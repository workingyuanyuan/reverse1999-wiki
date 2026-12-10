---
title: "Western Pioneer"
description: "Western Pioneer is a Plant boss that deals Reality DMG, met in Limbo."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "西部開拓者"
  - "西部开拓者"
  - "西部の開拓者"
  - "서부 개척자"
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
| Issue 53 EX-5 · Battle 1 | Limbo | Insight III Level 10 | 28,771 |

## Description

> An adventurer brimming with spirit.
>
> This was a land of sand and desolation, until she arrived.

## Skills

### Passive

**Miracle of a Hundred Eyes**: At the end of the round, if \[Hundred Eyes\] has reached 3 stacks, consume 3 stacks to immediately cast an ultimate (triggers 1 time per round). When an ally dies, gain 3 stacks of \[Hundred Eyes\].

**Wilderness Grit**: After being attacked, Ripostes with a rank 1 incantation (triggers up to 2 times per round).

**Ripper Bullet**: Inflicts 1 random effect from \[Collection of Neg Status\] for 2 rounds on the target hit.

### Incantation

**Shotgun Shower · Rank 1**: 1-target attack. Deals 200% Reality DMG and grants 1 random effect from \[Collection of Smog Status\] to all allies; gains 1 stack of \[Hundred Eyes\] for self.

**Penetrating Eye · Rank 1**: 1-target debuff. Inflicts \[Disarm\] on the target for 2 rounds and inflicts 2 random effects from \[Collection of Debuffs\] for 2 rounds.

### Ultimate

**No Mark Unstruck**: 1-target attack. Deals 500% Reality DMG. Grants 2 effects from \[Collection of Smog Status\] to all allies, and inflicts 2 effects from \[Collection of Debuffs\] on all enemies for 2 rounds.

## Statuses

- **Hundred Eyes**: At the end of the round, if having reached 3 stacks, immediately casts an ultimate.
- **Collection of Neg Status**: There are 5 effects: \[Gash\], \[Pollution\], \[Poison\], \[Corrode\], and \[Bleed\]. Prioritizes effects not yet applied.
- **Collection of Smog Status**: Includes all Stats Up effects, except the ones related to HP and Critical Techniques.
- **Disarm**: Cannot cast Attack-type incantations.
- **Collection of Debuffs**: There are 6 effects: Critical DEF -30%, Reality DEF -20%, Mental DEF -20%, \[Blind\], \[Mis-aim\], and \[Fracture I\]. Prioritizes effects not yet applied.
- **Gash**: When attacked, take additional (own ATK x20%) Genesis DMG.
- **Pollution**: After taking action, takes (the user's ATK x20%) Genesis DMG (stackable).
- **Poison**: At the end of the round, takes Genesis DMG based on the user's ATK (stackable).
- **Corrode**: When a round ends, takes Genesis DMG based on the carrier's current HP.
- **Bleed**: After action, takes (the caster's ATK ×100%) Genesis DMG.
- **Blind**: DMG Bonus -30% when attacking 1 target.
- **Mis-aim**: DMG Bonus -30% when attacking multiple targets.
- **Fracture I**: When attacked, takes additional (the user's ATK x20%) Genesis DMG.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Western Pioneer | 西部开拓者 | 西部開拓者 | 西部の開拓者 | 서부 개척자 |
