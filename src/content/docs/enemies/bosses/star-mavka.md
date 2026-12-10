---
title: "Star · Mavka"
description: "Star · Mavka is a Star boss that deals Mental DMG, met in Starfall Locale."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "The skills of Star · Mavka differ from stage to stage."
lastVerified: 2026-12-09
aliases:
  - "星·露薩爾姬"
  - "星·露萨尔姬"
  - "星・マフカ"
  - "천체·루살키"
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
| Afflatus | Star |
| Damage | Mental |
| Met in | [Starfall Locale](/enemies/resource-stages/) |

## Stages

| Stage | Mode | Level | HP | Skill set |
| --- | --- | --- | --- | --- |
| SL-01 | Starfall Locale | Lv.25 | 3,409 | 1 |
| SL-02 | Starfall Locale | Insight I Level 1 | 5,000 | 2 |
| SL-03 | Starfall Locale | Insight I Level 30 | 9,683 | 2 |
| SL-04 | Starfall Locale | Insight II Level 1 | 11,875 | 2 |
| SL-05 | Starfall Locale | Insight II Level 40 | 19,185 | 2 |
| SL-06 | Starfall Locale | Insight III Level 1 | 25,829 | 2 |

## Description

> Star Afflatus critter.
>
> She greets every single person who comes here in a friendly manner, but that only makes her seem more dangerous.

## Skill set 1

SL-01 · Starfall Locale

### Passive

**Shield: Star**: When entering battle, gains \[Shield: Star\]. When this shield breaks, gains another \[Shield: Star\] after 2 rounds.

**Riposte - Star**: Riposte when attacked. When the caster is in \[Shield: Star\], this attack inflicts Critical Resist -100% on the target for 1 round.

**Backfire**: When the shield breaks, enters \[Daze\] for 1 round and gives all enemies \[Meteor Blessing\] for 1 round.

### Incantation

**Misery: Star · Rank 1**: 1-target attack. Deals 150% Mental DMG. This attack enjoys Critical Rate +30% and Critical DMG +40%.

**Censure: Star · Rank 1**: Mass attack. Deals 150% Mental DMG to 2 enemies.

### Ultimate

**Deprived of Dance: Star**: Mass attack. Deals 350% Mental DMG to all enemies. Inflicts rank -1 to all incantations on the targets hit.

## Skill set 2

SL-02 · Starfall Locale, SL-03 · Starfall Locale, SL-04 · Starfall Locale, SL-05 · Starfall Locale, SL-06 · Starfall Locale

### Passive

**Shield: Star**: When entering battle, gains \[Shield: Star\]. When this shield breaks, gains another \[Shield: Star\] after 2 rounds.

**Riposte - Star**: Riposte when attacked. When the caster is in \[Shield: Star\], this attack inflicts Critical Resist -100% on the target for 1 round.

**Backfire**: When the shield breaks, enters \[Daze\] for 1 round and gives all enemies \[Meteor Blessing\] for 1 round.

**Control Resistance**: When a round ends, if the caster is in \[Control\], the caster gains 1 stack of \[Control Resistance\].

### Incantation

**Misery: Star · Rank 1**: 1-target attack. Deals 150% Mental DMG. This attack enjoys Critical Rate +30% and Critical DMG +40%.

**Censure: Star · Rank 1**: Mass attack. Deals 150% Mental DMG to 2 enemies.

### Ultimate

**Deprived of Dance: Star**: Mass attack. Deals 350% Mental DMG to all enemies. Inflicts rank -1 to all incantations on the targets hit.

## Statuses

- **Shield: Star**: Blocks DMG and enhances Riposte might when it exists.
- **Daze**: Cannot act.
- **Meteor Blessing**: At the start of the round, all incantations gains rank +1.
- **Control**: Statuses that limit characters' actions: Daze, Petrify, Nightmare, Freeze, Disarm, Silence, Seal.
- **Control Resistance**: At 4 stacks, turns into permanent Control Immunity.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Star · Mavka | 星·露萨尔姬 | 星·露薩爾姬 | 星・マフカ | 천체·루살키 |
