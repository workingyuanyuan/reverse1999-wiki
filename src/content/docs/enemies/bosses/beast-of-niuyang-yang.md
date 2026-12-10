---
title: "Beast of Niuyang · Yang"
description: "Beast of Niuyang · Yang is a Star boss that deals Reality DMG, met in Isle of Echoes."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "杻陽之獸·陽"
  - "杻阳之兽·阳"
  - "杻陽の獣・陽"
  - "축양의 야수·양"
sources:
  - title: "re1999-data, mainland client 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, tower_boss.json, tower_boss_episode.json, tower_boss_time.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, mainland client 113.0.1422: CharacterDataConfig.lua (the HP of an enemy)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data, mainland client 113.0.1422: TowerConfig.lua (Isle of Echoes)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/tower/config/TowerConfig.lua
  - title: "re1999-data, mainland client 113.0.1422: TowerEpisodeMo.lua (Isle of Echoes)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/tower/model/TowerEpisodeMo.lua
  - title: "re1999-data-global, global client 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, tower_boss.json, tower_boss_episode.json, tower_boss_time.json and the text in each language"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| Field | Value |
| --- | --- |
| Afflatus | Star |
| Damage | Reality |
| Met in | [Isle of Echoes](/enemies/isle-of-echoes/) |

## Stages

| Stage | Mode | Level | HP |
| --- | --- | --- | --- |
| Mountain Ghost 10 | Isle of Echoes | Insight III Level 40 | 308,337 |

## Description

> A creation resembling a mythical beast.
>
> Through countless years, in the glow of firelight and cooking smoke, they finally caught the spark and built its temple.

## Skills

### Passive

**Auto Riposte II**: DMG Taken Reduction +40%, Genesis DMG Taken +40%; after being attacked by a rank 1/2 incantation as the main target, riposte with a rank 1 \[Fiery Footfalls\].

**Sear-Touched Body**: When being attacked by a rank 1/2/3 incantation, gain 2/1/0 Moxie for self, while the source of damage gains 0/1/2 Moxie.

**Jointed Mobility**: When attacking, DMG Bonus +30%. When attacking, if holding 3 or more instances of \[Poison\] on self, DMG Bonus -60%.

### Incantation

**Fiery Footfalls · Rank 1**: 1-target attack. Deals 180% Reality DMG. If the target is in \[Heatburn\] status, inflicts \[Disarm\] on the target for 1 round.

**Fiery Footfalls · Rank 2**: 1-target attack. Deals 210% Reality DMG. If the target is in \[Heatburn\] status, inflicts \[Disarm\] on the target for 1 round.

**Unquenchable Inferno · Rank 1**: Mass attack. Deals 120% Reality DMG to 2 enemies. If the target is in \[Heatburn\] status, inflicts \[Fragility\] on the targets for 1 round.

**Unquenchable Inferno · Rank 2**: Mass attack. Deals 140% Reality DMG to 2 enemies. If the target is in \[Heatburn\] status, inflicts \[Fragility\] on the targets for 1 round.

### Ultimate

**World Ignition**: Mass attack. Deals 300% Reality DMG to all enemies. Inflicts 2 stack of \[Heatburn\] on the targets hit.

## Statuses

- **Fiery Footfalls**: 1-target attack. Deals 180% Reality DMG. If the target is in \[Heatburn\] status, inflicts \[Disarm\] on the target for 1 round.
- **Poison**: At the end of the round, takes Genesis DMG based on the user's ATK (stackable).
- **Heatburn**: ATK +5%; at the end of the round, take (own Max HP x8%) Genesis DMG (effect stackable, removed after casting an incantation on Beast of Niuyang · Yin).
- **Disarm**: Cannot cast Attack-type incantations.
- **Fragility**: When attacked, DMG Taken Reduction -50% (-1 stack after trigger).

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Beast of Niuyang · Yang | 杻阳之兽·阳 | 杻陽之獸·陽 | 杻陽の獣・陽 | 축양의 야수·양 |
