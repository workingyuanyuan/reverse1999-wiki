---
title: "Snowhill Lordbuncle"
description: "Snowhill Lordbuncle is a boss that deals Mental DMG, met in Limbo."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "The skills of Snowhill Lordbuncle differ from stage to stage."
lastVerified: 2026-12-09
aliases:
  - "雪山卡邦克魯之主"
  - "雪山卡邦克鲁之主"
  - "雪山のロード・カーバンクル"
  - "설산 카벙클의 왕"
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
| Afflatus | Beast, Plant, Mineral |
| Damage | Mental |
| Met in | [Limbo](/enemies/limbo/) |

## Stages

| Stage | Mode | Afflatus | Level | HP | Skill set |
| --- | --- | --- | --- | --- | --- |
| Issue 49 EX-7 · Battle 1 | Limbo | Beast | Insight III Level 45 | 441,063 | 1 |
| Issue 57 EX-7 · Battle 1 | Limbo | Plant | Insight III Level 45 | 441,063 | 2 |
| Issue 63 EX-7 · Battle 1 | Limbo | Mineral | Insight III Level 45 | 501,063 | — |

## Description

> The lord of the Critters who loves the cold.
>
> He's keen on making patterns in meadows and snowfields with his wheels—for this, he has collected dozens of kinds of "brushes."

## Skill set 1

Issue 49 EX-7 · Battle 1 · Limbo

### Passive

**Insulating Fluff**: When entering battle, gains 15 stacks of \[Insulating Fluff\]. After losing all stacks of Insulating Fluff, gains \[Polar Chill\] for 2 rounds. When \[Polar Chill\] ends, gains 15 stacks of \[Insulating Fluff\].

**Frosty Embrace**: When entering battle and at the end of the round, gain 1 stack of \[Cold Current\].

**Continuous Action I**: AP +1.

### Incantation

**Playful Mindset · Rank 1**: 1-target attack. Deals 250% Mental DMG.

**Golden Atmosphere · Rank 1**: Mass attack. Deals 180% Mental DMG to 2 enemies.

### Ultimate

**Property and Expression**: Mass attack. Deals 300% Mental DMG to all enemies, and inflicts \[Freeze\] on the main target for 1 round.

## Skill set 2

Issue 57 EX-7 · Battle 1 · Limbo

### Passive

**Insulating Fluff**: When entering battle, gains 15 stacks of \[Insulating Fluff\]. After losing all stacks of Insulating Fluff, gains \[Polar Chill\] for 2 rounds. When \[Polar Chill\] ends, gains 15 stacks of \[Insulating Fluff\].

**Frosty Embrace**: When entering battle and at the end of the round, gain 1 stack of \[Cold Current\].

**Continuous Action I**: AP +1.

### Incantation

**Playful Mindset · Rank 1**: 1-target attack. Deals 250% Mental DMG.

**Golden Atmosphere · Rank 1**: Mass attack. Deals 180% Mental DMG to 2 enemies.

### Ultimate

**Property and Expression**: Mass attack. Deals 300% Mental DMG to all enemies, and inflicts \[Freeze\] on the main target for 1 round.

## Statuses

- **Insulating Fluff**: Immune to \[Freeze\]. When being attacked, DMG Taken Reduction +80% (-1 stack after trigger, undispellable).
- **Polar Chill**: Cannot act. Critical Resist Rate -30%, DMG Taken Reduction -30%.
- **Cold Current**: After attacking, inflicts 1 stack of \[Cold\] on the main target.
- **Freeze**: Cannot act. Dispels the effect after taking Mental DMG attack.
- **Cold**: When there are 2 stacks, turns into Freeze status or extends the duration of existing Freeze status for 1 round.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Snowhill Lordbuncle | 雪山卡邦克鲁之主 | 雪山卡邦克魯之主 | 雪山のロード・カーバンクル | 설산 카벙클의 왕 |
