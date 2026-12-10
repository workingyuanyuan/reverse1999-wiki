---
title: "Ushuaia Gendarme"
description: "Ushuaia Gendarme is a boss that deals Reality DMG, met in Lucidscape."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "The skills of Ushuaia Gendarme differ from stage to stage."
lastVerified: 2026-12-09
aliases:
  - "烏蘇懷亞憲兵"
  - "乌斯怀亚宪兵"
  - "ウシュアイアの憲兵"
  - "우수아이아 군사경찰"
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
| Afflatus | Plant, Beast, Intellect, Star, Mineral, Spirit |
| Damage | Reality |
| Met in | [Lucidscape](/enemies/lucidscape/) |

## Stages

| Stage | Mode | Afflatus | Level | HP | Skill set |
| --- | --- | --- | --- | --- | --- |
| Issue 4 EX-3 · Battle 2 | Lucidscape | Plant | Insight III Level 20 | 158,062 | 1 |
| Issue 4 EX-3 · Battle 2 | Lucidscape | Beast | Insight III Level 20 | 148,132 | 2 |
| Issue 9 EX-4 · Battle 2 | Lucidscape | Intellect | Insight III Level 45 | 952,698 | 3 |
| Issue 10 EX-4 · Battle 2 | Lucidscape | Plant | Insight III Level 45 | 304,334 | 1 |
| Issue 10 EX-4 · Battle 2 | Lucidscape | Star | Insight III Level 45 | 608,668 | 4 |
| Issue 16 EX-4 · Battle 2 | Lucidscape | Beast | Insight III Level 45 | 952,698 | 2 |
| Issue 22 EX-3 · Battle 2 | Lucidscape | Mineral | Insight III Level 20 | 188,062 | — |
| Issue 22 EX-3 · Battle 2 | Lucidscape | Spirit | Insight III Level 20 | 308,132 | — |

## Description

> A gendarme of Ushuaia. Serious in conduct, strict in his enforcement.
>
> Having failed to become a track and field star, he ultimately chose a dull but stable job.

## Skill set 1

Issue 4 EX-3 · Battle 2 · Lucidscape, Issue 10 EX-4 · Battle 2 · Lucidscape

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

## Skill set 2

Issue 4 EX-3 · Battle 2 · Lucidscape, Issue 16 EX-4 · Battle 2 · Lucidscape

### Passive

**Alert Ⅱ**: When an ally is defeated, Moxie +2.

**Tremor Law Command**: Attacks on enemies with \[Paralyze\] or \[Daze\] statuses enjoy DMG Dealt +30%.

### Incantation

**Warning · Rank 1**: 1-target attack. Deals 200% Reality DMG.

**Warning · Rank 2**: 1-target attack. Deals 200% Reality DMG. Inflicts 1 stack of \[Paralyze\] on the target hit.

**Control and Contain · Rank 1**: 1-target attack. Deals 160% Reality DMG. If the target's current HP is below 50%, then deals 60% more Reality DMG.

**Control and Contain · Rank 2**: 1-target attack. Deals 240% Reality DMG. If the target's current HP is below 50%, then deals 90% more Reality DMG.

### Ultimate

**Armed Deterrence**: Mass attack. Deals 250% Reality DMG to all enemies. Inflicts 1 stack of \[Paralyze\] on the targets hit.

## Skill set 3

Issue 9 EX-4 · Battle 2 · Lucidscape

### Passive

**Alert Ⅱ**: When an ally is defeated, Moxie +2.

**Tremor Law Command**: Attacks on enemies with \[Paralyze\] or \[Daze\] statuses enjoy DMG Dealt +30%.

### Incantation

**Warning · Rank 1**: 1-target attack. Deals 200% Reality DMG.

**Warning · Rank 2**: 1-target attack. Deals 200% Reality DMG. Inflicts 1 stack of \[Paralyze\] on the target hit.

**Control and Contain · Rank 1**: 1-target attack. Deals 160% Reality DMG. If the target's current HP is below 50%, then deals 60% more Reality DMG.

**Control and Contain · Rank 2**: 1-target attack. Deals 240% Reality DMG. If the target's current HP is below 50%, then deals 90% more Reality DMG.

### Ultimate

**Armed Deterrence**: Mass attack. Deals 250% Reality DMG to all enemies. Inflicts 1 stack of \[Paralyze\] on the targets hit.

## Skill set 4

Issue 10 EX-4 · Battle 2 · Lucidscape

### Passive

**Alert Ⅱ**: When an ally is defeated, Moxie +2.

**Tremor Law Command**: Attacks on enemies with \[Paralyze\] or \[Daze\] statuses enjoy DMG Dealt +30%.

### Incantation

**Warning · Rank 1**: 1-target attack. Deals 200% Reality DMG.

**Warning · Rank 2**: 1-target attack. Deals 200% Reality DMG. Inflicts 1 stack of \[Paralyze\] on the target hit.

**Control and Contain · Rank 1**: 1-target attack. Deals 160% Reality DMG. If the target's current HP is below 50%, then deals 60% more Reality DMG.

**Control and Contain · Rank 2**: 1-target attack. Deals 240% Reality DMG. If the target's current HP is below 50%, then deals 90% more Reality DMG.

### Ultimate

**Armed Deterrence**: Mass attack. Deals 250% Reality DMG to all enemies. Inflicts 1 stack of \[Paralyze\] on the targets hit.

## Statuses

- **Taunt**: Draws the enemy's attention. When taking certain attacks, becomes the priority of the attacks.
- **Paralyze Counter**: When the caster is attacked, inflicts 1 stack of \[Paralyze\] on the opponent.
- **Paralyze**: When there are 2 stacks, turns into Daze status or extends the duration of existing Daze status for 1 round.
- **Daze**: Cannot act.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Ushuaia Gendarme | 乌斯怀亚宪兵 | 烏蘇懷亞憲兵 | ウシュアイアの憲兵 | 우수아이아 군사경찰 |
