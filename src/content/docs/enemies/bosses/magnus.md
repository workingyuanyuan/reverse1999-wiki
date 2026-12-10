---
title: "Magnus"
description: "Magnus is an Intellect and Star boss that deals Reality DMG, met in 10TH and Limbo."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "The skills of Magnus differ from stage to stage."
lastVerified: 2026-12-09
aliases:
  - "馬格努斯巨獸"
  - "马格努斯巨兽"
  - "巨獣マグヌス"
  - "매그너스 괴수"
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
  - title: "Reverse: 1999 Wiki (Fandom), Magnus (Enemy), revision 108053"
    url: https://reverse1999.fandom.com/wiki/Magnus_(Enemy)?oldid=108053
---
| Field | Value |
| --- | --- |
| Afflatus | Intellect, Star |
| Damage | Reality |
| Met in | [10TH Paradise Regained](/enemies/10th/), [Limbo](/enemies/limbo/) |

## Stages

| Stage | Mode | Afflatus | Level | HP | Skill set |
| --- | --- | --- | --- | --- | --- |
| 10TH-04 | Story Mode | Intellect | Insight III Level 1 | 26,699 | 1 |
| 10TH-04 | Hard Mode | Intellect | Insight III Level 30 | 31,176 | 2 |
| Issue 55 EX-6 · Battle 2 | Limbo | Star | Insight III Level 20 | 201,085 | 3 |

## Description

> A distant kin of Gorgon the Sea Monster—a legend feared by every captain and sailor. Do not approach. Do not look at it! It can consume everything—your body, your memories, your will—and then the sea will calm, as if nothing ever happened.

## Skill set 1

10TH-04 · Story Mode

### Passive

**Current's Weal**: DMG Taken -40%. Genesis DMG Taken +100%.

**All Tapped Out**: Ultimate only consumes 3 Moxie. Aftercasting Ultimate 2 times, gains \[Prostration\].

**Gaze from the Abyss**: At the end of the round, if there are fewer than 2 \[Mutant Olitiau\] present, summons 1 \[Mutant Olitiau\]. When an ally deals damage, the user's HP +(DMG Dealt x20%).

**Swarming**: When entering battle, gains 12 stacks of \[Cold Resistance\].

### Incantation

**Tectonic Tremor · Rank 1**: 1-target buff. Grants 1 stack of \[Rousing Morale\] to a random ally. If in \[Prostration\], effect changes to: recovers 5% of Max HP and devours 1 random ally to recover additional 5% of Max HP.

**Tectonic Tremor · Rank 2**: 1-target buff. Grants 2 stacks of \[Rousing Morale\] to a random ally. If in \[Prostration\], effect changes to: recovers 8% of Max HP and devours 1 random ally to recover additional 5% of Max HP.

### Ultimate

**Gaze of the Unknowable**: Mass buff. Grants other allies a \[Shield\] with (the user's ATK x100%) HP. When an enemy is inflicted with \[Cold\] or \[Freeze\], the \[Shield\] is increased to (the user's ATK x200%) HP.

## Skill set 2

10TH-04 · Hard Mode

### Passive

**Current's Weal**: DMG Taken -40%. Genesis DMG Taken +100%.

**All Tapped Out**: Ultimate only consumes 3 Moxie. Aftercasting Ultimate 2 times, gains \[Prostration\].

**Gaze from the Abyss**: At the end of the round, if there are fewer than 2 \[Mutant Olitiau\] present, summons 1 \[Mutant Olitiau\]. When an ally deals damage, the user's HP +(DMG Dealt x20%).

**Swarming**: When entering battle, gains 12 stacks of \[Cold Resistance\].

### Incantation

**Tectonic Tremor · Rank 1**: 1-target buff. Grants 1 stack of \[Rousing Morale\] to a random ally. If in \[Prostration\], effect changes to: recovers 5% of Max HP and devours 1 random ally to recover additional 5% of Max HP.

**Tectonic Tremor · Rank 2**: 1-target buff. Grants 2 stacks of \[Rousing Morale\] to a random ally. If in \[Prostration\], effect changes to: recovers 8% of Max HP and devours 1 random ally to recover additional 5% of Max HP.

### Ultimate

**Gaze of the Unknowable**: Mass buff. Grants other allies a \[Shield\] with (the user's ATK x100%) HP. When an enemy is inflicted with \[Cold\] or \[Freeze\], the \[Shield\] is increased to (the user's ATK x200%) HP.

## Skill set 3

Issue 55 EX-6 · Battle 2 · Limbo

### Passive

**Current's Weal**: DMG Taken -40%. Genesis DMG Taken +100%.

**All Tapped Out**: Ultimate only consumes 3 Moxie. Aftercasting Ultimate 2 times, gains \[Prostration\].

**Foundation's Support**: After an enemy casts Ultimate, Foundation artillery support triggers. Deals (Magnus Beast's Max HP x5%) Genesis DMG to the Magnus Beast.

### Incantation

**Tectonic Tremor · Rank 1**: 1-target buff. Grants 1 stack of \[Rousing Morale\] to a random ally. If in \[Prostration\], effect changes to: recovers 5% of Max HP and devours 1 random ally to recover additional 5% of Max HP.

**Tectonic Tremor · Rank 2**: 1-target buff. Grants 2 stacks of \[Rousing Morale\] to a random ally. If in \[Prostration\], effect changes to: recovers 8% of Max HP and devours 1 random ally to recover additional 5% of Max HP.

### Ultimate

**Gaze of the Unknowable**: Mass buff. Grants other allies a \[Shield\] with (the user's ATK x100%) HP. When an enemy is inflicted with \[Cold\] or \[Freeze\], the \[Shield\] is increased to (the user's ATK x200%) HP.

## Statuses

- **Prostration**: DMG Taken Reduction -20% .
- **Mutant Olitiau**: With an aggressive appearance, this flying critter actually has a peaceful character. Since they could not leave home, what the Manus offers is indeed a great temptation to them. Now they are free to go to the next cage.
- **Cold Resistance**: Polar Natives are adapted to extreme cold, immune to \[Frigid\]. When taking Reality DMG, loses 1 stack.
- **Rousing Morale**: DMG Bonus +50% when attacking (reduced by 1 stack on trigger).
- **Shield**: Blocks certain DMG for a certain duration.
- **Cold**: When there are 2 stacks, turns into Freeze status or extends the duration of existing Freeze status for 1 round.
- **Freeze**: Cannot act. Dispels the effect after taking Mental DMG attack.
- **Frigid**: Affected by the cold environment, at the end of the round deals (Max HP x3%) Genesis DMG, and loses 1 stack after casting an incantation or Ultimate (stackable up to 8 times, down to 1 time, undispellable).

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Magnus | 马格努斯巨兽 | 馬格努斯巨獸 | 巨獣マグヌス | 매그너스 괴수 |
