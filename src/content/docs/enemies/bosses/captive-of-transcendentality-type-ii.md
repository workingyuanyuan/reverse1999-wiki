---
title: "Captive of Transcendentality Type II"
description: "Captive of Transcendentality Type II is a boss that deals Mental DMG, met in Mane's Bulletin."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "The skills of Captive of Transcendentality Type II differ from stage to stage."
lastVerified: 2026-12-09
aliases:
  - "超限的囚徒·Ⅱ型"
  - "超越の囚人・Ⅱ型"
  - "한계 초월의 죄수·Ⅱ형"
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
| Captive of Transcendentality Type II | Mane's Bulletin | Insight III Level 60 | 200,000,000 | 1 |
| Captive of Transcendentality Type II | Mane's Bulletin Event Mode | Insight III Level 60 | 200,000,000 | 2 |

## Description

> A creature of fiction, living between lines of text, behind mirrors, in wall cracks, in dust motes, or on withered rose petals.
>
> "It doesn't have any meaning. Yes. We search for meaning where there is none, trying to fill lives that feel both endless and too short."

## Skill set 1

Captive of Transcendentality Type II · Mane's Bulletin

### Passive

**Answer No Questions**: At the end of the round, inflicts 3 stacks of \[Answer\] on all enemies. After being attacked by a mass/1-target attack, removes 1/2 stacks of \[Answer\] from the attacker.

**Consciousness Interference**: When attacking, for every (the target's Max HP x25%) HP lost to this attack, inflicts 1 stack of \[Paralyze\] and \[Brainwash\].

**Shackles of Multiple Advisors**: At the end of the round, gains 5 stacks of \[Ceremonious\]. When abilities have been strengthened 1/2 times, gains an additional 5/10 stacks of \[Ceremonious\]. After being attacked by a 1-target Ultimate, loses 5 stacks of \[Ceremonious\].

**Transcendence**: After actively taking an action, Observation Point +1. When Observation Points are full, cast Ultimate.

**Control Immunity**: Immune to \[Control\].

**Blessing**: Any single instance of DMG taken will not exceed 60 HP segments. After losing 20/40/100 HP segments, gains Genesis DMG Taken -30%/60%/90%, Final DMG Reduction +20%/40%/60%, and Final DMG Bonus +0%/40%/60%. For every additional 100 HP segments lost, gains Final DMG Reduction +5% and Final DMG Bonus +10% (up to 6 times). Upon losing 40/100 HP segments, abilities are strengthened 1/2 times.

**Reconstruction**: At the start of the round, if not in Afflatus Vulnerable status, all enemies gain 1 stack of \[Reconstruction · New\]. Starting from round 11, this unit additionally gains 2 stacks of \[Reconstruction · Verve\].

### Incantation

**Boundary of Dreams · Rank 1**: 1-target attack. Deals 300% Mental DMG to an enemy and inflicts 1 stack of \[Brainwash\] for 2 rounds. When abilities have been strengthened 1/2 times, deals an additional 100%/200% Mental DMG.

**Fabrication of Reality · Rank 1**: 1-target attack. Deals 300% Mental DMG to an enemy and inflicts 1 stack of \[Paralyze\]. When abilities have been strengthened 1/2 times, inflicts 1/2 additional stacks of \[Paralyze\].

### Ultimate

**Self-Referential Paradox**: 1-target attack. Deals 400% Mental DMG to an enemy and inflicts \[Speculate\] on the target for 1 round. When abilities have been strengthened 2 times, deals an additional 100% Mental DMG.

## Skill set 2

Captive of Transcendentality Type II · Mane's Bulletin Event Mode

### Passive

**Answer No Questions**: At the end of the round, inflicts 3 stacks of \[Answer\] on all enemies. After being attacked by a mass/1-target attack, removes 1/2 stacks of \[Answer\] from the attacker.

**Consciousness Interference**: When attacking, for every (the target's Max HP x25%) HP lost to this attack, inflicts 1 stack of \[Paralyze\] and \[Brainwash\].

**Shackles of Multiple Advisors**: At the end of the round, gains 5 stacks of \[Ceremonious\]. When abilities have been strengthened 1/2 times, gains an additional 5/10 stacks of \[Ceremonious\]. After being attacked by a 1-target Ultimate, loses 5 stacks of \[Ceremonious\].

**Transcendence**: After actively taking an action, Observation Point +1. When Observation Points are full, cast Ultimate.

**Control Immunity**: Immune to \[Control\].

**Blessing**: Any single instance of DMG taken will not exceed 60 HP segments. After losing 30/60/120 HP segments, gains Genesis DMG Taken -30%/60%/96%, Final DMG Reduction +20%/40%/60%, and Final DMG Bonus +0%/40%/60%. For every additional 80 HP segments lost, gains Final DMG Reduction +5% and Final DMG Bonus +10% (up to 7 times). Upon losing 40/100 HP segments, abilities are strengthened 1/2 times.

**Reconstruction**: At the start of the round, if not in Afflatus Vulnerable status, all enemies gain 1 stack of \[Reconstruction · New\]. Starting from round 11, this unit additionally gains 2 stacks of \[Reconstruction · Verve\].

### Incantation

**Boundary of Dreams · Rank 1**: 1-target attack. Deals 300% Mental DMG to an enemy and inflicts 1 stack of \[Brainwash\] for 2 rounds. When abilities have been strengthened 1/2 times, deals an additional 100%/200% Mental DMG.

**Fabrication of Reality · Rank 1**: 1-target attack. Deals 300% Mental DMG to an enemy and inflicts 1 stack of \[Paralyze\]. When abilities have been strengthened 1/2 times, inflicts 1/2 additional stacks of \[Paralyze\].

### Ultimate

**Self-Referential Paradox**: 1-target attack. Deals 400% Mental DMG to an enemy and inflicts \[Speculate\] on the target for 1 round. When abilities have been strengthened 2 times, deals an additional 100% Mental DMG.

## Statuses

- **Answer**: Incantation Might -5%, Ultimate Might -5% (stackable up to 20 times).
- **Paralyze**: When there are 2 stacks, turns into Daze status or extends the duration of existing Daze status for 1 round.
- **Brainwash**: Max HP -20% (stackable up to 4 times, each stack timed independently).
- **Ceremonious**: Ultimate Might +3% (up to 100 stacks, undispellable, disappears after casting an Ultimate).
- **Control**: Statuses that limit characters' actions: Daze, Petrify, Nightmare, Freeze, Disarm, Silence, Seal.
- **Reconstruction · New**: Incantation Might +5%, Ultimate Might +5%, DMG Taken Reduction +5% (stackable; undispellable).
- **Reconstruction · Verve**: Incantation Might +5%, Ultimate Might +5% (stackable; undispellable).
- **Speculate**: DMG Bonus -200%; after actively casting an incantation, Moxie +1.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Captive of Transcendentality Type II | 超限的囚徒·Ⅱ型 | 超限的囚徒·Ⅱ型 | 超越の囚人・Ⅱ型 | 한계 초월의 죄수·Ⅱ형 |
