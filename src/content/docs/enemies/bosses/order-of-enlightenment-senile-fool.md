---
title: "Order of Enlightenment · Senile Fool"
description: "Order of Enlightenment · Senile Fool is a Mineral boss that deals Reality DMG, met in Lucidscape."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "啟明會·癡人老者"
  - "启明会·痴人老者"
  - "イルミナシオン・愚か者の老人"
  - "계명회·어리석은 노인"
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
| Afflatus | Mineral |
| Damage | Reality |
| Met in | [Lucidscape](/enemies/lucidscape/) |

## Stages

| Stage | Mode | Level | HP |
| --- | --- | --- | --- |
| Issue 12 EX-3 · Battle 2 | Lucidscape | Insight III Level 20 | 506,406 |

## Description

> A follower of the Order of Enlightenment, a dangerous old man obsessed with the arcane. His obsession with forbidden knowledge sustains what's left of his life, and his faith fills his aging body with renewed vitality.

## Skills

### Passive

**The Mourned**: When attacking, if any target has a \[Neg Status\], then grant 1 stack of \[Sturdiness\] for self after attacking, triggers up to 5 times.

**The Revered**: When attacking and hitting a target, inflict 1 effect from \[Collection of Debuffs\] on a random target for 2 rounds.

### Incantation

**A Confession · Rank 1**: Self counter. Enters \[Taunt\] and DMG Taken -40% for 1 round.

**A Confession · Rank 2**: Self counter. Enters \[Taunt\] and DMG Taken -40% for 2 rounds.

**A Piece of Advice · Rank 1**: 1-target attack. Deals 180% Reality DMG. If the target hit is holding 3 or more \[Neg Status\], inflicts 1 additional stack of \[Weakness\] on the target.

**A Piece of Advice · Rank 2**: 1-target attack. Deals 220% Reality DMG. If the target hit is holding 3 or more \[Neg Status\], inflicts 1 additional stack of \[Weakness\] on the target.

### Ultimate

**Burning Devotion**: Mass attack. Deals 150% Reality DMG to all enemies. Inflicts 2 stacks of \[Weakness\] on the targets hit. After attacking, if any of the targets is below 80% HP, casts 1 more time.

## Statuses

- **Sturdiness**: When attacked, DMG Taken Reduction +25% (-1 stack after trigger).
- **Collection of Debuffs**: There are 6 effects: Critical DEF -30%, Reality DEF -20%, Mental DEF -20%, \[Blind\], \[Mis-aim\], and \[Fracture I\]. Prioritizes effects not yet applied.
- **Taunt**: Draws the enemy's attention. When taking certain attacks, becomes the priority of the attacks.
- **Weakness**: DMG Bonus -25% when attacking (reduced by 1 stack on trigger).
- **Blind**: DMG Bonus -30% when attacking 1 target.
- **Mis-aim**: DMG Bonus -30% when attacking multiple targets.
- **Fracture I**: When attacked, takes additional (the user's ATK x20%) Genesis DMG.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Order of Enlightenment · Senile Fool | 启明会·痴人老者 | 啟明會·癡人老者 | イルミナシオン・愚か者の老人 | 계명회·어리석은 노인 |
