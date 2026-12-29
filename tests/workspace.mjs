import { lstatSync, mkdirSync, mkdtempSync, realpathSync } from 'node:fs'
import { rm } from 'node:fs/promises'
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
  t.after(async () => {
    check(parent)
    check(root)
    const now = lstatSync(root, { bigint: true })
    if (dirname(root) !== parent || now.dev !== dev || now.ino !== ino) throw new Error('Changed workspace')
    // On Windows rmSync returned successfully with this Unicode path still present.
    await rm(root, { recursive: true, maxRetries: 3 })
    if (lstatSync(root, { throwIfNoEntry: false })) throw new Error(`Workspace still present: ${root}`)
  })
  return root
}
