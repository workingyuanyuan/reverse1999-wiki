---
title: "Black Bean King"
description: "Black Bean King is an Intellect and Star boss that deals Mental DMG, met in 7TH and Limbo."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "The skills of Black Bean King differ from stage to stage."
lastVerified: 2026-12-09
aliases:
  - "黑豆之王"
  - "黒豆キング"
  - "검은 콩의 왕"
sources:
  - title: "re1999-data, mainland client 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, mainland client 113.0.1422: CharacterDataConfig.lua (the HP of an enemy)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data, mainland client 113.0.1422: WeekwalkElementInfoMO.lua (Limbo)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk/model/WeekwalkElementInfoMO.lua
  - title: "re1999-data-global, global client 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.json and the text in each language"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
  - title: "Reverse: 1999 Story Compendium, commit 32bb097: the order of the main-story stages (stage codes)"
    url: https://github.com/VioletWilde/Reverse1999-Story-Compendium/tree/32bb0978c14b933df871cfc60f745fd2b5af9d6c
---
| Field | Value |
| --- | --- |
| Afflatus | Intellect, Star |
| Damage | Mental |
| Met in | [7TH Vereinsamt](/enemies/7th/), [Limbo](/enemies/limbo/) |

## Stages

| Stage | Mode | Afflatus | Level | HP | Skill set |
| --- | --- | --- | --- | --- | --- |
| 7TH-12 | Story Mode | Intellect | Insight II Level 50 | 41,707 | 1 |
| 7TH-12 | Hard Mode | Intellect | Insight III Level 30 | 62,605 | 1 |
| Issue 31 EX-6 · Battle 2 | Limbo | Star | Insight III Level 20 | 120,547 | 2 |
| Issue 32 EX-6 · Battle 2 | Limbo | Star | Insight III Level 20 | 120,547 | 2 |

## Description

> The embodiment of the taboo, from the precept "Do not eat beans."
>
> Here sits the king, foolish and familiar, yet authoritative and unyielding. There is only one way to get past him.

## Skill set 1

7TH-12 · Story Mode, 7TH-12 · Hard Mode

### Passive

**Feast of Beans**: When entering battle and at the end of the round, inflicts \[Bean Revulsion\] on a random enemy for 1 round. When another ally dies, loses (Max HP x50%) HP.

**Black Bean Shell**: When being attacked by Mental DMG, DMG Taken -30% and inflicts 1 stack of \[Bean Allergy\] on source of damage.

### Incantation

**Exerting Authority · Rank 1**: 1-target attack. Deals 200% Mental DMG. Penetration Rate +50% for this attack.

**Guilty Verdict · Rank 1**: Mass attack. Deals 150% Mental DMG to 2 enemies. Penetration Rate +50% for this attack.

### Ultimate

**Clenched Lips**: Mass attack. Deals 300% Mental DMG to all enemies. If the target is in the \[Severe Bean Allergy\] status, inflicts the \[Daze\] status on them for 2 rounds.

## Skill set 2

Issue 31 EX-6 · Battle 2 · Limbo, Issue 32 EX-6 · Battle 2 · Limbo

### Passive

**Feast of Beans**: When entering battle and at the end of the round, inflicts \[Bean Revulsion\] on a random enemy for 1 round. When another ally dies, loses (Max HP x50%) HP.

**Black Bean Shell**: When being attacked by Mental DMG, DMG Taken -30% and inflicts 1 stack of \[Bean Allergy\] on source of damage.

### Incantation

**Exerting Authority · Rank 1**: 1-target attack. Deals 200% Mental DMG. Penetration Rate +50% for this attack.

**Guilty Verdict · Rank 1**: Mass attack. Deals 150% Mental DMG to 2 enemies. Penetration Rate +50% for this attack.

### Ultimate

**Clenched Lips**: Mass attack. Deals 300% Mental DMG to all enemies. If the target is in the \[Severe Bean Allergy\] status, inflicts the \[Daze\] status on them for 2 rounds.

## Statuses

- **Bean Revulsion**: Cannot gain Moxie. After taking an action, Moxie -1.
- **Bean Allergy**: DMG Dealt -5%. DMG Taken +5%. After 5 stacks, change to \[Severe Bean Allergy\].
- **Severe Bean Allergy**: DMG Dealt -25% and DMG Taken +25%. After taking an action, take (Current HP x15%) Genesis DMG (undispellable, can no longer gain Bean Allergy).
- **Daze**: Cannot act.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Black Bean King | 黑豆之王 | 黑豆之王 | 黒豆キング | 검은 콩의 왕 |
