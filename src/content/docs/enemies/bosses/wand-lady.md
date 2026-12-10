---
title: "Wand Lady"
description: "Wand Lady is a boss that deals Mental DMG, met in 1ST, Limbo and Lucidscape."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "The skills of Wand Lady differ from stage to stage."
lastVerified: 2026-12-09
aliases:
  - "月杖女士"
  - "レディ・ワンド"
  - "미스 문완드"
sources:
  - title: "re1999-data, mainland client 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.json, weekwalk_ver2.json, weekwalk_ver2_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, mainland client 113.0.1422: CharacterDataConfig.lua (the HP of an enemy)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data, mainland client 113.0.1422: WeekwalkElementInfoMO.lua (Limbo)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk/model/WeekwalkElementInfoMO.lua
  - title: "re1999-data, mainland client 113.0.1422: WeekWalk_2HeartResultView.lua (Lucidscape)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk_2/view/WeekWalk_2HeartResultView.lua
  - title: "re1999-data-global, global client 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.json, weekwalk_ver2.json, weekwalk_ver2_scene.json and the text in each language"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
  - title: "Reverse: 1999 Story Compendium, commit 32bb097: the order of the main-story stages (stage codes)"
    url: https://github.com/VioletWilde/Reverse1999-Story-Compendium/tree/32bb0978c14b933df871cfc60f745fd2b5af9d6c
---
| Field | Value |
| --- | --- |
| Afflatus | Plant, Beast, Mineral |
| Damage | Mental |
| Met in | [1ST In Our Time](/enemies/1st/), [Limbo](/enemies/limbo/), [Lucidscape](/enemies/lucidscape/) |

## Stages

| Stage | Mode | Afflatus | Level | HP | Skill set |
| --- | --- | --- | --- | --- | --- |
| 1ST-16 | Story Mode | Plant | Lv.18 | 8,010 | 1 |
| 1ST-16 | Hard Mode | Plant | Lv.30 | 10,998 | 2 |
| Issue 25 EX-6 · Battle 1 | Limbo | Beast | Insight III Level 20 | 201,085 | 3 |
| Issue 26 EX-6 · Battle 1 | Limbo | Beast | Insight III Level 20 | 201,085 | 3 |
| Issue 1 EX-3 · Battle 2 | Lucidscape | Mineral | Insight III Level 20 | 87,136 | 4 |
| Issue 11 EX-4 · Battle 1 | Lucidscape | Plant | Insight III Level 45 | 367,553 | 5 |

## Description

> A lady with a magic crescent staff. Everywhere she goes, a huge wave of trees and vines come roaring over.

## Skill set 1

1ST-16 · Story Mode

### Passive

**Arrival of Silence**: Regularly inflicts Petrify on a random enemy.

**Control Resistance**: When a round ends, if the caster is in \[Control\], the caster gains 1 stack of \[Control Resistance\].

### Incantation

**The Wind Stop Here · Rank 1**: 1-target attack. Deals 200% Mental DMG.

**The Wind Stop Here · Rank 2**: 1-target attack. Deals 200% Mental DMG. Inflicts \[Petrify\] for 1 round on the target hit.

**The Plant Grow Here · Rank 1**: Mass attack. Deals 120% Mental DMG to 2 enemies and the caster's HP +(DMG Dealt ×20%).

**The Plant Grow Here · Rank 2**: Mass attack. Deals 180% Mental DMG to 2 enemies and the caster's HP +(DMG Dealt ×20%).

### Ultimate

**Cacophony down the Moon**: Mass attack. Deals 300% Mental DMG to all enemies.

## Skill set 2

1ST-16 · Hard Mode

### Passive

**Arrival of Silence**: Regularly inflicts Petrify on a random enemy.

**Aura of Exuberance Ⅰ**: At the start of the round, ATK and DMG Dealt +1% (stackable).

**Control Resistance**: When a round ends, if the caster is in \[Control\], the caster gains 1 stack of \[Control Resistance\].

### Incantation

**The Wind Stop Here · Rank 1**: 1-target attack. Deals 200% Mental DMG.

**The Wind Stop Here · Rank 2**: 1-target attack. Deals 200% Mental DMG. Inflicts \[Petrify\] for 1 round on the target hit.

**The Plant Grow Here · Rank 1**: Mass attack. Deals 120% Mental DMG to 2 enemies and the caster's HP +(DMG Dealt ×20%).

**The Plant Grow Here · Rank 2**: Mass attack. Deals 180% Mental DMG to 2 enemies and the caster's HP +(DMG Dealt ×20%).

### Ultimate

**Cacophony down the Moon**: Mass attack. Deals 300% Mental DMG to all enemies.

## Skill set 3

Issue 25 EX-6 · Battle 1 · Limbo, Issue 26 EX-6 · Battle 1 · Limbo

### Passive

**Words of Thorns**: After the caster is attacked, reflects (the caster's ATK ×50%) Genesis DMG.

**Continuous Action I**: AP +1.

### Incantation

**The Wind Stop Here · Rank 1**: 1-target attack. Deals 200% Mental DMG.

**The Wind Stop Here · Rank 2**: 1-target attack. Deals 200% Mental DMG. Inflicts \[Petrify\] for 1 round on the target hit.

**The Plant Grow Here · Rank 1**: Mass attack. Deals 120% Mental DMG to 2 enemies and the caster's HP +(DMG Dealt ×20%).

**The Plant Grow Here · Rank 2**: Mass attack. Deals 180% Mental DMG to 2 enemies and the caster's HP +(DMG Dealt ×20%).

### Ultimate

**Cacophony down the Moon**: Mass attack. Deals 300% Mental DMG to all enemies.

## Skill set 4

Issue 1 EX-3 · Battle 2 · Lucidscape

### Passive

**Arrival of Silence**: Regularly inflicts Petrify on a random enemy.

**Control Resistance**: When a round ends, if the caster is in \[Control\], the caster gains 1 stack of \[Control Resistance\].

### Incantation

**The Wind Stop Here · Rank 1**: 1-target attack. Deals 200% Mental DMG.

**The Wind Stop Here · Rank 2**: 1-target attack. Deals 200% Mental DMG. Inflicts \[Petrify\] for 1 round on the target hit.

**The Plant Grow Here · Rank 1**: Mass attack. Deals 120% Mental DMG to 2 enemies and the caster's HP +(DMG Dealt ×20%).

**The Plant Grow Here · Rank 2**: Mass attack. Deals 180% Mental DMG to 2 enemies and the caster's HP +(DMG Dealt ×20%).

### Ultimate

**Cacophony down the Moon**: Mass attack. Deals 300% Mental DMG to all enemies.

## Skill set 5

Issue 11 EX-4 · Battle 1 · Lucidscape

### Passive

**Arrival of Silence**: Regularly inflicts Petrify on a random enemy.

**Aura of Exuberance Ⅰ**: At the start of the round, ATK and DMG Dealt +1% (stackable).

### Incantation

**The Wind Stop Here · Rank 1**: 1-target attack. Deals 200% Mental DMG.

**The Wind Stop Here · Rank 2**: 1-target attack. Deals 200% Mental DMG. Inflicts \[Petrify\] for 1 round on the target hit.

**The Plant Grow Here · Rank 1**: Mass attack. Deals 120% Mental DMG to 2 enemies and the caster's HP +(DMG Dealt ×20%).

**The Plant Grow Here · Rank 2**: Mass attack. Deals 180% Mental DMG to 2 enemies and the caster's HP +(DMG Dealt ×20%).

### Ultimate

**Cacophony down the Moon**: Mass attack. Deals 300% Mental DMG to all enemies.

## Statuses

- **Control**: Statuses that limit characters' actions: Daze, Petrify, Nightmare, Freeze, Disarm, Silence, Seal.
- **Control Resistance**: At 4 stacks, turns into permanent Control Immunity.
- **Petrify**: Cannot act. Dispels the effect after taking Reality DMG attack.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Wand Lady | 月杖女士 | 月杖女士 | レディ・ワンド | 미스 문완드 |
