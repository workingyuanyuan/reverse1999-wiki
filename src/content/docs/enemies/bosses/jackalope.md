---
title: "Jackalope"
description: "Jackalope is a Beast and Star boss that deals Mental DMG, met in 1ST and Lucidscape."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "The skills of Jackalope differ from stage to stage."
lastVerified: 2026-12-09
aliases:
  - "傑克巨兔"
  - "杰克巨兔"
  - "巨ウサギ・ジャック"
  - "잭 래빗"
sources:
  - title: "re1999-data, mainland client 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk_ver2.json, weekwalk_ver2_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, mainland client 113.0.1422: CharacterDataConfig.lua (the HP of an enemy)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data, mainland client 113.0.1422: WeekWalk_2HeartResultView.lua (Lucidscape)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk_2/view/WeekWalk_2HeartResultView.lua
  - title: "re1999-data-global, global client 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk_ver2.json, weekwalk_ver2_scene.json and the text in each language"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
  - title: "Reverse: 1999 Story Compendium, commit 32bb097: the order of the main-story stages (stage codes)"
    url: https://github.com/VioletWilde/Reverse1999-Story-Compendium/tree/32bb0978c14b933df871cfc60f745fd2b5af9d6c
---
| Field | Value |
| --- | --- |
| Afflatus | Beast, Star |
| Damage | Mental |
| Met in | [1ST In Our Time](/enemies/1st/), [Lucidscape](/enemies/lucidscape/) |

## Stages

| Stage | Mode | Afflatus | Level | HP | Skill set |
| --- | --- | --- | --- | --- | --- |
| 1ST-04 | Story Mode | Beast | Lv.1 | 1,197 | 1 |
| 1ST-04 | Hard Mode | Beast | Lv.20 | 1,923 | 2 |
| Issue 1 EX-1 · Battle 1 | Lucidscape | Star | Insight II Level 35 | 49,664 | 3 |
| Issue 8 EX-2 · Battle 1 | Lucidscape | Beast | Insight III Level 1 | 78,248 | 4 |
| Issue 10 EX-2 · Battle 2 | Lucidscape | Star | Insight III Level 1 | 79,366 | 3 |
| Issue 12 EX-1 · Battle 1 | Lucidscape | Star | Insight II Level 35 | 54,631 | 3 |

## Description

> A rabbit-type critter with huge antlers. The earliest recorded sighting dates back to the Halloween of 1829. It was the craziest Halloween of the 80s and we all remember it.

## Skill set 1

1ST-04 · Story Mode

### Incantation

**Thought Melting · Rank 1**: 1-target attack. Deals 100% Mental DMG. Inflicts the \[Corrode\] status for 2 rounds on the target hit: at the end of the round, takes (own Current HP x15%) Genesis DMG, up to (the user's Max HP x15%).

**Thought Melting · Rank 2**: 1-target attack. Deals 150% Mental DMG. Inflicts the \[Corrode\] status for 3 rounds on the target hit: at the end of the round, takes (own Current HP x20%) Genesis DMG, up to (the user's Max HP x20%).

**Soul Spy · Rank 1**: Mass attack. Deals 150% Mental DMG to 2 enemies.

**Soul Spy · Rank 2**: Mass attack. Deals 225% Mental DMG to 2 enemies.

### Ultimate

**Happy Halloween**: Mass attack. Deals 260% Mental DMG to all enemies. If the caster's HP is above 50%, then deals 130% more Mental DMG.

## Skill set 2

1ST-04 · Hard Mode

### Passive

**Jack Bounce**: DMG Taken from an attack does not exceed 30% of the caster's Max HP.

### Incantation

**Thought Melting · Rank 1**: 1-target attack. Deals 100% Mental DMG. Inflicts the \[Corrode\] status for 2 rounds on the target hit: at the end of the round, takes (own Current HP x15%) Genesis DMG, up to (the user's Max HP x15%).

**Thought Melting · Rank 2**: 1-target attack. Deals 150% Mental DMG. Inflicts the \[Corrode\] status for 3 rounds on the target hit: at the end of the round, takes (own Current HP x20%) Genesis DMG, up to (the user's Max HP x20%).

**Soul Spy · Rank 1**: Mass attack. Deals 150% Mental DMG to 2 enemies.

**Soul Spy · Rank 2**: Mass attack. Deals 225% Mental DMG to 2 enemies.

### Ultimate

**Happy Halloween**: Mass attack. Deals 260% Mental DMG to all enemies. If the caster's HP is above 50%, then deals 130% more Mental DMG.

## Skill set 3

Issue 1 EX-1 · Battle 1 · Lucidscape, Issue 10 EX-2 · Battle 2 · Lucidscape, Issue 12 EX-1 · Battle 1 · Lucidscape

### Passive

**Jack Bounce**: DMG Taken from an attack does not exceed 30% of the caster's Max HP.

**Stubborn**: For every 10% Missing HP, DMG Taken -5%.

### Incantation

**Thought Melting · Rank 1**: 1-target attack. Deals 100% Mental DMG. Inflicts the \[Corrode\] status for 2 rounds on the target hit: at the end of the round, takes (own Current HP x15%) Genesis DMG, up to (the user's Max HP x15%).

**Thought Melting · Rank 2**: 1-target attack. Deals 150% Mental DMG. Inflicts the \[Corrode\] status for 3 rounds on the target hit: at the end of the round, takes (own Current HP x20%) Genesis DMG, up to (the user's Max HP x20%).

**Soul Spy · Rank 1**: Mass attack. Deals 150% Mental DMG to 2 enemies.

**Soul Spy · Rank 2**: Mass attack. Deals 225% Mental DMG to 2 enemies.

### Ultimate

**Happy Halloween**: Mass attack. Deals 260% Mental DMG to all enemies. If the caster's HP is above 50%, then deals 130% more Mental DMG.

## Skill set 4

Issue 8 EX-2 · Battle 1 · Lucidscape

### Passive

**Jack Bounce**: DMG Taken from an attack does not exceed 30% of the caster's Max HP.

**Stubborn**: For every 10% Missing HP, DMG Taken -5%.

### Incantation

**Thought Melting · Rank 1**: 1-target attack. Deals 100% Mental DMG. Inflicts the \[Corrode\] status for 2 rounds on the target hit: at the end of the round, takes (own Current HP x15%) Genesis DMG, up to (the user's Max HP x15%).

**Thought Melting · Rank 2**: 1-target attack. Deals 150% Mental DMG. Inflicts the \[Corrode\] status for 3 rounds on the target hit: at the end of the round, takes (own Current HP x20%) Genesis DMG, up to (the user's Max HP x20%).

**Soul Spy · Rank 1**: Mass attack. Deals 150% Mental DMG to 2 enemies.

**Soul Spy · Rank 2**: Mass attack. Deals 225% Mental DMG to 2 enemies.

### Ultimate

**Happy Halloween**: Mass attack. Deals 260% Mental DMG to all enemies. If the caster's HP is above 50%, then deals 130% more Mental DMG.

## Statuses

- **Corrode**: When a round ends, takes Genesis DMG based on the carrier's current HP.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Jackalope | 杰克巨兔 | 傑克巨兔 | 巨ウサギ・ジャック | 잭 래빗 |
