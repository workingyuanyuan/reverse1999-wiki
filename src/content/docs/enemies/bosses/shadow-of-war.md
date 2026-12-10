---
title: "Shadow of War"
description: "Shadow of War is a Spirit boss that deals Reality DMG, met in 11TH."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "The skills of Shadow of War differ from stage to stage."
lastVerified: 2026-12-09
aliases:
  - "戰爭之影"
  - "战争之影"
  - "戦争の影"
  - "전쟁의 그림자"
sources:
  - title: "re1999-data, mainland client 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, mainland client 113.0.1422: CharacterDataConfig.lua (the HP of an enemy)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data-global, global client 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json and the text in each language"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
  - title: "Reverse: 1999 Story Compendium, commit 32bb097: the order of the main-story stages (stage codes)"
    url: https://github.com/VioletWilde/Reverse1999-Story-Compendium/tree/32bb0978c14b933df871cfc60f745fd2b5af9d6c
  - title: "Reverse: 1999 Wiki (Fandom), Shadow of War (Enemy), revision 108073"
    url: https://reverse1999.fandom.com/wiki/Shadow_of_War_(Enemy)?oldid=108073
---
| Field | Value |
| --- | --- |
| Afflatus | Spirit |
| Damage | Reality |
| Met in | [11TH A Long Long Way](/enemies/11th/) |

## Stages

| Stage | Mode | Level | HP | Skill set |
| --- | --- | --- | --- | --- |
| 11TH-22 | Story Mode | Insight III Level 30 | 60,878 | 1 |
| 11TH-22 | Hard Mode | Insight III Level 60 | 67,680 | 2 |

## Description

> A steel behemoth forged to plow the land, crawling low, carrying its riders and followers toward a bygone golden age.
>
> It rains fire upon the warmongers, crushes the defiant, bellows for the silent, and delivers the cowardly to their final fate.

## Skill set 1

11TH-22 · Story Mode

### Passive

**Alchemical Arsenal**: There are four types of rounds. Cast \[Flesh Reclamation\] to load 1 random type.

\[Shock Rounds\]: After attacking, inflicts \[Paralyze\] on the target. Removed after casting an Ultimate.

\[AP Rounds\]: After attacking, inflicts \[Wound\] on the target. Removed after casting an Ultimate.

\[Incendiaries\]: After attacking, inflicts 10 stacks of \[Burn\] on the target. Removed after casting an Ultimate.

At the start of phase 2, there's a chance to load \[Catalyst Rounds\]: After attacking, if the main target has \[Paralyze\], \[Wound\] or \[Burn\], inflicts the corresponding status on the other enemies and deal additional (own Reality DEF x150%) Genesis DMG.

**Full Artillery**: At the start of the round, grants 3 stacks of \[Deceptive Facade\] on other minions. After every loading, gains Eureka +1. At the start of the round, if has 3 Eureka, consumes all Eureka to cast \[Deadly Barrel\].

**Mobile Trench**: At the start of each round, takes 2 actions and casts \[Flesh Reclamation\] and \[Gunfire Cultivation\] 1 time each in order.

**Cautious Advance**: After casting \[Deadly Barrel\], if there are empty positions on the field, summons 2 Grenadier​s. When entering phase 2, summons 1 Scout​. After an ally dies, Eureka -1.

## Skill set 2

11TH-22 · Hard Mode

### Passive

**Alchemical Arsenal**: There are four types of rounds. Cast \[Flesh Reclamation\] to load 1 random type.

\[Shock Rounds\]: After attacking, inflicts \[Paralyze\] on the target. Removed after casting an Ultimate.

\[AP Rounds\]: After attacking, inflicts \[Wound\] on the target. Removed after casting an Ultimate.

\[Incendiaries\]: After attacking, inflicts 10 stacks of \[Burn\] on the target. Removed after casting an Ultimate.

At the start of phase 2, there's a chance to load \[Catalyst Rounds\]: After attacking, if the main target has \[Paralyze\], \[Wound\] or \[Burn\], inflicts the corresponding status on the other enemies and deal additional (own Reality DEF x150%) Genesis DMG.

**Full Artillery**: At the start of the round, grants 3 stacks of \[Deceptive Facade\] on other minions. After every loading, gains Eureka +1. At the start of the round, if has 3 Eureka, consumes all Eureka to cast \[Deadly Barrel\].

**Mobile Trench**: At the start of each round, takes 2 actions and casts \[Flesh Reclamation\] and \[Gunfire Cultivation\] 1 time each in order.

**Cautious Advance**: After casting \[Deadly Barrel\], if there are empty positions on the field, summons 2 Grenadier​s. When entering phase 2, summons 1 Scout​. After an ally dies, Eureka -1.

## Statuses

- **Flesh Reclamation**: Self channel. Loads and inflicts \[Exposed\] on 1 random enemy.
- **Shock Rounds**: After attacking, inflicts \[Paralyze\] on the target. Removed after casting an Ultimate.
- **Paralyze**: When there are 2 stacks, turns into Daze status or extends the duration of existing Daze status for 1 round.
- **AP Rounds**: After attacking, inflicts \[Wound\] on the target. Removed after casting an Ultimate.
- **Wound**: When attacked, take additional (own ATK x20%) Genesis DMG.
- **Incendiaries**: After attacking, inflicts 10 stacks of \[Burn\] on the target. Removed after casting an Ultimate.
- **Burn**: Healing Taken -15% (unstackable). At the end of the round, takes (the holder's ATK x4%) Genesis DMG (stackable up to 30 times, multiple stacks of Burn is regarded as 1 \[Neg Status\], removes 50% of the stacks when triggered).
- **Catalyst Rounds**: After attacking, if the main target has \[Paralyze\], \[Wound\] or \[Burn\], inflict the corresponding status on the other enemies and deals additional (own Reality DEF x150%) Genesis DMG.
- **Deceptive Facade**: When acquiring this status, dispels \[Revealed\] from self. Each stack grants DMG Taken Reduction +30%, up to 3 stacks. Removes 1 stack after being attacked.
- **Deadly Barrel**: 1-target attack. Deals 1000% Reality DMG. If the target is in \[Neg Status\] status, additionally deals (own Reality DEF x150%) Genesis DMG.
- **Gunfire Cultivation**: Mass attack. Deals 120% Reality DMG. If the targets are in \[Neg Status\] status, additionally deals (own Reality DEF x80%) Genesis DMG.
- **Exposed**: Cannot act. DMG Taken Reduction -50%.
- **Revealed**: When acquiring this status, dispels \[Deceptive Facade\] from self. DMG Taken Reduction -70%.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Shadow of War | 战争之影 | 戰爭之影 | 戦争の影 | 전쟁의 그림자 |
