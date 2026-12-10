---
title: "The Werewolf"
description: "The Werewolf is a Plant boss that deals Mental DMG, met in Limbo."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "狼人"
  - "人狼"
  - "늑대인간"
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
| Issue 58 EX-7 · Battle 2 | Limbo | Insight III Level 45 | 327,940 |

## Description

> A merciless, bloodthirsty monster.
>
> They tend to be humane hunters, patient blacksmiths, or friendly neighbors. On the whole, they treat others with kindness—except when there's a full moon.

## Skills

### Passive

**Continuous Action I**: AP +1.

**Wolf Alpha**: At the start of the round, all allies gain 3 stacks of \[Group Symbiosis\]. When another ally dies, Moxie +5. If no other allies are present on the field, DMG Bonus +50%.

**Wolf Pack**: When entering battle, gains 10 stacks of \[Group Symbiosis\]. When in the \[Group Symbiosis\] status, ATK +30% when attacking.

### Incantation

**Dirty Thing · Rank 1**: Mass attack. Deals 120% Mental DMG to 2 enemies. If the user's HP is above 50%, this attack deals an additional 50% Mental DMG.

**Dirty Thing · Rank 2**: Mass attack. Deals 180% Mental DMG to 2 enemies. If the user's HP is above 50%, this attack deals an additional 75% Mental DMG.

**Poor Sod · Rank 1**: Mass attack. Deals 135% Mental DMG to 2 enemies. If the user's HP is below 50%, deals an additional 40% Mental DMG.

**Poor Sod · Rank 2**: Mass attack. Deals 200% Mental DMG to 2 enemies. If the user's HP is below 50%, deals an additional 60% Mental DMG.

### Ultimate

**Nosier Than Me**: 1-target attack. Deals 500% Mental DMG. Recovers (the user's ATK x200%) HP for all allies.

## Statuses

- **Group Symbiosis**: When being attacked, the damage taken is shared among all allies; -1 stack after each damage share.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| The Werewolf | 狼人 | 狼人 | 人狼 | 늑대인간 |
