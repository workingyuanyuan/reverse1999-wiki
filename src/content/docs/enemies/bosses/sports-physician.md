---
title: "Sports Physician"
description: "Sports Physician is a Spirit boss that deals Mental DMG, met in Limbo."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "場邊急救員"
  - "场边急救员"
  - "会場の救急隊員"
  - "장외 구급대원"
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
| Afflatus | Spirit |
| Damage | Mental |
| Met in | [Limbo](/enemies/limbo/) |

## Stages

| Stage | Mode | Level | HP |
| --- | --- | --- | --- |
| Issue 56 EX-7 · Battle 1 | Limbo | Insight III Level 45 | 381,194 |

## Description

> A medical professional providing on-the-spot care for athletes.
>
> With the rules of the games growing increasingly convoluted, the steady stream of patients barely gives him the chance to burn off all his energy.

## Skills

### Passive

**Emergency Treatments**: After an enemy takes an action, if an ally's HP is below 40%, Sports Physician casts the incantation \[Alchemy Ware\] once, triggers up to once per round.

**Bell of the Forest**: If own HP is below 50%, gain Healing Done +100%; after healing, grant \[Empower Incantation I\] to the target for 2 rounds.

**Restless Moxie**: Moxie required to gain Ultimates -2.

### Incantation

**Inherent Habit · Rank 1**: 1-target attack. Deals 150% Mental DMG. Inflicts DMG Taken +20% for 1 round on the target hit.

**Inherent Habit · Rank 2**: 1-target attack. Deals 250% Mental DMG. Inflicts DMG Taken +20% for 1 round on the target hit.

**Alchemy Ware · Rank 1**: Mass healing. Grants HP +(the caster's ATK x80%) and 1 stack of \[Sturdiness\] to all allies.

**Alchemy Ware · Rank 2**: Mass healing. Grants HP +(the caster's ATK x120%) and 1 stack of \[Sturdiness\] to all allies.

### Ultimate

**26 Secondary Reactions**: 1-target attack. Deals 450% Mental DMG. Inflicts \[Daze\] for 1 round on the target hit. After attacking, grant Moxie +1 to self.

## Statuses

- **Empower Incantation I**: At the start of the round, a random incantation gains rank +1.
- **Sturdiness**: When attacked, DMG Taken Reduction +25% (-1 stack after trigger).
- **Daze**: Cannot act.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Sports Physician | 场边急救员 | 場邊急救員 | 会場の救急隊員 | 장외 구급대원 |
