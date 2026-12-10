---
title: "Aggregated Filth"
description: "Aggregated Filth is a Mineral and Star boss that deals Mental DMG, met in Limbo."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "The skills of Aggregated Filth differ from stage to stage."
lastVerified: 2026-12-09
aliases:
  - "聚合的穢與濁"
  - "聚合的秽与浊"
  - "集合した穢れと汚れ"
  - "응축된 오염물질"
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
| Afflatus | Mineral, Star |
| Damage | Mental |
| Met in | [Limbo](/enemies/limbo/) |

## Stages

| Stage | Mode | Afflatus | Level | HP | Skill set |
| --- | --- | --- | --- | --- | --- |
| Issue 43 EX-7 · Battle 2 | Limbo | Mineral | Insight III Level 45 | 190,597 | 1 |
| Issue 55 EX-7 · Battle 2 | Limbo | Star | Insight III Level 45 | 147,021 | 2 |
| Issue 59 EX-6 · Battle 2 | Limbo | Mineral | Insight III Level 20 | 190,597 | 1 |

## Description

> A mutated Cyoeraeth, born from the depths of London's smog.
>
> It wraps itself in a thick haze, thriving in the sulfurous air as it sweeps past the mouths and noses of all beneath it.

## Skill set 1

Issue 43 EX-7 · Battle 2 · Limbo, Issue 59 EX-6 · Battle 2 · Limbo

### Passive

**Coalesced Smog**: AP +2

**Moving Coal Furnace III**: At the end of the round, inflict 1 instance of \[Poison\] on all units on the field; Poison DMG +30%.

### Incantation

**Rushing Haze · Rank 1**: 1-target attack. Deals 100% Mental DMG and inflicts 1 instance of \[Poison\] on the target.

**Rushing Haze · Rank 2**: 1-target attack. Deals 140% Mental DMG and inflicts 1 instance of \[Poison\] on the target.

**Rolling Smog · Rank 1**: Mass attack. Deals 70% Mental DMG to all enemies and inflicts 1 instance of \[Poison\] on the targets.

**Rolling Smog · Rank 2**: Mass attack. Deals 100% Mental DMG to all enemies and inflicts 1 instance of \[Poison\] on the targets.

### Ultimate

**Consuming Sunlight's Hue**: Mass attack. Deals 100% Mental DMG to all enemies; after attacking, resolves \[Poison\] effects on all units and inflicts 1 instance of \[Poison\] on the targets.

## Skill set 2

Issue 55 EX-7 · Battle 2 · Limbo

### Passive

**Cumulative Effects**: After attacking, inflict 1 stack of \[Pollution\] on the target.

**Moving Coal Furnace III**: At the end of the round, inflict 1 instance of \[Poison\] on all units on the field; Poison DMG +30%.

**Coalesced Smog**: AP +2

### Incantation

**Rushing Haze · Rank 1**: 1-target attack. Deals 100% Mental DMG and inflicts 1 instance of \[Poison\] on the target.

**Rushing Haze · Rank 2**: 1-target attack. Deals 140% Mental DMG and inflicts 1 instance of \[Poison\] on the target.

**Rolling Smog · Rank 1**: Mass attack. Deals 70% Mental DMG to all enemies and inflicts 1 instance of \[Poison\] on the targets.

**Rolling Smog · Rank 2**: Mass attack. Deals 100% Mental DMG to all enemies and inflicts 1 instance of \[Poison\] on the targets.

### Ultimate

**Consuming Sunlight's Hue**: Mass attack. Deals 100% Mental DMG to all enemies; after attacking, resolves \[Poison\] effects on all units and inflicts 1 instance of \[Poison\] on the targets.

## Statuses

- **Poison**: At the end of the round, takes Genesis DMG based on the user's ATK (stackable).
- **Pollution**: After taking action, takes (the user's ATK x20%) Genesis DMG (stackable).

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Aggregated Filth | 聚合的秽与浊 | 聚合的穢與濁 | 集合した穢れと汚れ | 응축된 오염물질 |
