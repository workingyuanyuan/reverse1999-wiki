---
title: "Distortion of Faith Type II"
description: "Distortion of Faith Type II is a boss that deals Mental DMG, met in Mane's Bulletin."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "The skills of Distortion of Faith Type II differ from stage to stage."
lastVerified: 2026-12-09
aliases:
  - "信仰的移位·Ⅱ型"
  - "信仰の変遷・Ⅱ型"
  - "신앙의 이동·Ⅱ형"
sources:
  - title: "re1999-data, mainland client 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, activity.json, activity128_stage.json, activity128_episode.json, activity128_countboss.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, mainland client 113.0.1422: CharacterDataConfig.lua (the HP of an enemy)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data, mainland client 113.0.1422: BossRushController.lua (Mane's Bulletin)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/bossrush/controller/BossRushController.lua
  - title: "re1999-data, mainland client 113.0.1422: Activity128Config.lua (Mane's Bulletin)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/versionactivity1_4/act128/config/Activity128Config.lua
  - title: "re1999-data-global, global client 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, activity.json, activity128_stage.json, activity128_episode.json, activity128_countboss.json and the text in each language"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| Field | Value |
| --- | --- |
| Afflatus | — |
| Damage | Mental |
| Met in | [Mane's Bulletin](/enemies/manes-bulletin/) |

## Stages

| Stage | Mode | Level | HP | Skill set |
| --- | --- | --- | --- | --- |
| Distortion of Faith Type II | Mane's Bulletin | Insight III Level 60 | 200,000,000 | 1 |
| Distortion of Faith Type II | Mane's Bulletin Event Mode | Insight III Level 60 | 200,000,000 | 2 |

## Description

> A non-real entity, softer, more viscous, like the most desired refuge in your dreams. Yes, you have voiced your refusal, yet you feel fingers probing your eye sockets, brain, and bones—familiar yet entirely new.
>
> Hush, blue, a new blue, a blue dream.

## Skill set 1

Distortion of Faith Type II · Mane's Bulletin

### Passive

**Gaze Upon Me**: At the start of the round, inflicts \[Bafflement\] on a random enemy. After Afflatus Guard is broken, loses 2 HP segments; after 1 round, recovers all Afflatus Guard.

**Blind Devotion**: At the start of the round, gains 8 stacks of \[Blind Devotion\]. When abilities have been strengthened 2 times, gains 2 additional stacks of \[Blind Devotion\]. When \[Blind Devotion\] reaches 40 stacks, removes all \[Blind Devotion\] held and immediately casts \[Chaos and Turmoil\].

**Fervent Invocation**: Whenever this unit's enemies cast a debuff-type incantation, inflicts 1 stack of \[Resounding Prayer\] on this unit for 3 rounds. At the end of the round, if this unit's enemies have cast at least 5 debuff incantations this round, inflicts DMG Taken Reduction -50% on this unit for 1 round.

**Transcendence**: After actively taking an action, Observation Point +1. When Observation Points are full, cast Ultimate.

**Blessing**: Any single instance of DMG taken will not exceed 30 HP segments. After losing 20/40/100 HP segments, gains Genesis DMG Taken -30%/60%/90%, Final DMG Reduction +20%/40%/60%, and Final DMG Bonus +0%/40%/60%. For every additional 100 HP segments lost, gains Final DMG Reduction +5% and Final DMG Bonus +10% (up to 6 times). Upon losing 40/100 HP segments, abilities are strengthened 1/2 times.

**Reconstruction**: At the start of each round, if not in Afflatus Vulnerable status, gains 1 stack of \[Reconstruction · New\] and syncs with all allies. Starting from round 11, this unit additionally gains 2 stacks of \[Reconstruction · Verve\].

**Control Immunity**: Immune to \[Control\].

### Incantation

**Reverent Waves · Rank 1**: Mass attack. Deals 200% Mental DMG to 2 enemies. After attacking, gains 1 stack of \[Sturdiness\] and 1 stack of \[Rousing Morale\]. When abilities have been strengthened at least 1 time, additionally gains 1 stack of \[Sturdiness\] and 1 stack of \[Rousing Morale\].

**Fractured Paradise · Rank 1**: Mass attack. Deals 100% Mental DMG to all enemies. After attacking, inflicts 1 stack of \[Collapse\] on all targets. When abilities have been strengthened at least 1 time, inflicts 1 additional stack of \[Collapse\].

### Ultimate

**Resurrection of Fanatic Faith**: Mass attack. Deals 160% Mental DMG to all enemies. After attacking, gains \[Ascending Devotion\] for 3 rounds. \[Ascending Devotion\]: At the end of the round, for each of this unit's allies not in a \[Control\] status, gains 2 stacks of \[Blind Devotion\].

## Skill set 2

Distortion of Faith Type II · Mane's Bulletin Event Mode

### Passive

**Gaze Upon Me**: At the start of the round, inflicts \[Bafflement\] on a random enemy. After Afflatus Guard is broken, loses 2 HP segments; after 1 round, recovers all Afflatus Guard.

**Blind Devotion**: At the start of the round, gains 8 stacks of \[Blind Devotion\]. When abilities have been strengthened 2 times, gains 2 additional stacks of \[Blind Devotion\]. When \[Blind Devotion\] reaches 40 stacks, removes all \[Blind Devotion\] held and immediately casts \[Chaos and Turmoil\].

**Fervent Invocation**: Whenever this unit's enemies cast a debuff-type incantation, inflicts 1 stack of \[Resounding Prayer\] on this unit for 3 rounds. At the end of the round, if this unit's enemies have cast at least 5 debuff incantations this round, inflicts DMG Taken Reduction -50% on this unit for 1 round.

**Transcendence**: After actively taking an action, Observation Point +1. When Observation Points are full, cast Ultimate.

**Blessing**: Any single instance of DMG taken will not exceed 60 HP segments. After losing 30/60/120 HP segments, gains Genesis DMG Taken -30%/60%/96%, Final DMG Reduction +20%/40%/60%, and Final DMG Bonus +0%/40%/60%. For every additional 80 HP segments lost, gains Final DMG Reduction +5% and Final DMG Bonus +10% (up to 7 times). Upon losing 40/100 HP segments, abilities are strengthened 1/2 times.

**Reconstruction**: At the start of each round, if not in Afflatus Vulnerable status, gains 1 stack of \[Reconstruction · New\] and syncs with all allies. Starting from round 11, this unit additionally gains 2 stacks of \[Reconstruction · Verve\].

**Control Immunity**: Immune to \[Control\].

### Incantation

**Reverent Waves · Rank 1**: Mass attack. Deals 200% Mental DMG to 2 enemies. After attacking, gains 1 stack of \[Sturdiness\] and 1 stack of \[Rousing Morale\]. When abilities have been strengthened at least 1 time, additionally gains 1 stack of \[Sturdiness\] and 1 stack of \[Rousing Morale\].

**Fractured Paradise · Rank 1**: Mass attack. Deals 100% Mental DMG to all enemies. After attacking, inflicts 1 stack of \[Collapse\] on all targets. When abilities have been strengthened at least 1 time, inflicts 1 additional stack of \[Collapse\].

### Ultimate

**Resurrection of Fanatic Faith**: Mass attack. Deals 160% Mental DMG to all enemies. After attacking, gains \[Ascending Devotion\] for 3 rounds. \[Ascending Devotion\]: At the end of the round, for each of this unit's allies not in a \[Control\] status, gains 2 stacks of \[Blind Devotion\].

## Statuses

- **Bafflement**: At the start of the round, generates 1 \[Be Silent\] incantation. At the end of the round, if there are \[Be Silent\] incantations remaining in the Spelldock, randomly rewrites 2 incantations with Icebound.
- **Blind Devotion**: When this reaches 40 stacks, removes all stacks of \[Blind Devotion\] held and immediately casts \[Chaos and Turmoil\].
- **Chaos and Turmoil**: Mass attack. Deals 300% Mental DMG to all enemies; for each stack of \[Resounding Prayer\] held, -10% Mental DMG. When abilities have been strengthened 2 times, deals an additional 200% Mental DMG.
- **Resounding Prayer**: DMG Taken Reduction -2% (stackable up to 10 times). While in \[Resounding Prayer\], \[Chaos and Turmoil\]'s DMG is reduced.
- **Reconstruction · New**: Incantation Might +5%, Ultimate Might +5%, DMG Taken Reduction +5% (stackable; undispellable).
- **Reconstruction · Verve**: Incantation Might +5%, Ultimate Might +5% (stackable; undispellable).
- **Control**: Statuses that limit characters' actions: Daze, Petrify, Nightmare, Freeze, Disarm, Silence, Seal.
- **Sturdiness**: When attacked, DMG Taken Reduction +25% (-1 stack after trigger).
- **Rousing Morale**: DMG Bonus +50% when attacking (reduced by 1 stack on trigger).
- **Collapse**: Critical Rate -30%, Critical DMG -30%, DMG Taken Reduction -15% (stackable; -1 stack after being targeted by a buff incantation, -3 stacks after casting a buff incantation).
- **Ascending Devotion**: At the end of the round, for each of this unit's allies not in a \[Control\] status, gains 2 stacks of \[Blind Devotion\].
- **Be Silent**: Debuff incantation. Inflicts \[Disarm\] on a random ally for 2 rounds.
- **Disarm**: Cannot cast Attack-type incantations.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Distortion of Faith Type II | 信仰的移位·Ⅱ型 | 信仰的移位·Ⅱ型 | 信仰の変遷・Ⅱ型 | 신앙의 이동·Ⅱ형 |
