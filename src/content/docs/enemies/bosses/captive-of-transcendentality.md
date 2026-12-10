---
title: "Captive of Transcendentality"
description: "Captive of Transcendentality is a Spirit boss that deals Mental DMG, met in Mane's Bulletin."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "超限的囚徒"
  - "超越の囚人"
  - "한계 초월의 죄수"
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
  - title: "Reverse: 1999 Wiki (Fandom), Captive of Transcendentality (Enemy), revision 87123"
    url: https://reverse1999.fandom.com/wiki/Captive_of_Transcendentality_(Enemy)?oldid=87123
---
| Field | Value |
| --- | --- |
| Afflatus | Spirit |
| Damage | Mental |
| Met in | [Mane's Bulletin](/enemies/manes-bulletin/) |

## Stages

| Stage | Mode | Level | HP |
| --- | --- | --- | --- |
| Captive of Transcendentality | Mane's Bulletin | Insight III Level 60 | 100,000,000 |

## Description

> A creature of fiction, living between lines of text, behind mirrors, in wall cracks, in dust motes, or on withered rose petals.
>
> "It doesn't have any meaning. Yes. We search for meaning where there is none, trying to fill lives that feel both endless and too short."

## Skills

### Passive

**Literary Exchange**: After being attacked, Obscurity -2 (up to 5 times per round). After being attacked by a Stronger Afflatus, Obscurity -3 (up to 2 times per round). Immune to Control effects, which decrease Obscurity by 10 instead. After being targeted by an actively cast non-Ultimate incantation, Obscurity -5. When Obscurity reaches 0, the allied side gains \[Witness Round\] and scores additional points (up to 4 times). Obscurity restores after \[Witness Round\] ends.

**Answer Every Question**: When being attacked, the attacker's Incantation Might -30%. When being attacked by a 1-target extra action, the attacker's Ultimate Might +30%. At the end of the round, if not in \[Witness Round\], inflicts 3 stacks of \[Answer\] on all enemies. After being attacked by a mass/1-target attack, removes 1/2 stacks of \[Answer\] from the attacker.

**Limits of Multiple Advisors**: At the end of each round, if not in \[Witness Round\], gains 5 stacks of \[Ceremonious\]. When abilities have been strengthened 1/2 times, gains 10/20 stacks instead. After being attacked by a 1-target Ultimate, loses 5 stacks of \[Ceremonious\].

**Transcendence**: After actively taking an action, Observation Point +1. When Observation Points are full, cast Ultimate.

**Blessing**: When attacked by a non-Stronger Afflatus, gains Critical DEF +100%. Any single instance of damage taken will not exceed 30 HP segments. After losing 20/40/100 HP segments, gains Genesis DMG Taken -30%/60%/90%, Final DMG Reduction +20%/40%/60%, and Final DMG Bonus +0%/40%/60%. For every additional 100 HP segments lost, gains Final DMG Reduction +5% and Final DMG Bonus +10% (up to 6 times). Upon losing 40/100 HP segments, abilities are strengthened 1/2 times.

**Reconstruction**: At the start of each round, if not in \[Witness Round\], all enemies gain 1 stack of \[Reconstruction · New\]. Starting from round 11, this unit additionally gains 2 stacks of \[Reconstruction · Verve\].

### Incantation

**Rift of Ideals · Rank 1**: Mass attack. Deals 250% Mental DMG to 2 enemies and inflicts 1 stack of \[Brainwash\] for 2 rounds. When abilities have been strengthened at least 1 time, deals an additional 100% Mental DMG.

**Dissolution of Being · Rank 1**: Mass attack. Deals 250% Mental DMG to 2 enemies and inflicts (target's Missing HP x20%) Genesis DMG. When abilities have been strengthened at least 1 time, deals an additional 100% Mental DMG.

### Ultimate

**Infinite Recursive Answers**: Mass attack. Deals 250% Mental DMG to all enemies and inflicts \[Speculate\] for 1 round. When abilities have been strengthened 2 times, deals an additional 100% Mental DMG.

## Statuses

- **Witness Round**: During \[Witness Round\], enemies cannot take active actions. Upon entering \[Witness Round\], the battle round limit increases accordingly.
- **Answer**: Incantation Might -5%, Ultimate Might -5% (stackable up to 20 times).
- **Ceremonious**: Ultimate Might +3% (up to 100 stacks, undispellable, disappears after casting an Ultimate).
- **Reconstruction · New**: Incantation Might +5%, Ultimate Might +5%, DMG Taken Reduction +5% (stackable; undispellable).
- **Reconstruction · Verve**: Incantation Might +5%, Ultimate Might +5% (stackable; undispellable).
- **Brainwash**: Max HP -20% (stackable up to 4 times, each stack timed independently).
- **Speculate**: DMG Bonus -200%; after actively casting an incantation, Moxie +1.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Captive of Transcendentality | 超限的囚徒 | 超限的囚徒 | 超越の囚人 | 한계 초월의 죄수 |
