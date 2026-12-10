---
title: "Noisy Spirit"
description: "Noisy Spirit is a Spirit boss that deals Mental DMG, met in Limbo."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "吵鬧的幽靈"
  - "吵闹的幽灵"
  - "騒がしい幽霊"
  - "시끄러운 유령"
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
| Afflatus | Spirit |
| Damage | Mental |
| Met in | [Limbo](/enemies/limbo/) |

## Stages

| Stage | Mode | Level | HP |
| --- | --- | --- | --- |
| Issue 54 EX-5 · Battle 2 | Limbo | Insight III Level 10 | 51,548 |

## Description

> A spirit trying to draw attention to itself.
>
> The furniture moves on its own, the faucet won't stop running, and the clock always chimes at the wrong time... This is obviously an instance of organized crime.

## Skills

### Passive

**Good Girl**: When entering battle, enters \[Concealment\] status for 2 rounds (only triggers 1 time).

**Good Girl Ⅱ**: DMG Heal +10% when entering battle.

**Continuous Action I**: AP +1.

**Control Resistance**: When a round ends, if the caster is in \[Control\], the caster gains 1 stack of \[Control Resistance\].

### Incantation

**Prank · Rank 1**: 1-target attack. Deals 160% Mental DMG. This attack gains Penetration Rate +30%.

**Prank · Rank 2**: 1-target attack. Deals 240% Mental DMG. This attack gains Penetration Rate +30%.

**Whispering Words · Rank 1**: 1-target attack. Deals 200% Mental DMG.

**Whispering Words · Rank 2**: 1-target attack. Deals 200% Mental DMG. Inflicts Mental DEF -25% for 2 rounds on the target hit.

### Ultimate

**The Sun Is Not Gentle**: Self counter. Enters \[Taunt\]: DMG Taken -20% and DMG Heal +20% for 3 rounds. Also enters \[Concealment\] for 1 round.

## Statuses

- **Concealment**: Dodges Reality DMG dealt by non-Ultimate attacks.
- **Control**: Statuses that limit characters' actions: Daze, Petrify, Nightmare, Freeze, Disarm, Silence, Seal.
- **Control Resistance**: At 4 stacks, turns into permanent Control Immunity.
- **Taunt**: Draws the enemy's attention. When taking certain attacks, becomes the priority of the attacks.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Noisy Spirit | 吵闹的幽灵 | 吵鬧的幽靈 | 騒がしい幽霊 | 시끄러운 유령 |
