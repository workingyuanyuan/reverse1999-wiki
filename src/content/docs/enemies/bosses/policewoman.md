---
title: "Policewoman"
description: "Policewoman is a Beast and Intellect boss that deals Reality DMG, met in Limbo."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "The skills of Policewoman differ from stage to stage."
lastVerified: 2026-12-09
aliases:
  - "警員"
  - "警员"
  - "警察補佐"
  - "순경"
sources:
  - title: "re1999-data, mainland client 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, mainland client 113.0.1422: CharacterDataConfig.lua (the HP of an enemy)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data, mainland client 113.0.1422: WeekwalkElementInfoMO.lua (Limbo)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk/model/WeekwalkElementInfoMO.lua
  - title: "re1999-data-global, global client 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.json and the text in each language"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| Field | Value |
| --- | --- |
| Afflatus | Beast, Intellect |
| Damage | Reality |
| Met in | [Limbo](/enemies/limbo/) |

## Stages

| Stage | Mode | Afflatus | Level | HP | Skill set |
| --- | --- | --- | --- | --- | --- |
| Issue 31 EX-5 · Battle 1 | Limbo | Beast | Insight III Level 10 | 56,943 | 1 |
| Issue 32 EX-5 · Battle 1 | Limbo | Beast | Insight III Level 10 | 56,943 | 1 |
| Issue 52 EX-5 · Battle 2 | Limbo | Intellect | Insight III Level 10 | 45,669 | 2 |

## Description

> She is here with poems, not to recite them, but to discipline the targets.

## Skill set 1

Issue 31 EX-5 · Battle 1 · Limbo, Issue 32 EX-5 · Battle 1 · Limbo

### Passive

**Stable Cooperation**: When entering battle, Reality DEF and Mental DEF +50%. When an ally dies, Reality DEF and Mental DEF -10%.

**Precept Ⅱ**: At the end of every 2 rounds, inflicts \[Disarm\] status on a random enemy for 1 round.

### Incantation

**Commandment Ⅴ · Rank 1**: 1-target attack. Deals 200% Reality DMG.

**Commandment Ⅴ · Rank 2**: 1-target attack. Deals 200% Reality DMG. Inflicts \[Disarm\] for 1 round on the target hit.

**Exhortation Ⅸ · Rank 1**: Mass buff. DMG Dealt +15% and DMG Taken -15% for all allies and Penetration Rate +10% for the caster. Lasts 2 rounds.

**Exhortation Ⅸ · Rank 2**: Mass buff. DMG Dealt +20% and DMG Taken -20% for all allies and Penetration Rate +10% for the caster. Lasts 2 rounds.

### Ultimate

**Unrestricted Chant**: Mass attack. Deals 300% Reality DMG to all enemies. If the caster is in \[Stats Up\] or \[Pos Status\] statuses, this attack enjoys Penetration Rate +8% and deals 100% more Reality DMG.

## Skill set 2

Issue 52 EX-5 · Battle 2 · Limbo

### Passive

**Stable Cooperation**: When entering battle, Reality DEF and Mental DEF +50%. When an ally dies, Reality DEF and Mental DEF -10%.

### Incantation

**Commandment Ⅴ · Rank 1**: 1-target attack. Deals 200% Reality DMG.

**Commandment Ⅴ · Rank 2**: 1-target attack. Deals 200% Reality DMG. Inflicts \[Disarm\] for 1 round on the target hit.

**Exhortation Ⅸ · Rank 1**: Mass buff. DMG Dealt +15% and DMG Taken -15% for all allies and Penetration Rate +10% for the caster. Lasts 2 rounds.

**Exhortation Ⅸ · Rank 2**: Mass buff. DMG Dealt +20% and DMG Taken -20% for all allies and Penetration Rate +10% for the caster. Lasts 2 rounds.

### Ultimate

**Unrestricted Chant**: Mass attack. Deals 300% Reality DMG to all enemies. If the caster is in \[Stats Up\] or \[Pos Status\] statuses, this attack enjoys Penetration Rate +8% and deals 100% more Reality DMG.

## Statuses

- **Disarm**: Cannot cast Attack-type incantations.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Policewoman | 警员 | 警員 | 警察補佐 | 순경 |
