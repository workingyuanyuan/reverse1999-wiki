---
title: "Plant · Mavka"
description: "Plant · Mavka is a Plant boss that deals Reality DMG, met in Sylvanus Shape."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "The skills of Plant · Mavka differ from stage to stage."
lastVerified: 2026-12-09
aliases:
  - "木·露薩爾姬"
  - "木·露萨尔姬"
  - "木・マフカ"
  - "나무·루살키"
sources:
  - title: "re1999-data, mainland client 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, mainland client 113.0.1422: CharacterDataConfig.lua (the HP of an enemy)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data-global, global client 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json and the text in each language"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| Field | Value |
| --- | --- |
| Afflatus | Plant |
| Damage | Reality |
| Met in | [Sylvanus Shape](/enemies/resource-stages/) |

## Stages

| Stage | Mode | Level | HP | Skill set |
| --- | --- | --- | --- | --- |
| SS-01 | Sylvanus Shape | Lv.25 | 3,409 | 1 |
| SS-02 | Sylvanus Shape | Insight I Level 1 | 5,000 | 2 |
| SS-03 | Sylvanus Shape | Insight I Level 30 | 9,683 | 2 |
| SS-04 | Sylvanus Shape | Insight II Level 1 | 11,875 | 2 |
| SS-05 | Sylvanus Shape | Insight II Level 40 | 19,185 | 2 |
| SS-06 | Sylvanus Shape | Insight III Level 1 | 25,829 | 2 |

## Description

> Plant Afflatus critter. By the time people take notice of the odd floral scent, it will be far, far too late.

## Skill set 1

SS-01 · Sylvanus Shape

### Passive

**Shield: Plant**: When entering battle, gains \[Shield: Plant\]. When this shield breaks, gains another \[Shield: Plant\] after 2 rounds.

**Riposte - Plant**: Riposte when attacked. When the caster is in \[Shield: Plant\], this attack inflicts 10 rounds of \[Poison\] to the target: when a round ends, takes (the caster's ATK ×10%) Genesis DMG.

**Backfire**: When the shield breaks, enters \[Daze\] for 1 round, purifies \[Poison\] from all enemies, and DMG +30% to them for 2 rounds.

### Incantation

**Misery: Plant · Rank 1**: Mass attack. Deals 120% Reality DMG to 2 enemies. If the target is afflicted with a \[Stats Down\], \[Neg Status\], or \[Control\] effect, this attack gains Penetration Rate +40%.

**Censure: Plant · Rank 1**: Mass attack. Deals 80% Reality DMG to 2 enemies. Inflicts \[Poison\] for 2 rounds on the targets hit: at the end of the round, deals (the user's ATK x30%) Genesis DMG to the target.

### Ultimate

**Deprived of Dance: Plant**: Mass attack. Deals 350% Reality DMG to all enemies. Immediately resolves existing \[Poison\] statuses on the targets hit.

## Skill set 2

SS-02 · Sylvanus Shape, SS-03 · Sylvanus Shape, SS-04 · Sylvanus Shape, SS-05 · Sylvanus Shape, SS-06 · Sylvanus Shape

### Passive

**Shield: Plant**: When entering battle, gains \[Shield: Plant\]. When this shield breaks, gains another \[Shield: Plant\] after 2 rounds.

**Riposte - Plant**: Riposte when attacked. When the caster is in \[Shield: Plant\], this attack inflicts 10 rounds of \[Poison\] to the target: when a round ends, takes (the caster's ATK ×10%) Genesis DMG.

**Backfire**: When the shield breaks, enters \[Daze\] for 1 round, purifies \[Poison\] from all enemies, and DMG +30% to them for 2 rounds.

**Control Resistance**: When a round ends, if the caster is in \[Control\], the caster gains 1 stack of \[Control Resistance\].

### Incantation

**Misery: Plant · Rank 1**: Mass attack. Deals 120% Reality DMG to 2 enemies. If the target is afflicted with a \[Stats Down\], \[Neg Status\], or \[Control\] effect, this attack gains Penetration Rate +40%.

**Censure: Plant · Rank 1**: Mass attack. Deals 80% Reality DMG to 2 enemies. Inflicts \[Poison\] for 2 rounds on the targets hit: at the end of the round, deals (the user's ATK x30%) Genesis DMG to the target.

### Ultimate

**Deprived of Dance: Plant**: Mass attack. Deals 350% Reality DMG to all enemies. Immediately resolves existing \[Poison\] statuses on the targets hit.

## Statuses

- **Shield: Plant**: Blocks DMG and enhances Riposte might when it exists.
- **Poison**: At the end of the round, takes Genesis DMG based on the user's ATK (stackable).
- **Daze**: Cannot act.
- **Control**: Statuses that limit characters' actions: Daze, Petrify, Nightmare, Freeze, Disarm, Silence, Seal.
- **Control Resistance**: At 4 stacks, turns into permanent Control Immunity.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Plant · Mavka | 木·露萨尔姬 | 木·露薩爾姬 | 木・マフカ | 나무·루살키 |
