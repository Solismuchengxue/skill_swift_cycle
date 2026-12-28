import { createHash } from 'node:crypto'
import { closeSync, fstatSync, lstatSync, openSync, readSync, readdirSync, realpathSync } from 'node:fs'
import { isAbsolute, join, parse, resolve } from 'node:path'
import { parseStrictJson } from './strict-json.mjs'

function need(ok, code) { if (!ok) throw new Error(code) }
function shape(x, fields) {
  need(x && typeof x === 'object' && !Array.isArray(x) &&
    Object.keys(x).sort().join(' ') === fields.split(' ').sort().join(' ') &&
    fields.split(' ').every(k => Object.hasOwn(x, k)), 'FIELDS')
}
function list(a) { need(Array.isArray(a) && a.length <= 1024, 'LIST'); return a }
function text(s) {
  need(typeof s === 'string' && s.isWellFormed() && s.trim() && s.length <= 8192, 'TEXT')
  return s
}
function id(s) { need(/^[a-z0-9][a-z0-9_.-]{0,95}$/.test(text(s)), 'ID'); return s }
function hash(x) { return createHash('sha256').update(JSON.stringify(x)).digest('hex') }
function unique(set, value, code) { need(!set.has(value), code); set.add(value) }

// Resolve every component without silently correcting casing or following a link.
function workspace(root) {
  need(isAbsolute(root) && resolve(root) === root, 'ROOT')
  let p = parse(root).root
  need(process.platform !== 'win32' || /^[a-z]:\\$/i.test(p), 'ROOT')
  for (const name of root.slice(p.length).split(/[\\/]/).filter(Boolean)) {
    p = join(p, name)
    need(lstatSync(p).isDirectory() && realpathSync.native(p) === p, 'ROOT')
  }
  return root
}
function safePath(path) {
  for (const name of text(path).split('/')) {
    need(name && !/[<>:"\\|?*\x00-\x1f]/.test(name) && !/[ .]$/.test(name) &&
      !/^(con|prn|aux|nul|com[1-9¹²³]|lpt[1-9¹²³])(\.|$)/i.test(name), 'PATH')
  }
  return path.normalize('NFC').toUpperCase()
}
function fingerprint(root, path, proof = false) {
  safePath(path)
  let p = root
  const parts = path.split('/')
  for (const [i, name] of parts.entries()) {
    need(readdirSync(p).includes(name), 'PATH_CASE_OR_MISSING')
    p = join(p, name)
    const st = lstatSync(p)
    need((i === parts.length - 1 ? st.isFile() && st.nlink === 1 : st.isDirectory())
      && realpathSync.native(p) === p, 'LINK_OR_TYPE')
  }
  const fd = openSync(p, 'r')
  try {
    const before = fstatSync(fd, { bigint: true })
    const h = createHash('sha256'), buf = Buffer.alloc(65536)
    let left = before.size
    need(before.isFile() && before.nlink === 1n && (!proof || left > 0n), 'FILE')
    while (left > 0n) {
      const n = readSync(fd, buf, 0, Number(left > 65536n ? 65536n : left), null)
      need(n > 0, 'DRIFT')
      h.update(buf.subarray(0, n))
      left -= BigInt(n)
    }
    const after = lstatSync(p, { bigint: true })
    need(['dev','ino','size','mtimeNs','ctimeNs','nlink'].every(k => before[k] === after[k]), 'DRIFT')
    return h.digest('hex')
  } finally { closeSync(fd) }
}

// Compare UTC instants without losing the fractional digits beyond milliseconds.
function instant(s) {
  const m = /^(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d)(?:\.(\d{1,6}))?(Z|[+-](?:[01]\d|2[0-3]):[0-5]\d)$/.exec(text(s))
  need(m && !s.startsWith('0000'), 'TIME')
  const local = Date.parse(m[1] + 'Z'), utc = Date.parse(m[1] + m[3])
  need(Number.isFinite(local) && new Date(local).toISOString() === m[1] + '.000Z' &&
    Number.isFinite(utc) && utc >= -62135596800000 && utc < 253402300800000, 'TIME')
  return BigInt(utc) * 1000n + BigInt((m[2] ?? '').padEnd(6, '0'))
}

function inspect(row, cases, candidate, reviewer) {
  shape(row, 'id candidate check caseId by at observed path sha256')
  id(row.id)
  const item = cases.find(c => c.id === row.check)
  need(item && item.caseId === row.caseId, 'CASE')
  need(row.candidate === candidate && /^[0-9a-f]{64}$/.test(text(candidate)), 'CANDIDATE')
  need(id(row.by) === reviewer, 'REVIEWER')
  need(/^[0-9a-f]{64}$/.test(text(row.sha256)), 'DIGEST')
  return { time: instant(row.at), fail: text(row.observed) !== item.expected }
}

function prepare(root, plan) {
  workspace(root)
  const scope = 'inputs outputs dependencies author reviewer checks proofs replay'
  const explicit = Object.hasOwn(plan, 'independent')
  shape(plan, explicit ? scope + ' independent' : scope)
  const independent = explicit ? plan.independent : true
  need(typeof independent === 'boolean', 'INDEPENDENCE')
  need(id(plan.author) !== id(plan.reviewer) || !independent, 'SAME_ACTOR')
  const paths = new Set(), checks = new Set(), proofs = new Set()
  const files = ['inputs','outputs','dependencies'].flatMap(role => list(plan[role]).toSorted().map(path => {
    unique(paths, safePath(path), 'DUP_PATH')
    return { role, path, sha256: fingerprint(root, path) }
  }))
  need(plan.outputs.length && list(plan.checks).length, 'EMPTY_SCOPE')
  for (const path of list(plan.proofs)) {
    unique(paths, safePath(path), 'DUP_PATH')
    proofs.add(path)
  }
  const cases = plan.checks.map(c => {
    shape(c, 'id action expected')
    unique(checks, id(c.id), 'DUP_CASE')
    return { id:c.id, expected:c.expected, caseId:hash([c.id, text(c.action), text(c.expected)]) }
  })
  const candidate = hash(['cycle/files/1', files])
  const ids = new Set(), digests = new Set()
  let floor = null
  const history = list(plan.replay).map(entry => {
    shape(entry, 'failure impact')
    const r = entry.failure
    const old = inspect(r, cases, r.candidate, r.by)
    need(old.fail && r.candidate !== candidate, 'INVALID_REPAIR')
    const affected = new Set()
    for (const caseId of list(entry.impact)) {
      need(cases.some(c => c.caseId === caseId), 'IMPACT')
      unique(affected, caseId, 'DUP_IMPACT')
    }
    unique(ids, r.id, 'DUP_ID')
    unique(digests, r.sha256, 'REUSED_PROOF')
    unique(paths, safePath(r.path), 'DUP_PATH')
    need(fingerprint(root, r.path, true) === r.sha256, 'OLD_PROOF')
    floor = floor === null || floor < old.time ? old.time : floor
    return [r.id,r.candidate,r.check,r.caseId,r.by,r.at,r.observed,r.path,r.sha256,entry.impact]
  })
  const binding = hash(['cycle/verify/1', candidate, plan.author, plan.reviewer, independent,
    cases.map(c => c.caseId), plan.proofs, history])
  return { snapshot:{ candidate, binding, independent, files, cases }, proofs, ids, digests, floor }
}

// Trusted host supplies scope separately from the observations.
export function freezeCandidate(root, plan) { return prepare(root, plan).snapshot }

export function verifyEvidence(root, plan, receipt) {
  const failures = [], errors = [], missing = [], blockers = [], conflicts = []
  const result = { status:'BLOCKED', errors, blockers, missing, failures, conflicts, replay:[] }
  try {
    const {snapshot, proofs, ids, digests, floor} = prepare(root, plan)
    const {candidate, binding, cases} = snapshot
    Object.assign(result, {candidate, binding, independent:snapshot.independent, replay:plan.replay.map(r => r.failure.id)})
    // A malformed envelope must block success without masking a genuine failure.
    try { shape(receipt, 'binding blockers observations') }
    catch (e) { errors.push({code:reason(e)}) }
    need(receipt.binding === binding, 'BINDING')
    const seen = new Map(), covered = new Set(), proofChecks = []
    for (const [index, row] of list(receipt.observations).entries()) {
      try {
        const {time, fail} = inspect(row, cases, candidate, plan.reviewer)
        need(proofs.has(row.path), 'PROOF_SCOPE')
        need(fingerprint(root, row.path, true) === row.sha256, 'PROOF')
        if (fail) failures.push({index, id:row.id, check:row.check, sha256:row.sha256, at:row.at})
        if (seen.has(row.check)) {
          if (seen.get(row.check) !== fail) conflicts.push(row.check)
          errors.push({index, code:'DUP_CHECK'})
        } else seen.set(row.check, fail)
        unique(ids, row.id, 'DUP_ID')
        unique(digests, row.sha256, 'REUSED_PROOF')
        need(floor === null || time >= floor, 'PREDATES_FAILURE')
        covered.add(row.check)
        proofChecks.push(row)
      } catch (e) { errors.push({index, code:reason(e)}) }
    }
    for (const c of cases) if (!covered.has(c.id)) missing.push(c.id)
    for (const [index, b] of list(receipt.blockers).entries()) {
      try { blockers.push(id(b)) }
      catch (e) { errors.push({blocker:index, code:reason(e)}) }
    }
    for (const r of proofChecks) need(fingerprint(root, r.path, true) === r.sha256, 'DRIFT')
    need(freezeCandidate(root, plan).binding === binding, 'DRIFT')
    if (!errors.length && !blockers.length) result.status = missing.length ? 'MISSING' : 'CHECKED'
  } catch (e) { errors.push({code:reason(e)}) }
  if (failures.length) result.status = 'FAIL'
  return result
}

function reason(e) { return /^[A-Z_]+$/.test(e?.message) ? e.message : 'INVALID_OR_UNREADABLE' }

if (import.meta.main) {
  try {
    need(process.argv.length === 2, 'ARGS')
    const chunks = []
    let length = 0
    for await (const chunk of process.stdin) {
      length += chunk.length
      need(length <= 2097152, 'TOO_LARGE')
      chunks.push(chunk)
    }
    const packet = parseStrictJson(new TextDecoder('utf-8', {fatal:true}).decode(Buffer.concat(chunks)))
    const check = Object.hasOwn(packet, 'receipt')
    shape(packet, check ? 'plan receipt' : 'plan')
    const out = check ? verifyEvidence(process.cwd(), packet.plan, packet.receipt)
      : {status:'FROZEN', ...freezeCandidate(process.cwd(), packet.plan)}
    console.log(JSON.stringify(out))
    process.exitCode = ['FROZEN','CHECKED'].includes(out.status) ? 0 : 1
  } catch (e) {
    console.log(JSON.stringify({status:'BLOCKED', errors:[{code:reason(e)}]}))
    process.exitCode = 1
  }
}
