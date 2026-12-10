---
title: "Police Officer"
description: "Police Officer is a Beast boss that deals Reality DMG, met in Lucidscape."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "治安警察"
  - "치안 경찰"
sources:
  - title: "re1999-data, mainland client 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk_ver2.json, weekwalk_ver2_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, mainland client 113.0.1422: CharacterDataConfig.lua (the HP of an enemy)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data, mainland client 113.0.1422: WeekWalk_2HeartResultView.lua (Lucidscape)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk_2/view/WeekWalk_2HeartResultView.lua
  - title: "re1999-data-global, global client 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk_ver2.json, weekwalk_ver2_scene.json and the text in each language"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| Field | Value |
| --- | --- |
| Afflatus | Beast |
| Damage | Reality |
| Met in | [Lucidscape](/enemies/lucidscape/) |

## Stages

| Stage | Mode | Level | HP |
| --- | --- | --- | --- |
| Issue 12 EX-3 · Battle 2 | Lucidscape | Insight III Level 20 | 253,367 |

## Description

> A member of the Metropolitan Police. They maintain the order for a living and supporting their families.
>
> As an old-fashioned person with a strong sense of justice, he became better and better at this job after given the baton and power.

## Skills

### Passive

**Alert Ⅱ**: When an ally is defeated, Moxie +2.

**Tremor Law Command**: Attacks on enemies with \[Paralyze\] or \[Daze\] statuses enjoy DMG Dealt +30%.

### Incantation

**Warning · Rank 1**: 1-target attack. Deals 200% Reality DMG.

**Warning · Rank 2**: 1-target attack. Deals 200% Reality DMG. Inflicts 1 stack of \[Paralyze\] on the target hit.

**Control and Contain · Rank 1**: 1-target attack. Deals 160% Reality DMG. If the target's current HP is below 50%, then deals 60% more Reality DMG.

**Control and Contain · Rank 2**: 1-target attack. Deals 240% Reality DMG. If the target's current HP is below 50%, then deals 90% more Reality DMG.

### Ultimate

**Armed Deterrence**: Mass attack. Deals 250% Reality DMG to all enemies. Inflicts 1 stack of \[Paralyze\] on the targets hit.

## Statuses

- **Paralyze**: When there are 2 stacks, turns into Daze status or extends the duration of existing Daze status for 1 round.
- **Daze**: Cannot act.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Police Officer | 治安警察 | 治安警察 | 治安警察 | 치안 경찰 |
