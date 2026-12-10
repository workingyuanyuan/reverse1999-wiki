---
title: "Phantom Etiquette"
description: "Phantom Etiquette is a Spirit boss that deals Mental DMG, met in 4TH."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "The skills of Phantom Etiquette differ from stage to stage."
lastVerified: 2026-12-09
aliases:
  - "濁導從者"
  - "浊导从者"
  - "ファントムエチケット"
  - "사악한 전도사"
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
| Afflatus | Spirit |
| Damage | Mental |
| Met in | [4TH El Oro de los Tigres](/enemies/4th/) |

## Stages

| Stage | Mode | Level | HP | Skill set |
| --- | --- | --- | --- | --- |
| 4TH-13 | Story Mode | Insight II Level 5 | 11,931 | 1 |
| 4TH-13 | Hard Mode | Insight II Level 35 | 16,885 | 2 |

## Description

> An illusion of a Manus believer. The Guiding One's clone or shard. Her most loyal puppet who lives and dies for her.

## Skill set 1

4TH-13 · Story Mode

### Passive

**Search the Past**: When the user is attacked, if the user's HP is below 50%, then steals every Moxie from the attacker (triggers only 1 time).

**Ritual Ripples Ⅰ**: After the caster casts an Ultimate, inflicts 1 stack of \[Rousing Morale\] on the caster.

**Continuous Action I**: AP +1.

**Control Resistance**: When a round ends, if the caster is in \[Control\], the caster gains 1 stack of \[Control Resistance\].

### Incantation

**Reduced to Nothing · Rank 1**: Mass attack. Deals 135% Mental DMG to 2 enemies. If the user's HP is below 50%, deals an additional 40% Mental DMG.

**Blooming Phantasia · Rank 1**: Mass attack. Deals 150% Mental DMG to 2 enemies.

### Ultimate

**Irrational Creation**: Mass attack. Deals 275% Mental DMG to all enemies. Recovers (this attack's DMG Dealt x40%) HP.

## Skill set 2

4TH-13 · Hard Mode

### Passive

**Search the Past**: When the user is attacked, if the user's HP is below 50%, then steals every Moxie from the attacker (triggers only 1 time).

**Ritual Ripples Ⅰ**: After the caster casts an Ultimate, inflicts 1 stack of \[Rousing Morale\] on the caster.

**Continuous Action II**: AP +2

**Control Resistance**: When a round ends, if the caster is in \[Control\], the caster gains 1 stack of \[Control Resistance\].

### Incantation

**Reduced to Nothing · Rank 1**: Mass attack. Deals 135% Mental DMG to 2 enemies. If the user's HP is below 50%, deals an additional 40% Mental DMG.

**Blooming Phantasia · Rank 1**: Mass attack. Deals 150% Mental DMG to 2 enemies.

### Ultimate

**Irrational Creation**: Mass attack. Deals 275% Mental DMG to all enemies. Recovers (this attack's DMG Dealt x40%) HP.

## Statuses

- **Rousing Morale**: DMG Bonus +50% when attacking (reduced by 1 stack on trigger).
- **Control**: Statuses that limit characters' actions: Daze, Petrify, Nightmare, Freeze, Disarm, Silence, Seal.
- **Control Resistance**: At 4 stacks, turns into permanent Control Immunity.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Phantom Etiquette | 浊导从者 | 濁導從者 | ファントムエチケット | 사악한 전도사 |
