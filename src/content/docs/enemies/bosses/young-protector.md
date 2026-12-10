---
title: "Young Protector"
description: "Young Protector is a Star boss that deals Reality DMG, met in Limbo."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "年幼的保護者"
  - "年幼的保护者"
  - "幼い守護者"
  - "어린 보호자"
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
| Afflatus | Star |
| Damage | Reality |
| Met in | [Limbo](/enemies/limbo/) |

## Stages

| Stage | Mode | Level | HP |
| --- | --- | --- | --- |
| Issue 25 EX-4 · Battle 2 | Limbo | Insight III Level 1 | 59,574 |
| Issue 26 EX-4 · Battle 2 | Limbo | Insight III Level 1 | 59,574 |

## Description

> The experience passed down generation by generation will teach her to put on the cloak and grab the axe.

## Skills

### Passive

**Hunter Instinct**: After entering battle and for every 3 rounds afterwards, loads 1 \[Silver Bullet\].

**Hunter Instinct Ⅱ**: ATK +5% when entering battle.

### Incantation

**A Silver Bullet · Rank 1**: Mass attack. Deals 120% Reality DMG to 2 enemies. If the target's HP is above 50%, this attack also deals 50% more Reality DMG.

**A Silver Bullet · Rank 2**: Mass attack. Deals 180% Reality DMG to 2 enemies. If the target's HP is above 50%, this attack also deals 75% more Reality DMG.

**A Dance · Rank 1**: Mass attack. Deals 120% Reality DMG to 2 enemies. If the target's HP is below 50%, this attack also deals 50% more Reality DMG.

**A Dance · Rank 2**: Mass attack. Deals 180% Reality DMG to 2 enemies. If the target's HP is below 50%, this attack also deals 75% more Reality DMG.

### Ultimate

**More Deadly than the Big Bad Wolves**: 1-target attack. Deals 450% Reality DMG. HP +(this attack's DMG ×50%).

## Statuses

- **Silver Bullet**: After attacking, reduces the primary target’s Reality DEF by 20% (reduced by 1 stack on trigger).

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Young Protector | 年幼的保护者 | 年幼的保護者 | 幼い守護者 | 어린 보호자 |
