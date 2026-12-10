---
title: "Groupbuncoal"
description: "Groupbuncoal is a Spirit and Plant boss that deals Mental DMG, met in Lucidscape."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "The skills of Groupbuncoal differ from stage to stage."
lastVerified: 2026-12-09
aliases:
  - "煤煙卡邦克魯群"
  - "煤烟卡邦克鲁群"
  - "すすカーバンクルの群れ"
  - "매연 카벙클 무리"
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
| Afflatus | Spirit, Plant |
| Damage | Mental |
| Met in | [Lucidscape](/enemies/lucidscape/) |

## Stages

| Stage | Mode | Afflatus | Level | HP | Skill set |
| --- | --- | --- | --- | --- | --- |
| Issue 6 EX-2 · Battle 1 | Lucidscape | Spirit | Insight III Level 1 | 79,284 | 1 |
| Issue 19 EX-2 · Battle 2 | Lucidscape | Plant | Insight III Level 1 | 79,284 | 2 |
| Issue 21 EX-2 · Battle 1 | Lucidscape | Plant | Insight III Level 1 | 79,284 | 2 |

## Description

> A cluster of critters that ingeniously harnesses industrial waste.
>
> They rummage through landfills, assembling odd contraptions, and use their searing bodies as energy sources—marching into a new era, unopposed.

## Skill set 1

Issue 6 EX-2 · Battle 1 · Lucidscape

### Passive

**Unified Cheers II**: After casting an ultimate, for each ally present, grant 1 stack of \[Rousing Morale\] and 1 stack of \[Sturdiness\] to self.

**Moving Coal Furnace II**: After attacking, inflict 1 instance of \[Poison\] on the target; Poison DMG +20%.

### Incantation

**Burly Side-to-Side · Rank 1**: 1-target attack. Deals 150% Mental DMG; after attacking, inflicts \[Corrode\] on the target for 2 rounds.

**Burly Side-to-Side · Rank 2**: 1-target attack. Deals 200% Mental DMG; after attacking, inflicts \[Corrode\] on the target for 2 rounds.

**Looong Pipeline · Rank 1**: Mass attack. Deals 100% Mental DMG to 2 enemies.

**Looong Pipeline · Rank 2**: Mass attack. Deals 140% Mental DMG to 2 enemies.

### Ultimate

**Emissions Strategy**: Mass attack. Deals 250% Mental DMG to all enemies; after attacking, inflicts 2 instances of \[Poison\] on the targets.

## Skill set 2

Issue 19 EX-2 · Battle 2 · Lucidscape, Issue 21 EX-2 · Battle 1 · Lucidscape

### Passive

**Unified Cheers II**: After casting an ultimate, for each ally present, grant 1 stack of \[Rousing Morale\] and 1 stack of \[Sturdiness\] to self.

**Moving Coal Furnace II**: After attacking, inflict 1 instance of \[Poison\] on the target; Poison DMG +20%.

### Incantation

**Burly Side-to-Side · Rank 1**: 1-target attack. Deals 150% Mental DMG; after attacking, inflicts \[Corrode\] on the target for 2 rounds.

**Burly Side-to-Side · Rank 2**: 1-target attack. Deals 200% Mental DMG; after attacking, inflicts \[Corrode\] on the target for 2 rounds.

**Looong Pipeline · Rank 1**: Mass attack. Deals 100% Mental DMG to 2 enemies.

**Looong Pipeline · Rank 2**: Mass attack. Deals 140% Mental DMG to 2 enemies.

### Ultimate

**Emissions Strategy**: Mass attack. Deals 250% Mental DMG to all enemies; after attacking, inflicts 2 instances of \[Poison\] on the targets.

## Statuses

- **Rousing Morale**: DMG Bonus +50% when attacking (reduced by 1 stack on trigger).
- **Sturdiness**: When attacked, DMG Taken Reduction +25% (-1 stack after trigger).
- **Poison**: At the end of the round, takes Genesis DMG based on the user's ATK (stackable).
- **Corrode**: When a round ends, takes Genesis DMG based on the carrier's current HP.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Groupbuncoal | 煤烟卡邦克鲁群 | 煤煙卡邦克魯群 | すすカーバンクルの群れ | 매연 카벙클 무리 |
