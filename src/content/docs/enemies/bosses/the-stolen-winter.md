---
title: "The Stolen Winter"
description: "The Stolen Winter is a Beast boss that deals Reality DMG, met in 12TH."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "The skills of The Stolen Winter differ from stage to stage."
lastVerified: 2026-12-09
aliases:
  - "隆冬的盜作"
  - "隆冬的盗作"
  - "厳冬の盗作"
  - "혹한을 훔친 자"
sources:
  - title: "re1999-data, mainland client 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, mainland client 113.0.1422: CharacterDataConfig.lua (the HP of an enemy)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data-global, global client 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json and the text in each language"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
  - title: "Reverse: 1999 Story Compendium, commit 32bb097: the order of the main-story stages (stage codes)"
    url: https://github.com/VioletWilde/Reverse1999-Story-Compendium/tree/32bb0978c14b933df871cfc60f745fd2b5af9d6c
---
| Field | Value |
| --- | --- |
| Afflatus | Beast |
| Damage | Reality |
| Met in | [12TH The Campaign's Tale](/enemies/12th/) |

## Stages

| Stage | Mode | Level | HP | Skill set |
| --- | --- | --- | --- | --- |
| 12TH-22 | Story Mode | Insight III Level 60 | 84,600 | 1 |
| 12TH-22 | Hard Mode | Insight III Level 60 | 84,600 | 2 |

## Description

> Once the fool who blocked the road with mockery, the war captive who built cages from profit.
>
> Now, he finally grasps the true answer. He denounces his arrogance and curses his past dullness. He steals the endless winter and offers the shivering thrill and eternally barren earth to the Mother of Resurrection.

## Skill set 1

12TH-22 · Story Mode

### Passive

**Military Response**: When entering battle, establish a \[Battlefront\] progress bar. If \[Battlefront\] progress is completed, the battle ends in defeat.

**Comprehensive Strategy**: At the start of the round, if HP is at 75%, 50%, or 25%, summon 1 "Tachanka." When HP reaches 0, enter Phase 2.

### Incantation

**Ode · Rank 1**: Self channel. Enters the \[Explosions Unending\] status for 3 rounds.

### Ultimate

**Scorched Earth Strategist**: Mass attack. Deals 400% Reality DMG to all enemies. Increases \[Battlefront\] progress by 20%. Gains 3 stacks of \[Sturdiness\].

## Skill set 2

12TH-22 · Hard Mode

### Passive

**Military Response**: When entering battle, establish a \[Battlefront\] progress bar. If \[Battlefront\] progress is completed, the battle ends in defeat.

**Comprehensive Strategy**: At the start of the round, if HP is at 75%, 50%, or 25%, summon 1 "Tachanka." When HP reaches 0, enter Phase 2.

### Incantation

**Ode · Rank 1**: Self channel. Enters the \[Explosions Unending\] status for 3 rounds.

### Ultimate

**Scorched Earth Strategist**: Mass attack. Deals 400% Reality DMG to all enemies. Increases \[Battlefront\] progress by 20%. Gains 3 stacks of \[Sturdiness\].

## Statuses

- **Battlefront**: Krutov's army increases Battlefront progress. When the progress bar is full, the battle ends in defeat.
- **Explosions Unending**: Mass attack. Deals 200% Reality DMG to all enemies. Increases in power with each cast. The third time this is cast, additionally inflicts \[Daze\] for 1 round.
- **Sturdiness**: When attacked, DMG Taken Reduction +25% (-1 stack after trigger).
- **Daze**: Cannot act.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| The Stolen Winter | 隆冬的盗作 | 隆冬的盜作 | 厳冬の盗作 | 혹한을 훔친 자 |
