---
title: "Order of Enlightenment · Elderly Woman"
description: "Order of Enlightenment · Elderly Woman is an Intellect and Star boss met in Lucidscape."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "The skills of Order of Enlightenment · Elderly Woman differ from stage to stage."
lastVerified: 2026-12-09
aliases:
  - "啟明會·耆宿老嫗"
  - "启明会·耆宿老妪"
  - "イルミナシオン・高徳の老婦人"
  - "계명회·우아한 노인"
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
| Afflatus | Intellect, Star |
| Damage | Reality |
| Met in | [Lucidscape](/enemies/lucidscape/) |

## Stages

| Stage | Mode | Afflatus | Level | HP | Skill set |
| --- | --- | --- | --- | --- | --- |
| Issue 3 EX-4 · Battle 2 | Lucidscape | Intellect | Insight III Level 45 | 155,943 | 1 |
| Issue 12 EX-4 · Battle 1 | Lucidscape | Star | Insight III Level 45 | 309,286 | 2 |

## Description

> A follower of the Order of Enlightenment, an elderly woman skilled in alchemical potions. She enjoys guiding humble young people and is adept at making insolent brats shut up for good.

## Skill set 1

Issue 3 EX-4 · Battle 2 · Lucidscape

### Passive

**The Mourned**: When attacking, if any target has a \[Neg Status\], then grant 1 stack of \[Sturdiness\] for self after attacking, triggers up to 5 times.

**The Revered**: When attacking and hitting a target, inflict 1 effect from \[Collection of Debuffs\] on a random target for 2 rounds.

### Incantation

**Moral Decay · Rank 1**: Mass debuff. Inflicts DMG Taken +30% on all enemies for 2 rounds.

**Moral Decay · Rank 2**: Mass debuff. Inflicts DMG Taken +30% on all enemies for 3 rounds.

**Perpetual Sophistry · Rank 1**: Mass attack. Deals 135% Reality DMG to 2 enemies. For each target hit that's holding 3 or more \[Neg Status\], grant Moxie +1 to a random ally.

**Perpetual Sophistry · Rank 2**: Mass attack. Deals 170% Reality DMG to 2 enemies. For each target hit that's holding 3 or more \[Neg Status\], grant Moxie +1 to a random ally.

### Ultimate

**Hypocritical World**: Mass attack. Deals 150% Reality DMG to all enemies and grants Moxie +1 to other allies. After attacking, if any of the targets is below 80% HP, casts 1 more time.

## Skill set 2

Issue 12 EX-4 · Battle 1 · Lucidscape

### Passive

**The Mourned**: When attacking, if any target has a \[Neg Status\], then grant 1 stack of \[Sturdiness\] for self after attacking, triggers up to 5 times.

**The Revered**: When attacking and hitting a target, inflict 1 effect from \[Collection of Debuffs\] on a random target for 2 rounds.

### Incantation

**Moral Decay · Rank 1**: Mass debuff. Inflicts DMG Taken +30% on all enemies for 2 rounds.

**Moral Decay · Rank 2**: Mass debuff. Inflicts DMG Taken +30% on all enemies for 3 rounds.

**Perpetual Sophistry · Rank 1**: Mass attack. Deals 135% Reality DMG to 2 enemies. For each target hit that's holding 3 or more \[Neg Status\], grant Moxie +1 to a random ally.

**Perpetual Sophistry · Rank 2**: Mass attack. Deals 170% Reality DMG to 2 enemies. For each target hit that's holding 3 or more \[Neg Status\], grant Moxie +1 to a random ally.

### Ultimate

**Hypocritical World**: Mass attack. Deals 150% Reality DMG to all enemies and grants Moxie +1 to other allies. After attacking, if any of the targets is below 80% HP, casts 1 more time.

## Statuses

- **Sturdiness**: When attacked, DMG Taken Reduction +25% (-1 stack after trigger).
- **Collection of Debuffs**: There are 6 effects: Critical DEF -30%, Reality DEF -20%, Mental DEF -20%, \[Blind\], \[Mis-aim\], and \[Fracture I\]. Prioritizes effects not yet applied.
- **Blind**: DMG Bonus -30% when attacking 1 target.
- **Mis-aim**: DMG Bonus -30% when attacking multiple targets.
- **Fracture I**: When attacked, takes additional (the user's ATK x20%) Genesis DMG.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Order of Enlightenment · Elderly Woman | 启明会·耆宿老妪 | 啟明會·耆宿老嫗 | イルミナシオン・高徳の老婦人 | 계명회·우아한 노인 |
