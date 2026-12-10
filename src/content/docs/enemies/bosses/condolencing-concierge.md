---
title: "Condolencing Concierge"
description: "Condolencing Concierge is a Spirit and Beast boss that deals Mental DMG, met in 2ND and Lucidscape."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "The skills of Condolencing Concierge differ from stage to stage."
lastVerified: 2026-12-09
aliases:
  - "唁喪迎賓士"
  - "唁丧迎宾士"
  - "コンドゥレンスコンシェルジュ"
  - "애도하는 컨시어지"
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
| Afflatus | Spirit, Beast |
| Damage | Mental |
| Met in | [2ND Tender Is the Night](/enemies/2nd/), [Lucidscape](/enemies/lucidscape/) |

## Stages

| Stage | Mode | Afflatus | Level | HP | Skill set |
| --- | --- | --- | --- | --- | --- |
| 2ND-06 | Story Mode | Spirit | Lv.22 | 2,279 | 1 |
| Issue 1 EX-4 · Battle 1 | Lucidscape | Beast | Insight III Level 45 | 105,855 | 2 |

## Description

> Manus Vindictae's loyal follower. He is gentle, polite and trustable. His sword will end all lives before they feel any pain.

## Skill set 1

2ND-06 · Story Mode

### Passive

**Ritual Ripple Ⅱ**: After the caster casts an Ultimate, inflicts 2 stacks of \[Sturdiness\] on the caster.

### Incantation

**Unexplainable Phenomenon · Rank 1**: 1-target attack. Deals 150% Mental DMG. HP +(the caster's ATK ×40%) for the ally with the lowest HP.

**Unexplainable Phenomenon · Rank 2**: 1-target attack. Deals 225% Mental DMG. HP +(the caster's ATK ×60%) for the ally with the lowest HP.

**Realist Sculpting · Rank 1**: Mass attack. Deals 120% Mental DMG to 2 enemies and the caster's HP +(DMG Dealt ×20%).

**Realist Sculpting · Rank 2**: Mass attack. Deals 180% Mental DMG to 2 enemies and the caster's HP +(DMG Dealt ×20%).

### Ultimate

**Deep Mad Chorus**: Self buff. Enters \[Furious Cry\] status: ATK, Leech Rate, and Healing Done +15% as well as (15% Max HP) Shield. Lasts 2 rounds.

## Skill set 2

Issue 1 EX-4 · Battle 1 · Lucidscape

### Passive

**Ritual Ripple Ⅱ**: After the caster casts an Ultimate, inflicts 2 stacks of \[Sturdiness\] on the caster.

### Incantation

**Unexplainable Phenomenon · Rank 1**: 1-target attack. Deals 150% Mental DMG. HP +(the caster's ATK ×40%) for the ally with the lowest HP.

**Unexplainable Phenomenon · Rank 2**: 1-target attack. Deals 225% Mental DMG. HP +(the caster's ATK ×60%) for the ally with the lowest HP.

**Realist Sculpting · Rank 1**: Mass attack. Deals 120% Mental DMG to 2 enemies and the caster's HP +(DMG Dealt ×20%).

**Realist Sculpting · Rank 2**: Mass attack. Deals 180% Mental DMG to 2 enemies and the caster's HP +(DMG Dealt ×20%).

### Ultimate

**Deep Mad Chorus**: Self buff. Enters \[Furious Cry\] status: ATK, Leech Rate, and Healing Done +15% as well as (15% Max HP) Shield. Lasts 2 rounds.

## Statuses

- **Sturdiness**: When attacked, DMG Taken Reduction +25% (-1 stack after trigger).
- **Furious Cry**: Increases ATK, Leech Rate, and Healing Done.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Condolencing Concierge | 唁丧迎宾士 | 唁喪迎賓士 | コンドゥレンスコンシェルジュ | 애도하는 컨시어지 |
