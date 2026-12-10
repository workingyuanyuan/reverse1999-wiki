---
title: "Wary Munchalo"
description: "Wary Munchalo is a Star boss that deals Reality DMG, met in Isle of Echoes."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "警戒的慢慢吞"
  - "警戒するノロリン"
  - "경계의 식사"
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
| Mountain Ghost SP-2 | Isle of Echoes | Insight III Level 50 | 391,432 |

## Description

> A critter that's always chewing, chewing, chewing.
>
> Its appetite and digestion skills have made it an indispensable resident at the Critter Center.

## Skills

### Passive

**Gluttonous Appetite**: Immune to all \[Stats Down\] effects. After taking each action, gain 2 stacks of \[Grow Big\]. At the end of the round, all enemies lose (Munchalo's Max HP x0.5%) HP.

**Pain-Fueled Appetite**: When entering battle and at the end of every 2 rounds, enter the \[Wary\] status. When being attacked, if in the \[Wary\] status, gain 1 stack of \[Grow Big\].

### Incantation

**Great Appetite · Rank 1**: Self heal. Recovers (ATK x200%) HP.

**Insulating Layer · Rank 1**: Self buff. Gains 3 stacks of \[Sturdiness\].

### Ultimate

**Always Eating**: Self heal. Recovers 20% of Missing HP, gains 10 stacks of \[Grow Big\].

## Statuses

- **Grow Big**: Max HP +1% (stackable).
- **Wary**: DMG Taken -30%. After being attacked, gain Moxie +1.
- **Sturdiness**: When attacked, DMG Taken Reduction +25% (-1 stack after trigger).

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Wary Munchalo | 警戒的慢慢吞 | 警戒的慢慢吞 | 警戒するノロリン | 경계의 식사 |
