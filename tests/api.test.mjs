import test from 'node:test'
import assert from 'node:assert/strict'
import {createHash} from 'node:crypto'
import {join, dirname} from 'node:path'
import {fork, spawnSync} from 'node:child_process'
import {once} from 'node:events'
import {closeSync,openSync} from 'node:fs'
import {mkdirSync,writeFileSync,readFileSync,readdirSync} from 'node:fs'
import {workspace} from './workspace.mjs'
import {createApi, readPipe} from '../skills/swift-cycle/scripts/api.mjs'

const fake='sk-only_for_mock_1234', original='限制 10 秒', op='SIMULATE_ONCE'
function fixture(t,chat=false) {
  const dir=workspace(t)
  const root=join(dir,'原 文'), vault=join(dir,'restricted')
  mkdirSync(root); mkdirSync(vault)
  const put=(path,text)=>writeFileSync(join(root,path),text)
  put('A.md',original); put('B.md','报告 10'); put('tool','excluded content')
  const packet={task:'核实时间',paths:['A.md','B.md'],plan:{
    inputs:['A.md'],dependencies:['tool'],outputs:['B.md'],proofs:[],author:'a',reviewer:'b',
    checks:[{id:'c',action:'read',expected:'10'}],replay:[]},
    policy:{request:'a'.repeat(32),organization:'org-test',project:'proj-test',credentialRef:'ref',
      model:'example-v1',effort:'low',tier:'default',inputLimit:8000,outputLimit:100,
      budget:18000,rates:{input:2,cached:1,output:5},priceRef:'fixture',timeoutMs:2000,
      expires:Date.now()+240000,...(chat?{protocol:'chat'}:{})}}
  const x={root,vault,put,packet,requests:[],reads:[],change:()=>{},files:()=>readdirSync(vault).map(
    name=>readFileSync(join(vault,name),'utf8')).join('')}
  const mock={
    pipe(fd) {
      x.reads.push(fd)
      if (!fd) return {approve:x.preview.approval}
      return {ref:'ref',key:fake}
    },
    async fetch(url,options) {
      const body=JSON.parse(options.body)
      x.requests.push({url,options,body,holds:x.api.usage().held})
      const content=JSON.stringify({binding:x.preview.intent.binding,findings:[{check:'c',file:1,line:1,kind:'risk',note:'Verify the timeout unit'}]})
      const r={model:'example-v1',service_tier:'default',...(chat?
        {id:'chatcmpl-mock',object:'chat.completion',choices:[{finish_reason:'stop',message:{role:'assistant',content}}],
          usage:{prompt_tokens:100,completion_tokens:30,total_tokens:130,prompt_tokens_details:{cached_tokens:40},
            completion_tokens_details:{reasoning_tokens:10}}}:
        {id:'resp_mock',object:'response',status:'completed',output:[{type:'message',role:'assistant',
          status:'completed',content:[{type:'output_text',text:content}]}],
          usage:{input_tokens:100,output_tokens:30,total_tokens:130,input_tokens_details:{cached_tokens:40},
            output_tokens_details:{reasoning_tokens:10}}})}
      x.change(r)
      return Response.json(r)
    }}
  x.mock=mock
  x.restart=()=>createApi({root,vault,mock})
  x.api=x.restart()
  x.previewNow=()=>x.preview=x.api.preview(packet)
  x.enable=()=>{x.api.on();return x.previewNow()}
  x.send=()=>x.api.send(packet,op)
  return x
}
// Run this same test file as a child with no inherited API environment. Both
// the inherited pipe reader and the real reservation code run before the fake.
async function worker() {
  const [packet] = await once(process, 'message')
  const root = process.cwd()
  const vault = join(dirname(root), 'restricted')
  assert.ok(root.endsWith('原 文') && dirname(root).includes('Cycle 核验 '))
  const api = createApi({root, vault, mock:{
    pipe: fd => readPipe(fd, 3000),
    async fetch() {
      process.send({reserved:api.usage().held})
      const [action] = await once(process, 'message')
      if (action === 'crash') process.exit(17)
      throw new Error('simulated wire fault')
    }
  }})
  api.on()
  process.send({approve:api.config(packet).approval})
  process.send(await api.send(packet, op))
  process.disconnect()
}

if (process.argv[2] === 'synthetic-pipes') {
  await worker()
} else {

test('config is a snapshot and old and new previews have identical limits and approvals', t=>{
  const x=fixture(t)
  const config=x.api.config()
  assert.deepEqual(config,createApi({mock:{}}).config())
  assert.deepEqual(config,{mode:'MOCK',enabled:false,defaultProtocol:'responses',
    routes:{responses:'https://api.openai.com/v1/responses',chat:'https://api.openai.com/v1/chat/completions'},
    maxTimeoutMs:120000,maxFiles:16,maxWireBytes:131072})
  assert.deepEqual(x.api.preview(x.packet),{status:'BLOCKED',reason:'OFF'})
  config.routes.responses='invalid'
  config.defaultProtocol='chat'
  config.maxTimeoutMs=1
  const preview=x.enable()
  assert.deepEqual(x.api.config(x.packet),preview)
  assert.equal(preview.intent.protocol,'responses')
  assert.equal(preview.intent.endpoint,x.api.config().routes.responses)
  assert.equal(x.api.config().enabled,true)
  assert.equal(x.api.preview().status,'BLOCKED')
  for (const [field,value] of [['protocol',undefined],['protocol','constructor'],['tier','auto'],['effort','max']]) {
    const packet=structuredClone(x.packet)
    packet.policy[field]=value
    assert.deepEqual(x.api.preview(packet),{status:'BLOCKED',reason:'POLICY_OR_SCOPE'})
    assert.deepEqual(x.api.config(packet),x.api.preview(packet))
  }
  x.api.off()
  assert.deepEqual(x.api.config(x.packet),x.api.preview(x.packet))
  assert.deepEqual(x.reads,[])
  assert.deepEqual(x.requests,[])
  assert.equal(x.files(),'')
})

test('published limits apply at the boundary and one unit over',async t=>{
  const x=fixture(t)
  const {maxTimeoutMs,maxFiles,maxWireBytes}=x.api.config()
  const {policy,paths,plan}=x.packet
  Object.assign(policy,{inputLimit:200000,budget:500000,timeoutMs:maxTimeoutMs})
  x.put('A.md','a'); x.put('B.md','b')
  assert.equal(x.enable().status,'PREVIEW')
  assert.equal((await x.send()).status,'OPINION')
  const overhead=Buffer.byteLength(x.requests[0].options.body)-2
  const remaining=maxWireBytes-overhead-65536
  x.put('A.md','a'.repeat(65536))
  x.put('B.md','b'.repeat(remaining))
  assert.equal(x.previewNow().status,'PREVIEW')
  x.put('B.md','b'.repeat(remaining+1))
  assert.equal(x.previewNow().status,'BLOCKED')
  x.put('A.md','a'); x.put('B.md','b')
  policy.timeoutMs++
  assert.equal(x.previewNow().status,'BLOCKED')
  policy.timeoutMs=maxTimeoutMs
  while(paths.length<=maxFiles) {
    const name='input-'+paths.length
    x.put(name,'a')
    paths.push(name)
    plan.inputs.push(name)
    if(paths.length>=maxFiles) assert.equal(x.previewNow().status,paths.length===maxFiles?'PREVIEW':'BLOCKED')
  }
  assert.equal(x.requests.length,1)
})

test('ledger checks options independently, even with a correct checksum',async t=>{
  const x=fixture(t,true)
  x.enable()
  assert.equal((await x.send()).status,'OPINION')
  const path=join(x.vault,x.packet.policy.request+'.hold')
  const original=readFileSync(path,'utf8')
  for(const bad of [{protocol:'constructor'},{tier:'auto'},{requestedEffort:'max'}]) {
    const {data}=JSON.parse(original)
    Object.assign(data,bad)
    const checksum=createHash('sha256').update(JSON.stringify(data)).digest('hex')
    writeFileSync(path,JSON.stringify({data,checksum}))
    assert.deepEqual(x.restart().usage(),{status:'UNKNOWN'})
  }
  writeFileSync(path,original)
  assert.equal(x.restart().usage().estimate,310)
})

test('OFF, preview, stale session, explicit opt-in',async t=>{
  const x=fixture(t)
  assert.equal(x.api.status().enabled,false)
  assert.equal((await x.send()).status,'BLOCKED')
  assert.equal(x.enable().status,'PREVIEW')
  assert.equal((await x.api.send(x.packet,'SEND_ONCE')).status,'BLOCKED')
  assert.deepEqual(x.reads,[])
  x.api.off()
  x.api.on()
  assert.equal((await x.send()).status,'BLOCKED')
  assert.deepEqual(x.reads,[0])
  assert.equal(x.files(),'')
})
for(const chat of [false,true]) test('wire, subset accounting and restart '+chat,async t=>{
  const x=fixture(t,chat)
  x.enable()
  const r=await x.send()
  assert.equal(r.status,'OPINION')
  assert.equal(r.mode,'MOCK')
  assert.deepEqual(r.usage,{input:100,output:30,cached:40,reasoning:10})
  assert.equal(r.estimate,310)
  const {url,options,body,holds}=x.requests[0]
  assert.equal(url,'https://api.openai.com/v1/'+(chat?'chat/completions':'responses'))
  assert.equal(options.redirect,'error')
  assert.equal(options.method,'POST')
  assert.equal(body.store,false)
  assert.equal(body.tools,undefined)
  assert.equal(chat?body.max_completion_tokens:body.max_output_tokens,100)
  assert.ok(options.body.includes(original))
  assert.ok(!options.body.includes('excluded content'))
  assert.equal(holds,16500)
  assert.equal(r.effort,null)
  const content=JSON.parse(chat?body.messages[1].content:body.input)
  assert.deepEqual(content.checks,[{id:'c',action:'read'}])
  assert.equal(x.api.usage().rows[0].requestedEffort,'low')
  assert.equal(x.api.usage().settled,null)
  const again=x.restart()
  assert.equal(again.status().enabled,false)
  assert.equal(again.usage().estimate,310)
  assert.equal(again.usage().held,0)
  x.enable()
  assert.equal((await x.send()).status,'BLOCKED')
  assert.equal(x.requests.length,1)
  for(const s of [fake,original,x.packet.task]) assert.ok(!(x.files()+JSON.stringify(r)).includes(s))
})
test('ineligible policy and unauthorized materials rejected before pipe',async t=>{
  const x=fixture(t)
  x.enable()
  for(const change of [{budget:16499},{timeoutMs:0},{rates:{input:1.2,cached:1,output:1}},
    {inputLimit:1},{protocol:'fallback'},{endpoint:'https://other.invalid'},{expires:Date.now()-1},
    {key:fake},{tier:'auto'},{model:fake},{request:'reuse'}]) {
    const p=structuredClone(x.packet)
    Object.assign(p.policy,change)
    assert.equal((await x.api.send(p,op)).status,'BLOCKED')
  }
  for(const paths of [['A.md'],['B.md','B.md'],['../bad','B.md'],['b.md'],['missing','B.md']]) {
    assert.equal((await x.api.send({...x.packet,paths},op)).status,'BLOCKED')
  }
  for(const s of [fake,'{"token":"test"}','password = test','x'.repeat(65537),Buffer.from([255]),'a\0b']) {
    x.put('A.md',s)
    assert.equal((await x.send()).status,'BLOCKED')
  }
  x.packet.paths[0]=x.packet.plan.inputs[0]='.env'
  x.put('.env','ordinary')
  assert.equal((await x.send()).status,'BLOCKED')
  assert.deepEqual(x.reads,[])
  assert.equal(x.requests.length,0)
})
test('changed intent, project-provided grant and changed local dependency',async t=>{
  const x=fixture(t)
  const {approval}=x.enable()
  for(const change of [{approve:approval},{task:'new'},{paths:['B.md']},
    {policy:{...x.packet.policy,effort:'high'}},{policy:{...x.packet.policy,protocol:'chat'}}])
    assert.equal((await x.api.send({...x.packet,...change},op)).status,'BLOCKED')
  x.put('tool','drift')
  assert.equal((await x.send()).status,'BLOCKED')
  assert.ok(!x.reads.includes(3))
  assert.equal(x.requests.length,0)
})
test('drift at credential delivery: hold survives, zero sends',async t=>{
  const x=fixture(t)
  x.enable()
  const read=x.mock.pipe
  x.mock.pipe=fd=>{if(fd===3)x.put('A.md','drift');return read(fd)}
  assert.equal((await x.send()).status,'PENDING')
  assert.equal(x.requests.length,0)
  assert.equal(x.restart().usage().held,16500)
})
test('different sessions share one exclusive spending window and fixed cap',async t=>{
  const x=fixture(t)
  x.packet.policy.budget=16500
  x.enable()
  const b=x.restart()
  b.on()
  const next=structuredClone(x.packet)
  next.policy.request='b'.repeat(32)
  const approvals=[x.preview.approval,b.config(next).approval]
  const read=x.mock.pipe
  x.mock.pipe=fd=>fd===0?{approve:approvals.shift()}:read(fd)
  const results=await Promise.all([x.send(),b.send(next,op)])
  assert.deepEqual(results.map(r=>r.status).sort(),['BLOCKED','OPINION'])
  assert.equal(x.requests.length,1)
  x.mock.pipe=read
  x.packet.policy.request='c'.repeat(32)
  x.previewNow()
  assert.equal((await x.send()).status,'BLOCKED')
  x.packet.policy.budget++
  x.previewNow()
  assert.equal((await x.send()).status,'BLOCKED')
  assert.equal(x.requests.length,1)
})
test('duplicate response retains second hold without counting usage twice',async t=>{
  const x=fixture(t)
  x.enable()
  await x.send()
  x.packet.policy.request='b'.repeat(32)
  x.previewNow()
  assert.equal((await x.send()).status,'PENDING')
  const state=x.restart().usage()
  assert.equal(state.estimate,310)
  assert.equal(state.held,16500)
})
test('unknown subsets are not actual zero',async t=>{
  const x=fixture(t)
  x.enable()
  x.change=r=>{delete r.usage.input_tokens_details;delete r.usage.output_tokens_details}
  const result=await x.send()
  assert.equal(result.usage.cached,null)
  assert.equal(result.usage.reasoning,null)
  assert.equal(result.estimate,350)
})
for(const [label,change] of Object.entries({
  refused:r=>r.output[0].content[0].type='refusal',
  incomplete:r=>r.status='incomplete',
  badModel:r=>r.model='other',
  badTier:r=>r.service_tier='other',
  badEffort:r=>r.reasoning={effort:'high'},
  noCriteria:r=>r.output[0].content[0].text=r.output[0].content[0].text.replace(/"findings":.*/, '"findings":[]}'),
  unknownCheck:r=>r.output[0].content[0].text=r.output[0].content[0].text.replace('"check":"c"', '"check":"missing"'),
  unsafeNote:r=>r.output[0].content[0].text=r.output[0].content[0].text.replace('Verify the timeout unit', fake),
  badUsage:r=>r.usage.input_tokens_details.cached_tokens=101,
  badTotals:r=>r.usage.total_tokens=999,
  badOpinion:r=>r.output[0].content[0].text='{}',
  wrongLine:r=>r.output[0].content[0].text=r.output[0].content[0].text.replace('"line":1','"line":9'),
  chatTruncated:r=>r.choices[0].finish_reason='length',
  chatRefused:r=>r.choices[0].message.refusal='no',
  transport:()=>{throw new Error(fake+original)}
})) test('no resend after '+label,async t=>{
  const x=fixture(t,label.startsWith('chat'))
  x.enable()
  x.change=change
  const result=await x.send()
  assert.equal(result.status,'PENDING')
  x.api=x.restart()
  x.packet.policy.request='c'.repeat(32)
  x.enable()
  assert.equal((await x.send()).status,'BLOCKED')
  assert.equal(x.api.usage().held,16500)
  assert.equal(x.requests.length,1)
  for(const s of [fake,original]) assert.ok(!(x.files()+JSON.stringify(result)).includes(s))
})
test('timeout abort and no retries',async t=>{
  const x=fixture(t)
  x.packet.policy.timeoutMs=50
  let count=0,signal
  x.mock.fetch=(_,o)=>{count++;signal=o.signal;return new Promise(()=>{})}
  x.enable()
  assert.equal((await x.send()).status,'PENDING')
  assert.equal(count,1)
  assert.equal(signal.aborted,true)
  assert.equal(x.restart().usage().held,16500)
})
test('damaged receipt blocks spending',async t=>{
  const x=fixture(t)
  x.enable()
  await x.send()
  writeFileSync(join(x.vault,readdirSync(x.vault).find(n=>n.endsWith('.done'))),'{}')
  assert.equal(x.api.usage().status,'UNKNOWN')
  x.packet.policy.request='c'.repeat(32)
  x.previewNow()
  assert.equal((await x.send()).status,'BLOCKED')
  assert.equal(x.requests.length,1)
})

test('status, off and rejected sends cannot touch the credential channel', async t => {
  const x = fixture(t)
  let inspected = false
  const trap = { get task() { inspected = true } }
  assert.equal(x.api.preview(trap).reason, 'OFF')
  assert.equal(x.api.config(trap).reason, 'OFF')
  assert.equal((await x.api.send(trap, op)).reason, 'OFF')
  assert.equal(inspected, false)
  x.enable()
  const read = x.mock.pipe
  x.mock.pipe = fd => { if (!fd) x.api.off(); return read(fd) }
  assert.equal((await x.send()).status, 'BLOCKED')
  assert.deepEqual(x.reads, [0])
  assert.equal(x.requests.length, 0)
})

test('revocation after dispatch aborts transmission and leaves the hold', async t => {
  const x = fixture(t)
  x.enable()
  x.mock.fetch = async (_, options) => {
    x.api.off()
    assert.equal(options.signal.aborted, true)
    throw new Error('aborted')
  }
  assert.equal((await x.send()).status, 'PENDING')
  assert.equal(x.api.usage().status, 'PENDING')
  assert.equal(x.api.status().enabled, false)
})

test('redirect, unexpected origin, wrong content and oversized output never yield an opinion', async t => {
  for (const response of [Response.redirect('https://example.invalid'), {status:200,redirected:true},
    {status:200,url:'https://example.invalid'}, new Response('text'),
    Response.json({text:'x'.repeat(524289)})]) {
    const x = fixture(t)
    x.enable()
    let calls = 0
    x.mock.fetch = async () => { calls++; return response }
    assert.equal((await x.send()).status, 'PENDING')
    assert.equal(calls, 1)
  }
})

test('a complete opinion cannot omit an approved criterion or reveal local answers', async t => {
  const x = fixture(t)
  x.packet.plan.checks.push({id:'second',action:'verify section 2',expected:'hidden-answer'})
  x.enable()
  assert.equal((await x.send()).status, 'PENDING')
  assert.equal(x.requests[0].options.body.includes('hidden-answer'), false)
})

test('credential reference mismatch and candidate drift after dispatch are unresolved', async t => {
  const mismatch = fixture(t)
  mismatch.enable()
  const read = mismatch.mock.pipe
  mismatch.mock.pipe = fd => fd === 3 ? {ref:'other',key:fake} : read(fd)
  assert.equal((await mismatch.send()).status, 'PENDING')
  assert.equal(mismatch.requests.length, 0)
  const drift = fixture(t)
  drift.enable()
  drift.change = () => drift.put('B.md', 'updated')
  assert.equal((await drift.send()).status, 'PENDING')
  assert.equal(drift.restart().usage().held, 16500)
})

test('standalone inspection is local and cannot enable a persistent session', t => {
  const {root,vault} = fixture(t)
  const run = (...args) => spawnSync(process.execPath,
    [join(import.meta.dirname,'../skills/swift-cycle/scripts/api.mjs'),...args], {cwd:root,encoding:'utf8'})
  assert.equal(JSON.parse(run('status').stdout).enabled, false)
  assert.equal(JSON.parse(run('config').stdout).defaultProtocol, 'responses')
  assert.equal(JSON.parse(run('usage',vault).stdout).status, 'READY')
  assert.equal(JSON.parse(run('usage',root).stdout).status, 'BLOCKED')
  for (const command of ['on','preview','send']) assert.equal(run(command).status, 1)
  assert.deepEqual(readdirSync(vault), [])
})

test('only returned effort is recorded as observed', async t => {
  const x = fixture(t)
  x.enable()
  x.change = r => { r.reasoning = {effort:'low'} }
  assert.equal((await x.send()).effort, 'low')
  assert.equal(x.api.usage().rows[0].request, x.packet.policy.request)
  assert.equal(x.api.usage().rows[0].effort, 'low')
})

async function childFor(t, x, input = 'pipe') {
  const child = fork(import.meta.filename, ['synthetic-pipes'], {
    cwd: x.root, windowsHide: true, timeout: 12000, execArgv: [],
    env: { SystemRoot:process.env.SystemRoot || '' },
    stdio:[input,'ignore','inherit','pipe','ipc']
  })
  const exited = once(child, 'exit')
  const next = () => Promise.race([
    once(child, 'message').then(([data]) => data),
    exited.then(([code]) => { throw new Error('Unexpected child exit ' + code) })
  ])
  const approval = next()
  child.send(x.packet)
  const grant = await approval
  return {child, exited, next, grant}
}

for (const source of ['ignore', 'file']) test('inherited descriptors reject '+source, async t => {
  const x = fixture(t)
  const fd = openSync(join(x.root, 'A.md'), 'r')
  try {
    const {next,exited} = await childFor(t,x,source === 'file' ? fd : source)
    assert.equal((await next()).status, 'BLOCKED')
    assert.equal((await exited)[0], 0)
    assert.equal(x.files(), '')
  } finally { closeSync(fd) }
})

for (const outcome of ['crash', 'fault']) test('cross-process hold and restart on '+outcome, async t => {
  const x = fixture(t)
  const {child,next,grant,exited} = await childFor(t,x)
  const ready = next()
  child.stdin.end(JSON.stringify(grant))
  child.stdio[3].end(JSON.stringify({ref:'ref',key:fake}))
  assert.equal((await ready).reserved, 16500)
  assert.equal(x.api.usage().status, 'BUSY')
  x.packet.policy.request = 'c'.repeat(32)
  x.enable()
  assert.equal((await x.send()).status, 'BLOCKED')
  child.send(outcome)
  assert.equal((await exited)[0], outcome === 'crash' ? 17 : 0)
  x.api = x.restart()
  x.enable()
  assert.equal((await x.send()).status, 'BLOCKED')
  assert.equal(x.api.usage().held, 16500)
  assert.equal(x.api.usage().status, outcome === 'crash' ? 'BUSY' : 'PENDING')
  assert.equal(x.requests.length, 0)
  assert.ok(!x.files().includes(fake))
})
}
