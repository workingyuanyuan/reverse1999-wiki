---
title: "Glory Days Manifest"
description: "Glory Days Manifest is a Beast boss that deals Mental DMG, met in Mane's Bulletin."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "舊日的榮耀"
  - "旧日的荣耀"
  - "旧日の栄光"
  - "지난날의 영광"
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
  - title: "Reverse: 1999 Wiki (Fandom), Glory Days Manifest (Enemy), revision 86803"
    url: https://reverse1999.fandom.com/wiki/Glory_Days_Manifest_(Enemy)?oldid=86803
---
| Field | Value |
| --- | --- |
| Afflatus | Beast |
| Damage | Mental |
| Met in | [Mane's Bulletin](/enemies/manes-bulletin/) |

## Stages

| Stage | Mode | Level | HP |
| --- | --- | --- | --- |
| Glory Days Manifest | Mane's Bulletin | Insight III Level 60 | 100,000,000 |

## Description

> A creature of fiction in the form of a warrior, with butterfly wings and bird talons, forever consumed by a glory that has already passed.
>
> "But the withered agave knows that becoming a butterfly is only to burn to ash. But the bloodied honey knows that becoming a hummingbird is only a triumph built on lies."
>
> They say glory is the blood of the sun, dripping onto the blade of obsidian.

## Skills

### Passive

**Counterattack of the Unyielding**: After being attacked, Obscurity -2 (up to 5 times per round). After being attacked by a Stronger Afflatus, Obscurity -3 (up to 2 times per round). When being inflicted with a Control effect, Obscurity -10. When being attacked by a unit with more than 6/8 types of \[Stats Up\] or \[Pos Status\] effects, Obscurity -3/6 (up to 6 times per round). When Obscurity reaches 0, the allied side gains \[Witness Round\] and scores additional points (up to 4 times). Obscurity fully restores after \[Witness Round\] ends.

**Vow of the Martyrs**: When an ally dies, gains 1 stack of \[Entrenched\].

**Persistence of the Righteous**: When attacking, if the target has fewer than 8/6 \[Stats Up\] or \[Pos Status\] effects, Penetration Rate +10%/20%. At the end of the round, if this unit has not acted this round, gains 1 stack of \[Indignation\].

**Transcendence**: After actively taking an action, Observation Point +1. When Observation Points are full, cast Ultimate.

**Blessing**: When attacked by a non-Stronger Afflatus, gains Critical DEF +100%. Any single instance of damage taken will not exceed 30 HP segments. After losing 20/40/100 HP segments, gains Genesis DMG Taken -30%/60%/90%, Final DMG Reduction +20%/40%/60%, and Final DMG Bonus +0%/40%/60%. For every additional 100 HP segments lost, gains Final DMG Reduction +5% and Final DMG Bonus +10% (up to 6 times). Upon losing 40/100 HP segments, abilities are strengthened 1/2 times.

**Reconstruction**: At the start of each round, if not in \[Witness Round\], all enemies gain 1 stack of \[Reconstruction · New\]. Starting from round 11, this unit additionally gains 2 stacks of \[Reconstruction · Verve\].

### Incantation

**Cull the Cowardly · Rank 1**: 1-target attack. Deals 200% Mental DMG. After abilities have been strengthened 1/2 times, deals an additional 50%/100% Mental DMG. If there is no Faded Honor present, resummons it.

**Crown the Courageous · Rank 1**: 1-target buff. For each ally present, gains 1 stack of \[Thorny\]. If there is no Tarnished Fame present, resummons it.

### Ultimate

**Charge with the Fearless**: Mass attack. Deals 300% Mental DMG to all enemies. If the main target has fewer than 8 \[Stats Up\] or \[Pos Status\] effects, inflicts 1 stack of \[Paralyze\] on them. When abilities have been strengthened 1/2 times, deals an additional 50%/100% Mental DMG. When targets have 6/8 types of \[Stats Up\] or \[Pos Status\] effects,deals -100%/200% Mental DMG.

## Statuses

- **Witness Round**: During \[Witness Round\], enemies cannot take active actions. Upon entering \[Witness Round\], the battle round limit increases accordingly.
- **Entrenched**: Critical DEF +3% (stackable up to 10 times).
- **Indignation**: Mental DEF -5%, Reality DEF -5%, Critical Resist Rate -5% (stackable up to 5 times).
- **Reconstruction · New**: Incantation Might +5%, Ultimate Might +5%, DMG Taken Reduction +5% (stackable; undispellable).
- **Reconstruction · Verve**: Incantation Might +5%, Ultimate Might +5% (stackable; undispellable).
- **Thorny**: Reflect (own ATK x15%) Genesis DMG (up to 50 stacks, undispellable).
- **Paralyze**: When there are 2 stacks, turns into Daze status or extends the duration of existing Daze status for 1 round.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Glory Days Manifest | 旧日的荣耀 | 舊日的榮耀 | 旧日の栄光 | 지난날의 영광 |
