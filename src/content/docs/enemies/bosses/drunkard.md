---
title: "Drunkard"
description: "Drunkard is a boss that deals Reality DMG, met in Lucidscape."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "The skills of Drunkard differ from stage to stage."
lastVerified: 2026-12-09
aliases:
  - "醉漢"
  - "醉汉"
  - "酔っ払い"
  - "주정꾼"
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
| Afflatus | Star, Beast, Plant |
| Damage | Reality |
| Met in | [Lucidscape](/enemies/lucidscape/) |

## Stages

| Stage | Mode | Afflatus | Level | HP | Skill set |
| --- | --- | --- | --- | --- | --- |
| Issue 2 EX-1 · Battle 2 | Lucidscape | Star | Insight II Level 35 | 55,348 | 1 |
| Issue 8 EX-3 · Battle 1 | Lucidscape | Beast | Insight III Level 20 | 150,018 | 2 |
| Issue 10 EX-1 · Battle 1 | Lucidscape | Plant | Insight II Level 35 | 56,286 | 3 |
| Issue 22 EX-1 · Battle 1 | Lucidscape | Plant | Insight II Level 35 | 55,348 | 3 |

## Description

> A drunk man singing brazenly. The pitch-black and bottomless abyss ahead isn't important. What's important is that we have some good alcohol here.

## Skill set 1

Issue 2 EX-1 · Battle 2 · Lucidscape

### Passive

**Tipsy Experience**: When entering battle, enters \[Drunk\] status.

### Incantation

**Always Drunk · Rank 1**: 1-target attack. Deals 200% Reality DMG.

**Always Drunk · Rank 2**: 1-target attack. Deals 300% Reality DMG.

**Communication Breakdown · Rank 1**: Self buff. Recovers (Missing HP x30%) HP for self; gains DMG Dealt +20% for 2 rounds.

**Communication Breakdown · Rank 2**: Self buff. Recovers (Missing HP x40%) HP for self; gains DMG Dealt +30% for 2 rounds.

### Ultimate

**Keep Raving and Carry On**: Mass attack. Deals 300% Reality DMG to all enemies. Inflicts Critical Resist Rate -25% for 3 rounds on the targets hit.

## Skill set 2

Issue 8 EX-3 · Battle 1 · Lucidscape

### Passive

**Tipsy Experience**: When entering battle, enters \[Drunk\] status.

### Incantation

**Always Drunk · Rank 1**: 1-target attack. Deals 200% Reality DMG.

**Always Drunk · Rank 2**: 1-target attack. Deals 300% Reality DMG.

**Communication Breakdown · Rank 1**: Self buff. Recovers (Missing HP x30%) HP for self; gains DMG Dealt +20% for 2 rounds.

**Communication Breakdown · Rank 2**: Self buff. Recovers (Missing HP x40%) HP for self; gains DMG Dealt +30% for 2 rounds.

### Ultimate

**Keep Raving and Carry On**: Mass attack. Deals 300% Reality DMG to all enemies. Inflicts Critical Resist Rate -25% for 3 rounds on the targets hit.

## Skill set 3

Issue 10 EX-1 · Battle 1 · Lucidscape, Issue 22 EX-1 · Battle 1 · Lucidscape

### Passive

**Tipsy Experience**: When entering battle, enters \[Drunk\] status.

### Incantation

**Always Drunk · Rank 1**: 1-target attack. Deals 200% Reality DMG.

**Always Drunk · Rank 2**: 1-target attack. Deals 300% Reality DMG.

**Communication Breakdown · Rank 1**: Self buff. Recovers (Missing HP x30%) HP for self; gains DMG Dealt +20% for 2 rounds.

**Communication Breakdown · Rank 2**: Self buff. Recovers (Missing HP x40%) HP for self; gains DMG Dealt +30% for 2 rounds.

### Ultimate

**Keep Raving and Carry On**: Mass attack. Deals 300% Reality DMG to all enemies. Inflicts Critical Resist Rate -25% for 3 rounds on the targets hit.

## Statuses

- **Drunk**: Critical Rate -50%, DMG Taken Reduction +30%. Dispelled when the carrier takes more than (Max HP ×30%) DMG from one attack.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Drunkard | 醉汉 | 醉漢 | 酔っ払い | 주정꾼 |
