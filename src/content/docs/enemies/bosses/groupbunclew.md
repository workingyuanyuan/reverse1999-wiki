---
title: "Groupbunclew"
description: "Groupbunclew is a Mineral boss that deals Mental DMG, met in Lucidscape."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "線團卡邦克魯群"
  - "线团卡邦克鲁群"
  - "糸玉カーバンクルの群れ"
  - "실뭉치 카벙클 무리"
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
| Afflatus | Mineral |
| Damage | Mental |
| Met in | [Lucidscape](/enemies/lucidscape/) |

## Stages

| Stage | Mode | Level | HP |
| --- | --- | --- | --- |
| Issue 1 EX-3 · Battle 2 | Lucidscape | Insight III Level 20 | 79,031 |

## Description

> A group of critters enjoying the Dust. None of them is literate, but the one holding the newspaper always looks smarter.

## Skills

### Passive

**Dustseeker Smell**: Attacks against enemies with HP below 30% enjoy DMG Dealt +15%.

### Incantation

**Jumpy Hops · Rank 1**: 1-target attack. Deals 200% Mental DMG.

**Jumpy Hops · Rank 2**: 1-target attack. Deals 250% Mental DMG. Inflicts Moxie -1 on the target hit.

**Messy Heap · Rank 1**: Mass attack. Deals 150% Mental DMG to 2 enemies.

**Messy Heap · Rank 2**: Mass attack. Deals 225% Mental DMG to 2 enemies.

### Ultimate

**Play in the Junkyard**: 1-target attack. Deals 450% Mental DMG. Inflicts the \[Silence\] status for 2 rounds on the target hit.

## Statuses

- **Silence**: Cannot cast Buff, Debuff, Heal, or Counter-type incantations.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Groupbunclew | 线团卡邦克鲁群 | 線團卡邦克魯群 | 糸玉カーバンクルの群れ | 실뭉치 카벙클 무리 |
