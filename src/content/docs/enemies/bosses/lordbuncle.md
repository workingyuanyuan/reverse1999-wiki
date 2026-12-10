---
title: "Lordbuncle"
description: "Lordbuncle is a boss that deals Mental DMG, met in 4TH, The Poussiere, Limbo and Lucidscape."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "The skills of Lordbuncle differ from stage to stage."
lastVerified: 2026-12-09
aliases:
  - "卡邦克魯之主"
  - "卡邦克鲁之主"
  - "ロード・カーバンクル"
  - "카벙클의 왕"
sources:
  - title: "re1999-data, mainland client 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.json, weekwalk_ver2.json, weekwalk_ver2_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, mainland client 113.0.1422: CharacterDataConfig.lua (the HP of an enemy)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data, mainland client 113.0.1422: WeekwalkElementInfoMO.lua (Limbo)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk/model/WeekwalkElementInfoMO.lua
  - title: "re1999-data, mainland client 113.0.1422: WeekWalk_2HeartResultView.lua (Lucidscape)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk_2/view/WeekWalk_2HeartResultView.lua
  - title: "re1999-data-global, global client 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.json, weekwalk_ver2.json, weekwalk_ver2_scene.json and the text in each language"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
  - title: "Reverse: 1999 Story Compendium, commit 32bb097: the order of the main-story stages (stage codes)"
    url: https://github.com/VioletWilde/Reverse1999-Story-Compendium/tree/32bb0978c14b933df871cfc60f745fd2b5af9d6c
  - title: "Reverse: 1999 Wiki (Fandom), Lordbuncle (Enemy), revision 107853"
    url: https://reverse1999.fandom.com/wiki/Lordbuncle_(Enemy)?oldid=107853
---
| Field | Value |
| --- | --- |
| Afflatus | Spirit, Star, Plant, Mineral, Intellect, Beast |
| Damage | Mental |
| Met in | [4TH El Oro de los Tigres](/enemies/4th/), [The Poussiere](/enemies/resource-stages/), [Limbo](/enemies/limbo/), [Lucidscape](/enemies/lucidscape/) |

## Stages

| Stage | Mode | Afflatus | Level | HP | Skill set |
| --- | --- | --- | --- | --- | --- |
| 4TH-20 | Story Mode | Spirit | Insight II Level 10 | 7,937 | 1 |
| 4TH-20 | Hard Mode | Spirit | Insight II Level 40 | 11,800 | 1 |
| LP-01 | The Poussiere | Spirit | Lv.12 | 1,776 | 1 |
| LP-02 | The Poussiere | Spirit | Lv.25 | 2,986 | 1 |
| Issue 33 EX-6 · Battle 1 | Limbo | Star | Insight III Level 20 | 121,586 | 2 |
| Issue 34 EX-6 · Battle 1 | Limbo | Plant | Insight III Level 20 | 121,586 | 3 |
| Issue 37 EX-6 · Battle 1 | Limbo | Star | Insight III Level 20 | 121,586 | 2 |
| Issue 51 EX-5 · Battle 2 | Limbo | Plant | Insight III Level 10 | 90,909 | 3 |
| Issue 1 EX-1 · Battle 2 | Lucidscape | Mineral | Insight II Level 35 | 55,610 | 4 |
| Issue 3 EX-1 · Battle 1 | Lucidscape | Mineral | Insight II Level 35 | 65,620 | 4 |
| Issue 5 EX-1 · Battle 2 | Lucidscape | Intellect | Insight II Level 35 | 55,610 | 5 |
| Issue 10 EX-2 · Battle 1 | Lucidscape | Plant | Insight III Level 1 | 80,106 | 6 |
| Issue 14 EX-1 · Battle 2 | Lucidscape | Spirit | Insight II Level 35 | 55,610 | 1 |
| Issue 16 EX-1 · Battle 2 | Lucidscape | Beast | Insight II Level 35 | 55,610 | 7 |
| Issue 18 EX-1 · Battle 2 | Lucidscape | Beast | Insight II Level 35 | 65,620 | 7 |
| Issue 21 EX-1 · Battle 2 | Lucidscape | Mineral | Insight II Level 35 | 55,610 | 4 |

## Description

> A master of the critters devouring the Dust. I never expected this little thing around. This is too strange, seriously!!!

## Skill set 1

4TH-20 · Story Mode, 4TH-20 · Hard Mode, LP-01 · The Poussiere, LP-02 · The Poussiere, Issue 14 EX-1 · Battle 2 · Lucidscape

### Passive

**Dustseeker Smell**: Attacks against enemies with HP below 30% enjoy DMG Dealt +15%.

### Incantation

**Playful Mindset · Rank 1**: 1-target attack. Deals 150% Mental DMG. HP +(the caster's ATK ×40%) for the ally with the lowest HP.

**Playful Mindset · Rank 2**: 1-target attack. Deals 225% Mental DMG. HP +(the caster's ATK ×60%) for the ally with the lowest HP.

**Golden Atmosphere · Rank 1**: Mass attack. Deals 150% Mental DMG to 2 enemies.

**Golden Atmosphere · Rank 2**: Mass attack. Deals 150% Mental DMG to 2 enemies. Inflicts Moxie -1 on the targets hit.

### Ultimate

**Property and Expression**: Mass attack. Deals 300% Mental DMG to all enemies. After attacking, inflicts 1 stack of \[Weakness\] on the targets.

## Skill set 2

Issue 33 EX-6 · Battle 1 · Limbo, Issue 37 EX-6 · Battle 1 · Limbo

### Passive

**Dustseeker Smell**: Attacks against enemies with HP below 30% enjoy DMG Dealt +15%.

**Continuous Action I**: AP +1.

**Balanced Scales**: For every 10% difference in HP between self and other allies, DMG Dealt +10% and DMG Taken -10%.

### Incantation

**Playful Mindset · Rank 1**: 1-target attack. Deals 150% Mental DMG. HP +(the caster's ATK ×40%) for the ally with the lowest HP.

**Playful Mindset · Rank 2**: 1-target attack. Deals 225% Mental DMG. HP +(the caster's ATK ×60%) for the ally with the lowest HP.

**Golden Atmosphere · Rank 1**: Mass attack. Deals 150% Mental DMG to 2 enemies.

**Golden Atmosphere · Rank 2**: Mass attack. Deals 150% Mental DMG to 2 enemies. Inflicts Moxie -1 on the targets hit.

### Ultimate

**Property and Expression**: Mass attack. Deals 300% Mental DMG to all enemies. After attacking, inflicts 1 stack of \[Weakness\] on the targets.

## Skill set 3

Issue 34 EX-6 · Battle 1 · Limbo, Issue 51 EX-5 · Battle 2 · Limbo

### Passive

**Dustseeker Smell**: Attacks against enemies with HP below 30% enjoy DMG Dealt +15%.

**Continuous Action I**: AP +1.

**Balanced Scales**: For every 10% difference in HP between self and other allies, DMG Dealt +10% and DMG Taken -10%.

### Incantation

**Playful Mindset · Rank 1**: 1-target attack. Deals 150% Mental DMG. HP +(the caster's ATK ×40%) for the ally with the lowest HP.

**Playful Mindset · Rank 2**: 1-target attack. Deals 225% Mental DMG. HP +(the caster's ATK ×60%) for the ally with the lowest HP.

**Golden Atmosphere · Rank 1**: Mass attack. Deals 150% Mental DMG to 2 enemies.

**Golden Atmosphere · Rank 2**: Mass attack. Deals 150% Mental DMG to 2 enemies. Inflicts Moxie -1 on the targets hit.

### Ultimate

**Property and Expression**: Mass attack. Deals 300% Mental DMG to all enemies. After attacking, inflicts 1 stack of \[Weakness\] on the targets.

## Skill set 4

Issue 1 EX-1 · Battle 2 · Lucidscape, Issue 3 EX-1 · Battle 1 · Lucidscape, Issue 21 EX-1 · Battle 2 · Lucidscape

### Passive

**Dustseeker Smell**: Attacks against enemies with HP below 30% enjoy DMG Dealt +15%.

### Incantation

**Playful Mindset · Rank 1**: 1-target attack. Deals 150% Mental DMG. HP +(the caster's ATK ×40%) for the ally with the lowest HP.

**Playful Mindset · Rank 2**: 1-target attack. Deals 225% Mental DMG. HP +(the caster's ATK ×60%) for the ally with the lowest HP.

**Golden Atmosphere · Rank 1**: Mass attack. Deals 150% Mental DMG to 2 enemies.

**Golden Atmosphere · Rank 2**: Mass attack. Deals 150% Mental DMG to 2 enemies. Inflicts Moxie -1 on the targets hit.

### Ultimate

**Property and Expression**: Mass attack. Deals 300% Mental DMG to all enemies. After attacking, inflicts 1 stack of \[Weakness\] on the targets.

## Skill set 5

Issue 5 EX-1 · Battle 2 · Lucidscape

### Passive

**Dustseeker Smell**: Attacks against enemies with HP below 30% enjoy DMG Dealt +15%.

### Incantation

**Playful Mindset · Rank 1**: 1-target attack. Deals 150% Mental DMG. HP +(the caster's ATK ×40%) for the ally with the lowest HP.

**Playful Mindset · Rank 2**: 1-target attack. Deals 225% Mental DMG. HP +(the caster's ATK ×60%) for the ally with the lowest HP.

**Golden Atmosphere · Rank 1**: Mass attack. Deals 150% Mental DMG to 2 enemies.

**Golden Atmosphere · Rank 2**: Mass attack. Deals 150% Mental DMG to 2 enemies. Inflicts Moxie -1 on the targets hit.

### Ultimate

**Property and Expression**: Mass attack. Deals 300% Mental DMG to all enemies. After attacking, inflicts 1 stack of \[Weakness\] on the targets.

## Skill set 6

Issue 10 EX-2 · Battle 1 · Lucidscape

### Passive

**Dustseeker Smell**: Attacks against enemies with HP below 30% enjoy DMG Dealt +15%.

### Incantation

**Playful Mindset · Rank 1**: 1-target attack. Deals 150% Mental DMG. HP +(the caster's ATK ×40%) for the ally with the lowest HP.

**Playful Mindset · Rank 2**: 1-target attack. Deals 225% Mental DMG. HP +(the caster's ATK ×60%) for the ally with the lowest HP.

**Golden Atmosphere · Rank 1**: Mass attack. Deals 150% Mental DMG to 2 enemies.

**Golden Atmosphere · Rank 2**: Mass attack. Deals 150% Mental DMG to 2 enemies. Inflicts Moxie -1 on the targets hit.

### Ultimate

**Property and Expression**: Mass attack. Deals 300% Mental DMG to all enemies. After attacking, inflicts 1 stack of \[Weakness\] on the targets.

## Skill set 7

Issue 16 EX-1 · Battle 2 · Lucidscape, Issue 18 EX-1 · Battle 2 · Lucidscape

### Passive

**Dustseeker Smell**: Attacks against enemies with HP below 30% enjoy DMG Dealt +15%.

### Incantation

**Playful Mindset · Rank 1**: 1-target attack. Deals 150% Mental DMG. HP +(the caster's ATK ×40%) for the ally with the lowest HP.

**Playful Mindset · Rank 2**: 1-target attack. Deals 225% Mental DMG. HP +(the caster's ATK ×60%) for the ally with the lowest HP.

**Golden Atmosphere · Rank 1**: Mass attack. Deals 150% Mental DMG to 2 enemies.

**Golden Atmosphere · Rank 2**: Mass attack. Deals 150% Mental DMG to 2 enemies. Inflicts Moxie -1 on the targets hit.

### Ultimate

**Property and Expression**: Mass attack. Deals 300% Mental DMG to all enemies. After attacking, inflicts 1 stack of \[Weakness\] on the targets.

## Statuses

- **Weakness**: DMG Bonus -25% when attacking (reduced by 1 stack on trigger).

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Lordbuncle | 卡邦克鲁之主 | 卡邦克魯之主 | ロード・カーバンクル | 카벙클의 왕 |
