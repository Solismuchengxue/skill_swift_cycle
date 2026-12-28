// Windows fallback for one known local Codex Desktop registration. Never list
// unrelated projects or infer a project ID from a matching filesystem path.
import { DatabaseSync } from 'node:sqlite'
import { homedir } from 'node:os'
import { statSync } from 'node:fs'
import { join, win32 } from 'node:path'
import { parseArgs } from 'node:util'
import { parseStrictJson } from './strict-json.mjs'

function requireMatch(ok, code) {
  if (!ok) throw new Error(code)
}

export function canonicalWindowsPath(input) {
  requireMatch(typeof input === 'string' && input.isWellFormed(), 'PATH')
  let path = input.replaceAll('/', '\\')
  if (/^\\\\\?\\UNC\\/i.test(path)) path = '\\\\' + path.slice(8)
  else if (/^\\\\\?\\[A-Za-z]:\\/.test(path)) path = path.slice(4)

  const drive = /^[A-Za-z]:\\/.test(path)
  requireMatch(drive || /^\\\\[^\\?.][^\\]*\\[^\\]+\\/.test(path), 'PATH')
  for (const part of path.slice(drive ? 3 : 2).split('\\')) {
    requireMatch(!/^(?:con|prn|aux|nul|conin\$|conout\$|com[0-9¹²³]|lpt[0-9¹²³])(?: *\.|$)/i.test(part), 'PATH')
    requireMatch(!/[ .]$|[<>:"|?*\x00-\x1f]/.test(part), 'PATH')
  }
  // Full Unicode case conversion can collapse distinct Windows directory names.
  const canonical = win32.normalize(path).replace(/[A-Z]/g, ch => ch.toLowerCase())
  return canonical.length > 3 ? canonical.replace(/\\$/, '') : canonical
}

export function verifyProject(database, projectId, cwd) {
  requireMatch(typeof projectId === 'string' && projectId.trim() &&
    projectId.isWellFormed() && !projectId.includes('\0'), 'PROJECT_ID')
  const expected = canonicalWindowsPath(cwd)
  const db = new DatabaseSync(database, { readOnly: true, timeout: 1000 })
  let rows
  try {
    db.exec('PRAGMA trusted_schema=OFF; PRAGMA query_only=ON;')
    rows = db.prepare(
      "SELECT entry.value, entry.type, json_valid(settings.value) AS valid, " +
      "json_type(settings.value) AS container FROM settings, json_each(settings.value) AS entry " +
      "WHERE settings.key = 'local-projects' AND entry.key = ? LIMIT 2"
    ).all(projectId)
  } finally {
    db.close()
  }
  requireMatch(rows.length === 1, 'NOT_UNIQUE')
  const row = rows[0]
  requireMatch(row.valid && row.container === 'object' && row.type === 'object', 'RECORD')
  const record = parseStrictJson(row.value)
  requireMatch(record.id === projectId, 'IDENTITY')
  for (const key of ['hostId', 'projectKind']) {
    requireMatch(!Object.hasOwn(record, key) || record[key] === 'local', 'NOT_LOCAL')
  }
  const roots = record.rootPaths
  requireMatch(Array.isArray(roots) && roots.length === 1, 'ONE_ROOT')
  requireMatch(canonicalWindowsPath(roots[0]) === expected, 'ROOT_MISMATCH')
  if (process.platform === 'win32' && /^[a-z]:/.test(expected)) {
    const options = { bigint: true, throwIfNoEntry: false }
    const registered = statSync(roots[0], options)
    const actual = statSync(cwd, options)
    // The registration comparison is also used with synthetic path fixtures.
    // For an existing local directory require the same volume and file ID.
    if (registered || actual) {
      requireMatch(registered?.isDirectory() && actual?.isDirectory() &&
        actual.ino !== 0n && registered.dev === actual.dev && registered.ino === actual.ino, 'ROOT_MISMATCH')
    }
  }
  return { projectId, hostId: 'local', path: roots[0] }
}

if (import.meta.main) {
  try {
    requireMatch(process.platform === 'win32', 'WINDOWS_ONLY')
    const options = { 'project-id': { type: 'string' }, cwd: { type: 'string' } }
    const { values, tokens } = parseArgs({ options, tokens: true })
    requireMatch(tokens.length === 2, 'ARGS')
    const home = process.env.CODEX_HOME ?? join(homedir(), '.codex')
    canonicalWindowsPath(home)
    const expected = canonicalWindowsPath(values.cwd)
    if (/^[a-z]:/.test(expected)) requireMatch(statSync(values.cwd).isDirectory(), 'MISSING_DIRECTORY')
    const result = verifyProject(join(home, '.codex-global-state.sqlite'), values['project-id'], values.cwd)
    console.log(JSON.stringify(result))
  } catch (error) {
    const code = /^[A-Z_]+$/.test(error.message) ? error.message : 'INVALID_OR_UNREADABLE'
    console.error('Local project could not be verified (' + code + ')')
    process.exitCode = 1
  }
}
