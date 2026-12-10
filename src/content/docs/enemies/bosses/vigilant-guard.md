---
title: "Vigilant Guard"
description: "Vigilant Guard is a boss that deals Reality DMG, met in Lucidscape."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "The skills of Vigilant Guard differ from stage to stage."
lastVerified: 2026-12-09
aliases:
  - "警惕的衛兵"
  - "警惕的卫兵"
  - "警戒する衛兵"
  - "경계하는 경비병"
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
| Afflatus | Beast, Spirit, Mineral, Star, Plant |
| Damage | Reality |
| Met in | [Lucidscape](/enemies/lucidscape/) |

## Stages

| Stage | Mode | Afflatus | Level | HP | Skill set |
| --- | --- | --- | --- | --- | --- |
| Issue 2 EX-2 · Battle 1 | Lucidscape | Beast | Insight III Level 1 | 79,793 | 1 |
| Issue 4 EX-2 · Battle 1 | Lucidscape | Spirit | Insight III Level 1 | 79,793 | 2 |
| Issue 7 EX-3 · Battle 1 | Lucidscape | Mineral | Insight III Level 20 | 121,056 | 3 |
| Issue 12 EX-2 · Battle 2 | Lucidscape | Mineral | Insight III Level 1 | 76,601 | 3 |
| Issue 13 EX-2 · Battle 1 | Lucidscape | Mineral | Insight III Level 1 | 78,729 | 3 |
| Issue 14 EX-1 · Battle 1 | Lucidscape | Star | Insight II Level 35 | 56,723 | 4 |
| Issue 19 EX-3 · Battle 1 | Lucidscape | Beast | Insight III Level 20 | 121,056 | 1 |
| Issue 21 EX-3 · Battle 1 | Lucidscape | Plant | Insight III Level 20 | 151,056 | — |

## Description

> A vigilant guard of Vienna.
>
> He sees little difference between arcanists and foreign spies, except that it's harder to get a bonus for capturing the former.

## Skill set 1

Issue 2 EX-2 · Battle 1 · Lucidscape, Issue 19 EX-3 · Battle 1 · Lucidscape

### Passive

**Guard's Mannerisms**: When being attacked, DMG Taken -30%; for every \[Neg Status\] status held, DMG Taken +20%, stacking up to +60%.

**Alert Ⅱ**: When an ally is defeated, Moxie +2.

### Incantation

**Standard Saber · Rank 1**: 1-target attack. Deals 160% Reality DMG. If the target's current HP is below 50%, then deals 60% more Reality DMG.

**Standard Saber · Rank 2**: 1-target attack. Deals 240% Reality DMG. If the target's current HP is below 50%, then deals 90% more Reality DMG.

**Above Glory · Rank 1**: 1-target attack. Deals 160% Reality DMG. If the target is in \[Stats Down\], \[Neg Status\], or \[Control\] statuses, this attack deals 40% more DMG.

**Above Glory · Rank 2**: 1-target attack. Deals 240% Reality DMG. If the target is in \[Stats Down\], \[Neg Status\], or \[Control\] statuses, this attack deals 40% more DMG.

### Ultimate

**For His Majesty!**: Mass attack. Deals 250% Reality DMG to all enemies. Inflicts DMG Dealt -30% for 2 rounds on the targets hit.

## Skill set 2

Issue 4 EX-2 · Battle 1 · Lucidscape

### Passive

**Guard's Mannerisms**: When being attacked, DMG Taken -30%; for every \[Neg Status\] status held, DMG Taken +20%, stacking up to +60%.

**Alert Ⅱ**: When an ally is defeated, Moxie +2.

### Incantation

**Standard Saber · Rank 1**: 1-target attack. Deals 160% Reality DMG. If the target's current HP is below 50%, then deals 60% more Reality DMG.

**Standard Saber · Rank 2**: 1-target attack. Deals 240% Reality DMG. If the target's current HP is below 50%, then deals 90% more Reality DMG.

**Above Glory · Rank 1**: 1-target attack. Deals 160% Reality DMG. If the target is in \[Stats Down\], \[Neg Status\], or \[Control\] statuses, this attack deals 40% more DMG.

**Above Glory · Rank 2**: 1-target attack. Deals 240% Reality DMG. If the target is in \[Stats Down\], \[Neg Status\], or \[Control\] statuses, this attack deals 40% more DMG.

### Ultimate

**For His Majesty!**: Mass attack. Deals 250% Reality DMG to all enemies. Inflicts DMG Dealt -30% for 2 rounds on the targets hit.

## Skill set 3

Issue 7 EX-3 · Battle 1 · Lucidscape, Issue 12 EX-2 · Battle 2 · Lucidscape, Issue 13 EX-2 · Battle 1 · Lucidscape

### Passive

**Guard's Mannerisms**: When being attacked, DMG Taken -30%; for every \[Neg Status\] status held, DMG Taken +20%, stacking up to +60%.

**Alert Ⅱ**: When an ally is defeated, Moxie +2.

### Incantation

**Standard Saber · Rank 1**: 1-target attack. Deals 160% Reality DMG. If the target's current HP is below 50%, then deals 60% more Reality DMG.

**Standard Saber · Rank 2**: 1-target attack. Deals 240% Reality DMG. If the target's current HP is below 50%, then deals 90% more Reality DMG.

**Above Glory · Rank 1**: 1-target attack. Deals 160% Reality DMG. If the target is in \[Stats Down\], \[Neg Status\], or \[Control\] statuses, this attack deals 40% more DMG.

**Above Glory · Rank 2**: 1-target attack. Deals 240% Reality DMG. If the target is in \[Stats Down\], \[Neg Status\], or \[Control\] statuses, this attack deals 40% more DMG.

### Ultimate

**For His Majesty!**: Mass attack. Deals 250% Reality DMG to all enemies. Inflicts DMG Dealt -30% for 2 rounds on the targets hit.

## Skill set 4

Issue 14 EX-1 · Battle 1 · Lucidscape

### Passive

**Guard's Mannerisms**: When being attacked, DMG Taken -30%; for every \[Neg Status\] status held, DMG Taken +20%, stacking up to +60%.

**Alert Ⅱ**: When an ally is defeated, Moxie +2.

### Incantation

**Standard Saber · Rank 1**: 1-target attack. Deals 160% Reality DMG. If the target's current HP is below 50%, then deals 60% more Reality DMG.

**Standard Saber · Rank 2**: 1-target attack. Deals 240% Reality DMG. If the target's current HP is below 50%, then deals 90% more Reality DMG.

**Above Glory · Rank 1**: 1-target attack. Deals 160% Reality DMG. If the target is in \[Stats Down\], \[Neg Status\], or \[Control\] statuses, this attack deals 40% more DMG.

**Above Glory · Rank 2**: 1-target attack. Deals 240% Reality DMG. If the target is in \[Stats Down\], \[Neg Status\], or \[Control\] statuses, this attack deals 40% more DMG.

### Ultimate

**For His Majesty!**: Mass attack. Deals 250% Reality DMG to all enemies. Inflicts DMG Dealt -30% for 2 rounds on the targets hit.

## Statuses

- **Control**: Statuses that limit characters' actions: Daze, Petrify, Nightmare, Freeze, Disarm, Silence, Seal.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Vigilant Guard | 警惕的卫兵 | 警惕的衛兵 | 警戒する衛兵 | 경계하는 경비병 |
