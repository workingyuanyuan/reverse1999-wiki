---
title: "Ash Lordbuncle"
description: "Ash Lordbuncle is a Beast boss that deals Mental DMG, met in Isle of Echoes."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "煤灰卡邦克魯之主"
  - "煤灰卡邦克鲁之主"
  - "ロード・煤塵カーバンクル"
  - "석탄재 카벙클의 왕"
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
| Ashen Beast 10 | Isle of Echoes | Insight III Level 40 | 403,056 |

## Description

> A critter lord who sees the smokestacks as the monuments of its achievements.
>
> To this ruler, nothing matters more than choosing the most majestic smokestack. In the ever-growing forest of smokestacks, it has outpaced even industry itself in its grand quest.

## Skills

### Passive

**Control Immunity**: Immune to \[Control\].

**Formation Inspection**: After attacking, shifts the target 3 positions backward; for each type of negative status on the target, Genesis DMG Dealt +5%; for each type of positive status on the target, Genesis DMG Dealt -5%.

**Work for Five, Rest for One**: After taking 5 actions, rests for 1 round; when resting, DMG Taken -100%.

### Incantation

**"Outstanding Chimney" Exhibition · Rank 1**: 1-target attack. Ignores Taunt. Deals 1% Mental DMG and an additional (the target's Max HP x100%) Genesis DMG to enemy #1.

## Statuses

- **Control**: Statuses that limit characters' actions: Daze, Petrify, Nightmare, Freeze, Disarm, Silence, Seal.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Ash Lordbuncle | 煤灰卡邦克鲁之主 | 煤灰卡邦克魯之主 | ロード・煤塵カーバンクル | 석탄재 카벙클의 왕 |
