---
title: "Thorny Alliance"
description: "Thorny Alliance is a boss that deals Reality DMG, met in 2ND and Lucidscape."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "The skills of Thorny Alliance differ from stage to stage."
lastVerified: 2026-12-09
aliases:
  - "帶刺的盟約"
  - "仙人掌魔精群"
  - "トゲトゲ盟約"
  - "가시 돋친 맹약"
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
| Afflatus | Plant, Mineral, Spirit, Intellect, Beast |
| Damage | Reality |
| Met in | [2ND Tender Is the Night](/enemies/2nd/), [Lucidscape](/enemies/lucidscape/) |

## Stages

| Stage | Mode | Afflatus | Level | HP | Skill set |
| --- | --- | --- | --- | --- | --- |
| 2ND-05 | Story Mode | Plant | Lv.22 | 4,260 | 1 |
| 2ND-05 | Hard Mode | Plant | Insight I Level 5 | 6,678 | 1 |
| Issue 1 EX-2 · Battle 2 | Lucidscape | Mineral | Insight III Level 1 | 79,284 | 2 |
| Issue 3 EX-2 · Battle 2 | Lucidscape | Spirit | Insight III Level 1 | 79,284 | 3 |
| Issue 4 EX-1 · Battle 1 | Lucidscape | Intellect | Insight II Level 35 | 58,752 | 4 |
| Issue 5 EX-1 · Battle 1 | Lucidscape | Plant | Insight II Level 35 | 58,752 | 1 |
| Issue 8 EX-1 · Battle 2 | Lucidscape | Spirit | Insight II Level 35 | 55,610 | 3 |
| Issue 9 EX-1 · Battle 2 | Lucidscape | Plant | Insight II Level 35 | 55,227 | 1 |
| Issue 11 EX-1 · Battle 1 | Lucidscape | Plant | Insight II Level 35 | 58,752 | 1 |
| Issue 16 EX-1 · Battle 1 | Lucidscape | Mineral | Insight II Level 35 | 58,752 | 2 |
| Issue 17 EX-2 · Battle 1 | Lucidscape | Plant | Insight III Level 1 | 78,752 | 1 |
| Issue 18 EX-2 · Battle 2 | Lucidscape | Beast | Insight III Level 1 | 78,752 | 5 |
| Issue 19 EX-1 · Battle 1 | Lucidscape | Beast | Insight II Level 35 | 58,752 | 5 |

## Description

> A union of Cacti, the manifestation of survival wisdom.
>
> Indeed, they're tender, fragile, trivial ... Then, they formed the alliance. I'm sure you're familiar with this part of the story.

## Skill set 1

2ND-05 · Story Mode, 2ND-05 · Hard Mode, Issue 5 EX-1 · Battle 1 · Lucidscape, Issue 9 EX-1 · Battle 2 · Lucidscape, Issue 11 EX-1 · Battle 1 · Lucidscape, Issue 17 EX-2 · Battle 1 · Lucidscape

### Passive

**Intimidating Stance**: When HP is below 30%, Critical Resist +30%.

### Incantation

**Many Plants · Rank 1**: Mass attack. Deals 120% Reality DMG to 2 enemies. If the target's HP is below 50%, this attack also deals 50% more Reality DMG.

**Many Plants · Rank 2**: Mass attack. Deals 180% Reality DMG to 2 enemies. If the target's HP is below 50%, this attack also deals 75% more Reality DMG.

**Many Rain · Rank 1**: Self counter for 2 rounds. When the caster is attacked, deals (the caster's ATK ×100%) Genesis DMG to the attacker.

**Many Rain · Rank 2**: Self counter for 2 rounds. Enters \[Taunt\] status. When the caster is attacked, deals (the caster's ATK ×100%) Genesis DMG to the attacker.

### Ultimate

**Prankster's Noise**: Mass attack. Deals 250% Reality DMG to all enemies. Inflicts Moxie -2 on the targets hit.

## Skill set 2

Issue 1 EX-2 · Battle 2 · Lucidscape, Issue 16 EX-1 · Battle 1 · Lucidscape

### Passive

**Intimidating Stance**: When HP is below 30%, Critical Resist +30%.

### Incantation

**Many Plants · Rank 1**: Mass attack. Deals 120% Reality DMG to 2 enemies. If the target's HP is below 50%, this attack also deals 50% more Reality DMG.

**Many Plants · Rank 2**: Mass attack. Deals 180% Reality DMG to 2 enemies. If the target's HP is below 50%, this attack also deals 75% more Reality DMG.

**Many Rain · Rank 1**: Self counter for 2 rounds. When the caster is attacked, deals (the caster's ATK ×100%) Genesis DMG to the attacker.

**Many Rain · Rank 2**: Self counter for 2 rounds. Enters \[Taunt\] status. When the caster is attacked, deals (the caster's ATK ×100%) Genesis DMG to the attacker.

### Ultimate

**Prankster's Noise**: Mass attack. Deals 250% Reality DMG to all enemies. Inflicts Moxie -2 on the targets hit.

## Skill set 3

Issue 3 EX-2 · Battle 2 · Lucidscape, Issue 8 EX-1 · Battle 2 · Lucidscape

### Passive

**Intimidating Stance**: When HP is below 30%, Critical Resist +30%.

### Incantation

**Many Plants · Rank 1**: Mass attack. Deals 120% Reality DMG to 2 enemies. If the target's HP is below 50%, this attack also deals 50% more Reality DMG.

**Many Plants · Rank 2**: Mass attack. Deals 180% Reality DMG to 2 enemies. If the target's HP is below 50%, this attack also deals 75% more Reality DMG.

**Many Rain · Rank 1**: Self counter for 2 rounds. When the caster is attacked, deals (the caster's ATK ×100%) Genesis DMG to the attacker.

**Many Rain · Rank 2**: Self counter for 2 rounds. Enters \[Taunt\] status. When the caster is attacked, deals (the caster's ATK ×100%) Genesis DMG to the attacker.

### Ultimate

**Prankster's Noise**: Mass attack. Deals 250% Reality DMG to all enemies. Inflicts Moxie -2 on the targets hit.

## Skill set 4

Issue 4 EX-1 · Battle 1 · Lucidscape

### Passive

**Intimidating Stance**: When HP is below 30%, Critical Resist +30%.

### Incantation

**Many Plants · Rank 1**: Mass attack. Deals 120% Reality DMG to 2 enemies. If the target's HP is below 50%, this attack also deals 50% more Reality DMG.

**Many Plants · Rank 2**: Mass attack. Deals 180% Reality DMG to 2 enemies. If the target's HP is below 50%, this attack also deals 75% more Reality DMG.

**Many Rain · Rank 1**: Self counter for 2 rounds. When the caster is attacked, deals (the caster's ATK ×100%) Genesis DMG to the attacker.

**Many Rain · Rank 2**: Self counter for 2 rounds. Enters \[Taunt\] status. When the caster is attacked, deals (the caster's ATK ×100%) Genesis DMG to the attacker.

### Ultimate

**Prankster's Noise**: Mass attack. Deals 250% Reality DMG to all enemies. Inflicts Moxie -2 on the targets hit.

## Skill set 5

Issue 18 EX-2 · Battle 2 · Lucidscape, Issue 19 EX-1 · Battle 1 · Lucidscape

### Passive

**Intimidating Stance**: When HP is below 30%, Critical Resist +30%.

### Incantation

**Many Plants · Rank 1**: Mass attack. Deals 120% Reality DMG to 2 enemies. If the target's HP is below 50%, this attack also deals 50% more Reality DMG.

**Many Plants · Rank 2**: Mass attack. Deals 180% Reality DMG to 2 enemies. If the target's HP is below 50%, this attack also deals 75% more Reality DMG.

**Many Rain · Rank 1**: Self counter for 2 rounds. When the caster is attacked, deals (the caster's ATK ×100%) Genesis DMG to the attacker.

**Many Rain · Rank 2**: Self counter for 2 rounds. Enters \[Taunt\] status. When the caster is attacked, deals (the caster's ATK ×100%) Genesis DMG to the attacker.

### Ultimate

**Prankster's Noise**: Mass attack. Deals 250% Reality DMG to all enemies. Inflicts Moxie -2 on the targets hit.

## Statuses

- **Taunt**: Draws the enemy's attention. When taking certain attacks, becomes the priority of the attacks.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Thorny Alliance | 仙人掌魔精群 | 帶刺的盟約 | トゲトゲ盟約 | 가시 돋친 맹약 |
