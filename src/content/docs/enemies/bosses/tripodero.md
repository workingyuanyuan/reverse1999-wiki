---
title: "Tripodero"
description: "Tripodero is a boss that deals Reality DMG, met in Limbo and Lucidscape."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "The skills of Tripodero differ from stage to stage."
lastVerified: 2026-12-09
aliases:
  - "特里波德羅"
  - "特里波德罗"
  - "トリポデロ"
  - "트라이포데로"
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
| Afflatus | Mineral, Beast, Intellect, Plant, Spirit |
| Damage | Reality |
| Met in | [Limbo](/enemies/limbo/), [Lucidscape](/enemies/lucidscape/) |

## Stages

| Stage | Mode | Afflatus | Level | HP | Skill set |
| --- | --- | --- | --- | --- | --- |
| Issue 58 EX-6 · Battle 1 | Limbo | Mineral | Insight III Level 20 | 94,695 | 1 |
| Issue 3 EX-3 · Battle 2 | Lucidscape | Beast | Insight III Level 20 | 91,158 | 2 |
| Issue 3 EX-4 · Battle 2 | Lucidscape | Intellect | Insight III Level 45 | 524,866 | 3 |
| Issue 8 EX-4 · Battle 1 | Lucidscape | Beast | Insight III Level 45 | 859,872 | 2 |
| Issue 10 EX-3 · Battle 1 | Lucidscape | Plant | Insight III Level 20 | 153,830 | 4 |
| Issue 13 EX-3 · Battle 2 | Lucidscape | Spirit | Insight III Level 20 | 159,527 | 5 |
| Issue 15 EX-3 · Battle 1 | Lucidscape | Plant | Insight III Level 20 | 153,830 | 4 |
| Issue 15 EX-4 · Battle 1 | Lucidscape | Plant | Insight III Level 45 | 859,872 | 4 |
| Issue 20 EX-4 · Battle 1 | Lucidscape | Mineral | Insight III Level 45 | 909,872 | 1 |
| Issue 21 EX-4 · Battle 2 | Lucidscape | Mineral | Insight III Level 45 | 952,698 | 1 |

## Description

> A strongly territorial bird-form Critter.
>
> Despite its aggressive nature, it is welcomed by many engineers. They believe that to be visited by a Tripodero is a testament to the quality of their construction.

## Skill set 1

Issue 58 EX-6 · Battle 1 · Limbo, Issue 20 EX-4 · Battle 1 · Lucidscape, Issue 21 EX-4 · Battle 2 · Lucidscape

### Passive

**Precise Vision**: When attacking a target that's with the \[Fracture II\] status, on the next round, all \[Neg Status\] the target receives are extended by +1 round.

### Incantation

**Pressurized Saliva · Rank 1**: 1-target attack. Deals 200% Reality DMG.

**Pressurized Saliva · Rank 2**: 1-target attack. Deals 250% Reality DMG.

**Spray Radius · Rank 1**: Mass attack. Deals 150% Reality DMG to 2 enemies; if a target is holding \[Fracture II\], casts a rank 1 \[Pressurized Saliva\] as a follow-up attack on the main target.

**Spray Radius · Rank 2**: Mass attack. Deals 200% Reality DMG to 2 enemies; if a target is holding \[Fracture II\], casts a rank 1 \[Pressurized Saliva\] as a follow-up attack on the main target.

### Ultimate

**Fatal Spit**: Self channel. Enters the \[Analyzed Destruction\] status for 2 rounds: when the channel ends, deals 300% Reality DMG to all enemies and inflicts \[Fracture II\] on the targets for 2 rounds.

## Skill set 2

Issue 3 EX-3 · Battle 2 · Lucidscape, Issue 8 EX-4 · Battle 1 · Lucidscape

### Passive

**Precise Vision**: When attacking a target that's with the \[Fracture II\] status, on the next round, all \[Neg Status\] the target receives are extended by +1 round.

### Incantation

**Pressurized Saliva · Rank 1**: 1-target attack. Deals 200% Reality DMG.

**Pressurized Saliva · Rank 2**: 1-target attack. Deals 250% Reality DMG.

**Spray Radius · Rank 1**: Mass attack. Deals 150% Reality DMG to 2 enemies; if a target is holding \[Fracture II\], casts a rank 1 \[Pressurized Saliva\] as a follow-up attack on the main target.

**Spray Radius · Rank 2**: Mass attack. Deals 200% Reality DMG to 2 enemies; if a target is holding \[Fracture II\], casts a rank 1 \[Pressurized Saliva\] as a follow-up attack on the main target.

### Ultimate

**Fatal Spit**: Self channel. Enters the \[Analyzed Destruction\] status for 2 rounds: when the channel ends, deals 300% Reality DMG to all enemies and inflicts \[Fracture II\] on the targets for 2 rounds.

## Skill set 3

Issue 3 EX-4 · Battle 2 · Lucidscape

### Passive

**Precise Vision**: When attacking a target that's with the \[Fracture II\] status, on the next round, all \[Neg Status\] the target receives are extended by +1 round.

**Galvanizing Dream**: After taking an action, other allies gain Moxie +1.

### Incantation

**Pressurized Saliva · Rank 1**: 1-target attack. Deals 200% Reality DMG.

**Pressurized Saliva · Rank 2**: 1-target attack. Deals 250% Reality DMG.

**Spray Radius · Rank 1**: Mass attack. Deals 150% Reality DMG to 2 enemies; if a target is holding \[Fracture II\], casts a rank 1 \[Pressurized Saliva\] as a follow-up attack on the main target.

**Spray Radius · Rank 2**: Mass attack. Deals 200% Reality DMG to 2 enemies; if a target is holding \[Fracture II\], casts a rank 1 \[Pressurized Saliva\] as a follow-up attack on the main target.

### Ultimate

**Fatal Spit**: Self channel. Enters the \[Analyzed Destruction\] status for 2 rounds: when the channel ends, deals 300% Reality DMG to all enemies and inflicts \[Fracture II\] on the targets for 2 rounds.

## Skill set 4

Issue 10 EX-3 · Battle 1 · Lucidscape, Issue 15 EX-3 · Battle 1 · Lucidscape, Issue 15 EX-4 · Battle 1 · Lucidscape

### Passive

**Precise Vision**: When attacking a target that's with the \[Fracture II\] status, on the next round, all \[Neg Status\] the target receives are extended by +1 round.

### Incantation

**Pressurized Saliva · Rank 1**: 1-target attack. Deals 200% Reality DMG.

**Pressurized Saliva · Rank 2**: 1-target attack. Deals 250% Reality DMG.

**Spray Radius · Rank 1**: Mass attack. Deals 150% Reality DMG to 2 enemies; if a target is holding \[Fracture II\], casts a rank 1 \[Pressurized Saliva\] as a follow-up attack on the main target.

**Spray Radius · Rank 2**: Mass attack. Deals 200% Reality DMG to 2 enemies; if a target is holding \[Fracture II\], casts a rank 1 \[Pressurized Saliva\] as a follow-up attack on the main target.

### Ultimate

**Fatal Spit**: Self channel. Enters the \[Analyzed Destruction\] status for 2 rounds: when the channel ends, deals 300% Reality DMG to all enemies and inflicts \[Fracture II\] on the targets for 2 rounds.

## Skill set 5

Issue 13 EX-3 · Battle 2 · Lucidscape

### Passive

**Precise Vision**: When attacking a target that's with the \[Fracture II\] status, on the next round, all \[Neg Status\] the target receives are extended by +1 round.

### Incantation

**Pressurized Saliva · Rank 1**: 1-target attack. Deals 200% Reality DMG.

**Pressurized Saliva · Rank 2**: 1-target attack. Deals 250% Reality DMG.

**Spray Radius · Rank 1**: Mass attack. Deals 150% Reality DMG to 2 enemies; if a target is holding \[Fracture II\], casts a rank 1 \[Pressurized Saliva\] as a follow-up attack on the main target.

**Spray Radius · Rank 2**: Mass attack. Deals 200% Reality DMG to 2 enemies; if a target is holding \[Fracture II\], casts a rank 1 \[Pressurized Saliva\] as a follow-up attack on the main target.

### Ultimate

**Fatal Spit**: Self channel. Enters the \[Analyzed Destruction\] status for 2 rounds: when the channel ends, deals 300% Reality DMG to all enemies and inflicts \[Fracture II\] on the targets for 2 rounds.

## Statuses

- **Fracture II**: When being attacked, take an additional (the user's ATK x50%) Genesis DMG.
- **Pressurized Saliva**: 1-target attack. Deals Reality DMG.
- **Analyzed Destruction**: Channels for 2 rounds; when the channel ends, deals 300% Reality DMG to all enemies and inflicts \[Fracture II\] on the targets for 2 rounds.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Tripodero | 特里波德罗 | 特里波德羅 | トリポデロ | 트라이포데로 |
