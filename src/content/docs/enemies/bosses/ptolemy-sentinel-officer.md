---
title: "Ptolemy, Sentinel Officer"
description: "Ptolemy, Sentinel Officer is a Plant and Beast boss that deals Reality DMG, met in 8TH and Lucidscape."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "The skills of Ptolemy, Sentinel Officer differ from stage to stage."
lastVerified: 2026-12-09
aliases:
  - "近衛團軍官·托勒密"
  - "近卫团军官·托勒密"
  - "近衛師団士官・トレミー"
  - "근위단 장교·톨레미"
sources:
  - title: "re1999-data, mainland client 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk_ver2.json, weekwalk_ver2_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, mainland client 113.0.1422: CharacterDataConfig.lua (the HP of an enemy)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data, mainland client 113.0.1422: WeekWalk_2HeartResultView.lua (Lucidscape)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk_2/view/WeekWalk_2HeartResultView.lua
  - title: "re1999-data-global, global client 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk_ver2.json, weekwalk_ver2_scene.json and the text in each language"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
  - title: "Reverse: 1999 Story Compendium, commit 32bb097: the order of the main-story stages (stage codes)"
    url: https://github.com/VioletWilde/Reverse1999-Story-Compendium/tree/32bb0978c14b933df871cfc60f745fd2b5af9d6c
---
| Field | Value |
| --- | --- |
| Afflatus | Plant, Beast |
| Damage | Reality |
| Met in | [8TH Tristes Tropiques](/enemies/8th/), [Lucidscape](/enemies/lucidscape/) |

## Stages

| Stage | Mode | Afflatus | Level | HP | Skill set |
| --- | --- | --- | --- | --- | --- |
| 8TH-18 | Story Mode | Plant | Insight III Level 1 | 29,357 | 1 |
| 8TH-18 | Hard Mode | Plant | Insight III Level 30 | 34,043 | 1 |
| Issue 1 EX-4 · Battle 1 | Lucidscape | Beast | Insight III Level 45 | 499,872 | 2 |
| Issue 11 EX-4 · Battle 1 | Lucidscape | Plant | Insight III Level 45 | 888,538 | 1 |

## Description

> A Zeno officer known for his ruthless methods, despite that he cares deeply for his soldiers.
>
> Although he lost his left eye in an arcanum accident, he remains a staunch arcanist advocate.

## Skill set 1

8TH-18 · Story Mode, 8TH-18 · Hard Mode, Issue 11 EX-4 · Battle 1 · Lucidscape

### Passive

**Enhanced Munitions**: When attacking, if holding a \[Bullet\], this attack is always a critical hit.

**Sabotage Supplies**: At the start of the first round, place 12 \[Explosive Trap\] into the enemy's Spellbox.

### Incantation

**Meticulous Cascade · Rank 1**: 1-target attack. Deals 200% Reality DMG. Detonates \[Explosive Trap\] in the enemy Spelldock, each \[Explosive Trap\] deals (their own Max HP x10%) Genesis DMG to all enemies.

**Meticulous Cascade · Rank 2**: 1-target attack. Deals 250% Reality DMG. Detonates \[Explosive Trap\] in the enemy Spelldock, each \[Explosive Trap\] deals (their own Max HP x10%) Genesis DMG to all enemies.

**Tactical Reprieve · Rank 1**: Self buff. Gains 2 Moxie and replenishes 2 random bullets.

**Tactical Reprieve · Rank 2**: Self buff. Gains 2 Moxie and replenishes 3 random bullets.

### Ultimate

**Three-Round Burst**: Self channel. Enters the \[Triple Tap\] status for 1 round.

## Skill set 2

Issue 1 EX-4 · Battle 1 · Lucidscape

### Passive

**Enhanced Munitions**: When attacking, if holding a \[Bullet\], this attack is always a critical hit.

**Vigilant Dream**: At the start of the round, if in Lucid Domain, other allies gain Reality DEF +25% and Mental DEF +25% for 2 rounds.

### Incantation

**Meticulous Cascade · Rank 1**: 1-target attack. Deals 200% Reality DMG. Detonates \[Explosive Trap\] in the enemy Spelldock, each \[Explosive Trap\] deals (their own Max HP x10%) Genesis DMG to all enemies.

**Meticulous Cascade · Rank 2**: 1-target attack. Deals 250% Reality DMG. Detonates \[Explosive Trap\] in the enemy Spelldock, each \[Explosive Trap\] deals (their own Max HP x10%) Genesis DMG to all enemies.

**Tactical Reprieve · Rank 1**: Self buff. Gains 2 Moxie and replenishes 2 random bullets.

**Tactical Reprieve · Rank 2**: Self buff. Gains 2 Moxie and replenishes 3 random bullets.

### Ultimate

**Three-Round Burst**: Self channel. Enters the \[Triple Tap\] status for 1 round.

## Statuses

- **Explosive Trap**: After being detonated by an enemy incantation, all allies take Genesis DMG (this incantation disappears after being played, but still consumes 1 AP).
- **Triple Tap**: If this channel status is still active at the start of the round, deals 400% Reality DMG to an enemy target and gains +2 Moxie (cannot act while channeling).

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Ptolemy, Sentinel Officer | 近卫团军官·托勒密 | 近衛團軍官·托勒密 | 近衛師団士官・トレミー | 근위단 장교·톨레미 |
