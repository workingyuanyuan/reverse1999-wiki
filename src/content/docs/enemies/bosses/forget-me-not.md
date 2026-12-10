---
title: "Forget Me Not"
description: "Forget Me Not is a Mineral boss that deals Mental DMG, met in 2ND."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "The skills of Forget Me Not differ from stage to stage."
lastVerified: 2026-12-09
aliases:
  - "勿忘我"
  - "ミュオソティス"
  - "포겟미낫"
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
| Afflatus | Mineral |
| Damage | Mental |
| Met in | [2ND Tender Is the Night](/enemies/2nd/) |

## Stages

| Stage | Mode | Level | HP | Skill set |
| --- | --- | --- | --- | --- |
| 2ND-13 | Story Mode | Insight I Level 1 | 9,022 | 1 |
| 2ND-13 | Hard Mode | Insight I Level 22 | 15,257 | 2 |

## Description

> An unnamed person who desires the reformation of everything. 2 drops of snake venom, 1 spoon of silence, 3 grams of shame, 2 fingers of an unrepentant heart, 5 ounces of unforgettable yesterday.

## Skill set 1

2ND-13 · Story Mode

### Passive

**Forget Me Not**: After being attacked, if HP is below 50%, recover (Missing HP x50%) HP and enter \[Vengeance Puppet\] status (triggers only 1 time).

**Continuous Action I**: AP +1.

### Incantation

**Abyss Movement · Rank 1**: 1-target attack. Deals 100% Mental DMG. If the caster is in at least 2 active \[Stats Up\] or \[Pos Status\] statuses, this attack also inflicts 1 round of \[Petrify\] status on the target.

**Abyss Movement · Rank 2**: 1-target attack. Deals 150% Mental DMG. If the caster is in at least 2 active \[Stats Up\] or \[Pos Status\] statuses, this attack also inflicts 1 round of \[Petrify\] status and 1 stack of \[Fragility\] status on the target.

**Void Movement · Rank 1**: Mass attack. Deals 135% Mental DMG to 2 enemies. For every \[Stats Up\] or \[Pos Status\] status the caster is in, deals 15% more Mental DMG.

**Void Movement · Rank 2**: Mass attack. Deals 200% Mental DMG to 2 enemies. For every \[Stats Up\] or \[Pos Status\] status the caster is in, deals 25% more Mental DMG.

### Ultimate

**Heavengazing from Hell**: Mass attack. Deals 240% Mental DMG to all enemies. Inflicts \[Corrode\] for 3 rounds on the targets hit: at the end of the round, takes (own Current HP x35%) Genesis DMG, up to (the user's Max HP x35%) in damage.

## Skill set 2

2ND-13 · Hard Mode

### Passive

**Stubborn**: For every 10% Missing HP, DMG Taken -5%.

**Forget Me Not**: After being attacked, if HP is below 50%, recover (Missing HP x50%) HP and enter the \[Vengeance Puppet\] status (triggers only 2 times).

**Continuous Action I**: AP +1.

### Incantation

**Abyss Movement · Rank 1**: 1-target attack. Deals 100% Mental DMG. If the caster is in at least 2 active \[Stats Up\] or \[Pos Status\] statuses, this attack also inflicts 1 round of \[Petrify\] status on the target.

**Abyss Movement · Rank 2**: 1-target attack. Deals 150% Mental DMG. If the caster is in at least 2 active \[Stats Up\] or \[Pos Status\] statuses, this attack also inflicts 1 round of \[Petrify\] status and 1 stack of \[Fragility\] status on the target.

**Void Movement · Rank 1**: Mass attack. Deals 135% Mental DMG to 2 enemies. For every \[Stats Up\] or \[Pos Status\] status the caster is in, deals 15% more Mental DMG.

**Void Movement · Rank 2**: Mass attack. Deals 200% Mental DMG to 2 enemies. For every \[Stats Up\] or \[Pos Status\] status the caster is in, deals 25% more Mental DMG.

### Ultimate

**Heavengazing from Hell**: Mass attack. Deals 240% Mental DMG to all enemies. Inflicts \[Corrode\] for 3 rounds on the targets hit: at the end of the round, takes (own Current HP x35%) Genesis DMG, up to (the user's Max HP x35%) in damage.

## Statuses

- **Vengeance Puppet**: DMG Bonus +30%, Leech Rate +30%, and HP -(current HP ×15%) after the carrier takes action. Cannot be dispelled.
- **Petrify**: Cannot act. Dispels the effect after taking Reality DMG attack.
- **Fragility**: When attacked, DMG Taken Reduction -50% (-1 stack after trigger).
- **Corrode**: When a round ends, takes Genesis DMG based on the carrier's current HP.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Forget Me Not | 勿忘我 | 勿忘我 | ミュオソティス | 포겟미낫 |
