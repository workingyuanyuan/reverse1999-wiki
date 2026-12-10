---
title: "Refined Lordbuncle"
description: "Refined Lordbuncle is a Plant boss that deals Mental DMG, met in Isle of Echoes and Limbo."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "The skills of Refined Lordbuncle differ from stage to stage."
lastVerified: 2026-12-09
aliases:
  - "紳士卡邦克魯之主"
  - "绅士卡邦克鲁之主"
  - "ロード・紳士カーバンクル"
  - "신사 카벙클의 왕"
sources:
  - title: "re1999-data, mainland client 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, tower_boss.json, tower_boss_episode.json, tower_boss_time.json, weekwalk.json, weekwalk_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, mainland client 113.0.1422: CharacterDataConfig.lua (the HP of an enemy)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data, mainland client 113.0.1422: TowerConfig.lua (Isle of Echoes)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/tower/config/TowerConfig.lua
  - title: "re1999-data, mainland client 113.0.1422: TowerEpisodeMo.lua (Isle of Echoes)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/tower/model/TowerEpisodeMo.lua
  - title: "re1999-data, mainland client 113.0.1422: WeekwalkElementInfoMO.lua (Limbo)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk/model/WeekwalkElementInfoMO.lua
  - title: "re1999-data-global, global client 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, tower_boss.json, tower_boss_episode.json, tower_boss_time.json, weekwalk.json, weekwalk_scene.json and the text in each language"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| Field | Value |
| --- | --- |
| Afflatus | Plant |
| Damage | Mental |
| Met in | [Isle of Echoes](/enemies/isle-of-echoes/), [Limbo](/enemies/limbo/) |

## Stages

| Stage | Mode | Level | HP | Skill set |
| --- | --- | --- | --- | --- |
| Operatic Reflection 5 | Isle of Echoes | Insight III Level 10 | 150,599 | 1 |
| Issue 59 EX-5 · Battle 1 | Limbo | Insight III Level 10 | 57,549 | 2 |

## Description

> A critter that perfectly mimics human customs.
>
> Even the most discerning of human gentlemen cannot find fault in its manners, and it has always taken great pride in this.

## Skill set 1

Operatic Reflection 5 · Isle of Echoes

### Passive

**Gentility**: After being attacked, the source of the damage gets 1 stack of \[I'm Polite\]; when attacking a target in the \[I'm Polite\] status, deal an additional (own ATK x50%) Genesis DMG and consume 1 stack of \[I'm Polite\].

**Dustseeker Smell**: Attacks against enemies with HP below 30% enjoy DMG Dealt +15%.

**Kindled Fuzz**: DMG Heal +100%. At the end of the round, each remaining stack of Burn applies 1 stack of \[Burnt Aroma\] on self.

### Incantation

**Stay Elegant! · Rank 1**: 1-target attack. Deals 150% Mental DMG. HP +(the caster's ATK ×40%) for the ally with the lowest HP.

**Stay Elegant! · Rank 2**: 1-target attack. Deals 225% Mental DMG. HP +(the caster's ATK ×60%) for the ally with the lowest HP.

**Stay Graceful! · Rank 1**: Mass attack. Deals 150% Mental DMG to 2 enemies.

**Stay Graceful! · Rank 2**: Mass attack. Deals 150% Mental DMG to 2 enemies. Inflicts Moxie -1 on the targets hit.

### Ultimate

**Page 357 of Good Manners**: Mass attack. Deals 300% Mental DMG to all enemies. After attacking, inflicts 1 stack of \[Weakness\] on the targets.

## Skill set 2

Issue 59 EX-5 · Battle 1 · Limbo

### Passive

**Gentility**: After being attacked, the source of the damage gets 1 stack of \[I'm Polite\]; when attacking a target in the \[I'm Polite\] status, deal an additional (own ATK x50%) Genesis DMG and consume 1 stack of \[I'm Polite\].

**Dustseeker Smell**: Attacks against enemies with HP below 30% enjoy DMG Dealt +15%.

### Incantation

**Stay Elegant! · Rank 1**: 1-target attack. Deals 150% Mental DMG. HP +(the caster's ATK ×40%) for the ally with the lowest HP.

**Stay Elegant! · Rank 2**: 1-target attack. Deals 225% Mental DMG. HP +(the caster's ATK ×60%) for the ally with the lowest HP.

**Stay Graceful! · Rank 1**: Mass attack. Deals 150% Mental DMG to 2 enemies.

**Stay Graceful! · Rank 2**: Mass attack. Deals 150% Mental DMG to 2 enemies. Inflicts Moxie -1 on the targets hit.

### Ultimate

**Page 357 of Good Manners**: Mass attack. Deals 300% Mental DMG to all enemies. After attacking, inflicts 1 stack of \[Weakness\] on the targets.

## Statuses

- **I'm Polite**: When being attacked by Refined Carbuncles, take additional Genesis DMG.
- **Burnt Aroma**: DMG Heal -1%. After reaching 10 stacks, converts to \["This Is Lit!"\] (Burnt Aroma lasts for 1 round).
- **Weakness**: DMG Bonus -25% when attacking (reduced by 1 stack on trigger).
- **"This Is Lit!"**: Cannot act, DMG Heal -100% for 1 round.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Refined Lordbuncle | 绅士卡邦克鲁之主 | 紳士卡邦克魯之主 | ロード・紳士カーバンクル | 신사 카벙클의 왕 |
