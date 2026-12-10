---
title: "Yateveo"
description: "Yateveo is a Plant boss that deals Reality and Mental DMG, met in Harvest Prime and Isle of Echoes."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "The skills of Yateveo differ from stage to stage."
lastVerified: 2026-12-09
aliases:
  - "食人樹"
  - "食人树"
  - "食人木"
  - "식인 나무"
sources:
  - title: "re1999-data, mainland client 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, tower_boss.json, tower_boss_episode.json, tower_boss_time.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, mainland client 113.0.1422: CharacterDataConfig.lua (the HP of an enemy)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data, mainland client 113.0.1422: TowerConfig.lua (Isle of Echoes)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/tower/config/TowerConfig.lua
  - title: "re1999-data, mainland client 113.0.1422: TowerEpisodeMo.lua (Isle of Echoes)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/tower/model/TowerEpisodeMo.lua
  - title: "re1999-data-global, global client 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, tower_boss.json, tower_boss_episode.json, tower_boss_time.json and the text in each language"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| Field | Value |
| --- | --- |
| Afflatus | Plant |
| Damage | Reality, Mental |
| Met in | [Harvest Prime](/enemies/resource-stages/), [Isle of Echoes](/enemies/isle-of-echoes/) |

## Stages

| Stage | Mode | Damage | Level | HP | Skill set |
| --- | --- | --- | --- | --- | --- |
| HP-01 | Harvest Prime | Reality | Lv.25 | 2,963 | 1 |
| HP-02 | Harvest Prime | Reality | Insight I Level 10 | 4,982 | 2 |
| HP-03 | Harvest Prime | Reality | Insight I Level 25 | 7,746 | 2 |
| HP-04 | Harvest Prime | Reality | Insight II Level 1 | 12,026 | 3 |
| Operatic Reflection SP-2 | Isle of Echoes | Mental | Insight III Level 50 | 467,640 | 4 |

## Description

> An ancient tree that feeds on humans. There is a blurred face on its scorched slime.
>
> When the flame burns to the ground, the hideous face will fade away in the ashes, putting an end to the sacrifice ritual at the price of grudge.

## Skill set 1

HP-01 · Harvest Prime

### Passive

**Hard Bark**: When entering battle, DMG Taken Reduction +50%. Whenever taking DMG, DMG Taken Reduction -5%, stacking up to 10 times.

### Incantation

**Stab · Rank 1**: Mass attack. Deals 150% Reality DMG to 2 enemies.

**Stab · Rank 2**: Mass attack. Deals 175% Reality DMG to 2 enemies. Inflicts Reality DEF -15% for 2 rounds on the targets hit.

**Twine · Rank 1**: 1-target attack. Deals 100% Reality DMG. Inflicts the \[Poison\] status for 2 rounds on the target hit: at the end of the round, deals (the user's ATK x40%) Genesis DMG.

**Twine · Rank 2**: 1-target attack. Deals 150% Reality DMG. Inflicts the \[Poison\] status for 3 rounds on the target hit: at the end of the round, deals (the user's ATK x40%) Genesis DMG.

### Ultimate

**Sacrifice Ritual**: Mass attack. Deals 275% Reality DMG to all enemies.

## Skill set 2

HP-02 · Harvest Prime, HP-03 · Harvest Prime

### Passive

**Hard Bark**: When entering battle, DMG Taken Reduction +50%. Whenever taking DMG, DMG Taken Reduction -5%, stacking up to 10 times.

**Break Free**: When a round ends, if the caster is below 40% HP, purifies \[Stats Down\], \[Neg Status\], and \[Control\] statuses from the caster, and the caster gains an \[Immunity Shield\] with (the caster's Max HP ×25%) HP (only triggers 1 time).

**Bloodthirsty Soul**: When a round starts, if the \[Immunity Shield\] is active, casts \[Sacrifice Ritual\] 1 time. For every \[Stats Up\] or \[Pos Status\] status the enemy is in, this attack enjoys Leech Rate +5% (only triggers 1 time).

### Incantation

**Stab · Rank 1**: Mass attack. Deals 150% Reality DMG to 2 enemies.

**Stab · Rank 2**: Mass attack. Deals 175% Reality DMG to 2 enemies. Inflicts Reality DEF -15% for 2 rounds on the targets hit.

**Twine · Rank 1**: 1-target attack. Deals 100% Reality DMG. Inflicts the \[Poison\] status for 2 rounds on the target hit: at the end of the round, deals (the user's ATK x40%) Genesis DMG.

**Twine · Rank 2**: 1-target attack. Deals 150% Reality DMG. Inflicts the \[Poison\] status for 3 rounds on the target hit: at the end of the round, deals (the user's ATK x40%) Genesis DMG.

### Ultimate

**Sacrifice Ritual**: Mass attack. Deals 275% Reality DMG to all enemies.

## Skill set 3

HP-04 · Harvest Prime

### Passive

**Hard Bark**: When entering battle, DMG Taken Reduction +50%. Whenever taking DMG, DMG Taken Reduction -5%, stacking up to 10 times.

**Break Free**: When a round ends, if the caster is below 40% HP, purifies \[Stats Down\], \[Neg Status\], and \[Control\] statuses from the caster, and the caster gains an \[Immunity Shield\] with (the caster's Max HP ×25%) HP (only triggers 1 time).

**Bloodthirsty Soul**: When a round starts, if the \[Immunity Shield\] is active, casts \[Sacrifice Ritual\] 1 time. For every \[Stats Up\] or \[Pos Status\] status the enemy is in, this attack enjoys Leech Rate +5% (only triggers 1 time).

**Aura of Exuberance Ⅰ**: At the start of the round, ATK and DMG Dealt +1% (stackable).

### Incantation

**Stab · Rank 1**: Mass attack. Deals 150% Reality DMG to 2 enemies.

**Stab · Rank 2**: Mass attack. Deals 175% Reality DMG to 2 enemies. Inflicts Reality DEF -15% for 2 rounds on the targets hit.

**Twine · Rank 1**: 1-target attack. Deals 100% Reality DMG. Inflicts the \[Poison\] status for 2 rounds on the target hit: at the end of the round, deals (the user's ATK x40%) Genesis DMG.

**Twine · Rank 2**: 1-target attack. Deals 150% Reality DMG. Inflicts the \[Poison\] status for 3 rounds on the target hit: at the end of the round, deals (the user's ATK x40%) Genesis DMG.

### Ultimate

**Sacrifice Ritual**: Mass attack. Deals 275% Reality DMG to all enemies.

## Skill set 4

Operatic Reflection SP-2 · Isle of Echoes

### Passive

**Earthen Shelter**: At the start of the round, gain 5 stacks of \[Earthen Shelter\]. When this unit is in the \[Earthen Shelter\] status, right before being attacked, the attacker loses 10% current HP, and after this unit attacks, the target loses 10% current HP (if the attack was an ultimate, the target loses an additional 10% current HP).

**Enroot**: After taking an action, gain 1 stack of \[Enroot\]. At the start of the round, if in a \[Control\] status, gain 3 stacks of \[Enroot\].

### Incantation

**Fuzzy Mindset · Rank 1**: 1-target attack. Deals 200% Mental DMG.

**Light Green Atmosphere · Rank 1**: Mass attack. Deals 150% Mental DMG to 2 enemies.

### Ultimate

**Imaginary Acceptance**: Mass attack. Deals 300% Mental DMG to all enemies.

## Statuses

- **Poison**: At the end of the round, takes Genesis DMG based on the user's ATK (stackable).
- **Control**: Statuses that limit characters' actions: Daze, Petrify, Nightmare, Freeze, Disarm, Silence, Seal.
- **Immunity Shield**: Immune to \[Stats Down\], \[Neg Status\], and \[Control\] statuses while Shield is active.
- **Sacrifice Ritual**: Deals Reality DMG to all enemies.
- **Earthen Shelter**: DMG Taken -15% (stacks up to 5 times, -1 stack when being attacked).
- **Enroot**: DMG Bonus +3%, DMG Heal +3% (after stacking to 10 times, changes into \[Lush Growth\]).
- **Lush Growth**: Immune to \[Control\]. DMG Bonus +30%, DMG Heal +30%. When being attacked, cause the attacker to take (the attacker's Current HP x10%) Genesis DMG. This unit no longer gains \[Enroot\].

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Yateveo | 食人树 | 食人樹 | 食人木 | 식인 나무 |
