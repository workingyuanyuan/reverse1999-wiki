---
title: "Rolling Stone"
description: "Rolling Stone is a Mineral boss that deals Mental DMG, met in Isle of Echoes."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "搖滾孤魂"
  - "摇滚孤魂"
  - "ロックンロールの魂"
  - "로큰롤 고스트"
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
| Afflatus | Mineral |
| Damage | Mental |
| Met in | [Isle of Echoes](/enemies/isle-of-echoes/) |

## Stages

| Stage | Mode | Level | HP |
| --- | --- | --- | --- |
| Star of Misfortune 8 | Isle of Echoes | Insight III Level 30 | 305,524 |

## Description

> She never fears the crashing waves. All the stars have their eyes on you, so don't be shy! Let's rock!

## Skills

### Passive

**Listen to New Stuff**: If having not actively casted an incantation for the round, enter the \[Restless Heart\] status at the end of the round.

**Rock's Not Dead**: After casting an Ultimate, recovers all companion audio.

**Trio**: At the end of the round, if HP is lower than 80%/60%/40%/20%, summons 3 companion audios consecutively (Can only trigger 1 time per phase.)

**Control Resistance**: When a round ends, if the caster is in \[Control\], the caster gains 1 stack of \[Control Resistance\].

### Incantation

**Treat for the Ears · Rank 1**: 1-target attack. Deals 200% Mental DMG.

**Treat for the Ears · Rank 2**: 1-target attack. Deals 300% Mental DMG.

**Challenge for the Eyes · Rank 1**: Mass attack. Deals 150% Mental DMG to 2 enemies.

**Challenge for the Eyes · Rank 2**: Mass attack. Deals 175% Mental DMG to 2 enemies. When this attack scores a critical hit, inflicts Moxie -1 on the targets.

### Ultimate

**Sleepless Rave**: Mass attack. Deals 300% Mental DMG to all enemies.

## Statuses

- **Restless Heart**: Critical Rate +50%. Excess Critical Rate is converted to Critical DMG. Removed after scoring a critical hit.
- **Control**: Statuses that limit characters' actions: Daze, Petrify, Nightmare, Freeze, Disarm, Silence, Seal.
- **Control Resistance**: At 4 stacks, turns into permanent Control Immunity.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Rolling Stone | 摇滚孤魂 | 搖滾孤魂 | ロックンロールの魂 | 로큰롤 고스트 |
