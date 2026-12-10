---
title: "Legers the Dead"
description: "Legers the Dead is a boss that deals Reality DMG, met in Isle of Echoes, Limbo and Lucidscape."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "The skills of Legers the Dead differ from stage to stage."
lastVerified: 2026-12-09
aliases:
  - "死人萊格斯"
  - "死人莱格斯"
  - "死者レジャース"
  - "데드맨 레거스"
sources:
  - title: "re1999-data, mainland client 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, tower_boss.json, tower_boss_episode.json, tower_boss_time.json, weekwalk.json, weekwalk_scene.json, weekwalk_ver2.json, weekwalk_ver2_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, mainland client 113.0.1422: CharacterDataConfig.lua (the HP of an enemy)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data, mainland client 113.0.1422: TowerConfig.lua (Isle of Echoes)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/tower/config/TowerConfig.lua
  - title: "re1999-data, mainland client 113.0.1422: TowerEpisodeMo.lua (Isle of Echoes)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/tower/model/TowerEpisodeMo.lua
  - title: "re1999-data, mainland client 113.0.1422: WeekwalkElementInfoMO.lua (Limbo)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk/model/WeekwalkElementInfoMO.lua
  - title: "re1999-data, mainland client 113.0.1422: WeekWalk_2HeartResultView.lua (Lucidscape)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk_2/view/WeekWalk_2HeartResultView.lua
  - title: "re1999-data-global, global client 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, tower_boss.json, tower_boss_episode.json, tower_boss_time.json, weekwalk.json, weekwalk_scene.json, weekwalk_ver2.json, weekwalk_ver2_scene.json and the text in each language"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
  - title: "Reverse: 1999 Wiki (Fandom), Legers the Dead (Enemy), revision 109489"
    url: https://reverse1999.fandom.com/wiki/Legers_the_Dead_(Enemy)?oldid=109489
---
| Field | Value |
| --- | --- |
| Afflatus | Mineral, Spirit, Plant, Star |
| Damage | Reality |
| Met in | [Isle of Echoes](/enemies/isle-of-echoes/), [Limbo](/enemies/limbo/), [Lucidscape](/enemies/lucidscape/) |

## Stages

| Stage | Mode | Afflatus | Level | HP | Skill set |
| --- | --- | --- | --- | --- | --- |
| Primitive Urge 9 | Isle of Echoes | Mineral | Insight III Level 35 | 197,910 | 1 |
| Primitive Urge 10 | Isle of Echoes | Mineral | Insight III Level 40 | 302,292 | 1 |
| Issue 51 EX-6 · Battle 1 | Limbo | Spirit | Insight III Level 20 | 110,770 | 2 |
| Issue 53 EX-6 · Battle 1 | Limbo | Plant | Insight III Level 20 | 126,594 | 3 |
| Issue 56 EX-6 · Battle 2 | Limbo | Star | Insight III Level 20 | 187,679 | 4 |
| Issue 1 EX-4 · Battle 2 | Lucidscape | Mineral | Insight III Level 45 | 514,574 | 5 |
| Issue 11 EX-4 · Battle 2 | Lucidscape | Star | Insight III Level 45 | 606,445 | 4 |

## Description

> A notorious figure in the mafia world, known for his control over San Francisco. After pulling the trigger for the first time, he felt an overwhelming rush of control and dominance. The feeling was addictive, exhilarating, and impossible to forget.

## Skill set 1

Primitive Urge 9 · Isle of Echoes, Primitive Urge 10 · Isle of Echoes

### Passive

**Terrifying Legend**: When entering battle and at the start of every 5 rounds thereafter, deploys the array \[Decree of Life and Death\] for 3 rounds. When this unit is in the \[Decree of Life and Death\] status, the first 3 times damage is taken each round are shared between all allies.

### Incantation

**Kiss of Death · Rank 1**: 1-target attack. Deals 180% Reality DMG. Inflicts \[Tracked\] for 3 rounds on the target hit.

**Kiss of Death · Rank 2**: 1-target attack. Deals 220% Reality DMG. Inflicts \[Tracked\] for 3 rounds on the target hit.

**In the Name of the Family · Rank 1**: Mass buff. Grants DMG Dealt +20% and Moxie +2 to other allies for 2 rounds.

**In the Name of the Family · Rank 2**: Mass buff. Grants DMG Dealt +30% and Moxie +2 to other allies for 2 rounds.

### Ultimate

**Power Over Life and Death**: Mass attack. Deals 150% Reality DMG to all enemies. After attacking, inflict the \[Tracked\] status on the enemy with the lowest HP for 3 rounds.

## Skill set 2

Issue 51 EX-6 · Battle 1 · Limbo

### Passive

**Ironclad Fist**: When entering battle, inflict \[Tracked\] on a random enemy for 3 rounds. For every other ally present, gain AP +1 for self and DMG Taken -30%.

### Incantation

**Kiss of Death · Rank 1**: 1-target attack. Deals 180% Reality DMG. Inflicts \[Tracked\] for 3 rounds on the target hit.

**Kiss of Death · Rank 2**: 1-target attack. Deals 220% Reality DMG. Inflicts \[Tracked\] for 3 rounds on the target hit.

**In the Name of the Family · Rank 1**: Mass buff. Grants DMG Dealt +20% and Moxie +2 to other allies for 2 rounds.

**In the Name of the Family · Rank 2**: Mass buff. Grants DMG Dealt +30% and Moxie +2 to other allies for 2 rounds.

### Ultimate

**Power Over Life and Death**: Mass attack. Deals 150% Reality DMG to all enemies. After attacking, inflict the \[Tracked\] status on the enemy with the lowest HP for 3 rounds.

## Skill set 3

Issue 53 EX-6 · Battle 1 · Limbo

### Passive

**Ironclad Fist**: When entering battle, inflict \[Tracked\] on a random enemy for 3 rounds. For every other ally present, gain AP +1 for self and DMG Taken -30%.

**Legers's Passive**: At the start of the round, for every ally present, gain AP +1.

**Legers's Passive**: For every ally present, gain DMG Taken -30%.

### Incantation

**Kiss of Death · Rank 1**: 1-target attack. Deals 180% Reality DMG. Inflicts \[Tracked\] for 3 rounds on the target hit.

**Kiss of Death · Rank 2**: 1-target attack. Deals 220% Reality DMG. Inflicts \[Tracked\] for 3 rounds on the target hit.

**In the Name of the Family · Rank 1**: Mass buff. Grants DMG Dealt +20% and Moxie +2 to other allies for 2 rounds.

**In the Name of the Family · Rank 2**: Mass buff. Grants DMG Dealt +30% and Moxie +2 to other allies for 2 rounds.

### Ultimate

**Power Over Life and Death**: Mass attack. Deals 150% Reality DMG to all enemies. After attacking, inflict the \[Tracked\] status on the enemy with the lowest HP for 3 rounds.

## Skill set 4

Issue 56 EX-6 · Battle 2 · Limbo, Issue 11 EX-4 · Battle 2 · Lucidscape

### Passive

**Ironclad Fist**: When entering battle, inflict \[Tracked\] on a random enemy for 3 rounds. For every other ally present, gain AP +1 for self and DMG Taken -30%.

### Incantation

**Kiss of Death · Rank 1**: 1-target attack. Deals 180% Reality DMG. Inflicts \[Tracked\] for 3 rounds on the target hit.

**Kiss of Death · Rank 2**: 1-target attack. Deals 220% Reality DMG. Inflicts \[Tracked\] for 3 rounds on the target hit.

**In the Name of the Family · Rank 1**: Mass buff. Grants DMG Dealt +20% and Moxie +2 to other allies for 2 rounds.

**In the Name of the Family · Rank 2**: Mass buff. Grants DMG Dealt +30% and Moxie +2 to other allies for 2 rounds.

### Ultimate

**Power Over Life and Death**: Mass attack. Deals 150% Reality DMG to all enemies. After attacking, inflict the \[Tracked\] status on the enemy with the lowest HP for 3 rounds.

## Skill set 5

Issue 1 EX-4 · Battle 2 · Lucidscape

### Passive

**Ironclad Fist**: When entering battle, inflict \[Tracked\] on a random enemy for 3 rounds. For every other ally present, gain AP +1 for self and DMG Taken -30%.

**Ethereal Dream**: At the start of the round, if in Lucid Domain, all allies gain 1 stack of \[Incorporeal\].

### Incantation

**Kiss of Death · Rank 1**: 1-target attack. Deals 180% Reality DMG. Inflicts \[Tracked\] for 3 rounds on the target hit.

**Kiss of Death · Rank 2**: 1-target attack. Deals 220% Reality DMG. Inflicts \[Tracked\] for 3 rounds on the target hit.

**In the Name of the Family · Rank 1**: Mass buff. Grants DMG Dealt +20% and Moxie +2 to other allies for 2 rounds.

**In the Name of the Family · Rank 2**: Mass buff. Grants DMG Dealt +30% and Moxie +2 to other allies for 2 rounds.

### Ultimate

**Power Over Life and Death**: Mass attack. Deals 150% Reality DMG to all enemies. After attacking, inflict the \[Tracked\] status on the enemy with the lowest HP for 3 rounds.

## Statuses

- **Decree of Life and Death**: \[Array\] effect: After an enemy takes an action, the enemy takes (Max HP x 10%) Genesis DMG.
- **Tracked**: Certain attacks will target the holder with priority.
- **Incorporeal**: Dodge 1 attack (-1 stack after trigger).
- **Array**: Battlefield effect. Continuously affects characters on the field (only one type of array can exist at a time, whether on the allied or enemy side).

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Legers the Dead | 死人莱格斯 | 死人萊格斯 | 死者レジャース | 데드맨 레거스 |
