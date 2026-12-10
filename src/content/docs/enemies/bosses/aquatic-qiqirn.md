---
title: "Aquatic Qiqirn"
description: "Aquatic Qiqirn is a Plant boss that deals Reality DMG, met in Limbo."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "水棲奇肯恩"
  - "水栖奇肯恩"
  - "水棲キキルン"
  - "수생 키키른"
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
| Damage | Reality |
| Met in | [Limbo](/enemies/limbo/) |

## Stages

| Stage | Mode | Level | HP |
| --- | --- | --- | --- |
| Issue 53 EX-7 · Battle 1 | Limbo | Insight III Level 45 | 294,559 |

## Description

> A canine creature that inhabits cold waters. They possess the trait of modesty, which they also bring to the land.

## Skills

### Passive

**Icefield Cover II**: When receiving a Reality DMG attack, Critical DEF +25%. When receiving a Mental DMG attack, Critical DEF -25%.

When being attacked, if the attack was not a critical hit, inflict 1 stack of \[Snowclad\] on the source of attack.

**Environmental Adaptation**: After being attacked, gain DMG Heal +10%, stacking up to 5 times. Dispel this status at the end of the round.

### Incantation

**Tail Flick · Rank 1**: 1-target attack. Deals 200% Reality DMG.

**Tail Flick · Rank 2**: 1-target attack. Deals 250% Reality DMG.

**Icebreaker Dive · Rank 1**: Mass attack. Deals 120% Reality DMG. Inflicts Critical Rate -20% for 1 attack on the targets hit.

**Icebreaker Dive · Rank 2**: Mass attack. Deals 150% Reality DMG. Inflicts Critical Rate -20% for 1 attack on the targets hit.

### Ultimate

**Fervent Pursuit**: 1-target attack. Deals 300% Reality DMG. Recovers (own Missing HP x40%) HP.

## Statuses

- **Snowclad**: Critical Resist Rate -7.5% and DMG Taken Reduction +7.5%. After 5 stacks, change to the Freeze status or extend the Freeze status for 1 round. This status is removed when casting an Ultimate.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Aquatic Qiqirn | 水栖奇肯恩 | 水棲奇肯恩 | 水棲キキルン | 수생 키키른 |
