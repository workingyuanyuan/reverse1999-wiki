---
title: "Spring · Mavka"
description: "Spring · Mavka is a Plant boss that deals Reality DMG, met in Isle of Echoes."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "春·露薩爾姬"
  - "春·露萨尔姬"
  - "マフカ・春"
  - "봄·루살키"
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
| Afflatus | Plant |
| Damage | Reality |
| Met in | [Isle of Echoes](/enemies/isle-of-echoes/) |

## Stages

| Stage | Mode | Level | HP |
| --- | --- | --- | --- |
| Primitive Urge SP-1 | Isle of Echoes | Insight III Level 50 | 313,146 |

## Description

> Plant Afflatus critter. By the time people take notice of the odd floral scent, it will be far, far too late.

## Skills

### Passive

**Four Seasons**: When entering battle, deploys the array \[Four Seasons\] for 4 rounds; at the start of every 5 rounds, if not in the \[Four Seasons\] array, redeploys \[Four Seasons\] for 4 rounds.

**Spring's Bloom**: After attacking, inflicts 1 instance of \[Poison\] on the target for 3 rounds: at the end of the round, takes (the user's ATK x30%) Genesis DMG; if in the \[Four Seasons\] array, inflicts 1 additional instance of \[Poison\].

### Incantation

**Misery: Plant · Rank 1**: Mass attack. Deals 120% Reality DMG to 2 enemies. If the target is afflicted with a \[Stats Down\], \[Neg Status\], or \[Control\] effect, this attack gains Penetration Rate +40%.

**Censure: Plant · Rank 1**: Mass attack. Deals 80% Reality DMG to 2 enemies. Inflicts \[Poison\] for 2 rounds on the targets hit: at the end of the round, deals (the user's ATK x30%) Genesis DMG to the target.

### Ultimate

**Deprived of Dance: Plant**: Mass attack. Deals 350% Reality DMG to all enemies. Immediately resolves existing \[Poison\] statuses on the targets hit.

## Statuses

- **Four Seasons**: Array: DMG Heal +20%, ATK +10%, Penetration Rate +20%, Critical DMG +30%. At the end of the round, gain 1 stack of \[Cycle of Seasons\]. At the start of the round, if holding 4 stacks of \[Cycle of Seasons\], consume all of those stacks and immediately cast an ultimate.
- **Poison**: At the end of the round, takes Genesis DMG based on the user's ATK (stackable).
- **Control**: Statuses that limit characters' actions: Daze, Petrify, Nightmare, Freeze, Disarm, Silence, Seal.
- **Cycle of Seasons**: After reaching 4 stacks, automatically casts an ultimate at the start of the round.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Spring · Mavka | 春·露萨尔姬 | 春·露薩爾姬 | マフカ・春 | 봄·루살키 |
