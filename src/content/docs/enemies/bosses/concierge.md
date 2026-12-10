---
title: "Concierge"
description: "Concierge is a boss that deals Reality DMG, met in 1ST and Lucidscape."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "The skills of Concierge differ from stage to stage."
lastVerified: 2026-12-09
aliases:
  - "迎賓士"
  - "迎宾士"
  - "コンシェルジュ"
  - "컨시어지"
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
| Afflatus | Beast, Mineral, Intellect, Star, Spirit |
| Damage | Reality |
| Met in | [1ST In Our Time](/enemies/1st/), [Lucidscape](/enemies/lucidscape/) |

## Stages

| Stage | Mode | Afflatus | Level | HP | Skill set |
| --- | --- | --- | --- | --- | --- |
| 1ST-15 | Story Mode | Beast | Lv.15 | 2,100 | 1 |
| 1ST-15 | Hard Mode | Beast | Lv.28 | 2,074 | 2 |
| Issue 1 EX-2 · Battle 1 | Lucidscape | Mineral | Insight III Level 1 | 78,248 | 3 |
| Issue 3 EX-1 · Battle 2 | Lucidscape | Intellect | Insight II Level 35 | 54,631 | 4 |
| Issue 6 EX-3 · Battle 1 | Lucidscape | Intellect | Insight III Level 20 | 156,846 | 4 |
| Issue 11 EX-1 · Battle 2 | Lucidscape | Star | Insight II Level 35 | 49,664 | 5 |
| Issue 12 EX-1 · Battle 2 | Lucidscape | Mineral | Insight II Level 35 | 55,624 | 3 |
| Issue 13 EX-2 · Battle 2 | Lucidscape | Spirit | Insight III Level 1 | 78,248 | 6 |
| Issue 16 EX-3 · Battle 1 | Lucidscape | Mineral | Insight III Level 20 | 156,846 | 3 |

## Description

> Manus Vindictae's loyal follower. He is a bodyguard, a butler and also a decent howling gentleman.

## Skill set 1

1ST-15 · Story Mode

### Passive

**Moxie Surge**: When a round ends, Moxie +1 for all allies.

### Incantation

**Rapturous Applause · Rank 1**: 1-target attack. Deals 200% Reality DMG.

**Rapturous Applause · Rank 2**: 1-target attack. Deals 250% Reality DMG. Moxie +1.

**Deep Howling · Rank 1**: Mass attack. Deals 150% Reality DMG to 2 enemies.

**Deep Howling · Rank 2**: Mass attack. Deals 225% Reality DMG to 2 enemies.

### Ultimate

**Overture: Dark Show**: Mass attack. Deals 270% Reality DMG to all enemies. If a target's HP is below 50%, deals an additional 135% Reality DMG.

## Skill set 2

1ST-15 · Hard Mode

### Passive

**Heated Drumming**: When defeated, grants Moxie +1 to the ally with the lowest Moxie.

**Moxie Surge**: When a round ends, Moxie +1 for all allies.

### Incantation

**Rapturous Applause · Rank 1**: 1-target attack. Deals 200% Reality DMG.

**Rapturous Applause · Rank 2**: 1-target attack. Deals 250% Reality DMG. Moxie +1.

**Deep Howling · Rank 1**: Mass attack. Deals 150% Reality DMG to 2 enemies.

**Deep Howling · Rank 2**: Mass attack. Deals 225% Reality DMG to 2 enemies.

### Ultimate

**Overture: Dark Show**: Mass attack. Deals 270% Reality DMG to all enemies. If a target's HP is below 50%, deals an additional 135% Reality DMG.

## Skill set 3

Issue 1 EX-2 · Battle 1 · Lucidscape, Issue 12 EX-1 · Battle 2 · Lucidscape, Issue 16 EX-3 · Battle 1 · Lucidscape

### Passive

**Heated Drumming**: When defeated, grants Moxie +1 to the ally with the lowest Moxie.

### Incantation

**Rapturous Applause · Rank 1**: 1-target attack. Deals 200% Reality DMG.

**Rapturous Applause · Rank 2**: 1-target attack. Deals 250% Reality DMG. Moxie +1.

**Deep Howling · Rank 1**: Mass attack. Deals 150% Reality DMG to 2 enemies.

**Deep Howling · Rank 2**: Mass attack. Deals 225% Reality DMG to 2 enemies.

### Ultimate

**Overture: Dark Show**: Mass attack. Deals 270% Reality DMG to all enemies. If a target's HP is below 50%, deals an additional 135% Reality DMG.

## Skill set 4

Issue 3 EX-1 · Battle 2 · Lucidscape, Issue 6 EX-3 · Battle 1 · Lucidscape

### Passive

**Heated Drumming**: When defeated, grants Moxie +1 to the ally with the lowest Moxie.

### Incantation

**Rapturous Applause · Rank 1**: 1-target attack. Deals 200% Reality DMG.

**Rapturous Applause · Rank 2**: 1-target attack. Deals 250% Reality DMG. Moxie +1.

**Deep Howling · Rank 1**: Mass attack. Deals 150% Reality DMG to 2 enemies.

**Deep Howling · Rank 2**: Mass attack. Deals 225% Reality DMG to 2 enemies.

### Ultimate

**Overture: Dark Show**: Mass attack. Deals 270% Reality DMG to all enemies. If a target's HP is below 50%, deals an additional 135% Reality DMG.

## Skill set 5

Issue 11 EX-1 · Battle 2 · Lucidscape

### Passive

**Heated Drumming**: When defeated, grants Moxie +1 to the ally with the lowest Moxie.

### Incantation

**Rapturous Applause · Rank 1**: 1-target attack. Deals 200% Reality DMG.

**Rapturous Applause · Rank 2**: 1-target attack. Deals 250% Reality DMG. Moxie +1.

**Deep Howling · Rank 1**: Mass attack. Deals 150% Reality DMG to 2 enemies.

**Deep Howling · Rank 2**: Mass attack. Deals 225% Reality DMG to 2 enemies.

### Ultimate

**Overture: Dark Show**: Mass attack. Deals 270% Reality DMG to all enemies. If a target's HP is below 50%, deals an additional 135% Reality DMG.

## Skill set 6

Issue 13 EX-2 · Battle 2 · Lucidscape

### Passive

**Heated Drumming**: When defeated, grants Moxie +1 to the ally with the lowest Moxie.

### Incantation

**Rapturous Applause · Rank 1**: 1-target attack. Deals 200% Reality DMG.

**Rapturous Applause · Rank 2**: 1-target attack. Deals 250% Reality DMG. Moxie +1.

**Deep Howling · Rank 1**: Mass attack. Deals 150% Reality DMG to 2 enemies.

**Deep Howling · Rank 2**: Mass attack. Deals 225% Reality DMG to 2 enemies.

### Ultimate

**Overture: Dark Show**: Mass attack. Deals 270% Reality DMG to all enemies. If a target's HP is below 50%, deals an additional 135% Reality DMG.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Concierge | 迎宾士 | 迎賓士 | コンシェルジュ | 컨시어지 |
