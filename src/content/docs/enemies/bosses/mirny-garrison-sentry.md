---
title: "Mirny Garrison Sentry"
description: "Mirny Garrison Sentry is a Plant and Spirit boss that deals Reality DMG, met in Lucidscape."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "The skills of Mirny Garrison Sentry differ from stage to stage."
lastVerified: 2026-12-09
aliases:
  - "米爾內駐軍哨兵"
  - "米尔内驻军哨兵"
  - "ミールヌイ駐屯地の見張り"
  - "미르니 주둔군 보초병"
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
| Afflatus | Plant, Spirit |
| Damage | Reality |
| Met in | [Lucidscape](/enemies/lucidscape/) |

## Stages

| Stage | Mode | Afflatus | Level | HP | Skill set |
| --- | --- | --- | --- | --- | --- |
| Issue 4 EX-4 · Battle 2 | Lucidscape | Plant | Insight III Level 45 | 235,647 | 1 |
| Issue 13 EX-4 · Battle 2 | Lucidscape | Spirit | Insight III Level 45 | 309,286 | 2 |

## Description

> A diligent sentry for the Mirny garrison.
>
> He firmly believes what he saw was, in fact, definitely not a bear.

## Skill set 1

Issue 4 EX-4 · Battle 2 · Lucidscape

### Passive

**Military Standardization**: Cannot gain Moxie.

At the start of the round or after taking an attack, gain 1 stack of \[Military Order\], stacking up to 6 times.

At the end of the round, if holding 6 stacks of \[Military Order\], consume 6 stacks to cast an Ultimate.

**Collaborative Strategy**: When casting an Ultimate, allies gain 1 stack of \[Military Order\]. When defeated, dispels all \[Stats Up\] and \[Pos Status\] from allies.

### Incantation

**Ballistics Adjustment · Rank 1**: 1-target buff. The ally with the highest ATK gains 1 stack of \[Power Burst\] and 1 stack of \[Sturdiness\].

**Ballistics Adjustment · Rank 2**: 1-target buff. The ally with the highest ATK gains 1 stack of \[Power Burst\] and 2 stacks of \[Sturdiness\].

**Piercing Projectile · Rank 1**: 1-target attack. Deals 180% Reality DMG. Inflicts Reality DEF -15% for 2 rounds on the target hit.

**Piercing Projectile · Rank 2**: 1-target attack. Deals 210% Reality DMG. Inflicts Reality DEF -15% for 2 rounds on the target hit.

### Ultimate

**Collaborative Assault**: 1-target attack. Deals 300% Reality DMG; the ally with the highest ATK gains 1 stack of \[Power Burst\].

## Skill set 2

Issue 13 EX-4 · Battle 2 · Lucidscape

### Passive

**Military Standardization**: Cannot gain Moxie.

At the start of the round or after taking an attack, gain 1 stack of \[Military Order\], stacking up to 6 times.

At the end of the round, if holding 6 stacks of \[Military Order\], consume 6 stacks to cast an Ultimate.

**Collaborative Strategy**: When casting an Ultimate, allies gain 1 stack of \[Military Order\]. When defeated, dispels all \[Stats Up\] and \[Pos Status\] from allies.

### Incantation

**Ballistics Adjustment · Rank 1**: 1-target buff. The ally with the highest ATK gains 1 stack of \[Power Burst\] and 1 stack of \[Sturdiness\].

**Ballistics Adjustment · Rank 2**: 1-target buff. The ally with the highest ATK gains 1 stack of \[Power Burst\] and 2 stacks of \[Sturdiness\].

**Piercing Projectile · Rank 1**: 1-target attack. Deals 180% Reality DMG. Inflicts Reality DEF -15% for 2 rounds on the target hit.

**Piercing Projectile · Rank 2**: 1-target attack. Deals 210% Reality DMG. Inflicts Reality DEF -15% for 2 rounds on the target hit.

### Ultimate

**Collaborative Assault**: 1-target attack. Deals 300% Reality DMG; the ally with the highest ATK gains 1 stack of \[Power Burst\].

## Statuses

- **Military Order**: Permission to use restricted weapons.
- **Power Burst**: DMG Bonus +25% when attacking (-1 stack after trigger).
- **Sturdiness**: When attacked, DMG Taken Reduction +25% (-1 stack after trigger).

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Mirny Garrison Sentry | 米尔内驻军哨兵 | 米爾內駐軍哨兵 | ミールヌイ駐屯地の見張り | 미르니 주둔군 보초병 |
