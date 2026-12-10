---
title: "The Self-Pitying Avenger"
description: "The Self-Pitying Avenger is a boss that deals Mental DMG, met in Mane's Bulletin."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "自我同情者"
  - "自己憐憫者"
  - "자기연민자"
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

| Stage | Mode | Level | HP |
| --- | --- | --- | --- |
| The Self-Pitying Avenger | Mane's Bulletin | Insight III Level 60 | 100,000,000 |

## Description

> A being existing beyond reality, formed from indistinguishable calls. Within a closed sphere, all that circulates are its own echoes.
>
> "Glorious, magnificent, progressive, exemplary, resounding, immortal—medals for the dead."
>
> The future is yours now.

## Skills

### Passive

**Overwhelming Momentum**: When entering battle, gains 1 stack of \[Limbo Form\]. At the start of the round, gains 1 stack of \[Resonant Proclamation\] for each stack of \[Limbo Form\]. At the start of the round, when abilities have been strengthened 2 times and this unit is not in the Afflatus Vulnerable status, gains 2 stacks of \[Resonant Proclamation\].

**Manufactured Assistant**: At the end of the round, alternates between summoning Distorted Perspectives and Agitated Emotions. If no allies remain, summons both instead and loses 1 stack of \[Limbo Form\].

**Voiceless**: When entering the Afflatus Vulnerable status, loses HP, reduces the duration of \[Shaken Resolve\] on enemies by 1 round, and recovers after 2 rounds.

At the start of the round, if this unit recovers from Afflatus Vulnerable, Afflatus Weakness switches between Star and Mineral.

**Transcendence**: After actively taking an action, Observation Point +1. When Observation Points are full, cast Ultimate.

**Control Immunity**: Immune to \[Control\].

**Reconstruction**: At the start of the round, if not in Afflatus Vulnerable status, all enemies gain 1 stack of \[Reconstruction · New\]. Starting from round 11, this unit additionally gains 2 stacks of \[Reconstruction · Verve\].

**Blessing**: Any single instance of DMG taken will not exceed 30 HP segments. After losing 20/40/100 HP segments, gains Genesis DMG Taken -30%/60%/90%, Final DMG Reduction +20%/40%/60%, and Final DMG Bonus +0%/40%/60%. For every additional 100 HP segments lost, gains Final DMG Reduction +5% and Final DMG Bonus +10% (up to 6 times). Upon losing 40/100 HP segments, abilities are strengthened 1/2 times.

### Incantation

**Before All Comes to Pass · Rank 1**: Mass attack. Deals 200% Mental DMG to all enemies. When abilities have been strengthened 1 time, deals an additional 100% Mental DMG. If this unit has 5 stacks of \[Resonant Proclamation\], consumes 5 stacks of \[Resonant Proclamation\] to perform an additional Skill 2 attack.

**After All Is Forgotten · Rank 1**: Mass attack. Deals 150% Mental DMG to all enemies. When abilities have been strengthened 1 time, deals an additional 100% Mental DMG. Upon hit, inflicts 1 stack of \[Shaken Resolve\] on all enemies for 2 rounds. If this unit has 5 stacks of \[Resonant Proclamation\], consumes 5 stacks of \[Resonant Proclamation\] to perform an additional Skill 1 attack.

### Ultimate

**Marching Toward Tomorrow**: Mass attack. Deals 400% Mental DMG to all enemies. Consumes all stacks of \[Limbo Form\]. For each stack consumed, this attack gains DMG Multiplier +100% and inflicts 2 stacks of \[Shaken Resolve\] on all enemies for 2 rounds. Gains 1 stack of \[Limbo Form\]; when abilities have been strengthened 2 times, gains 2 stacks of \[Limbo Form\] instead.

## Statuses

- **Limbo Form**: Critical Resist Rate +40%, Critical DEF +40%, Genesis DMG Taken -40% (undispellable, stackable up to 2 times).
- **Resonant Proclamation**: At 5 stacks, The Self-Pitying Avenger performs an additional attack (stackable up to 5 times).
- **Shaken Resolve**: At the end of the round, loses (Max HP x10%) HP (undispellable, stackable up to 5 times, each stack timed independently, triggers 1 time per round, -1 round after being healed by a heal incantation.)
- **Control**: Statuses that limit characters' actions: Daze, Petrify, Nightmare, Freeze, Disarm, Silence, Seal.
- **Reconstruction · New**: Incantation Might +5%, Ultimate Might +5%, DMG Taken Reduction +5% (stackable; undispellable).
- **Reconstruction · Verve**: Incantation Might +5%, Ultimate Might +5% (stackable; undispellable).

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| The Self-Pitying Avenger | 自我同情者 | 自我同情者 | 自己憐憫者 | 자기연민자 |
