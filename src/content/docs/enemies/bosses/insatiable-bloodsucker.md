---
title: "Insatiable Bloodsucker"
description: "Insatiable Bloodsucker is a Plant boss that deals Mental DMG, met in Mane's Bulletin."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "急性猩紅症"
  - "急性猩红症"
  - "急性渇血症"
  - "급성 선홍증"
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
| Afflatus | Plant |
| Damage | Mental |
| Met in | [Mane's Bulletin](/enemies/manes-bulletin/) |

## Stages

| Stage | Mode | Level | HP |
| --- | --- | --- | --- |
| Insatiable Bloodsucker | Mane's Bulletin | Insight III Level 60 | 100,000,000 |

## Description

> "How I wish I had a real vampire uncle. Mail from the editor can't make those deadbeat writers hand in their manuscripts, but bloody wings and fangs might."
>
> If one desires something strongly enough, will they live to see that dream come true?

## Skills

### Passive

**Transcendence**: After actively taking an action, Observation Point +1. When Observation Points are full, cast Ultimate.

**Blessing**: When attacked by a non-Stronger Afflatus, gains Critical DEF +100%. Any single instance of damage taken will not exceed 30 HP segments. After losing 20/40/100 HP segments, gains Genesis DMG Taken -30%/60%/90%, Final DMG Reduction +20%/40%/60%, and Final DMG Bonus +0%/40%/60%. For every additional 100 HP segments lost, gains Final DMG Reduction +5% and Final DMG Bonus +10% (up to 6 times). Upon losing 40/100 HP segments, abilities are strengthened 1/2 times.

**Reconstruction**: At the start of each round, if not in \[Witness Round\], all enemies gain 1 stack of \[Reconstruction · New\]. Starting from round 11, this unit additionally gains 2 stacks of \[Reconstruction · Verve\].

**Beneath the Wings of Night**: After being attacked, Obscurity -2 (up to 5 times per round). After being attacked by a Stronger Afflatus, Obscurity -3 (up to 2 times per round). Immune to Control effects, which decrease Obscurity by 10 instead. When attacked by a mass attack, Obscurity -2 (up to 8 times per round). When Obscurity reaches 0, the allied side gains \[Witness Round\] and scores additional points (up to 4 times). Obscurity fully restores after \[Witness Round\] ends.

**Blood-Borne Transmission**: At the start of the round, summons 2 Bloodthirsty Thralls. If there are at least 6 stacks of \[Blood Drinking\] at the start of the round, creates array \[Vampiric Plague\]. When abilities have been strengthened at least 2 times, the minimum amount of \[Blood Drinking\] required to create array \[Vampiric Plague\] is reduced to 5 stacks.

**Ceaseless Consumption**: When a \[Control\] effect is inflicted on an enemy, gains 1 stack of \[Blood Drinking\]. When attacked by an enemy under a channel status, inflicts 1 stack of \[Channel Interference\] on the attacker. At the end of the round, inflicts 2 stacks of \[Encroaching Blood\] on all enemies. Base Reality DEF +20% and Base Mental DEF +20%.

### Incantation

**Crimson Invasion · Rank 1**: 1-target attack. Deals 250% Mental DMG. Inflicts 5 stacks of \[Encroaching Blood\] on the target hit. When abilities have been strengthened at least 1 time, deals an additional 100% Mental DMG.

**Thirst for Blood · Rank 1**: Mass attack. Deals 150% Mental DMG to all enemies. Inflicts 3 stacks of \[Encroaching Blood\] on the targets hit. Gains 1 stack of \[Blood Drinking\]. When abilities have been strengthened at least 1 time, deals an additional 60% Mental DMG.

### Ultimate

**Feast Upon the Night**: Mass attack. Deals 400% Mental DMG to all enemies. For each stack of \[Encroaching Blood\] on the target, this attack deals an additional 10% Mental DMG. After attacking, inflicts 3 stacks of \[Encroaching Blood\] on all enemies and gains 1 stack of \[Blood Drinking\]. When abilities have been strengthened at least 2 times, deals an additional 150% Mental DMG.

## Statuses

- **Witness Round**: During \[Witness Round\], enemies cannot take active actions. Upon entering \[Witness Round\], the battle round limit increases accordingly.
- **Reconstruction · New**: Incantation Might +5%, Ultimate Might +5%, DMG Taken Reduction +5% (stackable; undispellable).
- **Reconstruction · Verve**: Incantation Might +5%, Ultimate Might +5% (stackable; undispellable).
- **Blood Drinking**: If there are 6 stacks at the start of the round, creates array \[Vampiric Plague\] (stacks up to 6 times, undispellable). When abilities have been strengthened 2 times, if there are 5 stacks of \[Blood Drinking\], creates array \[Vampiric Plague\].
- **Vampiric Plague**: \[Array\] effect: At the start of the round, Insatiable Bloodsucker gains Reality DEF +30% for 1 round. At the end of the round, deals (Max HP x30%) Genesis DMG to all enemies.
- **Control**: Statuses that limit characters' actions: Daze, Petrify, Nightmare, Freeze, Disarm, Silence, Seal.
- **Channel Interference**: At 3 stacks, gain \[Daze\] for 2 rounds (undispellable).
- **Encroaching Blood**: Healing Taken -30% (unstackable). After allies cast a total of 3 or more buff-type incantations, counter-type incantations, or Ultimates, -10 stacks (stackable up to 20 times, undispellable).
- **Array**: Battlefield effect. Continuously affects characters on the field (only one type of array can exist at a time, whether on the allied or enemy side).
- **Daze**: Cannot act.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Insatiable Bloodsucker | 急性猩红症 | 急性猩紅症 | 急性渇血症 | 급성 선홍증 |
