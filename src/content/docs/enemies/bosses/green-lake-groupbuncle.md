---
title: "Green Lake Groupbuncle"
description: "Green Lake Groupbuncle is a Plant and Mineral boss that deals Mental DMG, met in Lucidscape."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "The skills of Green Lake Groupbuncle differ from stage to stage."
lastVerified: 2026-12-09
aliases:
  - "綠湖卡邦克魯群"
  - "绿湖卡邦克鲁群"
  - "レイクミドロカーバンクルの群れ"
  - "그린 레이크 카벙클 무리"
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
| Afflatus | Plant, Mineral |
| Damage | Mental |
| Met in | [Lucidscape](/enemies/lucidscape/) |

## Stages

| Stage | Mode | Afflatus | Level | HP | Skill set |
| --- | --- | --- | --- | --- | --- |
| Issue 2 EX-2 · Battle 2 | Lucidscape | Plant | Insight III Level 1 | 78,854 | 1 |
| Issue 18 EX-2 · Battle 1 | Lucidscape | Mineral | Insight III Level 1 | 78,854 | 2 |

## Description

> A critter colony that delights in dust.
>
> They compulsively collect branches and scrap metal.

## Skill set 1

Issue 2 EX-2 · Battle 2 · Lucidscape

### Passive

**Corrupted Gift I**: When attacking, if the target's HP is less than 30%, additionally inflicts 1 stack of \[Pollution\]. Lasts 1 round.

### Incantation

**Jumpy in the Ditch · Rank 1**: 1-target attack. Deals 200% Mental DMG.

**Jumpy in the Ditch · Rank 2**: 1-target attack. Deals 250% Mental DMG.

**Mess of a Bush · Rank 1**: Mass attack. Deals 120% Mental DMG to 2 enemies. Inflicts 1 stack of \[Pollution\] for 1 round on the targets hit.

**Mess of a Bush · Rank 2**: Mass attack. Deals 150% Mental DMG to 2 enemies. Inflicts 1 stack of \[Pollution\] for 1 round on the targets hit.

### Ultimate

**Play with Me, in the Graveyard**: 1-target attack. Deals 400% Mental DMG. Targets afflicted with \[Pollution\] take an additional 200% Mental DMG.

## Skill set 2

Issue 18 EX-2 · Battle 1 · Lucidscape

### Passive

**Corrupted Gift I**: When attacking, if the target's HP is less than 30%, additionally inflicts 1 stack of \[Pollution\]. Lasts 1 round.

### Incantation

**Jumpy in the Ditch · Rank 1**: 1-target attack. Deals 200% Mental DMG.

**Jumpy in the Ditch · Rank 2**: 1-target attack. Deals 250% Mental DMG.

**Mess of a Bush · Rank 1**: Mass attack. Deals 120% Mental DMG to 2 enemies. Inflicts 1 stack of \[Pollution\] for 1 round on the targets hit.

**Mess of a Bush · Rank 2**: Mass attack. Deals 150% Mental DMG to 2 enemies. Inflicts 1 stack of \[Pollution\] for 1 round on the targets hit.

### Ultimate

**Play with Me, in the Graveyard**: 1-target attack. Deals 400% Mental DMG. Targets afflicted with \[Pollution\] take an additional 200% Mental DMG.

## Statuses

- **Pollution**: After taking action, takes (the user's ATK x20%) Genesis DMG (stackable).

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Green Lake Groupbuncle | 绿湖卡邦克鲁群 | 綠湖卡邦克魯群 | レイクミドロカーバンクルの群れ | 그린 레이크 카벙클 무리 |
