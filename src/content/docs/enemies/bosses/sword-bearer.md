---
title: "Sword Bearer"
description: "Sword Bearer is a Beast and Plant boss that deals Mental DMG, met in Limbo."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "執劍之人"
  - "执剑之人"
  - "剣を持つ者"
  - "칼을 든 자"
sources:
  - title: "re1999-data, mainland client 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, mainland client 113.0.1422: CharacterDataConfig.lua (the HP of an enemy)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data, mainland client 113.0.1422: WeekwalkElementInfoMO.lua (Limbo)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk/model/WeekwalkElementInfoMO.lua
  - title: "re1999-data-global, global client 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.json and the text in each language"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| Field | Value |
| --- | --- |
| Afflatus | Beast, Plant |
| Damage | Mental |
| Met in | [Limbo](/enemies/limbo/) |

## Stages

| Stage | Mode | Afflatus | Level | HP |
| --- | --- | --- | --- | --- |
| Issue 48 EX-6 · Battle 2 | Limbo | Beast | Insight III Level 20 | 324,750 |
| Issue 63 EX-6 · Battle 2 | Limbo | Plant | Insight III Level 20 | 354,750 |

## Description

> A judge with a sharp blade.
>
> An eye for an eye, a tooth for a tooth––she and the flames on her shoulders are both very certain of this principle.

## Skills

### Passive

**Sword of Themis**: When attacking, if HP percentage is higher than the target, ATK +30%. If HP percentage is lower than the target, Leech Rate +60%.

**Scales of Themis**: At the end of the round, for every 25% Missing Max HP, gain AP +1 on the next round.

**The Blind**: Each time after dealing damage, gains 1 stack of \[Doubt\]. Each time after taking Mental DMG, gains 1 stack of \[Doubt\]. When \[Doubt\] reaches 10 stacks, it is converted into \[Hesitation\] for 1 round.

**Control Immunity**: Immune to \[Control\].

### Incantation

**Power · Rank 1**: 1-target attack. Deals 200% Mental DMG.

**Power · Rank 2**: 1-target attack. Deals 200% Mental DMG plus (the caster's ATK ×50%) Genesis DMG.

### Ultimate

**Maverick Judge**: 1-target attack. Dispels all \[Stats Down\], \[Neg Status\], and \[Control\] effects from self and gains \[Immunity\] for 1 round. Deals 400% Mental DMG and an additional (ATK x100%) Genesis DMG to the target.

## Statuses

- **Doubt**: DMG Taken Reduction -5% (up to 10 stacks; cannot be dispelled).
- **Hesitation**: Cannot act. DMG Taken Reduction -50%, ignores immunity.
- **Control**: Statuses that limit characters' actions: Daze, Petrify, Nightmare, Freeze, Disarm, Silence, Seal.
- **Immunity**: Immune to \[Stats Down\], \[Neg Status\], and \[Control\] statuses.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Sword Bearer | 执剑之人 | 執劍之人 | 剣を持つ者 | 칼을 든 자 |
