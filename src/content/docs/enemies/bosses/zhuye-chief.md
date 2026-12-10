---
title: "Zhuye Chief"
description: "Zhuye Chief is a Star boss that deals Mental DMG, met in Isle of Echoes and Limbo."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "The skills of Zhuye Chief differ from stage to stage."
lastVerified: 2026-12-09
aliases:
  - "燭夜魁首"
  - "烛夜魁首"
  - "燭夜の頭領"
  - "촉야 대장"
sources:
  - title: "re1999-data, mainland client 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, tower_boss.json, tower_boss_episode.json, tower_boss_time.json, weekwalk.json, weekwalk_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, mainland client 113.0.1422: CharacterDataConfig.lua (the HP of an enemy)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data, mainland client 113.0.1422: TowerConfig.lua (Isle of Echoes)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/tower/config/TowerConfig.lua
  - title: "re1999-data, mainland client 113.0.1422: TowerEpisodeMo.lua (Isle of Echoes)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/tower/model/TowerEpisodeMo.lua
  - title: "re1999-data, mainland client 113.0.1422: WeekwalkElementInfoMO.lua (Limbo)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk/model/WeekwalkElementInfoMO.lua
  - title: "re1999-data-global, global client 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, tower_boss.json, tower_boss_episode.json, tower_boss_time.json, weekwalk.json, weekwalk_scene.json and the text in each language"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| Field | Value |
| --- | --- |
| Afflatus | Star |
| Damage | Mental |
| Met in | [Isle of Echoes](/enemies/isle-of-echoes/), [Limbo](/enemies/limbo/) |

## Stages

| Stage | Mode | Level | HP | Skill set |
| --- | --- | --- | --- | --- |
| Mountain Ghost 8 | Isle of Echoes | Insight III Level 30 | 185,791 | 1 |
| Issue 53 EX-6 · Battle 2 | Limbo | Insight III Level 20 | 82,421 | 2 |
| Issue 55 EX-5 · Battle 2 | Limbo | Insight III Level 10 | 52,822 | 2 |

## Description

> The tavern's nightmare, leaving no drop of liquor wherever it goes.
>
> Except for the most exquisite drinks, nothing can awaken it from its drunken stupor.

## Skill set 1

Mountain Ghost 8 · Isle of Echoes

### Passive

**Haughty Aura III**: When being attacked by a rank 1 incantation, gain Moxie +5 for self and enter the \[Moxie Guard\] for 2 rounds.

**Immense Force**: After taking an action, gain 3 stacks of \[Intensifying Buildup\]; when reaching 9 stacks, gain \[Explosive Outburst\]; after being attacked by a rank 2/3 incantation, lose 2/3 stacks of \[Intensifying Buildup\]; if no action was taken for the round, lose all stacks of \[Intensifying Buildup\].

### Incantation

**Flapping Wings · Rank 1**: Mass attack. Deals 120% Mental DMG to 2 enemies. Mental DMG +30% if a target is in \[Poison\] status.

**Flapping Wings · Rank 2**: Mass attack. Deals 140% Mental DMG to 2 enemies. Mental DMG +30% if a target is in \[Poison\] status.

**A Long Cry · Rank 1**: Mass attack. Deals 120% Mental DMG to 2 enemies. Casts rank 1 Flapping Wings as the follow-up attack if a target is in \[Poison\] status.

**A Long Cry · Rank 2**: Mass attack. Deals 140% Mental DMG to 2 enemies. Casts rank 1 Flapping Wings as the follow-up attack if a target is in \[Poison\] status.

### Ultimate

**Dancing Feathers**: Mass attack. Deals 300% Mental DMG to all enemies, and afterward immediately resolves all units' \[Poison\] statuses.

## Skill set 2

Issue 53 EX-6 · Battle 2 · Limbo, Issue 55 EX-5 · Battle 2 · Limbo

### Incantation

**Flapping Wings · Rank 1**: Mass attack. Deals 120% Mental DMG to 2 enemies. Mental DMG +30% if a target is in \[Poison\] status.

**Flapping Wings · Rank 2**: Mass attack. Deals 140% Mental DMG to 2 enemies. Mental DMG +30% if a target is in \[Poison\] status.

**A Long Cry · Rank 1**: Mass attack. Deals 120% Mental DMG to 2 enemies. Casts rank 1 Flapping Wings as the follow-up attack if a target is in \[Poison\] status.

**A Long Cry · Rank 2**: Mass attack. Deals 140% Mental DMG to 2 enemies. Casts rank 1 Flapping Wings as the follow-up attack if a target is in \[Poison\] status.

### Ultimate

**Dancing Feathers**: Mass attack. Deals 300% Mental DMG to all enemies, and afterward immediately resolves all units' \[Poison\] statuses.

## Statuses

- **Moxie Guard**: Gains immunity to Moxie reduction.
- **Intensifying Buildup**: When reaching 9 stacks, converts to \[Explosive Outburst\], greatly boosting damage output.
- **Explosive Outburst**: Penetration Rate +50% and Critical Rate +50%. Immune to \[Control\] (undispellable).
- **Poison**: At the end of the round, takes Genesis DMG based on the user's ATK (stackable).
- **Control**: Statuses that limit characters' actions: Daze, Petrify, Nightmare, Freeze, Disarm, Silence, Seal.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Zhuye Chief | 烛夜魁首 | 燭夜魁首 | 燭夜の頭領 | 촉야 대장 |
