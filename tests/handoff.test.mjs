import test from 'node:test'
import assert from 'node:assert/strict'
import { spawnSync } from 'node:child_process'
import { existsSync, mkdirSync, readFileSync, statSync } from 'node:fs'
import { join } from 'node:path'
import { DatabaseSync } from 'node:sqlite'
import { canonicalWindowsPath, verifyProject } from '../skills/swift-cycle/scripts/verify-local-project.mjs'
import { parseStrictJson } from '../skills/swift-cycle/scripts/strict-json.mjs'
import { workspace } from './workspace.mjs'

const id = 'fixture-one'
const cwd = 'F:\\Work\\Handoff'
const entry = { id, rootPaths: [cwd] }
const asMap = record => JSON.stringify({ [id]: record })

function fixture(t, ...rows) {
  const home = workspace(t)
  const file = join(home, '.codex-global-state.sqlite')
  const db = new DatabaseSync(file)
  try {
    db.exec('CREATE TABLE settings (scope, key, value)')
    const add = db.prepare("INSERT INTO settings VALUES ('desktop','local-projects',?)")
    for (const value of rows) add.run(value)
  } finally {
    db.close()
  }
  return { home, file, read: (path = cwd) => verifyProject(file, id, path) }
}

test('local registration needs neither a Git checkout nor a new database', t => {
  const { file, read } = fixture(t, asMap(entry))
  const before = readFileSync(file)
  assert.deepEqual(read('\\\\?\\f:\\WORK\\Handoff/'), { projectId: id, hostId: 'local', path: cwd })
  assert.deepEqual(before, readFileSync(file))
  assert.throws(() => read(cwd + '\\child'), /ROOT_MISMATCH/)
  assert.throws(() => verifyProject(file, ' ', cwd), /PROJECT_ID/)
  assert.throws(() => verifyProject(file, 'unknown', cwd), /NOT_UNIQUE/)
  const missing = file + '.missing'
  assert.throws(() => verifyProject(missing, id, cwd))
  assert.equal(existsSync(missing), false)
})

test('missing, duplicate or unrelated project registrations do not match', t => {
  const row = asMap(entry)
  for (const rows of [[], [row, row], [row.slice(0, -1) + ',' + row.slice(1)],
    [JSON.stringify({ other: entry })]]) {
    assert.throws(fixture(t, ...rows).read, /NOT_UNIQUE/)
  }
})

for (const [label, record, reason] of [
  ['embedded ID', { ...entry, id: 'other' }, /IDENTITY/],
  ['host', { ...entry, hostId: 'remote' }, /NOT_LOCAL/],
  ['kind', { ...entry, projectKind: 'remote' }, /NOT_LOCAL/],
  ['null host', { ...entry, hostId: null }, /NOT_LOCAL/],
  ['empty root', { id, rootPaths: [] }, /ONE_ROOT/],
  ['multiple roots', { id, rootPaths: [cwd, 'F:\\Other'] }, /ONE_ROOT/],
  ['different directory', { id, rootPaths: ['F:\\Other'] }, /ROOT_MISMATCH/],
  ['non-string root', { id, rootPaths: [false] }, /PATH/],
  ['missing record', {}, /IDENTITY/],
  ['null', null, /RECORD/],
  ['wrapped record', JSON.stringify(entry), /RECORD/],
]) test('rejects ' + label, t => assert.throws(fixture(t, asMap(record)).read, reason))

test('rejects duplicate escaped fields in the SQLite object', t => {
  const raw = asMap(entry).replace('{"id"', '{"\\u0069d":"other","id"')
  assert.throws(fixture(t, raw).read, /DUPLICATE_FIELD/)
})

test('invalid path aliases do not match even if both strings are identical', t => {
  for (const path of ['', 'F:Work', '\\Work', '\\\\.\\C:\\Work', cwd + '\\..\\Handoff',
    cwd + '\\.', cwd + ' ', cwd + ':data', '\\\\?\\relative\\path', 'F:\\W\0ork']) {
    assert.throws(() => canonicalWindowsPath(path), /PATH/)
  }
  const path = 'F:Work\\Handoff'
  assert.throws(() => fixture(t, asMap({ id, rootPaths: [path] })).read(path), /PATH/)
})

test('UNC, Unicode, spaces and extended path names', t => {
  const path = '\\\\server\\share\\项目 Name'
  const { read } = fixture(t, asMap({ ...entry, rootPaths: [path], hostId: 'local', projectKind: 'local' }))
  assert.equal(read('\\\\?\\UNC\\SERVER\\share\\项目 name').path, path)
  assert.equal(canonicalWindowsPath('f:/'), 'f:\\')
})

test('strict input rejects decoded duplicates, deep nesting and malformed JSON', () => {
  for (const input of ['{"x":1,"x":2}', '[{"a":1,"\\u0061" :2}]', '{"a":{"b":2,"b":3}}']) {
    assert.throws(() => parseStrictJson(input), /DUPLICATE_FIELD/)
  }
  for (const input of [null, '', '["x",]', '{"secret":invalid}', '['.repeat(129) + ']'.repeat(129)]) {
    assert.throws(() => parseStrictJson(input), /^((Syntax|Type)Error: )(JSON_INPUT|INVALID_JSON|JSON_DEPTH)$/)
  }
  const example = [{ x: ' } "key": ["escape\\"] ' }, { x: { x: 1 } }]
  assert.deepEqual(parseStrictJson(JSON.stringify(example)), example)
})

test('rejects Windows device names even when the registration agrees', t => {
  for (const name of ['NUL.txt', 'nul', 'COM1.bin', 'LPT²', 'conin$', 'aux .txt', 'PRN']) {
    const path = cwd + '\\' + name
    assert.throws(() => fixture(t, asMap({ id, rootPaths: [path] })).read(path), /PATH/)
  }
})

test('distinct Unicode paths cannot be collapsed by case conversion', t => {
  const dir = workspace(t)
  for (const [a,b] of [['İ', 'i\u0307'], ['K', 'K']]) {
    assert.notEqual(canonicalWindowsPath(cwd + '\\' + a), canonicalWindowsPath(cwd + '\\' + b))
    if (process.platform !== 'win32') continue
    const left = join(dir, a), right = join(dir, b)
    mkdirSync(left)
    mkdirSync(right)
    assert.notEqual(statSync(left, {bigint:true}).ino, statSync(right, {bigint:true}).ino)
    const { read } = fixture(t, asMap({ id, rootPaths: [left] }))
    assert.throws(() => read(right), /ROOT_MISMATCH/)
    assert.equal(read(left).path, left)
  }
})

test('CLI uses the specific local home and fails closed without a unique pair', t => {
  const local = workspace(t)
  const { home } = fixture(t, asMap({ id, rootPaths: [local] }))
  const script = join(import.meta.dirname, '../skills/swift-cycle/scripts/verify-local-project.mjs')
  const call = (...args) => spawnSync(process.execPath, [script, ...args], {
    encoding: 'utf8', env: { CODEX_HOME: home, SystemRoot: process.env.SystemRoot || '' },
  })
  const args = ['--project-id', id, '--cwd', local]
  const reply = call(...args)
  if (process.platform === 'win32') {
    assert.equal(reply.status, 0, reply.stderr)
    assert.deepEqual(JSON.parse(reply.stdout), { projectId: id, hostId: 'local', path: local })
    const omitted = spawnSync(process.execPath, [script, ...args], {
      cwd:local, encoding:'utf8', env:{ CODEX_HOME:home.slice(2), SystemRoot:process.env.SystemRoot },
    })
    assert.notEqual(omitted.status, 0)
    assert.match(omitted.stderr, /PATH/)
  } else {
    assert.match(reply.stderr, /WINDOWS_ONLY/)
  }
  for (const extra of [['--cwd', cwd], ['--project-id', id], ['--new']]) {
    const bad = call(...args, ...extra)
    assert.notEqual(bad.status, 0)
    assert.equal(bad.stdout, '')
  }
})
