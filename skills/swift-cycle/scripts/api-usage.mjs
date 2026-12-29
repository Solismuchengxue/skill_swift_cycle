import { createHash } from 'node:crypto'
import { lstatSync, openSync, closeSync, readFileSync, writeFileSync, fsyncSync,
  unlinkSync, readdirSync, realpathSync } from 'node:fs'
import { join, parse, resolve } from 'node:path'
import { parseStrictJson } from './strict-json.mjs'

export const digest = bytes => createHash('sha256').update(bytes).digest('hex')
export function check(ok) { if (!ok) throw new Error('INVALID') }
export function uint(n) { check(Number.isSafeInteger(n) && n >= 0); return n }
export const positive = n => { check(uint(n) > 0); return n }
export function keys(obj, names) {
  check(obj && typeof obj === 'object' && !Array.isArray(obj))
  const wanted = names.split(' ')
  check(Object.keys(obj).length === wanted.length && wanted.every(k => Object.hasOwn(obj,k)))
}
const sha = s => typeof s === 'string' && /^[a-f0-9]{64}$/.test(s)

// Validate the original request and each stored reservation independently.
export function checkOptions(protocol, effort, tier) {
  check(['responses','chat'].includes(protocol))
  check(['none','minimal','low','medium','high','xhigh'].includes(effort))
  check(['default','flex','priority'].includes(tier))
}

export function cost(rates, usage) {
  keys(rates,'input cached output')
  keys(usage,'input cached output reasoning')
  const {input,cached,output,reasoning} = usage
  check(uint(rates.cached) <= positive(rates.input))
  positive(rates.output)
  check(cached === null || uint(cached) <= positive(input))
  check(reasoning === null || uint(reasoning) <= positive(output))
  return positive((positive(input) - (cached ?? 0))*rates.input +
    (cached ?? 0)*rates.cached + positive(output)*rates.output)
}

// Existing private directory, outside the target tree. Never create or reset it.
export function directory(dir) {
  check(resolve(dir) === dir)
  let p = parse(dir).root
  check(process.platform !== 'win32' || /^[a-z]:\\$/i.test(p))
  for (const name of dir.slice(p.length).split(/[\\/]/).filter(Boolean)) {
    p = join(p,name)
    check(lstatSync(p).isDirectory() && realpathSync.native(p) === p)
  }
  check(dir !== parse(dir).root)
  return dir
}
function persist(dir, name, data) {
  const fd = openSync(join(dir,name),'wx',0o600)
  try { writeFileSync(fd,JSON.stringify(data)); fsyncSync(fd) }
  finally { closeSync(fd) }
  if (process.platform !== 'win32') {
    const parent = openSync(dir,'r')
    try { fsyncSync(parent) } finally { closeSync(parent) }
  }
}
function load(dir, name) {
  const path = join(dir,name), stat = lstatSync(path)
  check(stat.isFile() && stat.nlink === 1 && stat.size <= 8192)
  const record = parseStrictJson(new TextDecoder('utf-8',{fatal:true}).decode(readFileSync(path)))
  keys(record,'data checksum')
  const {data,checksum} = record
  check(digest(JSON.stringify(data)) === checksum)
  return data
}
function save(dir,name,data) {
  persist(dir,name,{data,checksum:digest(JSON.stringify(data))})
}
function scan(dir,mode) {
  const names = new Set(readdirSync(dir)), responses = new Set(), rows = []
  const busy = names.delete('busy')
  if (busy) {
    const lock = lstatSync(join(dir, 'busy'))
    check(lock.isFile() && lock.size === 0 && lock.nlink === 1)
  }
  let held = 0, estimate = 0, cap = null
  for (const name of [...names].sort()) {
    if (!/^[a-f0-9]{32}\.hold$/.test(name)) continue
    const h = load(dir,name)
    keys(h,'mode request approval reserve budget rates inputLimit outputLimit protocol model tier requestedEffort priceRef')
    checkOptions(h.protocol,h.requestedEffort,h.tier)
    check([h.model,h.priceRef].every(s => typeof s === 'string' && /^[a-zA-Z0-9][a-zA-Z0-9._:-]{0,127}$/.test(s)))
    check(h.mode === mode && typeof h.request === 'string' && name === h.request+'.hold' && sha(h.approval))
    cap ??= positive(h.budget)
    check(h.budget === cap && h.reserve === cost(h.rates,
      {input:h.inputLimit,output:h.outputLimit,cached:null,reasoning:null}))
    names.delete(name)
    const done = h.request+'.done'
    if (!names.delete(done)) {
      held = uint(held + h.reserve)
      rows.push({...h,status:'PENDING',usage:null})
      continue
    }
    const d = load(dir,done)
    keys(d,'approval response usage estimate effort')
    check(d.effort === null || d.effort === h.requestedEffort)
    check(d.approval === h.approval && sha(d.response) && !responses.has(d.response))
    check(d.usage.input <= h.inputLimit && d.usage.output <= h.outputLimit)
    check(d.estimate === cost(h.rates,d.usage) && d.estimate <= h.reserve)
    estimate = uint(estimate + d.estimate)
    responses.add(d.response)
    rows.push({...h,...d,status:'ESTIMATE'})
  }
  check(!names.size && uint(held + estimate) <= (cap ?? 0))
  return {mode, status:busy ? 'BUSY' : held ? 'PENDING' : 'READY',
    unit:'nanoUSD',cap,held,estimate,settled:null,rows}
}
export function usage(dir,mode) {
  try { return scan(directory(dir),mode) } catch { return {status:'UNKNOWN'} }
}
export async function reserve(dir,hold,once) {
  const lock = join(directory(dir),'busy')
  closeSync(openSync(lock,'wx',0o600))
  try {
    const state = scan(dir,hold.mode)
    check(!state.held && (state.cap === null || state.cap === hold.budget))
    check(uint(state.estimate + hold.reserve) <= hold.budget)
    check(!state.rows.some(r => r.request === hold.request || r.approval === hold.approval))
    save(dir,hold.request+'.hold',hold)
    try {
      const {response,usage,opinion,effort} = await once()
      check(!state.rows.some(r => r.response === response))
      check(usage.input <= hold.inputLimit && usage.output <= hold.outputLimit)
      const estimate = cost(hold.rates,usage)
      check(estimate <= hold.reserve)
      save(dir,hold.request+'.done',{approval:hold.approval,response,usage,estimate,effort})
      return {mode:hold.mode,status:'OPINION',model:hold.model,tier:hold.tier,effort,usage,estimate,unit:'nanoUSD',opinion}
    } catch { return {mode:hold.mode,status:'PENDING'} }
  } finally { unlinkSync(lock) }
}
