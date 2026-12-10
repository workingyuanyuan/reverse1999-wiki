---
title: "Unlicensed Idealist"
description: "Unlicensed Idealist is a Star and Mineral boss that deals Mental DMG, met in Limbo."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "The skills of Unlicensed Idealist differ from stage to stage."
lastVerified: 2026-12-09
aliases:
  - "無證的理想家"
  - "无证的理想家"
  - "許可を持っていない理想家"
  - "무면허 이상가"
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
| Afflatus | Star, Mineral |
| Damage | Mental |
| Met in | [Limbo](/enemies/limbo/) |

## Stages

| Stage | Mode | Afflatus | Level | HP | Skill set |
| --- | --- | --- | --- | --- | --- |
| Issue 29 EX-6 · Battle 1 | Limbo | Star | Insight III Level 20 | 88,851 | 1 |
| Issue 30 EX-6 · Battle 1 | Limbo | Star | Insight III Level 20 | 70,146 | 2 |
| Issue 48 EX-4 · Battle 1 | Limbo | Mineral | Insight III Level 1 | 23,491 | 3 |

## Description

> She is an optimistic and outgoing person who is also very empathetic. Her lack of romantic intuition is just one of her unique quirks.

## Skill set 1

Issue 29 EX-6 · Battle 1 · Limbo

### Passive

**Psychoanalysis**: When attacked, directs 50% of the damage taken by other allies to Unlicensed Idealist instead.

Whenever Unlicensed Idealist takes damage, 10% of that damage is stored as \[Empathy\], which can store up to 2% of Unlicensed Idealist's Max HP. Once \[Empathy\] is full, Unlicensed Idealist can no longer take damage on behalf of other allies.

**Psychoanalysis II**: When entering battle, Max HP +5%.

**Psychoanalysis III**: Whenever \[Empathy\] stores (Unlicensed Idealist's Max HP x1%) damage, recovers own (Max HP x2%) HP for all allies.

**Nostalgic Longing**: After another ally dies, gain AP +1, DMG Bonus +30%, and DMG Taken Reduction +30% for self. At the end of the round, gain additional Moxie +1.

**Continuous Action I**: AP +1.

### Incantation

**Subconscious · Rank 1**: 1-target attack. Deals 180% Mental DMG plus (Current \[Empathy\] x60%) Genesis DMG.

**Subconscious · Rank 2**: 1-target attack. Deals 270% Mental DMG plus (Current \[Empathy\] x80%) Genesis DMG.

**Association · Rank 1**: 1-target buff. Grants 2 stacks of \[Sturdiness\] to the target.

**Association · Rank 2**: 1-target buff. Grants 3 stacks of \[Sturdiness\] to the target.

### Ultimate

**Id, Ego, and Superego**: 1-target attack. Deals 350% Mental DMG plus (Current \[Empathy\] x250%) Genesis DMG to the target, and then resets \[Empathy\] to zero.

## Skill set 2

Issue 30 EX-6 · Battle 1 · Limbo

### Passive

**Psychoanalysis**: When attacked, directs 50% of the damage taken by other allies to Unlicensed Idealist instead.

Whenever Unlicensed Idealist takes damage, 10% of that damage is stored as \[Empathy\], which can store up to 2% of Unlicensed Idealist's Max HP. Once \[Empathy\] is full, Unlicensed Idealist can no longer take damage on behalf of other allies.

**Psychoanalysis II**: When entering battle, Max HP +5%.

**Psychoanalysis III**: Whenever \[Empathy\] stores (Unlicensed Idealist's Max HP x1%) damage, recovers own (Max HP x2%) HP for all allies.

### Incantation

**Subconscious · Rank 1**: 1-target attack. Deals 180% Mental DMG plus (Current \[Empathy\] x60%) Genesis DMG.

**Subconscious · Rank 2**: 1-target attack. Deals 270% Mental DMG plus (Current \[Empathy\] x80%) Genesis DMG.

**Association · Rank 1**: 1-target buff. Grants 2 stacks of \[Sturdiness\] to the target.

**Association · Rank 2**: 1-target buff. Grants 3 stacks of \[Sturdiness\] to the target.

### Ultimate

**Id, Ego, and Superego**: 1-target attack. Deals 350% Mental DMG plus (Current \[Empathy\] x250%) Genesis DMG to the target, and then resets \[Empathy\] to zero.

## Skill set 3

Issue 48 EX-4 · Battle 1 · Limbo

### Passive

**Psychoanalysis**: When attacked, directs 50% of the damage taken by other allies to Unlicensed Idealist instead.

Whenever Unlicensed Idealist takes damage, 10% of that damage is stored as \[Empathy\], which can store up to 2% of Unlicensed Idealist's Max HP. Once \[Empathy\] is full, Unlicensed Idealist can no longer take damage on behalf of other allies.

**Psychoanalysis II**: When entering battle, Max HP +5%.

**Psychoanalysis III**: Whenever \[Empathy\] stores (Unlicensed Idealist's Max HP x1%) damage, recovers own (Max HP x2%) HP for all allies.

**Nostalgic Longing**: After another ally dies, gain AP +1, DMG Bonus +30%, and DMG Taken Reduction +30% for self. At the end of the round, gain additional Moxie +1.

**Continuous Action I**: AP +1.

### Incantation

**Subconscious · Rank 1**: 1-target attack. Deals 180% Mental DMG plus (Current \[Empathy\] x60%) Genesis DMG.

**Subconscious · Rank 2**: 1-target attack. Deals 270% Mental DMG plus (Current \[Empathy\] x80%) Genesis DMG.

**Association · Rank 1**: 1-target buff. Grants 2 stacks of \[Sturdiness\] to the target.

**Association · Rank 2**: 1-target buff. Grants 3 stacks of \[Sturdiness\] to the target.

### Ultimate

**Id, Ego, and Superego**: 1-target attack. Deals 350% Mental DMG plus (Current \[Empathy\] x250%) Genesis DMG to the target, and then resets \[Empathy\] to zero.

## Statuses

- **Empathy**: Enhances Kakania's incantations. Records Kakania's damage taken.
- **Sturdiness**: When attacked, DMG Taken Reduction +25% (-1 stack after trigger).

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Unlicensed Idealist | 无证的理想家 | 無證的理想家 | 許可を持っていない理想家 | 무면허 이상가 |
