---
title: "Heinrich"
description: "Heinrich is a Spirit and Plant boss that deals Mental DMG, met in 6TH and Limbo."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "The skills of Heinrich differ from stage to stage."
lastVerified: 2026-12-09
aliases:
  - "海因里希"
  - "ハインリヒ"
  - "하인리히"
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
| Afflatus | Spirit, Plant |
| Damage | Mental |
| Met in | [6TH E lucevan le stelle](/enemies/6th/), [Limbo](/enemies/limbo/) |

## Stages

| Stage | Mode | Afflatus | Level | HP | Skill set |
| --- | --- | --- | --- | --- | --- |
| 6TH-21 | Story Mode | Spirit | Insight II Level 45 | 30,296 | 1 |
| 6TH-21 | Hard Mode | Spirit | Insight III Level 30 | 39,991 | 1 |
| Issue 27 EX-5 · Battle 2 | Limbo | Plant | Insight III Level 10 | 56,943 | 2 |
| Issue 28 EX-5 · Battle 2 | Limbo | Plant | Insight III Level 10 | 56,943 | 2 |
| Issue 59 EX-6 · Battle 1 | Limbo | Plant | Insight III Level 20 | 126,943 | 2 |

## Description

> One of the few who returned from the "Storm."
>
> And thus dreams were shattered, and a curtain of rain rose from the ground, creating a second river that mirrored its counterpart in the sky.

## Skill set 1

6TH-21 · Story Mode, 6TH-21 · Hard Mode

### Passive

**Set Designer**: After entering battle and at the start of every 3 rounds thereafter, deploy the Array \[Behind the Curtains\].

**Surpassing Excellence**: When being attacked by characters of Natural Afflatus, DMG Taken -30%.

### Incantation

**For Old Dreams · Rank 1**: 1-target attack. Deals 150% Mental DMG. Grants 1 stack of \[Incantation Origins\] to other allies.

**For Old Dreams · Rank 2**: 1-target attack. Deals 225% Mental DMG. Grants 1 stack of \[Incantation Origins\] to other allies.

**For Tomorrow · Rank 1**: Mass buff. Grants 1 stack of \[Sturdiness\] to all allies and 2 additional stacks of \[Incantation Origins\] to other allies.

**For Tomorrow · Rank 2**: Mass buff. Grants 2 stacks of \[Sturdiness\] to all allies and 3 additional stacks of \[Incantation Origins\] to other allies.

### Ultimate

**Declaration of Secession**: Mass attack. Deals 300% Mental DMG to all enemies. Inflicts Moxie -1 and the \[Disconcert\] status for 1 round on the targets hit.

## Skill set 2

Issue 27 EX-5 · Battle 2 · Limbo, Issue 28 EX-5 · Battle 2 · Limbo, Issue 59 EX-6 · Battle 1 · Limbo

### Passive

**Set Designer**: After entering battle and at the start of every 3 rounds thereafter, deploy the Array \[Behind the Curtains\].

### Incantation

**For Old Dreams · Rank 1**: 1-target attack. Deals 150% Mental DMG. Grants 1 stack of \[Incantation Origins\] to other allies.

**For Old Dreams · Rank 2**: 1-target attack. Deals 225% Mental DMG. Grants 1 stack of \[Incantation Origins\] to other allies.

**For Tomorrow · Rank 1**: Mass buff. Grants 1 stack of \[Sturdiness\] to all allies and 2 additional stacks of \[Incantation Origins\] to other allies.

**For Tomorrow · Rank 2**: Mass buff. Grants 2 stacks of \[Sturdiness\] to all allies and 3 additional stacks of \[Incantation Origins\] to other allies.

### Ultimate

**Declaration of Secession**: Mass attack. Deals 300% Mental DMG to all enemies. Inflicts Moxie -1 and the \[Disconcert\] status for 1 round on the targets hit.

## Statuses

- **Behind the Curtains**: All allies gain Penetration Rate +20%. After attacking, inflict 1 stack of \[Confusion\] on the target.
- **Incantation Origins**: The energy needed to attack.
- **Sturdiness**: When attacked, DMG Taken Reduction +25% (-1 stack after trigger).
- **Disconcert**: Cannot gain Moxie.
- **Confusion**: Critical Resist -25% (stackable, each stack timed independently).

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Heinrich | 海因里希 | 海因里希 | ハインリヒ | 하인리히 |
