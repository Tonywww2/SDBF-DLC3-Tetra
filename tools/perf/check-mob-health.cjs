// 从 DLC 仓库根目录运行 node tools/perf/check-mob-health.cjs
const assert = require('node:assert/strict')
const fs = require('node:fs')
const vm = require('node:vm')

const pack = 'pack/kubejs/contentpacks/sdbf_dlc3_tetra'
const read = path => fs.readFileSync(path, 'utf8')
const source = read(pack + '/server_scripts/mob_health.js')
const mixin = read(pack + '/mixin_scripts/enemy_health.js')
const base = read('../kubejs/server_scripts/enemy/enemy_attributes_patterns.js')
const table = JSON.parse(base.match(/let\s+additionalStageScale\s*=\s*(\{[^}]+})/)[1])
const stages = { '2_1': 1.03, '2_2': 1.06, '2_3': 1.08, '3_1': 1.15,
    '3_2': 1.19, '3_3': 1.24, '4_1': 1.30, '4_2': 1.40 }
const expected = structuredClone(table)
for (const [key, scale] of Object.entries(stages)) expected[key][1] *= scale

// 只模拟 KLM 的两个回调注册，倍率逻辑运行实际脚本。
for (const shared of [true, false]) {
    const hooks = []
    let calls = 0
    const KLM = {
        type() { return this }, at() { return this }, in() { return this },
        locate(i) { this.index = i; return this },
        inject(fn) { hooks[this.index] = fn }
    }
    const ctx = vm.createContext({ global: {}, KLM })
    if (shared) ctx.additionalStageScale = structuredClone(table)
    vm.runInContext(source, ctx)
    vm.runInContext(mixin, ctx)
    assert.equal(hooks.length, 2)
    const apply = ctx.global.sdbfDlc3ApplyMobHealth
    ctx.global.sdbfDlc3ApplyMobHealth = t => { calls++; apply(t) }
    if (!shared) ctx.additionalStageScale = structuredClone(table)
    for (let n = 0; n < 100000; n++) hooks[n & 1]({})
    assert.deepEqual(ctx.additionalStageScale, expected)
    assert.equal(calls, shared ? 0 : 1)
    assert.equal(Object.getOwnPropertyDescriptor(ctx.additionalStageScale, '__sdbf_dlc3_health').enumerable, false)
    ctx.additionalStageScale = structuredClone(table)
    hooks[1]({})
    hooks[0]({})
    assert.equal(calls, shared ? 1 : 2)
    assert.deepEqual(ctx.additionalStageScale, expected)
    console.log('PASS mob health', shared ? 'shared' : 'fallback', '100000 events + reload')
}
