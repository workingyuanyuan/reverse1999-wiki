---
title: "Manus Vindictae - Animus"
description: "Manus Vindictae - Animus is an Intellect boss that deals Reality DMG, met in Limbo."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "重塑之手·阿尼姆斯"
  - "アニムス"
  - "재건의 손·아니무스"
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
| Afflatus | Intellect |
| Damage | Reality |
| Met in | [Limbo](/enemies/limbo/) |

## Stages

| Stage | Mode | Level | HP |
| --- | --- | --- | --- |
| Issue 52 EX-7 · Battle 2 | Limbo | Insight III Level 45 | 374,263 |

## Description

> A loyal apostle who embodies the ideals of Manus Vindictae to the very end.
>
> Composed, restrained, calculating, and far-sighted. One of the earliest devotees of the Mother of Resurrection. She has dedicated her entire life to this icefield.
>
> None have witnessed her blood and tears. While others dismiss her warnings as nothing more than insane murmurs from someone dwelling too long on the lonely continent.

## Skills

### Passive

**Blind Obedience**: At the end of the round, grants \[Sacred Chant\] to self for 1 round. After being attacked by a 1-target Ultimate, loses \[Sacred Chant\] status.

**Paradise's Echo**: At the start of the round, inflicts \[Paradise's Echo\] on a random enemy for 1 round. At the end of the round, for every 2 types or 2 stacks of \[Neg Status\] on the target, the user casts \[Sanctum Guard\] to the target, up to 3 times per round.

### Incantation

**Guard the Sanctum · Rank 1**: 1-target attack. Deals 200% Reality DMG. If in \[Sacred Chant\] status, inflicts DMG Taken +20% on the target for 2 rounds.

**Guard the Sanctum · Rank 2**: 1-target attack. Deals 250% Reality DMG. If in \[Sacred Chant\] status, inflicts DMG Taken +20% on the target for 2 rounds.

**Coordinate the Ritual · Rank 1**: Mass attack. Deals 150% Reality DMG to 2 enemies. Inflicts 2 effects from the \[Collection of Neg Status\] on the targets for 2 rounds. If in \[Sacred Chant\] status, inflicts 1 additional effect from the \[Collection of Neg Status\] on the targets for 2 rounds.

**Coordinate the Ritual · Rank 2**: Mass attack. Deals 225% Reality DMG to 2 enemies. Inflicts 3 effects from the \[Collection of Neg Status\] on the targets for 2 rounds. If in \[Sacred Chant\] status, inflicts 1 additional effect from the \[Collection of Neg Status\] on the targets for 2 rounds.

### Ultimate

**Disciple of "Forever"**: Mass buff. Grants \[Sacred Chant\] to all allies for 3 rounds.

## Statuses

- **Sacred Chant**: When actively casting a basic incantation, there's a 50% chance to cast it an additional 1 time, and this effect counts as an extra action.
- **Paradise's Echo**: Tagged by Animus. At the end of the round, receives Animus's attacks based on the number of \[Neg Status\] effects this unit carries (undispellable, triggers up to 3 times).
- **Sanctum Guard**: 1-target attack. Deals 200% Reality DMG. If in \[Sacred Chant\] status, inflicts DMG Taken +20% on the target for 2 rounds.
- **Collection of Neg Status**: There are 5 effects: \[Gash\], \[Pollution\], \[Poison\], \[Corrode\], and \[Bleed\]. Prioritizes effects not yet applied.
- **Gash**: When attacked, take additional (own ATK x20%) Genesis DMG.
- **Pollution**: After taking action, takes (the user's ATK x20%) Genesis DMG (stackable).
- **Poison**: At the end of the round, takes Genesis DMG based on the user's ATK (stackable).
- **Corrode**: When a round ends, takes Genesis DMG based on the carrier's current HP.
- **Bleed**: After action, takes (the caster's ATK ×100%) Genesis DMG.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Manus Vindictae - Animus | 重塑之手·阿尼姆斯 | 重塑之手·阿尼姆斯 | アニムス | 재건의 손·아니무스 |
