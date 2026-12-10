---
title: "Martial Arts Actor"
description: "Martial Arts Actor is a Plant boss that deals Reality DMG, met in Limbo."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "武打演員"
  - "武打演员"
  - "アクション俳優"
  - "액션 배우"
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
| Afflatus | Plant |
| Damage | Reality |
| Met in | [Limbo](/enemies/limbo/) |

## Stages

| Stage | Mode | Level | HP |
| --- | --- | --- | --- |
| Issue 61 EX-5 · Battle 1 | Limbo | Insight III Level 10 | 68,983 |

## Skills

### Passive

**Martial Fundamentals**: Whenever casting a skill, gain 2 stacks of \[Choreographed Sequence\]; when attacking, if holding more than 3 stacks of \[Choreographed Sequence\], the casted skill will dispel 3 stacks of \[Choreographed Sequence\] to enhance that skill.

### Incantation

**Staple Technique · Rank 1**: 1-target attack. Deals 200% Reality DMG and inflicts 1 stack of \[Fragility\] on the target; while in the enhanced status, deals an additional 80% Reality DMG and inflicts 1 additional stack of \[Fragility\].

**Staple Technique · Rank 2**: 1-target attack. Deals 300% Reality DMG and inflicts 1 stack of \[Fragility\] on the target; while in the enhanced status, deals an additional 80% Reality DMG and inflicts 1 additional stack of \[Fragility\].

**Signature Move · Rank 1**: 1-target attack. Deals 200% Reality DMG; while in the enhanced status, deals an additional 100% Reality DMG.

**Signature Move · Rank 2**: 1-target attack. Deals 300% Reality DMG; while in the enhanced status, deals an additional 100% Reality DMG.

### Ultimate

**Diverse Repertoire**: 1-target attack. Deals 500% Reality DMG and grants Moxie +1 for self; while in the enhanced status, grants an additional Moxie +2 for self.

## Statuses

- **Choreographed Sequence**: Accumulate enough stacks and consume the stacks to enhance the next skill cast.
- **Fragility**: When attacked, DMG Taken Reduction -50% (-1 stack after trigger).

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Martial Arts Actor | 武打演员 | 武打演員 | アクション俳優 | 액션 배우 |
