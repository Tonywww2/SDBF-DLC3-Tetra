// DLC3 模块化饰品的成品配方：合成直接产出带默认模块的成品（实装计划第 7 节）。
// NBT 写「模块槽 → 模块 key」与「模块 key_material → 变体 key」，变体与用料见 tools/design_model 的体系脚本。
ServerEvents.recipes(event => {
    let modular = (item, modules) => {
        let nbt = {}
        Object.keys(modules).forEach(slot => {
            nbt[slot] = slot
            nbt[`${slot}_material`] = modules[slot]
        })
        return Item.of(item, nbt)
    }

    // 熔火之心：外壳熔核炽铁，导管火焰弹与黏液球，火芯熔渣锭（II 档）；火芯在工作台换成龙锭（III）、虹移之熵（IV）
    event.shapeless(modular('sdbf_dlc3_tetra:molten_heart', {
        'molten_heart/shell': 'molten_shell/alter_fiery',
        'molten_heart/conduit': 'molten_conduit/fire_charge',
        'molten_heart/core': 'molten_core/scoria'
    }), [
        'kubejs:alter_fiery',
        'minecraft:fire_charge',
        'minecraft:slime_ball',
        'kubejs:scoria_ingot'
    ]).id('sdbf_dlc3_tetra:molten_heart')

    // 毒素瓶：瓶身腐化晶莲，瓶塞黑木木板，毒芯腐化晶莲（II 档）；毒芯在工作台换成御腐水晶（I）、花粉球（III）、毒性腺体（IV）
    event.shapeless(modular('sdbf_dlc3_tetra:toxin_vial', {
        'toxin_vial/bottle': 'toxin_bottle/corrupted_crystalotus',
        'toxin_vial/stopper': 'toxin_stopper/dark_planks',
        'toxin_vial/core': 'toxin_core/corrupted_crystalotus'
    }), [
        'kubejs:corrupted_crystalotus',
        'twilightforest:dark_planks',
        'kubejs:corrupted_crystalotus'
    ]).id('sdbf_dlc3_tetra:toxin_vial')

    // 动力核心：青铜外壳（II 档）、锅炉；外壳在工作台换成钢（III）、压缩铁（IV），动力源换成电机、裂变引擎
    event.shapeless(modular('sdbf_dlc3_tetra:power_core', {
        'power_core/shell': 'power_shell/bronze',
        'power_core/source': 'power_source/boiler'
    }), [
        '2x #forge:ingots/bronze',
        'minecraft:furnace',
        'minecraft:water_bucket'
    ]).id('sdbf_dlc3_tetra:power_core')

    // 活体核心：受祝福的紫水晶蟹肉外壳（II 档）、狂乱血清、消化器；血清在工作台换成吸收、治愈、净化
    event.shapeless(modular('sdbf_dlc3_tetra:living_core', {
        'living_core/shell': 'living_shell/crab_meat',
        'living_core/serum': 'living_serum/frenzy',
        'living_core/digester': 'living_digester/meef'
    }), [
        'cataclysm:blessed_amethyst_crab_meat',
        'midnight:rifter_flesh',
        'twilightforest:raw_meef',
        'minecraft:fermented_spider_eye'
    ]).id('sdbf_dlc3_tetra:living_core')

    // 灾变之心：只有铁木基座，两个插件在工作台装
    event.shapeless(modular('sdbf_dlc3_tetra:cataclysm_heart', {
        'cataclysm_heart/base': 'cataclysm_base/ironwood'
    }), [
        '2x twilightforest:ironwood_ingot',
        'aether_redux:refined_sentrite',
        'aether:zanite_gemstone'
    ]).id('sdbf_dlc3_tetra:cataclysm_heart')

    // 炼金戒指：只有金戒坯，两个试剂在工作台装
    event.shapeless(modular('sdbf_dlc3_tetra:alchemy_ring', {
        'alchemy_ring/band': 'alchemy_band/gold'
    }), [
        '4x minecraft:gold_nugget',
        'minecraft:copper_ingot',
        'minecraft:glass_bottle'
    ]).id('sdbf_dlc3_tetra:alchemy_ring')

    // 诅咒戒指：只有铜戒坯，咒魂与诅咒层在工作台装
    event.shapeless(modular('sdbf_dlc3_tetra:cursed_ring', {
        'cursed_ring/band': 'cursed_band/copper'
    }), [
        'minecraft:copper_ingot',
        'minecraft:amethyst_shard'
    ]).id('sdbf_dlc3_tetra:cursed_ring')

    // 独立饰品：合成出最低档的默认模块，换吊坠、冠饰、靴底与升档在工作台
    event.shapeless(modular('sdbf_dlc3_tetra:necklace', {
        'necklace/cord': 'necklace_cord/string',
        'necklace/pendant': 'necklace_pendant/life_1'
    }), [
        '3x minecraft:string',
        '2x minecraft:amethyst_shard',
        'minecraft:golden_apple'
    ]).id('sdbf_dlc3_tetra:necklace')

    event.shapeless(modular('sdbf_dlc3_tetra:bracelet', {
        'bracelet/band': 'bracelet_band/copper'
    }), [
        '2x minecraft:copper_ingot',
        'minecraft:leather'
    ]).id('sdbf_dlc3_tetra:bracelet')

    event.shapeless(modular('sdbf_dlc3_tetra:glove', {
        'glove/palm': 'glove_palm/leather',
        'glove/knuckle': 'glove_knuckle/iron_1'
    }), [
        '3x minecraft:leather',
        'minecraft:string',
        '2x minecraft:iron_ingot'
    ]).id('sdbf_dlc3_tetra:glove')

    event.shapeless(modular('sdbf_dlc3_tetra:wader_boots', {
        'wader_boots/shell': 'wader_shell/leather',
        'wader_boots/sole': 'wader_sole/water'
    }), [
        '4x minecraft:leather',
        '2x minecraft:string',
        '2x aether:blue_aercloud'
    ]).id('sdbf_dlc3_tetra:wader_boots')

    event.shapeless(modular('sdbf_dlc3_tetra:crown', {
        'crown/band': 'crown_band/gold',
        'crown/jewel': 'crown_jewel/life_1'
    }), [
        '3x minecraft:gold_ingot',
        '2x aether:zanite_gemstone',
        'minecraft:golden_apple'
    ]).id('sdbf_dlc3_tetra:crown')
})
