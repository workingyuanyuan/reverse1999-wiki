---
title: "Summer · Mavka"
description: "Summer · Mavka is a Beast boss that deals Reality DMG, met in Isle of Echoes."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "夏·露薩爾姬"
  - "夏·露萨尔姬"
  - "マフカ・夏"
  - "여름·루살키"
sources:
  - title: "re1999-data, mainland client 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, tower_boss.json, tower_boss_episode.json, tower_boss_time.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, mainland client 113.0.1422: CharacterDataConfig.lua (the HP of an enemy)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data, mainland client 113.0.1422: TowerConfig.lua (Isle of Echoes)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/tower/config/TowerConfig.lua
  - title: "re1999-data, mainland client 113.0.1422: TowerEpisodeMo.lua (Isle of Echoes)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/tower/model/TowerEpisodeMo.lua
  - title: "re1999-data-global, global client 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, tower_boss.json, tower_boss_episode.json, tower_boss_time.json and the text in each language"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| Field | Value |
| --- | --- |
| Afflatus | Beast |
| Damage | Reality |
| Met in | [Isle of Echoes](/enemies/isle-of-echoes/) |

## Stages

| Stage | Mode | Level | HP |
| --- | --- | --- | --- |
| Primitive Urge SP-1 | Isle of Echoes | Insight III Level 50 | 313,146 |

## Description

> Beast Afflatus critter. She will embrace every child she acknowledges, including you and me.

## Skills

### Passive

**Four Seasons**: When entering battle, deploys the array \[Four Seasons\] for 4 rounds; at the start of every 5 rounds, if not in the \[Four Seasons\] array, redeploys \[Four Seasons\] for 4 rounds.

**Summer's Flourish**: At the end of the round, all allies gain Moxie +1; if in the \[Four Seasons\] array, gain an additional Moxie +1.

### Incantation

**Misery: Beast · Rank 1**: Mass attack. Deals 120% Reality DMG to 2 enemies. This attack gains Leech Rate +20%.

**Censure: Beast · Rank 1**: Mass attack. Deals 150% Reality DMG to 2 enemies.

### Ultimate

**Deprived of Dance: Beast**: Mass attack. Deals 250% Reality DMG to all enemies. Steals 1 Moxie from the targets hit.

## Statuses

- **Four Seasons**: Array: DMG Heal +20%, ATK +10%, Penetration Rate +20%, Critical DMG +30%. At the end of the round, gain 1 stack of \[Cycle of Seasons\]. At the start of the round, if holding 4 stacks of \[Cycle of Seasons\], consume all of those stacks and immediately cast an ultimate.
- **Cycle of Seasons**: After reaching 4 stacks, automatically casts an ultimate at the start of the round.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Summer · Mavka | 夏·露萨尔姬 | 夏·露薩爾姬 | マフカ・夏 | 여름·루살키 |
