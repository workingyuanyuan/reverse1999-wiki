---
title: "White Rooster Guardian"
description: "White Rooster Guardian is a Star boss that deals Reality DMG, met in Limbo."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "白公雞衛士"
  - "白公鸡卫士"
  - "白いおんどりの守護者"
  - "수탉 호위병"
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
| Afflatus | Star |
| Damage | Reality |
| Met in | [Limbo](/enemies/limbo/) |

## Stages

| Stage | Mode | Level | HP |
| --- | --- | --- | --- |
| Issue 31 EX-6 · Battle 2 | Limbo | Insight III Level 20 | 108,076 |
| Issue 32 EX-6 · Battle 2 | Limbo | Insight III Level 20 | 108,076 |

## Description

> The manifestation of the taboo, from the precept "Do not touch the white rooster."
>
> Here stands the knight, sword in hand. He is strange and silent, but also stubborn and uncompromising. There is only one way to get past him.

## Skills

### Passive

**Crow of the Brave**: At the end of the round, if an ally's HP percentage is lower than self, enters the \[Taunt\] status for 1 round, then evenly distributes the HP of all allies to equalize their HP percentage.

**Red-combed Knight**: When being attacked by Reality DMG, DMG Taken -30% and ripostes with a rank 1 incantation. When taking Mental DMG, dispels the \[Taunt\] status from self.

### Incantation

**Shield of Authority · Rank 1**: 1-target attack. Dispels all \[Stats Up\], \[Pos Status\], and \[Counter\] statuses from the target and deals 200% Reality DMG to them.

**Sword of Tenet · Rank 1**: Mass attack. Deals 150% Reality DMG to 2 enemies. Grants Moxie +1 to self.

### Ultimate

**Loud Declaration**: Self buff. Enters the \[Taunt\] and \[Whiteplume Guard\] statuses permanently.

## Statuses

- **Taunt**: Draws the enemy's attention. When taking certain attacks, becomes the priority of the attacks.
- **Counter**: Grants continuous Counter. Effect is triggered When the caster is attacked.
- **Whiteplume Guard**: ATK +15%, Reality DEF +30%, and Leech Rate +30%. Immune to \[Control\], cannot gain Moxie.
- **Control**: Statuses that limit characters' actions: Daze, Petrify, Nightmare, Freeze, Disarm, Silence, Seal.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| White Rooster Guardian | 白公鸡卫士 | 白公雞衛士 | 白いおんどりの守護者 | 수탉 호위병 |
