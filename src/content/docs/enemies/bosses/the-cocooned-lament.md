---
title: "The Cocooned Lament"
description: "The Cocooned Lament is a Plant boss that deals Mental DMG, met in Mane's Bulletin."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "蛻化的殘響"
  - "蜕化的残响"
  - "羽化の残響"
  - "탈피의 잔향"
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
| The Cocooned Lament | Mane's Bulletin | Insight III Level 60 | 100,000,000 |

## Description

> A creature of fiction, a delicate cocoon. Before it opens, everyone wonders what's inside.
>
> Could it be a moth with colorful, trembling wings?

## Skills

### Passive

**Engulfing Terror**: After being attacked, Obscurity -2 (up to 5 times per round). After being attacked by a Stronger Afflatus, Obscurity -3 (up to 2 times per round). Immune to Control effects, which decrease Obscurity by 10 instead. When attacked by an extra action, Obscurity -3 (up to 6 times per round). When Obscurity reaches 0, the allied side gains \[Witness Round\] and scores additional points (up to 4 times). Obscurity restores after \[Witness Round\] ends.

**Silken Cocoon**: When attacked by a non-extra action, Critical Resist Rate +50% and Critical DEF +50%. After casting Ultimate, eliminates existing allies and summons new ones.

**Metamorphosis**: After any ally acts, gains 1 stack of \[Breaking Cocoon\]. When abilities have been strengthened 1/2 times, gains 2/3 stacks instead. After casting Ultimate, removes all \[Breaking Cocoon\] stacks.

**Transcendence**: After actively taking an action, Observation Point +1. When Observation Points are full, cast Ultimate.

**Blessing**: When attacked by a non-Stronger Afflatus, gains Critical DEF +100%. Any single instance of damage taken will not exceed 30 HP segments. After losing 20/40/100 HP segments, gains Genesis DMG Taken -30%/60%/90%, Final DMG Reduction +20%/40%/60%, and Final DMG Bonus +0%/40%/60%. For every additional 100 HP segments lost, gains Final DMG Reduction +5% and Final DMG Bonus +10% (up to 6 times). Upon losing 40/100 HP segments, abilities are strengthened 1/2 times.

**Reconstruction**: At the start of each round, if not in \[Witness Round\], all enemies gain 1 stack of \[Reconstruction · New\]. Starting from round 11, this unit additionally gains 2 stacks of \[Reconstruction · Verve\].

### Incantation

**Bewilderment · Rank 1**: 1-target attack. Deals 120% Mental DMG. If the target is in the \[Chaos\] status, deals an additional 100% Mental DMG and inflicts \[Disarm\] for 2 rounds. When abilities have been strengthened at least 1 time, deals an additional 80% Mental DMG.

**Bafflement · Rank 1**: Mass attack. Deals 300% Mental DMG to 2 enemies and inflicts \[Chaos\] for 2 rounds. When abilities have been strengthened at least 1 time, deals an additional 80% Mental DMG.

### Ultimate

**Lost in a Torrent of Scales**: Mass attack. Deals 240% Mental DMG to all enemies, inflicts \[Chaos\] for 2 rounds, and casts Incantation 1 as an extra action on a random target 1 time. When abilities have been strengthened 2 times, deals an additional 80% Mental DMG.

## Statuses

- **Witness Round**: During \[Witness Round\], enemies cannot take active actions. Upon entering \[Witness Round\], the battle round limit increases accordingly.
- **Breaking Cocoon**: DMG Bonus +2.5%, DMG Taken Reduction +2.5% (stackable, undispellable).
- **Reconstruction · New**: Incantation Might +5%, Ultimate Might +5%, DMG Taken Reduction +5% (stackable; undispellable).
- **Reconstruction · Verve**: Incantation Might +5%, Ultimate Might +5% (stackable; undispellable).
- **Chaos**: When there are 3 stacks, enters \[DMG Bonus Down Ⅰ\] status for 2 rounds.
- **Disarm**: Cannot cast Attack-type incantations.
- **DMG Bonus Down Ⅰ**: DMG Bonus -40%.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| The Cocooned Lament | 蜕化的残响 | 蛻化的殘響 | 羽化の残響 | 탈피의 잔향 |
