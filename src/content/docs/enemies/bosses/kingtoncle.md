---
title: "Kingtoncle"
description: "Kingtoncle is a Spirit boss that deals Mental DMG, met in The Poussiere."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "紙箱之主"
  - "纸箱之主"
  - "ロード・紙箱カーバンクル"
  - "종이상자의 왕"
sources:
  - title: "re1999-data, mainland client 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, mainland client 113.0.1422: CharacterDataConfig.lua (the HP of an enemy)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data-global, global client 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json and the text in each language"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| Field | Value |
| --- | --- |
| Afflatus | Spirit |
| Damage | Mental |
| Met in | [The Poussiere](/enemies/resource-stages/) |

## Stages

| Stage | Mode | Level | HP |
| --- | --- | --- | --- |
| LP-05 | The Poussiere | Insight I Level 40 | 7,724 |
| LP-06 | The Poussiere | Insight II Level 10 | 9,370 |

## Description

> A master of the critters devouring the Dust. It is so big that the carton cannot contain it. It still enjoys the feeling of being embraced though.

## Skills

### Passive

**Dustseeker Smell**: Attacks against enemies with HP below 30% enjoy DMG Dealt +15%.

### Incantation

**Playful Mindset · Rank 1**: 1-target attack. Deals 150% Mental DMG. HP +(the caster's ATK ×40%) for the ally with the lowest HP.

**Playful Mindset · Rank 2**: 1-target attack. Deals 225% Mental DMG. HP +(the caster's ATK ×60%) for the ally with the lowest HP.

**Golden Atmosphere · Rank 1**: Mass attack. Deals 150% Mental DMG to 2 enemies.

**Golden Atmosphere · Rank 2**: Mass attack. Deals 150% Mental DMG to 2 enemies. Inflicts Moxie -1 on the targets hit.

### Ultimate

**Property and Expression**: Mass attack. Deals 300% Mental DMG to all enemies. After attacking, inflicts 1 stack of \[Weakness\] on the targets.

## Statuses

- **Weakness**: DMG Bonus -25% when attacking (reduced by 1 stack on trigger).

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Kingtoncle | 纸箱之主 | 紙箱之主 | ロード・紙箱カーバンクル | 종이상자의 왕 |
