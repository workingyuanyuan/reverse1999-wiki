---
title: "Primitive Olitiau"
description: "Primitive Olitiau is a boss that deals Reality DMG, met in 3RD and Lucidscape."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "The skills of Primitive Olitiau differ from stage to stage."
lastVerified: 2026-12-09
aliases:
  - "原生奧利圖歐"
  - "原生奥利图欧"
  - "原始のオリティアウ"
  - "원생 오리티우"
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
| Afflatus | Spirit, Beast, Star, Intellect, Mineral |
| Damage | Reality |
| Met in | [3RD Nouvelles et Textes pour Rien](/enemies/3rd/), [Lucidscape](/enemies/lucidscape/) |

## Stages

| Stage | Mode | Afflatus | Level | HP | Skill set |
| --- | --- | --- | --- | --- | --- |
| 3RD-08 | Story Mode | Spirit | Insight I Level 20 | 10,530 | 1 |
| 3RD-08 | Hard Mode | Spirit | Insight I Level 35 | 14,724 | 1 |
| Issue 1 EX-3 · Battle 1 | Lucidscape | Beast | Insight III Level 20 | 214,490 | 2 |
| Issue 3 EX-2 · Battle 1 | Lucidscape | Star | Insight III Level 1 | 93,152 | 3 |
| Issue 6 EX-4 · Battle 1 | Lucidscape | Beast | Insight III Level 45 | 514,574 | 4 |
| Issue 9 EX-3 · Battle 1 | Lucidscape | Intellect | Insight III Level 20 | 241,302 | 5 |
| Issue 13 EX-1 · Battle 2 | Lucidscape | Spirit | Insight II Level 35 | 55,183 | 1 |
| Issue 17 EX-4 · Battle 2 | Lucidscape | Beast | Insight III Level 45 | 604,574 | 6 |
| Issue 18 EX-3 · Battle 1 | Lucidscape | Beast | Insight III Level 20 | 254,574 | 6 |
| Issue 20 EX-3 · Battle 1 | Lucidscape | Intellect | Insight III Level 20 | 241,302 | 5 |
| Issue 22 EX-2 · Battle 2 | Lucidscape | Mineral | Insight III Level 1 | 103,152 | — |

## Description

> The most primitive individual among the species, and the one that took the most time to tame. As soon as it cries in silence, its followers will gather. An epoch-making way to deliver newspaper! It may replace the newsboys.

## Skill set 1

3RD-08 · Story Mode, 3RD-08 · Hard Mode, Issue 13 EX-1 · Battle 2 · Lucidscape

### Passive

**Racial Talent**: Mass DMG Taken -25%. 1-target DMG Taken +25%.

**Rising Current**: For every 10% Missing HP, Critical Rate +3% and Critical DMG +3%.

### Incantation

**Silent Song · Rank 1**: Mass attack. Deals 150% Reality DMG to 2 enemies.

**Silent Song · Rank 2**: Mass attack. Deals 150% Reality DMG to 2 enemies. Inflicts 1 stack of \[Cold\] on the targets hit.

**Hover · Rank 1**: Mass attack. Deals 120% Reality DMG to 2 enemies. If the target is in \[Stats Down\], \[Neg Status\], or \[Control\] statuses, this attack deals 40% more DMG.

**Hover · Rank 2**: Mass attack. Deals 180% Reality DMG to 2 enemies. If the target is in \[Stats Down\], \[Neg Status\], or \[Control\] statuses, this attack deals 40% more DMG.

### Ultimate

**"Pacifist"**: Mass attack. Deals 260% Reality DMG to all enemies. Inflicts 1 stack of \[Cold\] on the targets hit.

## Skill set 2

Issue 1 EX-3 · Battle 1 · Lucidscape

### Passive

**Racial Talent**: Mass DMG Taken -25%. 1-target DMG Taken +25%.

**Rising Current**: For every 10% Missing HP, Critical Rate +3% and Critical DMG +3%.

**Healing Dream**: At the end of the round, recover (Missing HP x20%) HP for other allies.

### Incantation

**Silent Song · Rank 1**: Mass attack. Deals 150% Reality DMG to 2 enemies.

**Silent Song · Rank 2**: Mass attack. Deals 150% Reality DMG to 2 enemies. Inflicts 1 stack of \[Cold\] on the targets hit.

**Hover · Rank 1**: Mass attack. Deals 120% Reality DMG to 2 enemies. If the target is in \[Stats Down\], \[Neg Status\], or \[Control\] statuses, this attack deals 40% more DMG.

**Hover · Rank 2**: Mass attack. Deals 180% Reality DMG to 2 enemies. If the target is in \[Stats Down\], \[Neg Status\], or \[Control\] statuses, this attack deals 40% more DMG.

### Ultimate

**"Pacifist"**: Mass attack. Deals 260% Reality DMG to all enemies. Inflicts 1 stack of \[Cold\] on the targets hit.

## Skill set 3

Issue 3 EX-2 · Battle 1 · Lucidscape

### Passive

**Racial Talent**: Mass DMG Taken -25%. 1-target DMG Taken +25%.

**Rising Current**: For every 10% Missing HP, Critical Rate +3% and Critical DMG +3%.

### Incantation

**Silent Song · Rank 1**: Mass attack. Deals 150% Reality DMG to 2 enemies.

**Silent Song · Rank 2**: Mass attack. Deals 150% Reality DMG to 2 enemies. Inflicts 1 stack of \[Cold\] on the targets hit.

**Hover · Rank 1**: Mass attack. Deals 120% Reality DMG to 2 enemies. If the target is in \[Stats Down\], \[Neg Status\], or \[Control\] statuses, this attack deals 40% more DMG.

**Hover · Rank 2**: Mass attack. Deals 180% Reality DMG to 2 enemies. If the target is in \[Stats Down\], \[Neg Status\], or \[Control\] statuses, this attack deals 40% more DMG.

### Ultimate

**"Pacifist"**: Mass attack. Deals 260% Reality DMG to all enemies. Inflicts 1 stack of \[Cold\] on the targets hit.

## Skill set 4

Issue 6 EX-4 · Battle 1 · Lucidscape

### Passive

**Racial Talent**: Mass DMG Taken -25%. 1-target DMG Taken +25%.

**Rising Current**: For every 10% Missing HP, Critical Rate +3% and Critical DMG +3%.

**Continuous Action I**: AP +1.

**Mocking Dream**: At the start of an even-numbered round, gain \[Taunt\] for 1 round.

### Incantation

**Silent Song · Rank 1**: Mass attack. Deals 150% Reality DMG to 2 enemies.

**Silent Song · Rank 2**: Mass attack. Deals 150% Reality DMG to 2 enemies. Inflicts 1 stack of \[Cold\] on the targets hit.

**Hover · Rank 1**: Mass attack. Deals 120% Reality DMG to 2 enemies. If the target is in \[Stats Down\], \[Neg Status\], or \[Control\] statuses, this attack deals 40% more DMG.

**Hover · Rank 2**: Mass attack. Deals 180% Reality DMG to 2 enemies. If the target is in \[Stats Down\], \[Neg Status\], or \[Control\] statuses, this attack deals 40% more DMG.

### Ultimate

**"Pacifist"**: Mass attack. Deals 260% Reality DMG to all enemies. Inflicts 1 stack of \[Cold\] on the targets hit.

## Skill set 5

Issue 9 EX-3 · Battle 1 · Lucidscape, Issue 20 EX-3 · Battle 1 · Lucidscape

### Passive

**Racial Talent**: Mass DMG Taken -25%. 1-target DMG Taken +25%.

**Rising Current**: For every 10% Missing HP, Critical Rate +3% and Critical DMG +3%.

### Incantation

**Silent Song · Rank 1**: Mass attack. Deals 150% Reality DMG to 2 enemies.

**Silent Song · Rank 2**: Mass attack. Deals 150% Reality DMG to 2 enemies. Inflicts 1 stack of \[Cold\] on the targets hit.

**Hover · Rank 1**: Mass attack. Deals 120% Reality DMG to 2 enemies. If the target is in \[Stats Down\], \[Neg Status\], or \[Control\] statuses, this attack deals 40% more DMG.

**Hover · Rank 2**: Mass attack. Deals 180% Reality DMG to 2 enemies. If the target is in \[Stats Down\], \[Neg Status\], or \[Control\] statuses, this attack deals 40% more DMG.

### Ultimate

**"Pacifist"**: Mass attack. Deals 260% Reality DMG to all enemies. Inflicts 1 stack of \[Cold\] on the targets hit.

## Skill set 6

Issue 17 EX-4 · Battle 2 · Lucidscape, Issue 18 EX-3 · Battle 1 · Lucidscape

### Passive

**Racial Talent**: Mass DMG Taken -25%. 1-target DMG Taken +25%.

**Rising Current**: For every 10% Missing HP, Critical Rate +3% and Critical DMG +3%.

### Incantation

**Silent Song · Rank 1**: Mass attack. Deals 150% Reality DMG to 2 enemies.

**Silent Song · Rank 2**: Mass attack. Deals 150% Reality DMG to 2 enemies. Inflicts 1 stack of \[Cold\] on the targets hit.

**Hover · Rank 1**: Mass attack. Deals 120% Reality DMG to 2 enemies. If the target is in \[Stats Down\], \[Neg Status\], or \[Control\] statuses, this attack deals 40% more DMG.

**Hover · Rank 2**: Mass attack. Deals 180% Reality DMG to 2 enemies. If the target is in \[Stats Down\], \[Neg Status\], or \[Control\] statuses, this attack deals 40% more DMG.

### Ultimate

**"Pacifist"**: Mass attack. Deals 260% Reality DMG to all enemies. Inflicts 1 stack of \[Cold\] on the targets hit.

## Statuses

- **Cold**: When there are 2 stacks, turns into Freeze status or extends the duration of existing Freeze status for 1 round.
- **Control**: Statuses that limit characters' actions: Daze, Petrify, Nightmare, Freeze, Disarm, Silence, Seal.
- **Taunt**: Draws the enemy's attention. When taking certain attacks, becomes the priority of the attacks.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Primitive Olitiau | 原生奥利图欧 | 原生奧利圖歐 | 原始のオリティアウ | 원생 오리티우 |
