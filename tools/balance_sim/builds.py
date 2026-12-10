"""各体系的成套配装（取各体系文档第 7 节「验收」列出的部件，主题明确的证印、锻核、咒戒一并装上）。
没有本体系内容的配装位按预算标称值补足（k = 1，与连招、敌人无关），见报告第 2 节。"""
from loadout import Build

E, C, F, H, CH = 'slashblade/dlc3_edge/', 'slashblade/dlc3_core/', 'slashblade/dlc3_fuller/', 'slashblade/dlc3_hone/', 'slashblade/dlc3_charm/'
SK, PL, SE = 'armor/dlc3_armor_socket/', 'armor/dlc3_plate/', 'armor/dlc3_seal/'
I = 'sdbf_dlc3_tetra:'


def parts(blade=None, hilt=None, wrap=None, socket=None, handle=None, scabbard=None, tsuba=None):
    p = {}
    for k, v in (('blade', blade), ('handle', handle or hilt), ('scabbard', scabbard or hilt), ('tsuba', tsuba or hilt),
                 ('wrap', wrap), ('socket', socket)):
        if v:
            p[k] = v
    return p


def B(name, system, p, imps=(), hone=None, sets=None, items=(), sockets=(), plates=None, seal=None, form=None, note=''):
    im = [(k, 1) for k in imps]
    if plates:
        im.append((PL + plates, 4))
    if seal:
        im.append((SE + seal, 1))
    return Build(name, system, parts=p, imps=im, hones=[H + hone] if hone else [], sets=sets or {}, items=list(items),
                 sockets=list(sockets), form=form, note=note)


BUILDS = [
    B('火焰·焰形＋超载', 'fire', parts('scorch', 'blaze', 'blaze', 'blaze_core'),
      [E + 'flame_edge', C + 'overload'], 'overload', {'inferno': 4}, [I + 'molten_heart'], [SK + 'fire_spellstone'],
      'heat_lining', 'dragon'),
    B('火焰·融骸＋烈阳', 'fire', parts('scorch', 'blaze', 'blaze', 'blaze_core'),
      [E + 'bone_melt', C + 'sun_burst'], 'overload', {'inferno': 4}, [I + 'molten_heart'], [SK + 'fire_spellstone'],
      'heat_lining', 'dragon'),
    B('冰霜·冰棱', 'frost', parts('rime', 'frost_edge', 'frost_edge', 'frost_core'),
      [E + 'shatter', C + 'ice_spike'], 'shatter', {'frost': 4}, (), [SK + 'frost_spellstone'], 'cold_lining', 'frost'),
    B('冰霜·凝滞', 'frost', parts('rime', 'frost_edge', 'frost_edge', 'frost_core'),
      [E + 'shatter', C + 'stasis'], 'shatter', {'frost': 4}, (), [SK + 'frost_spellstone'], 'cold_lining', 'frost'),
    B('雷霆·聚雷', 'thunder', parts('call_lightning', 'thunder', 'thunder', 'thunder'),
      [E + 'tribulation', C + 'focus', F + 'conduction'], 'call_lightning', {'thunder': 4},
      [I + 'cataclysm_heart', I + 'cataclysm_heart#cataclysm_offense/storm_3'], [SK + 'charge_core'], None, 'wind_runner'),
    B('雷霆·扩散', 'thunder', parts('call_lightning', 'thunder', 'thunder', 'thunder'),
      [E + 'tribulation', C + 'spread', F + 'conduction'], 'call_lightning', {'thunder': 4},
      [I + 'cataclysm_heart', I + 'cataclysm_heart#cataclysm_offense/storm_3'], [SK + 'charge_core'], None, 'wind_runner'),
    B('风之力', 'wind', parts('wind_force', 'airborne', 'airborne', 'return_wind'),
      [C + 'wind_control', F + 'breeze'], 'wind_force', None, (), [SK + 'wind_push'], None, 'wind_forge'),
    B('风之力·风眼', 'wind', parts('wind_force', 'airborne', 'airborne', 'return_wind'),
      [C + 'wind_eye', F + 'breeze'], 'wind_force', None, (), [SK + 'wind_push'], None, 'wind_forge'),
    B('幻影刃·地裂', 'phantom', parts('sword_qi', 'sword_force', 'sword_force', 'multi'),
      [E + 'earth_blade', F + 'aerial_qi', C + 'sword_case'], 'sword_qi', None, (), [SK + 'counter_blade'], None, 'knight'),
    B('物理破甲', 'phys', parts('lunge', 'keen', 'keen', 'heavy_blow'),
      [F + 'thrust', C + 'armor_crack', E + 'armor_killer'], 'lunge', {'heavy': 4}),
    B('瘟疫·撒毒', 'plague', parts('plague_wound', 'plague_power', 'plague_power', 'lost'),
      [C + 'plague_core', F + 'venom', E + 'spray_blight'], 'mixed_toxin', {'plague': 4}, [I + 'toxin_vial'], (), None,
      'nature'),
    B('瘟疫·永狂', 'plague', parts('plague_wound', 'plague_power', 'plague_power', 'lost'),
      [C + 'plague_core', F + 'venom', E + 'eternal_madness'], 'mixed_toxin', {'plague': 4}, [I + 'toxin_vial'], (),
      None, 'nature'),
    B('癫火', 'frenzy', parts('frenzy', 'fervor', 'fervor', 'spread'),
      [E + 'burning_heart', F + 'frenzy_strike', C + 'frenzy_flame'], 'fervor'),
] + [
    B(f'猎首·{n}', 'headhunt', parts('weapon_form', 'ferocity', 'ferocity', 'battle_will'),
      [F + 'headhunt', C + 'dodge_thrust', E + 'dragon_spin'], 'weapon', {'stance': 4}, (), [SK + 'berserk'],
      form=f, note='刀式' + n)
    for f, n in (('strike', '强斩'), ('chain', '连斩'), ('break', '破势'), ('spread', '横扫'))
] + [
    B(f'援击·{n}', 'summon', parts('soul_call', 'command', None, f'amplify'),
      [C + core, F + 'wyvern_soul'], 'assist', {'dominion': 4}, (), [SK + 'king_soul'], note=n)
    for core, n in (('pursuit_core', '追击'), ('skim_core', '掠空'), ('raid_core', '突袭'), ('hex_core', '咒术'))
] + [
    B('贯虹·鞘芯', 'charge', parts('rainbow_pierce', 'momentum', 'recharge', 'steady_charge'),
      [E + 'rainbow_edge', C + 'rainbow_sheath'], 'rainbow_pierce', {'zenith': 4}),
    B('贯虹·忆念', 'charge', parts('rainbow_pierce', 'momentum', 'recharge', 'steady_charge'),
      [E + 'rainbow_edge', C + 'memory'], 'rainbow_pierce', {'zenith': 4}),
    B('暴击·横扫', 'crit', parts('crit_damage', 'precision', 'crit_damage', 'lucky_crit'),
      [F + 'sweep', E + 'insight', C + 'gambler', CH + 'crit_paper'], 'sweep', {'mint': 4}, (), [SK + 'lucky_charm']),
    B('暴击·赌徒', 'crit', parts('crit_damage', 'precision', 'crit_damage', 'lucky_crit'),
      [F + 'sweep', E + 'insight', C + 'gambler', CH + 'crit_paper'], 'gambler', {'pearl': 4}, (), [SK + 'lucky_charm']),
    B('咒蚀', 'hex', parts('hex_corrode', 'hex_carve', 'hex_carve', 'rage'),
      [E + 'hex_shadow', C + 'jade_seal'], 'hex_corrode', {'hex': 4}, (), [SK + 'void_pearl']),
    B('磁场·北极', 'magnet', dict(blade='discharge', handle='magnetism', scabbard='magnetism', tsuba='discharge',
                                 socket='flux_core'),
      [C + 'north_core', F + 'activator'], 'magnetize', {'polarity': 4}, (), [SK + 'damper']),
    B('磁场·南极', 'magnet', dict(blade='discharge', handle='magnetism', scabbard='magnetism', tsuba='discharge',
                                 socket='flux_core'),
      [C + 'south_core', F + 'activator'], 'magnetize', {'polarity': 4}, (), [SK + 'damper']),
    B('机械', 'mech', parts('serration', 'drive_train', 'drive_train', 'mech_star'),
      [E + 'chain_edge', C + 'thruster', F + 'electric_drive'], 'rpm', None, [I + 'power_core'], [SK + 'dialyzer'],
      'mech_frame'),
    B('金属·游侠', 'metal', parts('ranger', 'hard_edge', None, None),
      [C + 'sunk_edge'], 'hard_edge', None),
    B('金属·奢击', 'metal', parts('lavish_strike', 'hard_edge', None, None),
      [C + 'sunk_edge', CH + 'piglin_map'], 'hard_edge', {'snout': 4}),
    B('渊海', 'ocean', parts('heart_of_sea', 'surge', 'surge', 'child_of_sea'),
      [E + 'water_blade', F + 'tide', C + 'deep_rite'], 'ocean_heart', {'abyss': 4},
      [I + 'cataclysm_heart', I + 'cataclysm_heart#cataclysm_offense/abyssal_egg_2'], [SK + 'water_breath']),
    B('石骨', 'stone', dict(blade='rock_shatter', handle='rock_shatter', tsuba='rock_shatter'),
      [C + 'crystal_pillar'], 'rock_shatter'),
    B('活体·撕咬', 'bio', dict(scabbard='flesh', tsuba='flesh', wrap='flesh', socket='primal_core'),
      [E + 'living_blade', F + 'orifice', C + 'primal_cradle'], 'living', None,
      [I + 'living_core', I + 'living_core#living_serum/frenzy'], [SK + 'ether_guard'], 'living_frame'),
    B('反击（护甲）', 'armor', dict(blade='recoil', handle='recoil', scabbard='recoil', tsuba='recoil', socket='bulwark'),
      [], 'recoil', {'rib': 4}, (), [SK + 'recoil_stud'], 'heavy_plate'),
]


def mixed(b):
    """普通混搭：刀的六个材料部件用本体系材料，再加一个刃形或鞘芯和打磨线，其余配装位用主包（约半数份额）。"""
    imps = [(k, n) for k, n in b.imps if '/dlc3_core/' in k or '/dlc3_edge/' in k][:1]
    return Build(b.name + '（混搭）', b.system, parts=dict(b.parts), imps=imps, hones=list(b.hones), form=b.form,
                 note='普通混搭')


MIXED = []
_seen = set()
for _b in BUILDS:
    if _b.system not in _seen:
        _seen.add(_b.system)
        MIXED.append(mixed(_b))

