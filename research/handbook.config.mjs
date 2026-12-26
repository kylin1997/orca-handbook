import { readFileSync } from 'node:fs'
import { resolve } from 'node:path'

const pkg = resolve('src/packages/process-host')
const manifest = JSON.parse(readFileSync(resolve(pkg, 'package.json'), 'utf8'))
const alias = Object.entries(manifest.exports)
  .filter(([, target]) => target['orca-source'])
  .map(([entry, target]) => ({
    find: manifest.name + entry.slice(1),
    replacement: resolve(pkg, target['orca-source'])
  }))
  .sort((a, b) => b.find.length - a.find.length)

export default {
  resolve: { alias },
  test: {
    maxWorkers: 1,
    isolate: false,
    setupFiles: ['config/scripts/test-runtime/environment/vitest-headless-emulator-preload.ts']
  }
}
