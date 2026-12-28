import test from 'node:test'
import assert from 'node:assert/strict'
import {createHash} from 'node:crypto'
import {writeFileSync, mkdirSync, linkSync, symlinkSync} from 'node:fs'
import {join} from 'node:path'
import {spawnSync} from 'node:child_process'
import {freezeCandidate, verifyEvidence} from '../skills/swift-cycle/scripts/verify.mjs'

import {workspace} from './workspace.mjs'

const cli = join(import.meta.dirname,'../skills/swift-cycle/scripts/verify.mjs')
const digest = bytes => createHash('sha256').update(bytes).digest('hex')
function setup(t) {
  const root = workspace(t)
  const put = (p, bytes) => writeFileSync(join(root,p), bytes)
  mkdirSync(join(root,'说明'))
  put('说明/原 文.md','10 秒')
  put('Out.mjs','throw new Error("must not run")')
  put('lib',Buffer.from([0,255]))
  const plan = {inputs:['说明/原 文.md'], outputs:['Out.mjs'], dependencies:['lib'],
    author:'maker',reviewer:'tester', replay:[], proofs:['p1','p2','extra'],
    checks:[{id:'read',action:'读回',expected:'10'},{id:'home',action:'查看首页',expected:'10'}]}
  function build(tag) {
    const snap = freezeCandidate(root,plan)
    const observations = snap.cases.map((c,i) => {
      const path = plan.proofs[i], bytes = tag+c.id
      put(path,bytes)
      return {id:tag+i,candidate:snap.candidate,check:c.id,caseId:c.caseId,by:'tester',
        at:'2026-12-28T00:00:00.000001Z',observed:'10',path,sha256:digest(bytes)}
    })
    return {binding:snap.binding,blockers:[],observations}
  }
  const receipt = build('a')
  const run = (r=receipt) => verifyEvidence(root,plan,r)
  const freeze = () => freezeCandidate(root, plan)
  function repair(){
    const [failure,downstream] = receipt.observations
    failure.observed='5'
    assert.equal(run().status,'FAIL')
    plan.replay=[{failure,impact:[downstream.caseId]}]
    plan.proofs=['new1','new2']
    put('Out.mjs','修复')
    return build('b')
  }
  return {root,put,plan,receipt,run,freeze,repair}
}

test('ESM and CLI bind bytes, no target execution',t=>{
  const {root,plan,receipt,run,freeze}=setup(t)
  assert.equal(run().status,'CHECKED')
  assert.equal(freeze().files[2].sha256,digest(Buffer.from([0,255])))
  for (const [input,status,exit] of [[{plan},'FROZEN',0],[{plan,receipt},'CHECKED',0],
    [{plan,receipt:{...receipt,observations:[]}},'MISSING',1],['{','BLOCKED',1]]) {
    const p=spawnSync(process.execPath,[cli],{cwd:root,input:typeof input==='string'?input:JSON.stringify(input),encoding:'utf8'})
    assert.equal(p.status,exit,p.stderr)
    assert.equal(JSON.parse(p.stdout).status,status)
  }
})
for(const path of ['说明/原 文.md','Out.mjs','lib','p1']) test('post-check drift '+path,t=>{
  const {put,run}=setup(t)
  assert.equal(run().status,'CHECKED')
  put(path,'drift')
  assert.equal(run().status,'BLOCKED')
})
test('case policy and role identities are bound',t=>{
  const {plan,freeze,run}=setup(t)
  for(const actor of ['maker','Maker',' tester','']) {
    plan.reviewer=actor
    assert.throws(freeze)
  }
  plan.reviewer='other'
  assert.equal(run().status,'BLOCKED')
  plan.reviewer='tester'
  plan.checks[0].action+='!'
  assert.equal(run().errors[0].code,'BINDING')
  plan.checks.push(plan.checks[0])
  assert.throws(freeze,/DUP_CASE/)
})
test('local retests need explicit scope and cannot count as independent', t => {
  const {plan, receipt, freeze, run} = setup(t)
  plan.reviewer = plan.author
  assert.throws(freeze, /SAME_ACTOR/)
  plan.independent = false
  receipt.binding = freeze().binding
  for (const row of receipt.observations) row.by = plan.author
  assert.equal(run().status, 'CHECKED')
  assert.equal(run().independent, false)
  plan.independent = true
  assert.equal(run().status, 'BLOCKED')
  plan.independent = null
  assert.throws(freeze, /INDEPENDENCE/)
})

test('unsafe aliases, case mistakes, hard links and linked parents',t=>{
  const {root,plan,freeze}=setup(t)
  linkSync(join(root,'lib'),join(root,'hard'))
  plan.dependencies=[]
  for(const path of ['out.mjs','OUT.MJS','../Out.mjs','/a','a\\b','./Out.mjs','C:tmp',
    'Out.mjs:stream','NUL','a//x','a.','lib','hard','说明/原 文.md']) {
    plan.outputs=[path]
    assert.throws(freeze,path)
  }
  symlinkSync(join(root,'说明'),join(root,'redirect'),process.platform==='win32'?'junction':'dir')
  plan.outputs=['redirect/原 文.md']
  assert.throws(freeze,/LINK_OR_TYPE/)
})
test('missing, unresolved and malformed are distinct',t=>{
  const {receipt,run}=setup(t)
  receipt.blockers=['paused','dispute']
  assert.equal(run().status,'BLOCKED')
  receipt.blockers=[]
  receipt.observations.pop()
  assert.deepEqual(run().missing,['home'])
  assert.equal(run().status,'MISSING')
  delete receipt.blockers
  assert.equal(run().status,'BLOCKED')
})
test('wrong actor, claim, candidate, proof and duplicate IDs',t=>{
  const {receipt,run,put}=setup(t)
  for(const [key,value,code] of [['by','maker','REVIEWER'],['candidate','f'.repeat(64),'CANDIDATE'],
    ['caseId','x','CASE'],['path','lib','PROOF_SCOPE'],['sha256','0'.repeat(64),'PROOF'],
    ['id','a0','DUP_ID'],['observed','','TEXT'],['at','2026-02-29T00:00:00Z','TIME']]) {
    const r=structuredClone(receipt)
    r.observations[1][key]=value
    assert.equal(run(r).errors[0].code,code)
    assert.equal(run(r).status,'BLOCKED')
  }
  put('p2','aread')
  receipt.observations[1].sha256=receipt.observations[0].sha256
  assert.equal(run().errors[0].code,'REUSED_PROOF')
})
for (const front of [true,false]) test('bad evidence and genuine counterexample, bad first='+front,t=>{
  const {receipt,run,put}=setup(t)
  put('extra','independent')
  const row=receipt.observations[0]
  const fail={...row,id:'bad-value',observed:'5',path:'extra',sha256:digest('independent')}
  const bad=[null,{...row,at:'no'},{...row,check:'task'}]
  receipt.observations=front?[...bad,fail,...receipt.observations]:[...receipt.observations,fail,...bad]
  const out=run()
  assert.equal(out.status,'FAIL')
  assert.deepEqual(out.conflicts,['read'])
  assert.equal(out.failures[0].id,'bad-value')
  assert.deepEqual(out.errors.map(e=>e.code).sort(),['CASE','DUP_CHECK','FIELDS','TIME'])
})
test('a malformed blocker never hides valid counterevidence', t => {
  const {receipt, run} = setup(t)
  receipt.observations[0].observed = 'unexpected'
  receipt.blockers = ['paused', null, 'dispute']
  const result = run()
  assert.equal(result.status, 'FAIL')
  assert.deepEqual(result.blockers, ['paused', 'dispute'])
  assert.equal(result.errors[0].code, 'TEXT')
  assert.equal(result.failures[0].check, 'read')
  delete receipt.blockers
  assert.equal(run().status, 'FAIL')
})

test('the CLI fails closed on duplicate keys and malformed UTF-8', t => {
  const {root, plan, receipt} = setup(t)
  const valid = JSON.stringify({plan, receipt})
  const duplicate = '{"plan":null,' + valid.slice(1)
  const damaged = Buffer.from(valid)
  damaged[damaged.indexOf('maker')] = 255
  for (const input of [duplicate, damaged]) {
    const result = spawnSync(process.execPath, [cli], {cwd:root, input, encoding:'utf8'})
    assert.equal(result.status, 1)
    assert.equal(JSON.parse(result.stdout).status, 'BLOCKED')
  }
})

test('full pass plus bad tail cannot be checked, duplicate ID cannot erase failure',t=>{
  const {receipt,run}=setup(t)
  receipt.observations.push({ ...receipt.observations[0],check:'task' })
  assert.equal(run().status,'BLOCKED')
  Object.assign(receipt.observations[1],{id:'a0',observed:'5'})
  assert.equal(run().status,'FAIL')
  assert.equal(run().failures[0].index,1)
})
test('repair requires changed material, original case and downstream',t=>{
  const {run,plan,repair,freeze,put}=setup(t)
  const r=repair()
  assert.equal(run(r).status,'CHECKED')
  for (const i of [0,1]) {
    const partial=structuredClone(r)
    partial.observations.splice(i,1)
    assert.equal(run(partial).status,'MISSING')
    const c=plan.checks[i]
    c.action+='!'
    assert.throws(freeze,i===0?/CASE/:/IMPACT/)
    c.action=c.action.slice(0,-1)
  }
  put('Out.mjs','throw new Error("must not run")')
  assert.throws(freeze,/INVALID_REPAIR/)
  put('Out.mjs','修复')
  put('p1','lost')
  assert.throws(freeze,/OLD_PROOF/)
})
test('all retests respect microseconds, UTC and invalid clocks',t=>{
  const {run,repair}=setup(t)
  const r=repair()
  for(const row of r.observations) {
    for(const [at,code] of [['2026-12-28T08:00:00+08:00','PREDATES_FAILURE'],
      ['0001-01-01T00:00:00+01:00','TIME'],['2026-12-28T08:00:00+08:60','TIME'],
      ['2026-12-28T00:00:00','TIME'],['2026-12-28T00:00:00.0000001Z','TIME']]) {
      row.at=at
      assert.equal(run(r).errors[0].code,code)
    }
    row.at='2026-12-27T19:00:00.000001-05:00'
    assert.equal(run(r).status,'CHECKED')
  }
})
