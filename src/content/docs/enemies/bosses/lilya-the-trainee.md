---
title: "Lilya the Trainee"
description: "Lilya the Trainee is a Star boss that deals Reality DMG, met in 3RD."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "實習空軍·紅弩箭"
  - "实习空军·红弩箭"
  - "空軍見習い・リーリャ"
  - "공군 사관생·릴리아"
sources:
  - title: "re1999-data, mainland client 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, mainland client 113.0.1422: CharacterDataConfig.lua (the HP of an enemy)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data-global, global client 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json and the text in each language"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
  - title: "Reverse: 1999 Story Compendium, commit 32bb097: the order of the main-story stages (stage codes)"
    url: https://github.com/VioletWilde/Reverse1999-Story-Compendium/tree/32bb0978c14b933df871cfc60f745fd2b5af9d6c
---
| Field | Value |
| --- | --- |
| Afflatus | Star |
| Damage | Reality |
| Met in | [3RD Nouvelles et Textes pour Rien](/enemies/3rd/) |

## Stages

| Stage | Mode | Level | HP |
| --- | --- | --- | --- |
| 3RD-15 | Story Mode | Insight I Level 30 | 10,638 |
| 3RD-15 | Hard Mode | Insight I Level 40 | 15,070 |

## Description

> An intern of Zeno's air force, and a conceited pilot.
>
> She "takes credit" for the wordy Flying Manuals of Zeno. The latest version includes "Bottled liquid prohibited," "Frequent barrel roll at low altitude prohibited," etc.

## Skills

### Passive

**Growing Fury**: At the end of the round, DMG Dealt +5%, DMG Taken -5% (stackable).

**Continuous Action I**: AP +1.

**Control Resistance**: When a round ends, if the caster is in \[Control\], the caster gains 1 stack of \[Control Resistance\].

### Incantation

**Aerial Acceleration · Rank 1**: 1-target attack. Deals 160% Reality DMG. When this attack scores a critical hit, it enjoys Penetration Rate +50%.

**Barrel Roll · Rank 1**: Mass attack. Deals 150% Reality DMG to 2 enemies.

### Ultimate

**Immature Skill**: 1-target attack. Deals 450% Reality DMG. HP +(this attack's DMG ×50%).

## Statuses

- **Control**: Statuses that limit characters' actions: Daze, Petrify, Nightmare, Freeze, Disarm, Silence, Seal.
- **Control Resistance**: At 4 stacks, turns into permanent Control Immunity.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Lilya the Trainee | 实习空军·红弩箭 | 實習空軍·紅弩箭 | 空軍見習い・リーリャ | 공군 사관생·릴리아 |
