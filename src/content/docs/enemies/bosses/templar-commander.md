---
title: "Templar Commander"
description: "Templar Commander is a Mineral boss that deals Reality DMG, met in Lucidscape."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "聖殿騎士·長官"
  - "圣殿骑士·长官"
  - "テンプル騎士・隊長"
  - "템플 기사단·단장"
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
| Afflatus | Mineral |
| Damage | Reality |
| Met in | [Lucidscape](/enemies/lucidscape/) |

## Stages

| Stage | Mode | Level | HP |
| --- | --- | --- | --- |
| Issue 7 EX-4 · Battle 1 | Lucidscape | Insight III Level 45 | 369,170 |

## Description

> A Templar commander.
>
> His orders are obeyed immediately and without question.

## Skills

### Passive

**Among the Poleis**: Upon reaching max \[Detection\], summons 1 Templar Soldier (up to 2 allies can exist on the field).

**Blood Oath**: At the start of the round, if there are other allies, gains DMG Taken -20% for 1 round.

When defeated, inflicts DMG Taken +50% on other allies for 2 rounds.

**Detection**: When taking an \[Assassination\] attack, DMG Taken +50%.

Increase Detection level every round.

When at low or 0 Detection level, taking any attack triggers \[Assassination\].

When at middle or high Detection level, DMG Taken -30%.

When at high Detection level, gain a \[Shield\] with (own Max HP x30%) HP. When the \[Shield\] is broken, Detection level is reset to 0.

### Incantation

**Commander's Mark · Rank 1**: 1-target attack. Deals 200% Reality DMG. Grants DMG Dealt +20% to all allies for 2 rounds.

**Commander's Mark · Rank 2**: 1-target attack. Deals 300% Reality DMG. Grants DMG Dealt +20% to all allies for 2 rounds.

**Commander's Will · Rank 1**: 1-target attack. Deals 200% Reality DMG. Grants DMG Taken -20% to all allies for 2 rounds.

**Commander's Will · Rank 2**: 1-target attack. Deals 300% Reality DMG. Grants DMG Taken -20% to all allies for 2 rounds.

### Ultimate

**Manipulator's Suppression**: Mass attack. Deal 250% Reality DMG to all enemies and make all other allies perform follow-up attacks.

## Statuses

- **Detection**: When taking an \[Assassination\] attack, DMG Taken +50%.

  When at low or 0 Detection level, taking any attack triggers \[Assassination\].

  When at middle of high Detection level, DMG Taken -30%.

  When at high Detection level, gains a \[Shield\] with (own Max HP x30%) HP. When the \[Shield\] is broken, Detection level is reset to 0.
- **Assassination**: For every 100 points of Critical Technique the attacker has more than the target, the attack gains an additional Final DMG Dealt +5%.
- **Shield**: Blocks certain DMG for a certain duration.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Templar Commander | 圣殿骑士·长官 | 聖殿騎士·長官 | テンプル騎士・隊長 | 템플 기사단·단장 |
