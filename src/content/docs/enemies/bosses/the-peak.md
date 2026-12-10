---
title: "The Peak"
description: "The Peak is a Beast boss that deals Reality DMG, met in Limbo."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "大廈的頂點"
  - "大厦的顶点"
  - "ビルの頂点"
  - "건물 꼭대기"
sources:
  - title: "re1999-data, mainland client 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, mainland client 113.0.1422: CharacterDataConfig.lua (the HP of an enemy)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data, mainland client 113.0.1422: WeekwalkElementInfoMO.lua (Limbo)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk/model/WeekwalkElementInfoMO.lua
  - title: "re1999-data-global, global client 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.json and the text in each language"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| Field | Value |
| --- | --- |
| Afflatus | Beast |
| Damage | Reality |
| Met in | [Limbo](/enemies/limbo/) |

## Stages

| Stage | Mode | Level | HP |
| --- | --- | --- | --- |
| Issue 49 EX-6 · Battle 1 | Limbo | Insight III Level 20 | 128,815 |

## Description

> She always manages to find the best coping strategy in troubling times. In her own words, the higher the tide, the more likely it is to reach the summit.

## Skills

### Passive

**Winter Period**: When entering battle and at the end of the round, enters \[Freeze\] status. When in \[Freeze\] status, DMG Taken Reduction +15%.

**New Tactics**: At the start of every 2 rounds, if in \[Freeze\] status, gains 1 stack of \[Unsparing\] (stackable); if not in \[Freeze\] status, casts \[A New Wave\].

**Orator**: When entering battle, Moxie +5.

### Incantation

**Old Idea · Rank 1**: 1-target attack. Deals 120% Reality DMG plus (the caster's Reality DEF ×80%) Genesis DMG.

**Old Idea · Rank 2**: 1-target attack. Deals 180% Reality DMG plus (the caster's Reality DEF ×120%) Genesis DMG. If the caster has an active \[Shield\] after the attack, Moxie +1 to the caster.

**A New Wave · Rank 1**: Mass buff. Grants a Shield with (the user's Reality DEF x150%) HP to all allies for 2 rounds.

**A New Wave · Rank 2**: Mass buff. Grants a Shield with (the user's Reality DEF x225%) HP to all allies for 2 rounds.

### Ultimate

**The Future Is Near**: Self counter. Enters \[Taunt\] and \[Fanged Partner\] statuses and gains Control Immunity and Riposte: when attacked, deals 100% Reality DMG and (Reality DEF ×100%) Genesis DMG. Lasts 2 rounds.

## Statuses

- **Freeze**: Cannot act. Dispels the effect after taking Mental DMG attack.
- **Unsparing**: DMG Dealt +5% (up to 50 stacks, undispellable).
- **A New Wave**: Mass buff. Grants a Shield with (the user's Reality DEF x225%) HP to all allies for 2 rounds.
- **Shield**: Blocks certain DMG for a certain duration.
- **Taunt**: Draws the enemy's attention. When taking certain attacks, becomes the priority of the attacks.
- **Fanged Partner**: Immune to \[Control\]. Ripostes when the caster is attacked. The Riposte is regarded as 1 extra action.
- **Control**: Statuses that limit characters' actions: Daze, Petrify, Nightmare, Freeze, Disarm, Silence, Seal.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| The Peak | 大厦的顶点 | 大廈的頂點 | ビルの頂点 | 건물 꼭대기 |
