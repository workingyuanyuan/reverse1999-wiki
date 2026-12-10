---
title: "Medicine Pocket (Boss)"
description: "Medicine Pocket (Boss) is a Mineral boss that deals Mental DMG, met in Limbo."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "兔毛手袋（首領）"
  - "兔毛手袋（首领）"
  - "メディスンポケット（ボス）"
  - "메디슨 포켓 (보스)"
  - "Medicine Pocket"
  - "兔毛手袋"
  - "メディスンポケット"
  - "메디슨 포켓"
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
| Afflatus | Mineral |
| Damage | Mental |
| Met in | [Limbo](/enemies/limbo/) |

## Stages

| Stage | Mode | Level | HP |
| --- | --- | --- | --- |
| Issue 54 EX-5 · Battle 1 | Limbo | Insight III Level 10 | 58,441 |

## Description

> Default Skin

## Skills

### Passive

**Bell of the Forest**: Right after casting an Ultimate, recovers (Medicine Pocket's ATK x80%) HP for all allies.

**Heavy Dosage**: When defeated, the attacker loses all Moxie and Eureka.

**Bell of the Forest**: After casting an Ultimate, all allies recover (Dangerous Doctor's ATK x80%) HP.

### Incantation

**Inherent Habit · Rank 1**: 1-target attack. Deals 150% Mental DMG. Inflicts DMG Taken +20% for 1 round on the target hit.

**Inherent Habit · Rank 2**: 1-target attack. Deals 250% Mental DMG. Inflicts DMG Taken +20% for 1 round on the target hit.

**Inherent Habit · Rank 3**: 1-target attack. Deals 450% Mental DMG. Inflicts DMG Taken +20% for 1 round on the target hit.

**Alchemy Ware · Rank 1**: Mass healing. Grants HP +(the caster's ATK x80%) and 1 stack of \[Sturdiness\] to all allies.

**Alchemy Ware · Rank 2**: Mass healing. Grants HP +(the caster's ATK x120%) and 1 stack of \[Sturdiness\] to all allies.

**Alchemy Ware · Rank 3**: Mass healing. Grants HP +(the caster's ATK x200%) and 1 stack of \[Sturdiness\] to all allies.

### Ultimate

**26 Secondary Reactions**: 1-target attack. Deals 450% Mental DMG. Inflicts \[Daze\] for 1 round on the target hit. After attacking, grant Moxie +1 to self.

## Statuses

- **Sturdiness**: When attacked, DMG Taken Reduction +25% (-1 stack after trigger).
- **Daze**: Cannot act.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Medicine Pocket | 兔毛手袋 | 兔毛手袋 | メディスンポケット | 메디슨 포켓 |
