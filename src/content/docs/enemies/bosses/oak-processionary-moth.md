---
title: "Oak Processionary Moth"
description: "Oak Processionary Moth is a Beast boss that deals Reality DMG, met in Lucidscape."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "櫟列隊蛾"
  - "栎列队蛾"
  - "チャドクガ"
  - "참나무 털나방"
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
| Afflatus | Beast |
| Damage | Reality |
| Met in | [Lucidscape](/enemies/lucidscape/) |

## Stages

| Stage | Mode | Level | HP |
| --- | --- | --- | --- |
| Issue 4 EX-2 · Battle 2 | Lucidscape | Insight III Level 1 | 79,793 |

## Description

> A furry moth. The nightmare of plants, cleaners and doctors.
>
> There are no contingency treatment for them, but take it easy. The nurses are skilled in this.

## Skills

### Passive

**Desire for Blood**: For every \[Stats Down\], \[Neg Status\], or \[Control\] status on the caster, Leech Rate +20%.

### Incantation

**Triggered Down · Rank 1**: 1-target attack. Deals 160% Reality DMG. If the target's current HP is above 50%, then deals 60% more Reality DMG.

**Triggered Down · Rank 2**: 1-target attack. Deals 240% Reality DMG. If the target's current HP is above 50%, then deals 90% more Reality DMG.

**Bloodvore Ambush · Rank 1**: Mass attack. Deals 120% Reality DMG to 2 enemies. This attack gains Leech Rate +20%.

**Bloodvore Ambush · Rank 2**: Mass attack. Deals 180% Reality DMG to 2 enemies. This attack gains Leech Rate +20%.

### Ultimate

**Source of Corruption**: Mass attack. Deals 250% Reality DMG to all enemies. Inflicts 1 stack of \[Paralyze\] on the targets hit.

## Statuses

- **Control**: Statuses that limit characters' actions: Daze, Petrify, Nightmare, Freeze, Disarm, Silence, Seal.
- **Paralyze**: When there are 2 stacks, turns into Daze status or extends the duration of existing Daze status for 1 round.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Oak Processionary Moth | 栎列队蛾 | 櫟列隊蛾 | チャドクガ | 참나무 털나방 |
