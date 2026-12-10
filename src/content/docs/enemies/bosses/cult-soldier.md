---
title: "Cult Soldier"
description: "Cult Soldier is a Mineral boss that deals Reality DMG, met in Lucidscape."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "秩序神教士兵"
  - "コスモスの兵士"
  - "코스모스 교단 병사"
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
| Issue 7 EX-4 · Battle 1 | Lucidscape | Insight III Level 45 | 530,206 |

## Description

> A soldier who serves the Cult of Kosmos.
>
> He doesn't understand the true meaning of chaos or order, but he understands Deimos's wrath.

## Skills

### Passive

**Cooperation Experience**: When being attacked, for every ally on the field, DMG Taken -15%.

**Public Attention**: After taking an \[Assassination\] attack, increases other allies' \[Detection\] level. Triggers up to 1 time per round.

**For Kosmos**: When entering battle and at the start of every 3 rounds, gains \[Hail Kosmos\]. Dispels the effect after being attacked by an \[Assassination\] attack.

### Incantation

**Poke · Rank 1**: 1-target attack. Deals 160% Reality DMG. If the target is in \[Stats Down\], \[Neg Status\], or \[Control\] status, this attack deals 80% extra Reality DMG.

**Poke · Rank 2**: 1-target attack. Deals 240% Reality DMG. If the target is in \[Stats Down\], \[Neg Status\], or \[Control\] status, this attack deals 80% extra Reality DMG.

**Sneak Attack · Rank 1**: 1-target attack. Deals 200% Reality DMG. Inflicts \[Nasty Wound\] for 2 rounds on the target hit.

**Sneak Attack · Rank 2**: 1-target attack. Deals 300% Reality DMG. Inflicts \[Nasty Wound\] for 2 rounds on the target hit.

### Ultimate

**Conquest of Kosmos**: Mass attack. Deals 250% Reality DMG to all enemies. Inflicts 3 stacks of \[Blunted\] on the targets hit.

## Statuses

- **Assassination**: For every 100 points of Critical Technique the attacker has more than the target, the attack gains an additional Final DMG Dealt +5%.
- **Detection**: When taking an \[Assassination\] attack, DMG Taken +50%.

  When at low or 0 Detection level, taking any attack triggers \[Assassination\].

  When at middle of high Detection level, DMG Taken -30%.

  When at high Detection level, gains a \[Shield\] with (own Max HP x30%) HP. When the \[Shield\] is broken, Detection level is reset to 0.
- **Hail Kosmos**: Incantation Might +40%, Penetration Rate +30%.
- **Control**: Statuses that limit characters' actions: Daze, Petrify, Nightmare, Freeze, Disarm, Silence, Seal.
- **Nasty Wound**: Healing Taken -50%.
- **Blunted**: DMG Dealt -25% (-1 stack when scoring a critical hit with an incantation).
- **Shield**: Blocks certain DMG for a certain duration.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Cult Soldier | 秩序神教士兵 | 秩序神教士兵 | コスモスの兵士 | 코스모스 교단 병사 |
