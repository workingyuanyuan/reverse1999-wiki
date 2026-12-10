---
title: "Moldir, Admiral's Aide"
description: "Moldir, Admiral's Aide is a Plant boss that deals Reality DMG, met in 8TH."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "將軍副官·莫莉德爾"
  - "将军副官·莫莉德尔"
  - "元帥の副官・モルダー"
  - "장군 부관·몰디르"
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
| Afflatus | Plant |
| Damage | Reality |
| Met in | [8TH Tristes Tropiques](/enemies/8th/) |

## Stages

| Stage | Mode | Level | HP |
| --- | --- | --- | --- |
| 8TH-21 | Story Mode | Insight III Level 1 | 15,705 |
| 8TH-21 | Hard Mode | Insight III Level 30 | 27,680 |

## Description

> A Zeno officer, Admiral Igor's aide and adopted daughter.
>
> Reserved and taciturn, she never hesitates to carry out her orders. Extremely capable, she handles many of the Admiral's most important tasks. In Lopera's eyes, she is a kind and gentle elder sister.

## Skills

### Passive

**Offensive Momentum**: After attacking, gain 1 stack of \[Unsparing\] and lose 1 stack of \[Regen\]. After being attacked, gain 1 stack of \[Regen\] and lose 1 stack of \[Unsparing\].

### Incantation

**Military Melee · Rank 1**: 1-target attack. Deals 150% Reality DMG. After this attack scores a critical hit, launch this attack again as a follow-up attack.

**Riposte Pose · Rank 1**: Self counter. Enters \[Riposte Pose\] for 1 round: after being attacked, ripostes the source of damage, dealing 150% Reality DMG; after the riposte, inflicts \[Disarm\] on the target for 1 round.

### Ultimate

**Opportunistic Maneuvers**: Self buff. Grants Critical Rate +100% to self for 3 rounds.

## Statuses

- **Unsparing**: DMG Dealt +5% (up to 50 stacks, undispellable).
- **Regen**: At the start of each round, recover (own Max HP x1%) HP (up to 50 stacks, undispellable).
- **Riposte Pose**: After being attacked, ripostes the source of damage, dealing 150% Reality DMG; after the riposte, inflicts \[Disarm\] on the target for 1 round.
- **Disarm**: Cannot cast Attack-type incantations.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Moldir, Admiral's Aide | 将军副官·莫莉德尔 | 將軍副官·莫莉德爾 | 元帥の副官・モルダー | 장군 부관·몰디르 |
