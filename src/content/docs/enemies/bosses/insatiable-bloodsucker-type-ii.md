---
title: "Insatiable Bloodsucker Type II"
description: "Insatiable Bloodsucker Type II is a boss that deals Mental DMG, met in Mane's Bulletin."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "The skills of Insatiable Bloodsucker Type II differ from stage to stage."
lastVerified: 2026-12-09
aliases:
  - "急性猩紅症·Ⅱ型"
  - "急性猩红症·Ⅱ型"
  - "急性渇血症・Ⅱ型"
  - "급성 선홍증·Ⅱ형"
sources:
  - title: "re1999-data, mainland client 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, activity.json, activity128_stage.json, activity128_episode.json, activity128_countboss.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, mainland client 113.0.1422: CharacterDataConfig.lua (the HP of an enemy)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data, mainland client 113.0.1422: BossRushController.lua (Mane's Bulletin)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/bossrush/controller/BossRushController.lua
  - title: "re1999-data, mainland client 113.0.1422: Activity128Config.lua (Mane's Bulletin)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/versionactivity1_4/act128/config/Activity128Config.lua
  - title: "re1999-data-global, global client 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, activity.json, activity128_stage.json, activity128_episode.json, activity128_countboss.json and the text in each language"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| Field | Value |
| --- | --- |
| Afflatus | — |
| Damage | Mental |
| Met in | [Mane's Bulletin](/enemies/manes-bulletin/) |

## Stages

| Stage | Mode | Level | HP | Skill set |
| --- | --- | --- | --- | --- |
| Insatiable Bloodsucker Type II | Mane's Bulletin | Insight III Level 60 | 200,000,000 | 1 |
| Insatiable Bloodsucker Type II | Mane's Bulletin Event Mode | Insight III Level 60 | 200,000,000 | 2 |

## Description

> "An uncle I have not seen in years has sent me an invitation to a ball, along with a bloodstained fang. Should I visit his secluded estate?"
>
> After wading so long through the mire of ideals, you discover that you took the wrong fork long ago.

## Skill set 1

Insatiable Bloodsucker Type II · Mane's Bulletin

### Passive

**Midnight Banquet**: At the start of the round, removes all \[Crimson Protection\] held and inflicts an equivalent number of \[Poison\] instances on all enemies for 2 rounds: at the end of the round, takes (the user's ATK x30%) Genesis DMG. Afterward, gains 3 stacks of \[Crimson Protection\]; when abilities have been strengthened 1/2 times, gains an additional 1/3 stacks of \[Crimson Protection\]. After being attacked, removes 1 stack of \[Crimson Protection\].

**Endless Thralls**: After casting an Ultimate, summons 2 Bloodthirsty Thralls Type II (up to 2). When abilities have been strengthened 2 times, summons more powerful Bloodthirsty Thralls Type II. At the start of the round, for each other allied unit, gains 1 stack of \[Stabilize\].

**Transcendence**: After actively taking an action, Observation Point +1. When Observation Points are full, cast Ultimate.

**Blessing**: Any single instance of DMG taken will not exceed 60 HP segments. After losing 20/40/100 HP segments, gains Genesis DMG Taken -30%/60%/90%, Final DMG Reduction +20%/40%/60%, and Final DMG Bonus +0%/40%/60%. For every additional 100 HP segments lost, gains Final DMG Reduction +5% and Final DMG Bonus +10% (up to 6 times). Upon losing 40/100 HP segments, abilities are strengthened 1/2 times.

**Reconstruction**: At the start of the round, if not in Afflatus Vulnerable status, all enemies gain 1 stack of \[Reconstruction · New\]. Starting from round 11, this unit additionally gains 2 stacks of \[Reconstruction · Verve\].

**Control Immunity**: Immune to \[Control\].

### Incantation

**Crimson Seep · Rank 1**: 1-target attack. Deals 200% Mental DMG. Inflicts 2 stacks of \[Hemolysis\] on the target. When abilities have been strengthened, this attack gains DMG Multiplier +100%.

**Vampiric Embrace · Rank 1**: Mass attack. Deals 150% Mental DMG to all enemies. Inflicts 1 stack of \[Hemolysis\] on the targets. When abilities have been strengthened, this attack gains DMG Multiplier +50%.

### Ultimate

**The Banquet Commences**: Mass attack. Deals 200% Mental DMG to all enemies. For each other allied unit, gains 1 stack of \[Blood Production\]. Inflicts Reality DEF and Mental DEF -40% on self for 1 round. When abilities have been strengthened 2 times, DMG Multiplier +100%.

## Skill set 2

Insatiable Bloodsucker Type II · Mane's Bulletin Event Mode

### Passive

**Midnight Banquet**: At the start of the round, removes all \[Crimson Protection\] held and inflicts an equivalent number of \[Poison\] instances on all enemies for 2 rounds: at the end of the round, takes (the user's ATK x30%) Genesis DMG. Afterward, gains 3 stacks of \[Crimson Protection\]; when abilities have been strengthened 1/2 times, gains an additional 1/3 stacks of \[Crimson Protection\]. After being attacked, removes 1 stack of \[Crimson Protection\].

**Endless Thralls**: After casting an Ultimate, summons 2 Bloodthirsty Thralls Type II (up to 2). When abilities have been strengthened 2 times, summons more powerful Bloodthirsty Thralls Type II. At the start of the round, for each other allied unit, gains 1 stack of \[Stabilize\].

**Transcendence**: After actively taking an action, Observation Point +1. When Observation Points are full, cast Ultimate.

**Blessing**: Any single instance of DMG taken will not exceed 60 HP segments. After losing 30/60/120 HP segments, gains Genesis DMG Taken -30%/60%/96%, Final DMG Reduction +20%/40%/60%, and Final DMG Bonus +0%/40%/60%. For every additional 80 HP segments lost, gains Final DMG Reduction +5% and Final DMG Bonus +10% (up to 7 times). Upon losing 40/100 HP segments, abilities are strengthened 1/2 times.

**Reconstruction**: At the start of the round, if not in Afflatus Vulnerable status, all enemies gain 1 stack of \[Reconstruction · New\]. Starting from round 11, this unit additionally gains 2 stacks of \[Reconstruction · Verve\].

**Control Immunity**: Immune to \[Control\].

### Incantation

**Crimson Seep · Rank 1**: 1-target attack. Deals 200% Mental DMG. Inflicts 2 stacks of \[Hemolysis\] on the target. When abilities have been strengthened, this attack gains DMG Multiplier +100%.

**Vampiric Embrace · Rank 1**: Mass attack. Deals 150% Mental DMG to all enemies. Inflicts 1 stack of \[Hemolysis\] on the targets. When abilities have been strengthened, this attack gains DMG Multiplier +50%.

### Ultimate

**The Banquet Commences**: Mass attack. Deals 200% Mental DMG to all enemies. For each other allied unit, gains 1 stack of \[Blood Production\]. Inflicts Reality DEF and Mental DEF -40% on self for 1 round. When abilities have been strengthened 2 times, DMG Multiplier +100%.

## Statuses

- **Crimson Protection**: When attacked by a basic incantation, Critical Resist Rate +10% and DMG Taken Reduction +10% (undispellable, stackable).
- **Poison**: At the end of the round, takes Genesis DMG based on the user's ATK (stackable).
- **Stabilize**: When attacked by Mental DMG, DMG Taken Reduction +30% (-1 stack after trigger).
- **Reconstruction · New**: Incantation Might +5%, Ultimate Might +5%, DMG Taken Reduction +5% (stackable; undispellable).
- **Reconstruction · Verve**: Incantation Might +5%, Ultimate Might +5% (stackable; undispellable).
- **Control**: Statuses that limit characters' actions: Daze, Petrify, Nightmare, Freeze, Disarm, Silence, Seal.
- **Hemolysis**: DMG Bonus -20%, DMG Taken Reduction -10%, Genesis DMG Dealt -20% (stackable up to 10 times).
- **Blood Production**: DMG Bonus +5%, Incantation Might +5% (undispellable, stackable).

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Insatiable Bloodsucker Type II | 急性猩红症·Ⅱ型 | 急性猩紅症·Ⅱ型 | 急性渇血症・Ⅱ型 | 급성 선홍증·Ⅱ형 |
