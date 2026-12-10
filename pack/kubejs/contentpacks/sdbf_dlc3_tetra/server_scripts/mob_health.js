// DLC3 怪物生命倍率（平衡模型第 1 节；按平衡调整方案第 1.8 节，2026-12-09 作者审定）：
// max(1, (1 + T/2) × 0.9)，乘到主包 enemy/enemy_attributes_patterns.js 的 additionalStageScale 生命一列。
// 主包每次加载脚本都会重建这张表，这里每次加载只乘一次（表上记标记）。攻击、护甲、魔抗不变。
// 内容包脚本与主包脚本同一作用域时在加载时直接生效；不在同一作用域时由 mixin_scripts/enemy_health.js 在主包的
// 生成事件开头调用 global.sdbfDlc3ApplyMobHealth（同样只乘一次）。
let SDBF_DLC3_MOB_HEALTH = {
    '2_1': 1.03, '2_2': 1.06, '2_3': 1.08,
    '3_1': 1.15, '3_2': 1.19, '3_3': 1.24,
    '4_1': 1.30, '4_2': 1.40
}

global.sdbfDlc3ApplyMobHealth = table => {
    if (!table || table.__sdbf_dlc3_health) return
    Object.keys(SDBF_DLC3_MOB_HEALTH).forEach(stage => {
        if (table[stage]) table[stage][1] = table[stage][1] * SDBF_DLC3_MOB_HEALTH[stage]
    })
    Object.defineProperty(table, '__sdbf_dlc3_health', { value: true, enumerable: false })
    console.info('[SDBF DLC3] 怪物生命倍率已乘到 additionalStageScale')
}

if (typeof additionalStageScale !== 'undefined') {
    global.sdbfDlc3ApplyMobHealth(additionalStageScale)
}
