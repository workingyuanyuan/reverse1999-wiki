---
title: "Horn and Tail Enveiled"
description: "Horn and Tail Enveiled is a Plant boss that deals Reality DMG, met in Limbo."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "角與尾的虛像"
  - "角与尾的虚像"
  - "角と尻尾の虚像"
  - "뿔과 꼬리의 허상"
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
| Issue 51 EX-7 · Battle 2 | Limbo | Insight III Level 45 | 441,063 |

## Description

> A manifestation of consciousness. Shrouded in a hazy mist, it takes on an elusive, indistinct form. Its appearance is reminiscent of the totems worshipped by followers, its figure resembling the decaying remnants of the night. Born in the labyrinth of a mysterious god, it seeks absolution in a world plagued by sin and depravity.

## Skills

### Passive

**Exceptional Attention**: At the start of the round, cast \[Passionate Embrace\] on the leftmost enemy character, and gain Moxie +1 for self.

**Sensual Reception**: At the start of the enemy round, inflict \[Bared\] for 1 round on the first enemy character that actively casted an incantation on the previous round.

**Worship of Fertility**: Gains immunity to Moxie reduction. When being attacked by a mass attack, DMG Taken -70%. After being attacked by 3 mass attacks, casts 1 rank 1 incantation 1 attack.

### Incantation

**Licked by Thorns · Rank 1**: 1-target attack. Deals 200% Reality DMG. Prioritizes targets in the \[Bared\] status. After attacking, inflicts \[Nasty Wound\] on the target for 3 rounds and shifts them 3 positions forward.

**Passionate Embrace · Rank 1**: 1-target attack. Deals 200% Reality DMG; if the target is in the \[Ensorcelled\] status, deals an additional 250% Reality DMG; if the target is not in the \[Ensorcelled\] status, then after attacking, inflicts \[Ensorcelled\] on the target for 4 rounds; this skill is never actively cast.

### Ultimate

**Together, Into the Abyss**: Mass attack. Deals 250% Reality DMG to all enemies. After attacking, inflicts Moxie -5 on the targets and shifts a random target 2 positions forward; if a target is in the \[Ensorcelled\] status, recovers (the target's ATK x200%) HP for that target.

## Statuses

- **Passionate Embrace**: 1-target attack. Deals 200% Reality DMG; if the target is in the \[Ensorcelled\] status, deals an additional 250% Reality DMG; if the target is not in the \[Ensorcelled\] status, then after attacking, inflicts \[Ensorcelled\] on the target for 4 rounds; this skill is never actively cast.
- **Bared**: DMG Taken Reduction -25%, and becomes the attack target of \[Licked by Thorns\].
- **Nasty Wound**: Healing Taken -50%.
- **Ensorcelled**: DMG Taken Reduction -40%, DMG Bonus +40%. Immune to Moxie Reduction.
- **Licked by Thorns**: 1-target attack. Deals 200% Reality DMG. Prioritizes targets in the \[Bared\] status. After attacking, inflicts \[Nasty Wound\] on the target for 3 rounds and shifts them 3 positions forward.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Horn and Tail Enveiled | 角与尾的虚像 | 角與尾的虛像 | 角と尻尾の虚像 | 뿔과 꼬리의 허상 |
