---
title: "Dependable Defender"
description: "Dependable Defender is a Beast and Mineral boss that deals Reality DMG, met in Lucidscape."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "The skills of Dependable Defender differ from stage to stage."
lastVerified: 2026-12-09
aliases:
  - "踏實的防衛者"
  - "踏实的防卫者"
  - "着実な防衛者"
  - "착실한 방위군"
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
| Afflatus | Beast, Mineral |
| Damage | Reality |
| Met in | [Lucidscape](/enemies/lucidscape/) |

## Stages

| Stage | Mode | Afflatus | Level | HP | Skill set |
| --- | --- | --- | --- | --- | --- |
| Issue 5 EX-2 · Battle 1 | Lucidscape | Beast | Insight III Level 1 | 84,487 | 1 |
| Issue 6 EX-2 · Battle 2 | Lucidscape | Beast | Insight III Level 1 | 78,854 | 1 |
| Issue 17 EX-2 · Battle 2 | Lucidscape | Mineral | Insight III Level 1 | 78,854 | 2 |
| Issue 18 EX-1 · Battle 1 | Lucidscape | Mineral | Insight II Level 35 | 58,752 | 2 |
| Issue 19 EX-2 · Battle 1 | Lucidscape | Beast | Insight III Level 1 | 84,487 | 1 |
| Issue 21 EX-2 · Battle 2 | Lucidscape | Mineral | Insight III Level 1 | 78,854 | 2 |

## Description

> A patrol guard of the Foundation. A skillful in-staff member.
>
> His mother must have many wishes about his bright future. It's certainly just a wish.

## Skill set 1

Issue 5 EX-2 · Battle 1 · Lucidscape, Issue 6 EX-2 · Battle 2 · Lucidscape, Issue 19 EX-2 · Battle 1 · Lucidscape

### Passive

**Order with Prosperity**: When defeated, other allies gain 1 stack of \[Sturdiness\].

### Incantation

**Brute Strength · Rank 1**: 1-target attack. Deals 100% Reality DMG. Inflicts the \[Poison\] status for 2 rounds on the target hit: at the end of the round, deals (the user's ATK x40%) Genesis DMG.

**Brute Strength · Rank 2**: 1-target attack. Deals 150% Reality DMG. Inflicts the \[Poison\] status for 3 rounds on the target hit: at the end of the round, deals (the user's ATK x40%) Genesis DMG.

**Array · Rank 1**: Mass attack. Deals 120% Reality DMG to 2 enemies. If the target is afflicted with a \[Stats Down\], \[Neg Status\], or \[Control\] effect, this attack gains Penetration Rate +40%.

**Array · Rank 2**: Mass attack. Deals 180% Reality DMG to 2 enemies. If the target is afflicted with a \[Stats Down\], \[Neg Status\], or \[Control\] effect, this attack gains Penetration Rate +40%.

### Ultimate

**Portable EM Shot**: Mass attack. Deals 250% Reality DMG to all enemies. Inflicts Reality DEF -25% and Mental DEF -25% for 2 rounds on the targets hit.

## Skill set 2

Issue 17 EX-2 · Battle 2 · Lucidscape, Issue 18 EX-1 · Battle 1 · Lucidscape, Issue 21 EX-2 · Battle 2 · Lucidscape

### Passive

**Order with Prosperity**: When defeated, other allies gain 1 stack of \[Sturdiness\].

### Incantation

**Brute Strength · Rank 1**: 1-target attack. Deals 100% Reality DMG. Inflicts the \[Poison\] status for 2 rounds on the target hit: at the end of the round, deals (the user's ATK x40%) Genesis DMG.

**Brute Strength · Rank 2**: 1-target attack. Deals 150% Reality DMG. Inflicts the \[Poison\] status for 3 rounds on the target hit: at the end of the round, deals (the user's ATK x40%) Genesis DMG.

**Array · Rank 1**: Mass attack. Deals 120% Reality DMG to 2 enemies. If the target is afflicted with a \[Stats Down\], \[Neg Status\], or \[Control\] effect, this attack gains Penetration Rate +40%.

**Array · Rank 2**: Mass attack. Deals 180% Reality DMG to 2 enemies. If the target is afflicted with a \[Stats Down\], \[Neg Status\], or \[Control\] effect, this attack gains Penetration Rate +40%.

### Ultimate

**Portable EM Shot**: Mass attack. Deals 250% Reality DMG to all enemies. Inflicts Reality DEF -25% and Mental DEF -25% for 2 rounds on the targets hit.

## Statuses

- **Sturdiness**: When attacked, DMG Taken Reduction +25% (-1 stack after trigger).
- **Poison**: At the end of the round, takes Genesis DMG based on the user's ATK (stackable).
- **Control**: Statuses that limit characters' actions: Daze, Petrify, Nightmare, Freeze, Disarm, Silence, Seal.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Dependable Defender | 踏实的防卫者 | 踏實的防衛者 | 着実な防衛者 | 착실한 방위군 |
