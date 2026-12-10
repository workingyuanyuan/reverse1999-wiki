---
title: "Templar Axeman"
description: "Templar Axeman is a Mineral and Star boss that deals Reality DMG, met in Lucidscape."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "The skills of Templar Axeman differ from stage to stage."
lastVerified: 2026-12-09
aliases:
  - "聖殿騎士·斧兵"
  - "圣殿骑士·斧兵"
  - "テンプル騎士・斧兵"
  - "템플 기사단·도끼병"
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
| Afflatus | Mineral, Star |
| Damage | Reality |
| Met in | [Lucidscape](/enemies/lucidscape/) |

## Stages

| Stage | Mode | Afflatus | Level | HP | Skill set |
| --- | --- | --- | --- | --- | --- |
| Issue 7 EX-4 · Battle 1 | Lucidscape | Mineral | Insight III Level 45 | 192,015 | 1 |
| Issue 7 EX-4 · Battle 2 | Lucidscape | Star | Insight III Level 45 | 523,122 | 2 |

## Description

> An axe-wielding Templar.
>
> Bringing order sometimes demands violence and this axe thirsts for blood.

## Skill set 1

Issue 7 EX-4 · Battle 1 · Lucidscape

### Passive

**Sanctified Privilege**: When entering battle and at the start of every 2 rounds, if HP is above 50%, gains Reality and Mental DEF +50% for 2 rounds;

if HP is below 50%, removes 1 type of \[Stats Up\], and increases \[Detection\] level to maximum.

**Divine Synergy**: Shares 50% of other allies' DMG Taken from attacks.

**Gather Energy**: Upon reaching max \[Detection\], enters the \[Gather Energy\] status for 2 rounds. After losing the \[Gather Energy\] status, resets \[Detection\] level to 0.

**Detection**: When taking an \[Assassination\] attack, DMG Taken +50%.

Increase Detection level every round.

When at low or 0 Detection level, taking any attack triggers \[Assassination\].

When at middle or high Detection level, DMG Taken -30%.

When at high Detection level, gain a \[Shield\] with (own Max HP x30%) HP. When the \[Shield\] is broken, Detection level is reset to 0.

### Incantation

**Bulwark · Rank 1**: 1-target attack. Deals 200% Reality DMG. If HP is above 50%, gains \[Taunt\] for 1 round.

**Bulwark · Rank 2**: 1-target attack. Deals 300% Reality DMG. If HP is above 50%, gains \[Taunt\] for 1 round.

**Wary · Rank 1**: 1-target attack. Deals 200% Reality DMG. Increases own \[Detection\] level.

**Wary · Rank 2**: 1-target attack. Deals 300% Reality DMG. Increases own \[Detection\] level.

### Ultimate

**Manipulator's Judgment**: 1-target attack. Deals 300% Reality DMG. Gains DMG Taken -50% for 2 rounds.

## Skill set 2

Issue 7 EX-4 · Battle 2 · Lucidscape

### Passive

**Sanctified Privilege**: When entering battle and at the start of every 2 rounds, if HP is above 50%, gains Reality and Mental DEF +50% for 2 rounds;

if HP is below 50%, removes 1 type of \[Stats Up\], and increases \[Detection\] level to maximum.

**Divine Synergy**: Shares 50% of other allies' DMG Taken from attacks.

**Gather Energy**: Upon reaching max \[Detection\], enters the \[Gather Energy\] status for 2 rounds. After losing the \[Gather Energy\] status, resets \[Detection\] level to 0.

**Detection**: When taking an \[Assassination\] attack, DMG Taken +50%.

Increase Detection level every round.

When at low or 0 Detection level, taking any attack triggers \[Assassination\].

When at middle or high Detection level, DMG Taken -30%.

When at high Detection level, gain a \[Shield\] with (own Max HP x30%) HP. When the \[Shield\] is broken, Detection level is reset to 0.

### Incantation

**Bulwark · Rank 1**: 1-target attack. Deals 200% Reality DMG. If HP is above 50%, gains \[Taunt\] for 1 round.

**Bulwark · Rank 2**: 1-target attack. Deals 300% Reality DMG. If HP is above 50%, gains \[Taunt\] for 1 round.

**Wary · Rank 1**: 1-target attack. Deals 200% Reality DMG. Increases own \[Detection\] level.

**Wary · Rank 2**: 1-target attack. Deals 300% Reality DMG. Increases own \[Detection\] level.

### Ultimate

**Manipulator's Judgment**: 1-target attack. Deals 300% Reality DMG. Gains DMG Taken -50% for 2 rounds.

## Statuses

- **Detection**: When taking an \[Assassination\] attack, DMG Taken +50%.

  When at low or 0 Detection level, taking any attack triggers \[Assassination\].

  When at middle of high Detection level, DMG Taken -30%.

  When at high Detection level, gains a \[Shield\] with (own Max HP x30%) HP. When the \[Shield\] is broken, Detection level is reset to 0.
- **Gather Energy**: Cannot use incantations. After the channel ends, deals (the target's Max HP x20%) Reality DMG to a random enemy. For every 1 round the channel lasts, deals an additional (the target's Max HP x10%) Genesis DMG at the end of the channel. (removed after receiving 2 Assassination attacks).
- **Assassination**: For every 100 points of Critical Technique the attacker has more than the target, the attack gains an additional Final DMG Dealt +5%.
- **Shield**: Blocks certain DMG for a certain duration.
- **Taunt**: Draws the enemy's attention. When taking certain attacks, becomes the priority of the attacks.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Templar Axeman | 圣殿骑士·斧兵 | 聖殿騎士·斧兵 | テンプル騎士・斧兵 | 템플 기사단·도끼병 |
