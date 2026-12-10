---
title: "Sophia"
description: "Sophia is a Spirit boss that deals Mental DMG, met in 7TH."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "The skills of Sophia differ from stage to stage."
lastVerified: 2026-12-09
aliases:
  - "蘇菲亞"
  - "苏菲亚"
  - "ソフィア"
  - "소피아"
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
| Afflatus | Spirit |
| Damage | Mental |
| Met in | [7TH Vereinsamt](/enemies/7th/) |

## Stages

| Stage | Mode | Level | HP | Skill set |
| --- | --- | --- | --- | --- |
| 7TH-20 | Story Mode | Insight III Level 1 | 48,141 | 1 |
| 7TH-20 | Hard Mode | Insight III Level 30 | 53,970 | 2 |

## Description

> Once a corrector, once a face of intimacy and familiarity.
>
> You have made your choices.

## Skill set 1

7TH-20 · Story Mode

### Passive

**Madness of Tangible Forms**: When taking an action, gains additional Moxie +1. When losing Moxie, recovers (ATK x200%) HP.

**Blessing of the Idol**: At the start of the round, randomly gains either \[Reality Boon\] or \[Mental Boon\]. When the \[Irrational Ascension\] status disappears, loses (Max HP x50%) HP.

**Control Adaption**: At the end of the round, if in a \[Control\] status, gains the \[Control Immunity\] status for 3 rounds.

**Continuous Action I**: AP +1.

### Incantation

**Outside the Truth · Rank 1**: 1-target attack. Deals 100% Mental DMG plus (the target's ATK x30%) Genesis DMG. When in the \[Irrational Ascension\] status, inflicts 1 stack of \[Paralyze\] on the target.

**Outside the Truth · Rank 2**: 1-target attack. Deals 120% Mental DMG plus (the target's ATK x40%) Genesis DMG. When in the \[Irrational Ascension\] status, inflicts 1 stack of \[Paralyze\] on the target.

**Call of Fate · Rank 1**: Mass attack. Deals 100% Mental DMG plus (the target's Current HP x6%) Genesis DMG to 2 enemies. When in the \[Irrational Ascension\] status, this attack inflicts 1 stack of \[Weakness\] on the targets.

**Call of Fate · Rank 2**: Mass attack. Deals 120% Mental DMG plus (the target's Current HP x8%) Genesis DMG to 2 enemies. When in the \[Irrational Ascension\] status, this attack inflicts 1 stack of \[Weakness\] on the targets.

### Ultimate

**Clearer and Brighter**: Self buff. Gains the \[Irrational Ascension\] status.

## Skill set 2

7TH-20 · Hard Mode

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
| Sophia | 苏菲亚 | 蘇菲亞 | ソフィア | 소피아 |
