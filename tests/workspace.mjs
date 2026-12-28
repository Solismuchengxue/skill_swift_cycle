import { lstatSync, mkdirSync, mkdtempSync, realpathSync, rmSync } from 'node:fs'
import { dirname, join } from 'node:path'

// Only clean the new directory that this test just created, inside this checkout.
export function workspace(t) {
  const parent = join(realpathSync.native(join(import.meta.dirname, '..')), 'tmp')
  mkdirSync(parent, { recursive: true })
  function check(path) {
    if (!lstatSync(path).isDirectory() || realpathSync.native(path) !== path) {
      throw new Error('Redirected temporary directory')
    }
  }
  check(parent)
  const root = mkdtempSync(join(parent, 'Cycle 核验 '))
  check(root)
  const { dev, ino } = lstatSync(root, { bigint: true })
  t.after(() => {
    check(parent)
    check(root)
    const now = lstatSync(root, { bigint: true })
    if (dirname(root) !== parent || now.dev !== dev || now.ino !== ino) throw new Error('Changed workspace')
    rmSync(root, { recursive: true, maxRetries: 3 })
  })
  return root
}
