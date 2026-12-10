---
title: "The Sun's Thrall"
description: "The Sun's Thrall is a Mineral boss that deals Mental DMG, met in Mane's Bulletin."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "太陽的寵臣"
  - "太阳的宠臣"
  - "太陽の寵臣"
  - "태양의 충신"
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
| Afflatus | Mineral |
| Damage | Mental |
| Met in | [Mane's Bulletin](/enemies/manes-bulletin/) |

## Stages

| Stage | Mode | Level | HP |
| --- | --- | --- | --- |
| The Sun's Thrall | Mane's Bulletin | Insight III Level 60 | 100,000,000 |

## Description

> A creature of fiction. Massive in form, ever accompanied by countless anomalies, its horns never fall silent. People raise their hands, welcoming the Sun King and La Belle Époque's glow as it settles over the present, until the horns sound and they slip into the reflection.
>
> We live in an era like this—where cities fall from the sky, and rain rises to meet it. What strange thing waits for us next?

## Skills

### Passive

**What Hasn't Faded**: After being attacked, Obscurity -2 (up to 5 times per round). After being attacked by a Stronger Afflatus, Obscurity -3 (up to 2 times per round). Immune to Control effects, which decrease Obscurity by 10 instead. When attacked by a \[Conduit\], Obscurity -5 (up to 3 times per round). When Obscurity reaches 0, the allied side gains \[Witness Round\] and scores additional points (up to 4 times). Obscurity restores after \[Witness Round\] ends.

**What Will Resurface**: When being actively attacked, the attack counts as a Stronger Afflatus attack. When abilities have been strengthened 1 time, at the end of the round, Observation Point +1.

**What Still Glitters**: At the start of the round, removes and inflicts 1 stack of \[Skyward Gaze\] on all enemies. When abilities have been strengthened 1/2 times, inflicts 2/3 stacks of \[Skyward Gaze\] on all enemies at the start of the round. After being attacked, if the attacker is afflicted with \[Skyward Gaze\], inflicts 1 stack of \[Skyward Gaze\] on all enemies, then removes 2 stacks of \[Skyward Gaze\] from the attacker.

**Transcendence**: After actively taking an action, Observation Point +1. When Observation Points are full, cast Ultimate.

**Blessing**: When attacked by a non-Stronger Afflatus, gains Critical DEF +100%. Any single instance of damage taken will not exceed 30 HP segments. After losing 20/40/100 HP segments, gains Genesis DMG Taken -30%/60%/90%, Final DMG Reduction +20%/40%/60%, and Final DMG Bonus +0%/40%/60%. For every additional 100 HP segments lost, gains Final DMG Reduction +5% and Final DMG Bonus +10% (up to 6 times). Upon losing 40/100 HP segments, abilities are strengthened 1/2 times.

**Reconstruction**: At the start of each round, if not in \[Witness Round\], all enemies gain 1 stack of \[Reconstruction · New\]. Starting from round 11, this unit additionally gains 2 stacks of \[Reconstruction · Verve\].

### Incantation

**Glorify the Past · Rank 1**: Mass attack. Deals 150% Mental DMG to all enemies. After hitting a target afflicted with \[Vacant\], deals an additional (the target's Current HP x40%) Genesis DMG to the target and removes \[Vacant\] from them; otherwise, inflicts \[Vacant\] on the target. When abilities have been strengthened, this attack gains DMG Multiplier +50%.

### Ultimate

**Return to Glorious Depths**: Mass attack. Deals 250% Mental DMG to all enemies. Inflicts \[Conservatism\] on all enemies for 1 round. When abilities have been strengthened 2 times, inflicts \[Conservatism\] for 2 rounds instead.

## Statuses

- **Conduit**: Characters with the \[Conduit\] tag.
- **Witness Round**: During \[Witness Round\], enemies cannot take active actions. Upon entering \[Witness Round\], the battle round limit increases accordingly.
- **Skyward Gaze**: Incantation Might -15%, Ultimate Might -15%, Genesis DMG Dealt -15% (undispellable, stackable up to 5 times).
- **Reconstruction · New**: Incantation Might +5%, Ultimate Might +5%, DMG Taken Reduction +5% (stackable; undispellable).
- **Reconstruction · Verve**: Incantation Might +5%, Ultimate Might +5% (stackable; undispellable).
- **Vacant**: Enables The Sun's Thrall to deal additional Genesis DMG to the holder.
- **Conservatism**: When performing an extra action, Critical Rate -50% and Critical DMG -70%.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| The Sun's Thrall | 太阳的宠臣 | 太陽的寵臣 | 太陽の寵臣 | 태양의 충신 |
