---
title: "\"Athenian\""
description: "\"Athenian\" is a Star boss that deals Reality DMG, met in Lucidscape."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "“雅典市民”"
  - "「アテナイの市民」"
  - "‘아테네 시민’"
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
| Afflatus | Star |
| Damage | Reality |
| Met in | [Lucidscape](/enemies/lucidscape/) |

## Stages

| Stage | Mode | Level | HP |
| --- | --- | --- | --- |
| Issue 7 EX-4 · Battle 2 | Lucidscape | Insight III Level 45 | 212,082 |

## Description

> A Cult soldier disguised as an Athenian.
>
> In the name of order, they will turn joy into chaos.

## Skills

### Passive

**Cooperative Disguise**: When being attacked, for every ally on the field, DMG Taken -15%.

**Swift Defense**: After taking an \[Assassination\] attack, greatly increases own \[Detection\] level. Triggers up to 1 time per round.

**For Kosmos**: When entering battle and at the start of every 3 rounds, gains \[Hail Kosmos\]. Dispels the effect after being attacked by an \[Assassination\] attack.

### Incantation

**Tackle · Rank 1**: 1-target attack. Deals 160% Mental DMG; if the target is not buffed by \[Stats Up\] or \[Pos Status\], deals 80% extra Mental DMG.

**Tackle · Rank 2**: 1-target attack. Deals 240% Mental DMG; if the target is not buffed by \[Stats Up\] or \[Pos Status\], deals 80% extra Mental DMG.

**Stomp · Rank 1**: 1-target attack. Deals 200% Mental DMG. After attacking, dispels 1 type of \[Stats Up\] and \[Pos Status\] from the target.

**Stomp · Rank 2**: 1-target attack. Deals 300% Mental DMG. After attacking, dispels 2 types of \[Stats Up\] and \[Pos Status\] from the target.

### Ultimate

**Disguise of Kosmos**: Mass attack. Deals 250% Mental DMG to all enemies. After attacking, dispels their \[Stats Up\] and \[Pos Status\].

## Statuses

- **Assassination**: For every 100 points of Critical Technique the attacker has more than the target, the attack gains an additional Final DMG Dealt +5%.
- **Detection**: When taking an \[Assassination\] attack, DMG Taken +50%.

  When at low or 0 Detection level, taking any attack triggers \[Assassination\].

  When at middle of high Detection level, DMG Taken -30%.

  When at high Detection level, gains a \[Shield\] with (own Max HP x30%) HP. When the \[Shield\] is broken, Detection level is reset to 0.
- **Hail Kosmos**: Incantation Might +40%, Penetration Rate +30%.
- **Shield**: Blocks certain DMG for a certain duration.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| "Athenian" | “雅典市民” | “雅典市民” | 「アテナイの市民」 | ‘아테네 시민’ |
