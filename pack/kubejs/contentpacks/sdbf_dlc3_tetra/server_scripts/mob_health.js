// DLC3 怪物生命倍率（平衡模型第 1 节）：乘到主包 enemy/enemy_attributes_patterns.js 的 additionalStageScale 生命一列。
// 主包每次加载脚本都会重建这张表，这里每次加载只乘一次（表上记标记）。攻击、护甲、魔抗不变。
// 内容包脚本与主包脚本同一作用域时在加载时直接生效；不在同一作用域时由 mixin_scripts/enemy_health.js 在主包的
// 生成事件开头调用 global.sdbfDlc3ApplyMobHealth（同样只乘一次）。
let SDBF_DLC3_MOB_HEALTH = {
    '1_2': 1.02, '1_3': 1.04, '1_4': 1.08,
    '2_1': 1.17, '2_2': 1.22, '2_3': 1.26,
    '3_1': 1.40, '3_2': 1.49, '3_3': 1.58,
    '4_1': 1.71, '4_2': 1.89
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
