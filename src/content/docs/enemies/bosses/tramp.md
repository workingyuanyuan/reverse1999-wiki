---
title: "Tramp"
description: "Tramp is a Star and Beast boss that deals Reality DMG, met in Lucidscape."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "The skills of Tramp differ from stage to stage."
lastVerified: 2026-12-09
aliases:
  - "流浪者"
  - "ホームレス"
  - "부랑인"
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
| Afflatus | Star, Beast |
| Damage | Reality |
| Met in | [Lucidscape](/enemies/lucidscape/) |

## Stages

| Stage | Mode | Afflatus | Level | HP | Skill set |
| --- | --- | --- | --- | --- | --- |
| Issue 7 EX-1 · Battle 2 | Lucidscape | Star | Insight II Level 35 | 56,286 | 1 |
| Issue 15 EX-1 · Battle 2 | Lucidscape | Beast | Insight II Level 35 | 56,286 | 2 |

## Description

> An unkempt tramp who is still afraid to admit to his mistakes.
>
> He still has an obsession with his past and has never considered putting his faded fire axe away.

## Skill set 1

Issue 7 EX-1 · Battle 2 · Lucidscape

### Passive

**Dead End Ⅱ**: When HP is below 30%, Critical Rate and Critical DMG +30%.

### Incantation

**Disparaging · Rank 1**: 1-target attack. Deals 200% Reality DMG.

**Disparaging · Rank 2**: 1-target attack. Deals 200% Reality DMG. Inflicts the \[Bleed\] status for 1 round on the target hit.

**Self-Comforting · Rank 1**: 1-target attack. Deals 160% Reality DMG. This attack gains Leech Rate +30%.

**Self-Comforting · Rank 2**: 1-target attack. Deals 240% Reality DMG. This attack gains Leech Rate +30%.

### Ultimate

**Past Nightmares**: Mass attack. Dispels all \[Stats Up\] and \[Pos Status\] statuses from all enemies and deals 320% Reality DMG to them.

## Skill set 2

Issue 15 EX-1 · Battle 2 · Lucidscape

### Passive

**Dead End Ⅱ**: When HP is below 30%, Critical Rate and Critical DMG +30%.

### Incantation

**Disparaging · Rank 1**: 1-target attack. Deals 200% Reality DMG.

**Disparaging · Rank 2**: 1-target attack. Deals 200% Reality DMG. Inflicts the \[Bleed\] status for 1 round on the target hit.

**Self-Comforting · Rank 1**: 1-target attack. Deals 160% Reality DMG. This attack gains Leech Rate +30%.

**Self-Comforting · Rank 2**: 1-target attack. Deals 240% Reality DMG. This attack gains Leech Rate +30%.

### Ultimate

**Past Nightmares**: Mass attack. Dispels all \[Stats Up\] and \[Pos Status\] statuses from all enemies and deals 320% Reality DMG to them.

## Statuses

- **Bleed**: After action, takes (the caster's ATK ×100%) Genesis DMG.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Tramp | 流浪者 | 流浪者 | ホームレス | 부랑인 |
