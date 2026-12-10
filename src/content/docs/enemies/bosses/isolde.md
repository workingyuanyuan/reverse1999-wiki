---
title: "Isolde (Boss)"
description: "Isolde (Boss) is a Spirit and Star boss that deals Mental DMG, met in 6TH and Limbo."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "The skills of Isolde (Boss) differ from stage to stage."
lastVerified: 2026-12-09
aliases:
  - "伊索爾德（首領）"
  - "伊索尔德（首领）"
  - "イゾルデ（ボス）"
  - "이졸데 (보스)"
  - "Isolde"
  - "伊索爾德"
  - "伊索尔德"
  - "イゾルデ"
  - "이졸데"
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
| Afflatus | Spirit, Star |
| Damage | Mental |
| Met in | [6TH E lucevan le stelle](/enemies/6th/), [Limbo](/enemies/limbo/) |

## Stages

| Stage | Mode | Afflatus | Level | HP | Skill set |
| --- | --- | --- | --- | --- | --- |
| 6TH-10 | Story Mode | Spirit | Insight II Level 45 | 59,622 | 1 |
| 6TH-10 | Hard Mode | Spirit | Insight III Level 20 | 67,028 | 1 |
| Issue 51 EX-5 · Battle 1 | Limbo | Spirit | Insight III Level 10 | 38,661 | 1 |
| Issue 56 EX-7 · Battle 2 | Limbo | Star | Insight III Level 45 | 382,255 | 2 |

## Description

> A renowned actress and dutiful daughter of the Dittarsdorf family.
>
> Who am I? Who am I? Can someone please tell me?

## Skill set 1

6TH-10 · Story Mode, 6TH-10 · Hard Mode, Issue 51 EX-5 · Battle 1 · Limbo

### Passive

**Control Resistance**: When a round ends, if the caster is in \[Control\], the caster gains 1 stack of \[Control Resistance\].

**Curtain Call**: When being attacked, DMG Taken -80%; when another ally dies, lose (Max HP x33%) HP.

**Protect the Delicate**: After being attacked, other allies gain 2 stacks of \[Rousing Morale\] and recover (Missing HP x30%) HP.

### Incantation

**Twirling Melody · Rank 1**: Mass attack. Deals 120% Reality DMG to 2 enemies. Inflicts 2 stacks of \[Burn\] on the targets hit.

**Desired Freedom · Rank 1**: Mass debuff. Inflicts Critical DEF -15% and Reality DEF -15% on all enemies for 2 rounds.

### Ultimate

**Choking on Blood**: Inflict 10 stacks of Burn on the main target and 5 stacks of Burn on all other targets. Grant 1 stack of \[Rousing Morale\] to all allies, then cast \[Intermezzo\] as a follow-up attack, which gets Incantation Might +5% for every excess stack of Burn on the main target.

## Skill set 2

Issue 56 EX-7 · Battle 2 · Limbo

### Passive

**Control Resistance**: When a round ends, if the caster is in \[Control\], the caster gains 1 stack of \[Control Resistance\].

**Curtain Call**: When being attacked, DMG Taken -80%; when another ally dies, lose (Max HP x33%) HP.

**Protect the Delicate**: After being attacked, other allies gain 2 stacks of \[Rousing Morale\] and recover (Missing HP x30%) HP.

### Incantation

**Twirling Melody · Rank 1**: Mass attack. Deals 120% Reality DMG to 2 enemies. Inflicts 2 stacks of \[Burn\] on the targets hit.

**Desired Freedom · Rank 1**: Mass debuff. Inflicts Critical DEF -15% and Reality DEF -15% on all enemies for 2 rounds.

### Ultimate

**Choking on Blood**: Inflict 10 stacks of Burn on the main target and 5 stacks of Burn on all other targets. Grant 1 stack of \[Rousing Morale\] to all allies, then cast \[Intermezzo\] as a follow-up attack, which gets Incantation Might +5% for every excess stack of Burn on the main target.

## Statuses

- **Control**: Statuses that limit characters' actions: Daze, Petrify, Nightmare, Freeze, Disarm, Silence, Seal.
- **Control Resistance**: At 4 stacks, turns into permanent Control Immunity.
- **Rousing Morale**: DMG Bonus +50% when attacking (reduced by 1 stack on trigger).
- **Burn**: Healing Taken -15% (unstackable). At the end of the round, takes (the holder's ATK x4%) Genesis DMG (stackable up to 30 times, multiple stacks of Burn is regarded as 1 \[Neg Status\], removes 50% of the stacks when triggered).
- **Intermezzo**: Deals 50% Reality DMG to all enemies. For each stack of \[Burn\] on the target, this attack deals 10% additional Reality DMG.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Isolde | 伊索尔德 | 伊索爾德 | イゾルデ | 이졸데 |
