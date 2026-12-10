---
title: "Mutant Rats"
description: "Mutant Rats is a boss that deals Reality DMG, met in Lucidscape."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "The skills of Mutant Rats differ from stage to stage."
lastVerified: 2026-12-09
aliases:
  - "變異鼠群"
  - "变异鼠群"
  - "ミュータントネズミの群れ"
  - "변이 쥐 떼"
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
| Afflatus | Intellect, Spirit, Plant |
| Damage | Reality |
| Met in | [Lucidscape](/enemies/lucidscape/) |

## Stages

| Stage | Mode | Afflatus | Level | HP | Skill set |
| --- | --- | --- | --- | --- | --- |
| Issue 4 EX-3 · Battle 1 | Lucidscape | Intellect | Insight III Level 20 | 121,056 | 1 |
| Issue 14 EX-3 · Battle 2 | Lucidscape | Spirit | Insight III Level 20 | 154,682 | 2 |
| Issue 22 EX-3 · Battle 1 | Lucidscape | Plant | Insight III Level 20 | 181,056 | — |

## Description

> A group of rats tangled together, or something else. Tangling tails should be the major of the wanderers in the dark, but there are always exceptions, and they have nothing to do with how much one has learned.

## Skill set 1

Issue 4 EX-3 · Battle 1 · Lucidscape

### Passive

**Toxicity & Pathology**: When attacking, inflicts \[Poison\] for 1 round on the target hit: at the end of the round, deals (the user's ATK x30%) Genesis DMG to the target. When defeated, dispels \[Poison\] from all enemies.

**Spread of Poison**: Inflicted \[Poison\] status duration +1 round.

### Incantation

**Hazardous Crust · Rank 1**: 1-target attack. Deals 100% Reality DMG. Inflicts the \[Poison\] status for 2 rounds on the target hit: at the end of the round, deals (the user's ATK x40%) Genesis DMG.

**Hazardous Crust · Rank 2**: 1-target attack. Deals 150% Reality DMG. Inflicts the \[Poison\] status for 3 rounds on the target hit: at the end of the round, deals (the user's ATK x40%) Genesis DMG.

**Instinct Action · Rank 1**: Mass attack. Deals 120% Reality DMG to 2 enemies. If the target is afflicted with a \[Stats Down\], \[Neg Status\], or \[Control\] effect, this attack gains Penetration Rate +40%.

**Instinct Action · Rank 2**: Mass attack. Deals 180% Reality DMG to 2 enemies. If the target is afflicted with a \[Stats Down\], \[Neg Status\], or \[Control\] effect, this attack gains Penetration Rate +40%.

### Ultimate

**Air Purge Operation**: Mass attack. Deals 300% Reality DMG to all enemies. If the target hit is in the \[Poison\] status, extends the status duration by 1 round.

## Skill set 2

Issue 14 EX-3 · Battle 2 · Lucidscape

### Passive

**Toxicity & Pathology**: When attacking, inflicts \[Poison\] for 1 round on the target hit: at the end of the round, deals (the user's ATK x30%) Genesis DMG to the target. When defeated, dispels \[Poison\] from all enemies.

**Spread of Poison**: Inflicted \[Poison\] status duration +1 round.

### Incantation

**Hazardous Crust · Rank 1**: 1-target attack. Deals 100% Reality DMG. Inflicts the \[Poison\] status for 2 rounds on the target hit: at the end of the round, deals (the user's ATK x40%) Genesis DMG.

**Hazardous Crust · Rank 2**: 1-target attack. Deals 150% Reality DMG. Inflicts the \[Poison\] status for 3 rounds on the target hit: at the end of the round, deals (the user's ATK x40%) Genesis DMG.

**Instinct Action · Rank 1**: Mass attack. Deals 120% Reality DMG to 2 enemies. If the target is afflicted with a \[Stats Down\], \[Neg Status\], or \[Control\] effect, this attack gains Penetration Rate +40%.

**Instinct Action · Rank 2**: Mass attack. Deals 180% Reality DMG to 2 enemies. If the target is afflicted with a \[Stats Down\], \[Neg Status\], or \[Control\] effect, this attack gains Penetration Rate +40%.

### Ultimate

**Air Purge Operation**: Mass attack. Deals 300% Reality DMG to all enemies. If the target hit is in the \[Poison\] status, extends the status duration by 1 round.

## Statuses

- **Poison**: At the end of the round, takes Genesis DMG based on the user's ATK (stackable).
- **Control**: Statuses that limit characters' actions: Daze, Petrify, Nightmare, Freeze, Disarm, Silence, Seal.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Mutant Rats | 变异鼠群 | 變異鼠群 | ミュータントネズミの群れ | 변이 쥐 떼 |
