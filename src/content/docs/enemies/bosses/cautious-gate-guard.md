---
title: "Cautious Gate Guard"
description: "Cautious Gate Guard is a Star boss that deals Reality DMG, met in Isle of Echoes."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "謹慎的城門郎"
  - "谨慎的城门郎"
  - "注意深い門番"
  - "신중한 성 문지기"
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
| Mountain Ghost 3 | Isle of Echoes | Insight III Level 1 | 168,974 |

## Description

> A dutiful city gatekeeper.
>
> A fine lock forged of copper and iron, impervious to flattery and bribery—only the wind can pass freely.

## Skills

### Passive

**Mighty Presence**: Gain 1 stack of \[Triumphal\] when attacked. After performing an action with over 4 stacks of \[Triumphal\], consume all \[Triumphal\] stacks for a follow-up attack.

**Horse Trainer I**: After taking an action, summon a red tailed striped horse, can trigger up to once per round; if holding 3 or more instances of \[Poison\] on self, the summon is disabled.

**Determined Defender**: At the start of the round, gain 2 stacks of \[Tough Defense II\]; when a \[Control\] status is removed from self, gain \[Control Immunity\] for 2 rounds.

### Incantation

**Forceful Expulsion · Rank 1**: 1-target attack. Deals 180% Reality DMG. Inflicts the \[Harried\] status on the target hit. Deals an additional Reality DMG +40% and removes \[Harried\] if the target is already in the \[Harried\] status.

**Forceful Expulsion · Rank 2**: 1-target attack. Deals 210% Reality DMG. Inflicts the \[Harried\] status on the target hit. Deals an additional Reality DMG +60% and removes \[Harried\] if the target is already in the \[Harried\] status.

**Unbending Spirit · Rank 1**: Self counter. Enters \[Taunt\] status for 2 rounds. Grants Reality DEF +25% to self for 2 rounds.

**Unbending Spirit · Rank 2**: Self counter. Enters \[Taunt\] status for 2 rounds. Grants Reality DEF +35% to self for 3 rounds.

### Ultimate

**Unrelenting Presence**: Mass attack. Deals 300% Reality DMG to all enemies. Grants DMG Dealt +30% to all allies for 2 rounds.

## Statuses

- **Triumphal**: Buff mark. Enhances certain incantation effects.
- **Poison**: At the end of the round, takes Genesis DMG based on the user's ATK (stackable).
- **Tough Defense II**: When being attacked, DMG Taken Reduction +50% (-1 stack after trigger, undispellable).
- **Control**: Statuses that limit characters' actions: Daze, Petrify, Nightmare, Freeze, Disarm, Silence, Seal.
- **Control Immunity**: Immune to \[Control\] (cannot be dispelled).
- **Harried**: Debuff mark. Triggers additional effects when receiving certain attacks.
- **Taunt**: Draws the enemy's attention. When taking certain attacks, becomes the priority of the attacks.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Cautious Gate Guard | 谨慎的城门郎 | 謹慎的城門郎 | 注意深い門番 | 신중한 성 문지기 |
