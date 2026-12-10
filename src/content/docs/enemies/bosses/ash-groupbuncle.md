---
title: "Ash Groupbuncle"
description: "Ash Groupbuncle is a Beast boss that deals Mental DMG, met in Isle of Echoes."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "煤灰卡邦克魯群"
  - "煤灰卡邦克鲁群"
  - "煤塵カーバンクルの群れ"
  - "석탄재 카벙클 무리"
sources:
  - title: "re1999-data, mainland client 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, tower_boss.json, tower_boss_episode.json, tower_boss_time.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, mainland client 113.0.1422: CharacterDataConfig.lua (the HP of an enemy)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data, mainland client 113.0.1422: TowerConfig.lua (Isle of Echoes)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/tower/config/TowerConfig.lua
  - title: "re1999-data, mainland client 113.0.1422: TowerEpisodeMo.lua (Isle of Echoes)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/tower/model/TowerEpisodeMo.lua
  - title: "re1999-data-global, global client 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, tower_boss.json, tower_boss_episode.json, tower_boss_time.json and the text in each language"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| Field | Value |
| --- | --- |
| Afflatus | Beast |
| Damage | Mental |
| Met in | [Isle of Echoes](/enemies/isle-of-echoes/) |

## Stages

| Stage | Mode | Level | HP |
| --- | --- | --- | --- |
| Ashen Beast 9 | Isle of Echoes | Insight III Level 40 | 296,865 |

## Description

> A cluster of critters that ingeniously harnesses industrial waste.
>
> They rummage through landfills, assembling odd contraptions, and use their searing bodies as energy sources—marching into a new era, unopposed.

## Skills

### Passive

**Control Immunity**: Immune to \[Control\].

**Formation Inspection**: After attacking, shifts the target 3 positions backward; for each type of negative status on the target, Genesis DMG Dealt +5%; for each type of positive status on the target, Genesis DMG Dealt -5%.

**Work for Five, Rest for One**: After taking 5 actions, rests for 1 round; when resting, DMG Taken -100%.

### Incantation

**Emissions Strategy · Rank 1**: 1-target attack. Ignores Taunt. Deals 1% Mental DMG and an additional (the target's Max HP x80%) Genesis DMG to enemy #1.

## Statuses

- **Control**: Statuses that limit characters' actions: Daze, Petrify, Nightmare, Freeze, Disarm, Silence, Seal.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Ash Groupbuncle | 煤灰卡邦克鲁群 | 煤灰卡邦克魯群 | 煤塵カーバンクルの群れ | 석탄재 카벙클 무리 |
