---
title: "Shielded Security"
description: "Shielded Security is a Mineral boss that deals Reality DMG, met in Lucidscape."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "防暴員警"
  - "防暴警察"
  - "機動警察"
  - "진압 경찰"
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
| Damage | Reality |
| Met in | [Lucidscape](/enemies/lucidscape/) |

## Stages

| Stage | Mode | Level | HP |
| --- | --- | --- | --- |
| Issue 12 EX-3 · Battle 2 | Lucidscape | Insight III Level 20 | 158,062 |

## Description

> A member of the Metropolitan Police. They maintain the order for a living and work hard to support their families.
>
> Strictly following the rules and expecting for no change, using a shield against the villains is his only mercy.

## Skills

### Passive

**Regen Ⅰ**: For every Moxie owned, DMG Heal +10%.

**Roughshod Over**: When a round starts and at least 2 allies are still alive, Moxie +1 to the caster. If an ally dies, Moxie -1 for the caster.

### Incantation

**Intimidate · Rank 1**: Mass attack. Deals 150% Reality DMG to 2 enemies.

**Intimidate · Rank 2**: Mass attack. Deals 225% Reality DMG to 2 enemies.

**Commandment · Rank 1**: Mass buff. DMG Dealt +15% and DMG Taken -15% for all allies. Lasts 2 rounds.

**Commandment · Rank 2**: Mass buff. DMG Dealt +20% and DMG Taken -20% for all allies. Lasts 2 rounds.

### Ultimate

**Armed Persuasion**: Mass attack. Deals 250% Reality DMG to all enemies. The caster gains \[Taunt\] and \[Paralyze Counter\] statuses and DMG Taken -50% for 1 round.

## Statuses

- **Taunt**: Draws the enemy's attention. When taking certain attacks, becomes the priority of the attacks.
- **Paralyze Counter**: When the caster is attacked, inflicts 1 stack of \[Paralyze\] on the opponent.
- **Paralyze**: When there are 2 stacks, turns into Daze status or extends the duration of existing Daze status for 1 round.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Shielded Security | 防暴警察 | 防暴員警 | 機動警察 | 진압 경찰 |
