//mixin(value = "server_scripts:enemy/enemy_attributes.js")
// DLC3 怪物生命倍率的后备入口：在主包两处 EntityEvents.spawned 的开头把倍率乘进 additionalStageScale（只乘一次），
// 见 server_scripts/mob_health.js。

KLM.type('EventSubscription')
    .at('head')
    .in('EntityEvents.spawned')
    .locate(0)
    .inject(function sdbfDlc3DragonSpawned(event) {
        if (typeof additionalStageScale !== 'undefined' && additionalStageScale && !additionalStageScale.__sdbf_dlc3_health
                && global.sdbfDlc3ApplyMobHealth) {
            global.sdbfDlc3ApplyMobHealth(additionalStageScale)
        }
    })

KLM.type('EventSubscription')
    .at('head')
    .in('EntityEvents.spawned')
    .locate(1)
    .inject(function sdbfDlc3Spawned(event) {
        if (typeof additionalStageScale !== 'undefined' && additionalStageScale && !additionalStageScale.__sdbf_dlc3_health
                && global.sdbfDlc3ApplyMobHealth) {
            global.sdbfDlc3ApplyMobHealth(additionalStageScale)
        }
    })
