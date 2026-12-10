---
title: "Robot Type I"
description: "Robot Type I is a Beast boss that deals Reality DMG, met in Lucidscape."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "機器人Ⅰ型"
  - "机器人Ⅰ型"
  - "ロボットⅠ型"
  - "로봇Ⅰ형"
sources:
  - title: "re1999-data, mainland client 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk_ver2.json, weekwalk_ver2_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, mainland client 113.0.1422: CharacterDataConfig.lua (the HP of an enemy)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data, mainland client 113.0.1422: WeekWalk_2HeartResultView.lua (Lucidscape)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk_2/view/WeekWalk_2HeartResultView.lua
  - title: "re1999-data-global, global client 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk_ver2.json, weekwalk_ver2_scene.json and the text in each language"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| Field | Value |
| --- | --- |
| Afflatus | Beast |
| Damage | Reality |
| Met in | [Lucidscape](/enemies/lucidscape/) |

## Stages

| Stage | Mode | Level | HP |
| --- | --- | --- | --- |
| Issue 8 EX-3 · Battle 1 | Lucidscape | Insight III Level 20 | 250,451 |

## Description

> The security robot of the New Human Company. Its low price has won it popularity among the civilians.
>
> As the prototype of a landmark security robot, it has a monumental significance that other robots don't.

## Skills

### Passive

**Reinforced Construct I**: Reality DMG Taken -10%.

### Incantation

**Violation Warning · Rank 1**: 1-target attack. Deals 200% Reality DMG.

**Violation Warning · Rank 2**: 1-target attack. Deals 300% Reality DMG.

**Deterring · Rank 1**: Mass attack. Deals 120% Reality DMG to 2 enemies. This attack gains Penetration Rate +30%.

**Deterring · Rank 2**: Mass attack. Deals 180% Reality DMG to 2 enemies. This attack gains Penetration Rate +30%.

### Ultimate

**Suppression System α**: Mass attack. Dispels all \[Stats Up\], \[Pos Status\], and \[Counter\] statuses from all enemies and deals 300% Reality DMG to them.

## Statuses

- **Counter**: Grants continuous Counter. Effect is triggered When the caster is attacked.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Robot Type I | 机器人Ⅰ型 | 機器人Ⅰ型 | ロボットⅠ型 | 로봇Ⅰ형 |
