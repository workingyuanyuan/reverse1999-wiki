---
title: "Premonition of Falling"
description: "Premonition of Falling is a Spirit boss that deals Mental DMG, met in Lucidscape."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "墜落預感"
  - "坠落预感"
  - "墜落の予感"
  - "추락의 예감"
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
| Afflatus | Spirit |
| Damage | Mental |
| Met in | [Lucidscape](/enemies/lucidscape/) |

## Stages

| Stage | Mode | Level | HP |
| --- | --- | --- | --- |
| Issue 8 EX-3 · Battle 2 | Lucidscape | Insight III Level 20 | 257,136 |
| Issue 19 EX-3 · Battle 2 | Lucidscape | Insight III Level 20 | 257,136 |

## Description

> An imagination that cannot be contained.
>
> It's not about giving in to defeatism, but rather an obsession for rare experiences.

## Skills

### Passive

**Ritual Ripples Ⅰ**: After the caster casts an Ultimate, inflicts 1 stack of \[Rousing Morale\] on the caster.

### Incantation

**Scale Flame · Rank 1**: 1-target attack. Deals 160% Mental DMG. This attack gains Penetration Rate +30%.

**Scale Flame · Rank 2**: 1-target attack. Deals 240% Mental DMG. This attack gains Penetration Rate +30%.

**Ignition of Chaos · Rank 1**: Mass attack. Deals 150% Mental DMG to 2 enemies.

**Ignition of Chaos · Rank 2**: Mass attack. Deals 225% Mental DMG to 2 enemies.

### Ultimate

**Burned in the Wild**: Mass attack. Deals 270% Mental DMG to all enemies. This attack enjoys Penetration Rate +30%.

## Statuses

- **Rousing Morale**: DMG Bonus +50% when attacking (reduced by 1 stack on trigger).

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Premonition of Falling | 坠落预感 | 墜落預感 | 墜落の予感 | 추락의 예감 |
