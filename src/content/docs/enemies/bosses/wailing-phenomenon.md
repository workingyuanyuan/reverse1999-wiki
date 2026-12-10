---
title: "Wailing Phenomenon"
description: "Wailing Phenomenon is a Mineral and Plant boss that deals Mental DMG, met in Limbo."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "The skills of Wailing Phenomenon differ from stage to stage."
lastVerified: 2026-12-09
aliases:
  - "號哭的現象"
  - "号哭的现象"
  - "号泣する具象"
  - "울부짖는 현상"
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
| Afflatus | Mineral, Plant |
| Damage | Mental |
| Met in | [Limbo](/enemies/limbo/) |

## Stages

| Stage | Mode | Afflatus | Level | HP | Skill set |
| --- | --- | --- | --- | --- | --- |
| Issue 29 EX-6 · Battle 2 | Limbo | Mineral | Insight III Level 20 | 93,528 | 1 |
| Issue 30 EX-6 · Battle 2 | Limbo | Mineral | Insight III Level 20 | 93,528 | 1 |
| Issue 44 EX-7 · Battle 2 | Limbo | Mineral | Insight III Level 45 | 296,322 | 2 |
| Issue 52 EX-6 · Battle 1 | Limbo | Plant | Insight III Level 20 | 107,245 | 3 |
| Issue 58 EX-7 · Battle 1 | Limbo | Mineral | Insight III Level 45 | 326,322 | 2 |
| Issue 61 EX-7 · Battle 2 | Limbo | Mineral | Insight III Level 45 | 296,322 | 2 |

## Description

> No words, no thoughts, just a piercing cry born into the phenomenal world.

## Skill set 1

Issue 29 EX-6 · Battle 2 · Limbo, Issue 30 EX-6 · Battle 2 · Limbo

### Passive

**Madness of Tangible Forms**: When taking an action, gains additional Moxie +1. When losing Moxie, recovers (ATK x200%) HP.

**Blessing of the Idol**: At the start of the round, randomly gains either \[Reality Boon\] or \[Mental Boon\]. When the \[Irrational Ascension\] status disappears, loses (Max HP x50%) HP.

**Control Adaption**: At the end of the round, if in a \[Control\] status, gains the \[Control Immunity\] status for 3 rounds.

### Incantation

**Outside the Truth · Rank 1**: 1-target attack. Deals 100% Mental DMG plus (the target's ATK x30%) Genesis DMG. When in the \[Irrational Ascension\] status, inflicts 1 stack of \[Paralyze\] on the target.

**Outside the Truth · Rank 2**: 1-target attack. Deals 120% Mental DMG plus (the target's ATK x40%) Genesis DMG. When in the \[Irrational Ascension\] status, inflicts 1 stack of \[Paralyze\] on the target.

**Call of Fate · Rank 1**: Mass attack. Deals 100% Mental DMG plus (the target's Current HP x6%) Genesis DMG to 2 enemies. When in the \[Irrational Ascension\] status, this attack inflicts 1 stack of \[Weakness\] on the targets.

**Call of Fate · Rank 2**: Mass attack. Deals 120% Mental DMG plus (the target's Current HP x8%) Genesis DMG to 2 enemies. When in the \[Irrational Ascension\] status, this attack inflicts 1 stack of \[Weakness\] on the targets.

### Ultimate

**Clearer and Brighter**: Self buff. Gains the \[Irrational Ascension\] status.

## Skill set 2

Issue 44 EX-7 · Battle 2 · Limbo, Issue 58 EX-7 · Battle 1 · Limbo, Issue 61 EX-7 · Battle 2 · Limbo

### Passive

**Madness of Tangible Forms**: When taking an action, gains additional Moxie +1. When losing Moxie, recovers (ATK x200%) HP.

**Blessing of the Idol**: At the start of the round, recover (the user's ATK x200%) HP to all allies and grant Moxie +1 to other allies. When \[Irrational Ascension\] disappears, lose 50% Max HP.

**Control Adaption**: At the end of the round, if in a \[Control\] status, gains the \[Control Immunity\] status for 3 rounds.

### Incantation

**Outside the Truth · Rank 1**: 1-target attack. Deals 100% Mental DMG plus (the target's ATK x30%) Genesis DMG. When in the \[Irrational Ascension\] status, inflicts 1 stack of \[Paralyze\] on the target.

**Outside the Truth · Rank 2**: 1-target attack. Deals 120% Mental DMG plus (the target's ATK x40%) Genesis DMG. When in the \[Irrational Ascension\] status, inflicts 1 stack of \[Paralyze\] on the target.

**Call of Fate · Rank 1**: Mass attack. Deals 100% Mental DMG plus (the target's Current HP x6%) Genesis DMG to 2 enemies. When in the \[Irrational Ascension\] status, this attack inflicts 1 stack of \[Weakness\] on the targets.

**Call of Fate · Rank 2**: Mass attack. Deals 120% Mental DMG plus (the target's Current HP x8%) Genesis DMG to 2 enemies. When in the \[Irrational Ascension\] status, this attack inflicts 1 stack of \[Weakness\] on the targets.

### Ultimate

**Clearer and Brighter**: Self buff. Gains the \[Irrational Ascension\] status.

## Skill set 3

Issue 52 EX-6 · Battle 1 · Limbo

### Passive

**Madness of Tangible Forms**: When taking an action, gains additional Moxie +1. When losing Moxie, recovers (ATK x200%) HP.

**Blessing of the Idol**: At the start of the round, randomly gains either \[Reality Boon\] or \[Mental Boon\]. When the \[Irrational Ascension\] status disappears, loses (Max HP x50%) HP.

**Control Adaption**: At the end of the round, if in a \[Control\] status, gains the \[Control Immunity\] status for 3 rounds.

### Incantation

**Outside the Truth · Rank 1**: 1-target attack. Deals 100% Mental DMG plus (the target's ATK x30%) Genesis DMG. When in the \[Irrational Ascension\] status, inflicts 1 stack of \[Paralyze\] on the target.

**Outside the Truth · Rank 2**: 1-target attack. Deals 120% Mental DMG plus (the target's ATK x40%) Genesis DMG. When in the \[Irrational Ascension\] status, inflicts 1 stack of \[Paralyze\] on the target.

**Call of Fate · Rank 1**: Mass attack. Deals 100% Mental DMG plus (the target's Current HP x6%) Genesis DMG to 2 enemies. When in the \[Irrational Ascension\] status, this attack inflicts 1 stack of \[Weakness\] on the targets.

**Call of Fate · Rank 2**: Mass attack. Deals 120% Mental DMG plus (the target's Current HP x8%) Genesis DMG to 2 enemies. When in the \[Irrational Ascension\] status, this attack inflicts 1 stack of \[Weakness\] on the targets.

### Ultimate

**Clearer and Brighter**: Self buff. Gains the \[Irrational Ascension\] status.

## Statuses

- **Reality Boon**: Riposte after taking Reality DMG. Dispelled when taking Mental DMG.
- **Mental Boon**: Riposte after taking Mental DMG. Dispelled when taking Reality DMG.
- **Irrational Ascension**: Blocks (own Max HP x50%) HP worth of damage. AP +1, but cannot gain Moxie. At the end of the round, perform a mass attack (undispellable, unstackable with Shields).
- **Control**: Statuses that limit characters' actions: Daze, Petrify, Nightmare, Freeze, Disarm, Silence, Seal.
- **Control Immunity**: Immune to \[Control\] (cannot be dispelled).
- **Paralyze**: When there are 2 stacks, turns into Daze status or extends the duration of existing Daze status for 1 round.
- **Weakness**: DMG Bonus -25% when attacking (reduced by 1 stack on trigger).

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Wailing Phenomenon | 号哭的现象 | 號哭的現象 | 号泣する具象 | 울부짖는 현상 |
