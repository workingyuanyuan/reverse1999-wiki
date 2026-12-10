---
title: "Mineral · Mavka"
description: "Mineral · Mavka is a Mineral boss that deals Mental DMG, met in Mountain Echoes."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "The skills of Mineral · Mavka differ from stage to stage."
lastVerified: 2026-12-09
aliases:
  - "岩·露薩爾姬"
  - "岩·露萨尔姬"
  - "岩・マフカ"
  - "암석·루살키"
sources:
  - title: "re1999-data, mainland client 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, mainland client 113.0.1422: CharacterDataConfig.lua (the HP of an enemy)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data-global, global client 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json and the text in each language"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| Field | Value |
| --- | --- |
| Afflatus | Mineral |
| Damage | Mental |
| Met in | [Mountain Echoes](/enemies/resource-stages/) |

## Stages

| Stage | Mode | Level | HP | Skill set |
| --- | --- | --- | --- | --- |
| ME-01 | Mountain Echoes | Lv.25 | 3,409 | 1 |
| ME-02 | Mountain Echoes | Insight I Level 1 | 5,000 | 2 |
| ME-03 | Mountain Echoes | Insight I Level 30 | 9,683 | 2 |
| ME-04 | Mountain Echoes | Insight II Level 1 | 11,875 | 2 |
| ME-05 | Mountain Echoes | Insight II Level 40 | 19,185 | 2 |
| ME-06 | Mountain Echoes | Insight III Level 1 | 25,829 | 2 |

## Description

> Mineral Afflatus critter. Silent, stubborn, unwilling to yield, just like an unchanging mountain range.

## Skill set 1

ME-01 · Mountain Echoes

### Passive

**Shield: Mineral**: When entering battle, gains \[Shield: Mineral\]. When this shield breaks, gains another \[Shield: Mineral\] after 2 rounds.

**Riposte - Mineral**: Riposte when attacked. If the caster is in \[Shield: Mineral\], this attack additionally deals (Target's Max HP ×10%) Genesis DMG.

**Backfire**: When the shield breaks, enters \[Daze\] for 1 round and gives all enemies Critical Rate +100% for 2 rounds.

### Incantation

**Misery: Mineral · Rank 1**: 1-target attack. Deals 160% Mental DMG. This attack gains Penetration Rate +30%.

**Censure: Mineral · Rank 1**: Mass attack. Deals 150% Mental DMG to 2 enemies.

### Ultimate

**Deprived of Dance: Mineral**: Mass attack. Deals 250% Mental DMG to all enemies. For every 10% Missing HP on a target, Penetration Rate +10% for this attack to that target.

## Skill set 2

ME-02 · Mountain Echoes, ME-03 · Mountain Echoes, ME-04 · Mountain Echoes, ME-05 · Mountain Echoes, ME-06 · Mountain Echoes

### Passive

**Shield: Mineral**: When entering battle, gains \[Shield: Mineral\]. When this shield breaks, gains another \[Shield: Mineral\] after 2 rounds.

**Riposte - Mineral**: Riposte when attacked. If the caster is in \[Shield: Mineral\], this attack additionally deals (Target's Max HP ×10%) Genesis DMG.

**Backfire**: When the shield breaks, enters \[Daze\] for 1 round and gives all enemies Critical Rate +100% for 2 rounds.

**Control Resistance**: When a round ends, if the caster is in \[Control\], the caster gains 1 stack of \[Control Resistance\].

### Incantation

**Misery: Mineral · Rank 1**: 1-target attack. Deals 160% Mental DMG. This attack gains Penetration Rate +30%.

**Censure: Mineral · Rank 1**: Mass attack. Deals 150% Mental DMG to 2 enemies.

### Ultimate

**Deprived of Dance: Mineral**: Mass attack. Deals 250% Mental DMG to all enemies. For every 10% Missing HP on a target, Penetration Rate +10% for this attack to that target.

## Statuses

- **Shield: Mineral**: Blocks DMG and enhances Riposte might when it exists.
- **Daze**: Cannot act.
- **Control**: Statuses that limit characters' actions: Daze, Petrify, Nightmare, Freeze, Disarm, Silence, Seal.
- **Control Resistance**: At 4 stacks, turns into permanent Control Immunity.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Mineral · Mavka | 岩·露萨尔姬 | 岩·露薩爾姬 | 岩・マフカ | 암석·루살키 |
