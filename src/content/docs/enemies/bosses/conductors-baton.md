---
title: "Conductor's Baton"
description: "Conductor's Baton is a Plant boss that deals Mental DMG, met in Limbo."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "樂章指揮杖"
  - "乐章指挥杖"
  - "楽章の指揮棒"
  - "악장 지휘봉"
sources:
  - title: "re1999-data, mainland client 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, mainland client 113.0.1422: CharacterDataConfig.lua (the HP of an enemy)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data, mainland client 113.0.1422: WeekwalkElementInfoMO.lua (Limbo)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk/model/WeekwalkElementInfoMO.lua
  - title: "re1999-data-global, global client 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.json and the text in each language"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| Field | Value |
| --- | --- |
| Afflatus | Plant |
| Damage | Mental |
| Met in | [Limbo](/enemies/limbo/) |

## Stages

| Stage | Mode | Level | HP |
| --- | --- | --- | --- |
| Issue 60 EX-6 · Battle 2 | Limbo | Insight III Level 20 | 98,379 |

## Description

> A weapon in the hands of an eavesdropper, apparently a conductor's baton. Conducting is a subtle discipline, and this eavesdropper lurking in the shadows has yet to master the delicate art of "pianissimo."

## Skills

### Passive

**Harmonized Melodies**: After actively casting an attack-type incantation, gain 1 stack of \[Symphonic Unity\] for self.

### Incantation

**Cadence Guide · Rank 1**: Mass attack. Deals 150% Mental DMG to 2 enemies; if this unit has at least 2 stacks of \[Symphonic Unity\], consumes 2 stacks of \[Symphonic Unity\] and deals an additional (own ATK x50%) Genesis DMG.

## Statuses

- **Symphonic Unity**: Gain ATK +2% and DEF +2% for self (stacks up to 10 times).

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Conductor's Baton | 乐章指挥杖 | 樂章指揮杖 | 楽章の指揮棒 | 악장 지휘봉 |
