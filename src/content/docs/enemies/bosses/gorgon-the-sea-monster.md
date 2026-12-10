---
title: "Gorgon the Sea Monster"
description: "Gorgon the Sea Monster is an Intellect boss that deals Reality DMG, met in 5TH."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "The skills of Gorgon the Sea Monster differ from stage to stage."
lastVerified: 2026-12-09
aliases:
  - "海怪戈爾貢"
  - "海怪戈尔贡"
  - "ゴルゴン"
  - "바다 괴물 고르곤"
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
| Afflatus | Intellect |
| Damage | Reality |
| Met in | [5TH The Prisoner in the Cave](/enemies/5th/) |

## Stages

| Stage | Mode | Level | HP | Skill set |
| --- | --- | --- | --- | --- |
| 5TH-05 | Story Mode | Insight II Level 20 | 14,557 | 1 |
| 5TH-05 | Hard Mode | Insight III Level 1 | 31,050 | 2 |

## Description

> A gigantic sea monster from ancient legends.
>
> It is the maritime nightmare that chills captains to the bone, the embodiment of shipwrecks and oceanic calamities, and by far the most terrifying tale you've ever heard.

## Skill set 1

5TH-05 · Story Mode

### Passive

**Revival Period**: When defeated, other tentacles are immediately defeated, recovers (Max HP x50%) HP, and enters the \[Deepsea Terror\] status for 2 rounds. Also exposes the core.

**Current's Weal**: DMG Taken -40%. Genesis DMG Taken +100%.

**Continuous Action I**: AP +1.

**Regeneration Period**: When a tentacle dies, it gathers life force and is re-summoned after a certain number of rounds. When dying, if it has already gathered life force, the summon interval is extended by 2 rounds.

**Control Immunity**: Immune to \[Control\].

### Incantation

**Tectonic Tremor · Rank 1**: Mass attack. Deals 120% Reality DMG to 2 enemies. This attack gains Leech Rate +20%.

**Tectonic Tremor · Rank 2**: Mass attack. Deals 180% Reality DMG to 2 enemies. This attack gains Leech Rate +20%.

**Seaquake · Rank 1**: Mass attack. Deals 150% Reality DMG to 2 enemies.

**Seaquake · Rank 2**: Mass attack. Deals 225% Reality DMG to 2 enemies.

### Ultimate

**Ancient Salute**: Mass attack. Deals 300% Reality DMG to all enemies. After attacking, inflicts 1 stack of \[Weakness\] on all enemies.

## Skill set 2

5TH-05 · Hard Mode

### Passive

**Revival Period**: When defeated, other tentacles are immediately defeated, recovers (Max HP x50%) HP, and enters the \[Deepsea Terror\] status for 2 rounds. Also exposes the core.

**Current's Weal**: DMG Taken -40%. Genesis DMG Taken +100%.

**Continuous Action I**: AP +1.

**Regeneration Period**: When a tentacle dies, it gathers life force and is re-summoned after a certain number of rounds. When dying, if it has already gathered life force, the summon interval is extended by 2 rounds.

**Control Immunity**: Immune to \[Control\].

### Incantation

**Tectonic Tremor · Rank 1**: Mass attack. Deals 120% Reality DMG to 2 enemies. This attack gains Leech Rate +20%.

**Tectonic Tremor · Rank 2**: Mass attack. Deals 180% Reality DMG to 2 enemies. This attack gains Leech Rate +20%.

**Seaquake · Rank 1**: Mass attack. Deals 150% Reality DMG to 2 enemies.

**Seaquake · Rank 2**: Mass attack. Deals 225% Reality DMG to 2 enemies.

### Ultimate

**Ancient Salute**: Mass attack. Deals 300% Reality DMG to all enemies. After attacking, inflicts 1 stack of \[Weakness\] on all enemies.

## Statuses

- **Deepsea Terror**: Cannot take action. AP -1. Takes no DMG.
- **Control**: Statuses that limit characters' actions: Daze, Petrify, Nightmare, Freeze, Disarm, Silence, Seal.
- **Weakness**: DMG Bonus -25% when attacking (reduced by 1 stack on trigger).

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Gorgon the Sea Monster | 海怪戈尔贡 | 海怪戈爾貢 | ゴルゴン | 바다 괴물 고르곤 |
