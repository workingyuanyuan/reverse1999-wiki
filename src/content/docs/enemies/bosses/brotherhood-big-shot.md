---
title: "Brotherhood Big Shot"
description: "Brotherhood Big Shot is a Plant boss that deals Reality DMG, met in 8TH."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "兄弟會大咖"
  - "兄弟会大腕"
  - "ブラザーズの大物"
  - "형제단 거물"
sources:
  - title: "re1999-data, mainland client 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, mainland client 113.0.1422: CharacterDataConfig.lua (the HP of an enemy)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data-global, global client 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json and the text in each language"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
  - title: "Reverse: 1999 Story Compendium, commit 32bb097: the order of the main-story stages (stage codes)"
    url: https://github.com/VioletWilde/Reverse1999-Story-Compendium/tree/32bb0978c14b933df871cfc60f745fd2b5af9d6c
---
| Field | Value |
| --- | --- |
| Afflatus | Plant |
| Damage | Reality |
| Met in | [8TH Tristes Tropiques](/enemies/8th/) |

## Stages

| Stage | Mode | Level | HP |
| --- | --- | --- | --- |
| 8TH-11 | Story Mode | Insight II Level 50 | 19,070 |
| 8TH-11 | Hard Mode | Insight III Level 30 | 21,469 |

## Description

> Enforcers of the Apostles Brotherhood, once stars of a certain fighting competition.
>
> Though they may be retired prize fighters, they have long realized that no fighting technique is as reliable as a good shotgun.

## Skills

### Passive

**Survival Reflexes**: When entering battle, enter the \[Uncanny Agility\] status for 1 round.

**Tampered Supplies**: At the start of the first round, places 12 \[Depleted Ammunition\] into the enemy's Spellbox.

### Incantation

**Combat Arts · Rank 1**: 1-target attack. Deals 150% Reality DMG. Inflicts 1 stack of \[Searing Gash\] for 2 rounds on the target hit.

**Combat Arts · Rank 2**: 1-target attack. Deals 150% Reality DMG. Inflicts 2 stacks of \[Searing Gash\] for 2 rounds on the target hit.

**Concussive Blast · Rank 1**: Mass attack. Deals 100% Reality DMG to 2 enemies. Inflicts 1 stack of \[Searing Gash\] for 2 rounds on the targets hit.

**Concussive Blast · Rank 2**: Mass attack. Deals 100% Reality DMG to 2 enemies. Inflicts 2 stacks of \[Searing Gash\] for 2 rounds on the targets hit.

### Ultimate

**Killer Performance**: 1-target attack. Deals 350% Mental DMG. Enters the \[Uncanny Agility\] status for 1 round.

## Statuses

- **Uncanny Agility**: Dodges any non-Ultimate attacks.
- **Depleted Ammunition**: An incantation with no effect (this incantation disappears after being played, but still consumes 1 AP).
- **Searing Gash**: Healing Done -10%. When attacked, take an additional (own ATK x20%) Genesis DMG.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Brotherhood Big Shot | 兄弟会大腕 | 兄弟會大咖 | ブラザーズの大物 | 형제단 거물 |
