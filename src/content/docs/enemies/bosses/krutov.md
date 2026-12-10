---
title: "Krutov"
description: "Krutov is a Beast boss that deals Reality DMG, met in 12TH."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "格魯托夫"
  - "格鲁托夫"
  - "フロートホフ"
  - "크루토프"
sources:
  - title: "re1999-data, mainland client 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, mainland client 113.0.1422: CharacterDataConfig.lua (the HP of an enemy)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data-global, global client 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json and the text in each language"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
  - title: "Reverse: 1999 Story Compendium, commit 32bb097: the order of the main-story stages (stage codes)"
    url: https://github.com/VioletWilde/Reverse1999-Story-Compendium/tree/32bb0978c14b933df871cfc60f745fd2b5af9d6c
  - title: "Reverse: 1999 Wiki (Fandom), Krutov (Enemy), revision 108087"
    url: https://reverse1999.fandom.com/wiki/Krutov_(Enemy)?oldid=108087
---
| Field | Value |
| --- | --- |
| Afflatus | Beast |
| Damage | Reality |
| Met in | [12TH The Campaign's Tale](/enemies/12th/) |

## Stages

| Stage | Mode | Level | HP |
| --- | --- | --- | --- |
| 12TH-21 | Story Mode | Insight III Level 60 | 58,725 |
| 12TH-21 | Hard Mode | Insight III Level 60 | 58,725 |

## Description

> Former chief of staff of the Gryphon Legion. An ambitious man allied with Manus Vindictae.
>
> For conquest and plunder, he will execute his will without hesitation until he tears open the lifeblood of thousands.

## Skills

### Passive

**Anti-Aircraft Maneuvers**: When attacked by \[Air Support\] or a rank 2+ incantation, dispel all of this unit's channel statuses. At the start of round 3, casts an empowered Ultimate one time and end the battle; this unit cannot be defeated beforehand.

### Incantation

**Ambitious Plundering · Rank 1**: Self channel. Enters the \[Explosions Unending\] status for 3 rounds.

**Dominate Will · Rank 1**: 1-target attack. Deals 200% Reality DMG. Inflicts \[Fracture I\] on the target for 2 rounds.

**Dominate Will · Rank 2**: 1-target attack. Deals 250% Reality DMG. Inflicts \[Fracture I\] on the target for 2 rounds.

### Ultimate

**Lives are Expendable**: Mass attack. Deals 400% Reality DMG to all enemies. Shifts 2 random targets 2 positions forward.

## Statuses

- **Air Support**: Deals Genesis DMG to all enemies based on their Max HP and dispels all of their \[Channel\] statuses.
- **Explosions Unending**: Mass attack. Deals 200% Reality DMG to all enemies. Increases in power with each cast. The third time this is cast, additionally inflicts \[Daze\] for 1 round.
- **Fracture I**: When attacked, takes additional (the user's ATK x20%) Genesis DMG.
- **Daze**: Cannot act.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Krutov | 格鲁托夫 | 格魯托夫 | フロートホフ | 크루토프 |
