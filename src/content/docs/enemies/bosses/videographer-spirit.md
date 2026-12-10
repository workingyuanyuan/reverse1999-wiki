---
title: "Videographer Spirit"
description: "Videographer Spirit is a Plant boss that deals Mental DMG, met in Limbo."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "跟拍的幽靈"
  - "跟拍的幽灵"
  - "撮影者の幽霊"
  - "파파라치 유령"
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
| Afflatus | Plant |
| Damage | Mental |
| Met in | [Limbo](/enemies/limbo/) |

## Stages

| Stage | Mode | Level | HP |
| --- | --- | --- | --- |
| Issue 61 EX-6 · Battle 1 | Limbo | Insight III Level 20 | 187,679 |

## Description

> A spirit walking among the crowd.
>
> His feet float above the ground—he never felt such ease when he was alive.

## Skills

### Passive

**New Photography Theory**: At the beginning of every 2 rounds, enters \[Lens Cap\] status for 1 round.

**New Photography Theory Ⅲ**: When the caster is in \[Lens Cap\] status, Penetration Rate +30%.

**Continuous Action I**: AP +1.

**Control Resistance**: When a round ends, if the caster is in \[Control\], the caster gains 1 stack of \[Control Resistance\].

### Incantation

**The Onlooker · Rank 1**: 1-target attack. Deals 200% Mental DMG.

**The Onlooker · Rank 2**: 1-target attack. Deals 250% Mental DMG. Inflicts the \[Blind\] status for 1 round on the target hit.

**The Witness · Rank 1**: 1-target attack. Deals 200% Mental DMG.

**The Witness · Rank 2**: 1-target attack. Deals 250% Mental DMG. Inflicts Moxie -1 on the target hit.

### Ultimate

**A Picture at a Price**: Mass attack. Deals 300% Mental DMG to all enemies. Other allies enter \[Lens Cap\] status for 1 round.

## Statuses

- **Lens Cap**: When attacked by Reality DMG, DMG Taken Reduction +50%.
- **Control**: Statuses that limit characters' actions: Daze, Petrify, Nightmare, Freeze, Disarm, Silence, Seal.
- **Control Resistance**: At 4 stacks, turns into permanent Control Immunity.
- **Blind**: DMG Bonus -30% when attacking 1 target.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Videographer Spirit | 跟拍的幽灵 | 跟拍的幽靈 | 撮影者の幽霊 | 파파라치 유령 |

## Edition differences

- In the global client, Videographer Spirit in Issue 61 EX-6 · Battle 1 has the Afflatus Beast.
