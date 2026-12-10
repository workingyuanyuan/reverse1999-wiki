---
title: "Sootikiki"
description: "Sootikiki is a boss that deals Mental DMG, met in Limbo and Lucidscape."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "The skills of Sootikiki differ from stage to stage."
lastVerified: 2026-12-09
aliases:
  - "奇奇比翁"
  - "チルチルギオン"
  - "키키비온"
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
---
| Field | Value |
| --- | --- |
| Afflatus | Spirit, Mineral, Beast, Star, Plant |
| Damage | Mental |
| Met in | [Limbo](/enemies/limbo/), [Lucidscape](/enemies/lucidscape/) |

## Stages

| Stage | Mode | Afflatus | Level | HP | Skill set |
| --- | --- | --- | --- | --- | --- |
| Issue 56 EX-6 · Battle 1 | Limbo | Spirit | Insight III Level 20 | 205,106 | 1 |
| Issue 3 EX-4 · Battle 1 | Lucidscape | Mineral | Insight III Level 45 | 529,276 | 2 |
| Issue 5 EX-4 · Battle 1 | Lucidscape | Beast | Insight III Level 45 | 661,595 | 3 |
| Issue 6 EX-3 · Battle 1 | Lucidscape | Mineral | Insight III Level 20 | 348,547 | 4 |
| Issue 9 EX-4 · Battle 1 | Lucidscape | Spirit | Insight III Level 45 | 304,334 | 5 |
| Issue 12 EX-4 · Battle 1 | Lucidscape | Star | Insight III Level 45 | 951,252 | 6 |
| Issue 16 EX-3 · Battle 1 | Lucidscape | Mineral | Insight III Level 20 | 522,820 | 4 |
| Issue 16 EX-4 · Battle 1 | Lucidscape | Mineral | Insight III Level 45 | 304,334 | 7 |
| Issue 17 EX-3 · Battle 1 | Lucidscape | Plant | Insight III Level 20 | 154,334 | 8 |
| Issue 18 EX-4 · Battle 2 | Lucidscape | Beast | Insight III Level 45 | 929,276 | 9 |
| Issue 19 EX-4 · Battle 2 | Lucidscape | Plant | Insight III Level 45 | 304,334 | 8 |
| Issue 21 EX-4 · Battle 1 | Lucidscape | Plant | Insight III Level 45 | 304,334 | 8 |
| Issue 22 EX-4 · Battle 1 | Lucidscape | Plant | Insight III Level 45 | 1,001,595 | 8 |

## Description

> A beast-like critter covered in an excessive amount of industrial waste.
>
> Born of modern industry, it adapts to its environment with the resilience of a true Londoner—only it's far better at it than most humans.

## Skill set 1

Issue 56 EX-6 · Battle 1 · Limbo

### Passive

**Tacky Buildup**: After attacking, inflict 1 stack of \[Pollution\] on the target.

**Continuous Action I**: AP +1.

### Incantation

**"Hold Your Breath!" · Rank 1**: 1-target attack. Deals 150% Mental DMG; after attacking, inflict 2 instances of \[Poison\] on the target and 2 instances of \[Poison\] on self.

**"Hold Your Breath!" · Rank 2**: 1-target attack. Deals 200% Mental DMG; after attacking, inflict 2 instances of \[Poison\] on the target and 2 instances of \[Poison\] on self.

**"Cover Your Nose!" · Rank 1**: Mass attack. Deals 100% Mental DMG to 2 enemies; after attacking, inflict 1 instance of \[Poison\] on the targets and 2 instances of \[Poison\] on self.

**"Cover Your Nose!" · Rank 2**: Mass attack. Deals 140% Mental DMG to 2 enemies; after attacking, inflict 1 instance of \[Poison\] on the targets and 2 instances of \[Poison\] on self.

### Ultimate

**Slag Bubble Bath**: Mass attack. Deals 250% Mental DMG to all enemies; after attacking, inflict 2 instances of \[Poison\] on the targets and 4 instances of \[Poison\] on self.

## Skill set 2

Issue 3 EX-4 · Battle 1 · Lucidscape

### Passive

**Tacky Buildup**: After attacking, inflict 1 stack of \[Pollution\] on the target.

**Moving Coal Furnace II**: After attacking, inflict 1 instance of \[Poison\] on the target; Poison DMG +20%.

**Ethereal Dream**: At the start of the round, if in Lucid Domain, all allies gain 1 stack of \[Incorporeal\].

### Incantation

**"Hold Your Breath!" · Rank 1**: 1-target attack. Deals 150% Mental DMG; after attacking, inflict 2 instances of \[Poison\] on the target and 2 instances of \[Poison\] on self.

**"Hold Your Breath!" · Rank 2**: 1-target attack. Deals 200% Mental DMG; after attacking, inflict 2 instances of \[Poison\] on the target and 2 instances of \[Poison\] on self.

**"Cover Your Nose!" · Rank 1**: Mass attack. Deals 100% Mental DMG to 2 enemies; after attacking, inflict 1 instance of \[Poison\] on the targets and 2 instances of \[Poison\] on self.

**"Cover Your Nose!" · Rank 2**: Mass attack. Deals 140% Mental DMG to 2 enemies; after attacking, inflict 1 instance of \[Poison\] on the targets and 2 instances of \[Poison\] on self.

### Ultimate

**Slag Bubble Bath**: Mass attack. Deals 250% Mental DMG to all enemies; after attacking, inflict 2 instances of \[Poison\] on the targets and 4 instances of \[Poison\] on self.

## Skill set 3

Issue 5 EX-4 · Battle 1 · Lucidscape

### Passive

**Tacky Buildup**: After attacking, inflict 1 stack of \[Pollution\] on the target.

**Continuous Action I**: AP +1.

**Vigilant Dream**: At the start of the round, if in Lucid Domain, other allies gain Reality DEF +25% and Mental DEF +25% for 2 rounds.

### Incantation

**"Hold Your Breath!" · Rank 1**: 1-target attack. Deals 150% Mental DMG; after attacking, inflict 2 instances of \[Poison\] on the target and 2 instances of \[Poison\] on self.

**"Hold Your Breath!" · Rank 2**: 1-target attack. Deals 200% Mental DMG; after attacking, inflict 2 instances of \[Poison\] on the target and 2 instances of \[Poison\] on self.

**"Cover Your Nose!" · Rank 1**: Mass attack. Deals 100% Mental DMG to 2 enemies; after attacking, inflict 1 instance of \[Poison\] on the targets and 2 instances of \[Poison\] on self.

**"Cover Your Nose!" · Rank 2**: Mass attack. Deals 140% Mental DMG to 2 enemies; after attacking, inflict 1 instance of \[Poison\] on the targets and 2 instances of \[Poison\] on self.

### Ultimate

**Slag Bubble Bath**: Mass attack. Deals 250% Mental DMG to all enemies; after attacking, inflict 2 instances of \[Poison\] on the targets and 4 instances of \[Poison\] on self.

## Skill set 4

Issue 6 EX-3 · Battle 1 · Lucidscape, Issue 16 EX-3 · Battle 1 · Lucidscape

### Passive

**Tacky Buildup**: After attacking, inflict 1 stack of \[Pollution\] on the target.

**Continuous Action I**: AP +1.

**Healing Dream**: At the end of the round, recover (Missing HP x20%) HP for other allies.

### Incantation

**"Hold Your Breath!" · Rank 1**: 1-target attack. Deals 150% Mental DMG; after attacking, inflict 2 instances of \[Poison\] on the target and 2 instances of \[Poison\] on self.

**"Hold Your Breath!" · Rank 2**: 1-target attack. Deals 200% Mental DMG; after attacking, inflict 2 instances of \[Poison\] on the target and 2 instances of \[Poison\] on self.

**"Cover Your Nose!" · Rank 1**: Mass attack. Deals 100% Mental DMG to 2 enemies; after attacking, inflict 1 instance of \[Poison\] on the targets and 2 instances of \[Poison\] on self.

**"Cover Your Nose!" · Rank 2**: Mass attack. Deals 140% Mental DMG to 2 enemies; after attacking, inflict 1 instance of \[Poison\] on the targets and 2 instances of \[Poison\] on self.

### Ultimate

**Slag Bubble Bath**: Mass attack. Deals 250% Mental DMG to all enemies; after attacking, inflict 2 instances of \[Poison\] on the targets and 4 instances of \[Poison\] on self.

## Skill set 5

Issue 9 EX-4 · Battle 1 · Lucidscape

### Passive

**Tacky Buildup**: After attacking, inflict 1 stack of \[Pollution\] on the target.

**Moving Coal Furnace II**: After attacking, inflict 1 instance of \[Poison\] on the target; Poison DMG +20%.

### Incantation

**"Hold Your Breath!" · Rank 1**: 1-target attack. Deals 150% Mental DMG; after attacking, inflict 2 instances of \[Poison\] on the target and 2 instances of \[Poison\] on self.

**"Hold Your Breath!" · Rank 2**: 1-target attack. Deals 200% Mental DMG; after attacking, inflict 2 instances of \[Poison\] on the target and 2 instances of \[Poison\] on self.

**"Cover Your Nose!" · Rank 1**: Mass attack. Deals 100% Mental DMG to 2 enemies; after attacking, inflict 1 instance of \[Poison\] on the targets and 2 instances of \[Poison\] on self.

**"Cover Your Nose!" · Rank 2**: Mass attack. Deals 140% Mental DMG to 2 enemies; after attacking, inflict 1 instance of \[Poison\] on the targets and 2 instances of \[Poison\] on self.

### Ultimate

**Slag Bubble Bath**: Mass attack. Deals 250% Mental DMG to all enemies; after attacking, inflict 2 instances of \[Poison\] on the targets and 4 instances of \[Poison\] on self.

## Skill set 6

Issue 12 EX-4 · Battle 1 · Lucidscape

### Passive

**Tacky Buildup**: After attacking, inflict 1 stack of \[Pollution\] on the target.

**Moving Coal Furnace II**: After attacking, inflict 1 instance of \[Poison\] on the target; Poison DMG +20%.

### Incantation

**"Hold Your Breath!" · Rank 1**: 1-target attack. Deals 150% Mental DMG; after attacking, inflict 2 instances of \[Poison\] on the target and 2 instances of \[Poison\] on self.

**"Hold Your Breath!" · Rank 2**: 1-target attack. Deals 200% Mental DMG; after attacking, inflict 2 instances of \[Poison\] on the target and 2 instances of \[Poison\] on self.

**"Cover Your Nose!" · Rank 1**: Mass attack. Deals 100% Mental DMG to 2 enemies; after attacking, inflict 1 instance of \[Poison\] on the targets and 2 instances of \[Poison\] on self.

**"Cover Your Nose!" · Rank 2**: Mass attack. Deals 140% Mental DMG to 2 enemies; after attacking, inflict 1 instance of \[Poison\] on the targets and 2 instances of \[Poison\] on self.

### Ultimate

**Slag Bubble Bath**: Mass attack. Deals 250% Mental DMG to all enemies; after attacking, inflict 2 instances of \[Poison\] on the targets and 4 instances of \[Poison\] on self.

## Skill set 7

Issue 16 EX-4 · Battle 1 · Lucidscape

### Passive

**Tacky Buildup**: After attacking, inflict 1 stack of \[Pollution\] on the target.

**Moving Coal Furnace II**: After attacking, inflict 1 instance of \[Poison\] on the target; Poison DMG +20%.

### Incantation

**"Hold Your Breath!" · Rank 1**: 1-target attack. Deals 150% Mental DMG; after attacking, inflict 2 instances of \[Poison\] on the target and 2 instances of \[Poison\] on self.

**"Hold Your Breath!" · Rank 2**: 1-target attack. Deals 200% Mental DMG; after attacking, inflict 2 instances of \[Poison\] on the target and 2 instances of \[Poison\] on self.

**"Cover Your Nose!" · Rank 1**: Mass attack. Deals 100% Mental DMG to 2 enemies; after attacking, inflict 1 instance of \[Poison\] on the targets and 2 instances of \[Poison\] on self.

**"Cover Your Nose!" · Rank 2**: Mass attack. Deals 140% Mental DMG to 2 enemies; after attacking, inflict 1 instance of \[Poison\] on the targets and 2 instances of \[Poison\] on self.

### Ultimate

**Slag Bubble Bath**: Mass attack. Deals 250% Mental DMG to all enemies; after attacking, inflict 2 instances of \[Poison\] on the targets and 4 instances of \[Poison\] on self.

## Skill set 8

Issue 17 EX-3 · Battle 1 · Lucidscape, Issue 19 EX-4 · Battle 2 · Lucidscape, Issue 21 EX-4 · Battle 1 · Lucidscape, Issue 22 EX-4 · Battle 1 · Lucidscape

### Passive

**Tacky Buildup**: After attacking, inflict 1 stack of \[Pollution\] on the target.

**Moving Coal Furnace II**: After attacking, inflict 1 instance of \[Poison\] on the target; Poison DMG +20%.

### Incantation

**"Hold Your Breath!" · Rank 1**: 1-target attack. Deals 150% Mental DMG; after attacking, inflict 2 instances of \[Poison\] on the target and 2 instances of \[Poison\] on self.

**"Hold Your Breath!" · Rank 2**: 1-target attack. Deals 200% Mental DMG; after attacking, inflict 2 instances of \[Poison\] on the target and 2 instances of \[Poison\] on self.

**"Cover Your Nose!" · Rank 1**: Mass attack. Deals 100% Mental DMG to 2 enemies; after attacking, inflict 1 instance of \[Poison\] on the targets and 2 instances of \[Poison\] on self.

**"Cover Your Nose!" · Rank 2**: Mass attack. Deals 140% Mental DMG to 2 enemies; after attacking, inflict 1 instance of \[Poison\] on the targets and 2 instances of \[Poison\] on self.

### Ultimate

**Slag Bubble Bath**: Mass attack. Deals 250% Mental DMG to all enemies; after attacking, inflict 2 instances of \[Poison\] on the targets and 4 instances of \[Poison\] on self.

## Skill set 9

Issue 18 EX-4 · Battle 2 · Lucidscape

### Passive

**Tacky Buildup**: After attacking, inflict 1 stack of \[Pollution\] on the target.

**Moving Coal Furnace II**: After attacking, inflict 1 instance of \[Poison\] on the target; Poison DMG +20%.

### Incantation

**"Hold Your Breath!" · Rank 1**: 1-target attack. Deals 150% Mental DMG; after attacking, inflict 2 instances of \[Poison\] on the target and 2 instances of \[Poison\] on self.

**"Hold Your Breath!" · Rank 2**: 1-target attack. Deals 200% Mental DMG; after attacking, inflict 2 instances of \[Poison\] on the target and 2 instances of \[Poison\] on self.

**"Cover Your Nose!" · Rank 1**: Mass attack. Deals 100% Mental DMG to 2 enemies; after attacking, inflict 1 instance of \[Poison\] on the targets and 2 instances of \[Poison\] on self.

**"Cover Your Nose!" · Rank 2**: Mass attack. Deals 140% Mental DMG to 2 enemies; after attacking, inflict 1 instance of \[Poison\] on the targets and 2 instances of \[Poison\] on self.

### Ultimate

**Slag Bubble Bath**: Mass attack. Deals 250% Mental DMG to all enemies; after attacking, inflict 2 instances of \[Poison\] on the targets and 4 instances of \[Poison\] on self.

## Statuses

- **Pollution**: After taking action, takes (the user's ATK x20%) Genesis DMG (stackable).
- **Poison**: At the end of the round, takes Genesis DMG based on the user's ATK (stackable).
- **Incorporeal**: Dodge 1 attack (-1 stack after trigger).

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Sootikiki | 奇奇比翁 | 奇奇比翁 | チルチルギオン | 키키비온 |
