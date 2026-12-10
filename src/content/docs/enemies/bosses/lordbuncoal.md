---
title: "Lordbuncoal"
description: "Lordbuncoal is a boss that deals Mental DMG, met in Limbo and Lucidscape."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "The skills of Lordbuncoal differ from stage to stage."
lastVerified: 2026-12-09
aliases:
  - "煤煙卡邦克魯之主"
  - "煤烟卡邦克鲁之主"
  - "ロード・すすカーバンクル"
  - "매연 카벙클의 왕"
sources:
  - title: "re1999-data, mainland client 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.json, weekwalk_ver2.json, weekwalk_ver2_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, mainland client 113.0.1422: CharacterDataConfig.lua (the HP of an enemy)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data, mainland client 113.0.1422: WeekwalkElementInfoMO.lua (Limbo)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk/model/WeekwalkElementInfoMO.lua
  - title: "re1999-data, mainland client 113.0.1422: WeekWalk_2HeartResultView.lua (Lucidscape)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk_2/view/WeekWalk_2HeartResultView.lua
  - title: "re1999-data-global, global client 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.json, weekwalk_ver2.json, weekwalk_ver2_scene.json and the text in each language"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| Field | Value |
| --- | --- |
| Afflatus | Mineral, Spirit, Intellect, Plant, Beast |
| Damage | Mental |
| Met in | [Limbo](/enemies/limbo/), [Lucidscape](/enemies/lucidscape/) |

## Stages

| Stage | Mode | Afflatus | Level | HP | Skill set |
| --- | --- | --- | --- | --- | --- |
| Issue 54 EX-7 · Battle 2 | Limbo | Mineral | Insight III Level 45 | 693,080 | 1 |
| Issue 1 EX-4 · Battle 1 | Lucidscape | Mineral | Insight III Level 45 | 303,222 | 2 |
| Issue 5 EX-2 · Battle 2 | Lucidscape | Spirit | Insight III Level 1 | 88,093 | 3 |
| Issue 9 EX-4 · Battle 1 | Lucidscape | Intellect | Insight III Level 45 | 608,668 | 4 |
| Issue 10 EX-3 · Battle 2 | Lucidscape | Intellect | Insight III Level 20 | 506,734 | 4 |
| Issue 11 EX-3 · Battle 1 | Lucidscape | Plant | Insight III Level 20 | 253,189 | 5 |
| Issue 13 EX-3 · Battle 2 | Lucidscape | Spirit | Insight III Level 20 | 506,378 | 3 |
| Issue 15 EX-3 · Battle 2 | Lucidscape | Beast | Insight III Level 20 | 506,734 | 6 |
| Issue 16 EX-4 · Battle 1 | Lucidscape | Beast | Insight III Level 45 | 608,668 | 6 |
| Issue 17 EX-3 · Battle 1 | Lucidscape | Intellect | Insight III Level 20 | 258,668 | 4 |
| Issue 19 EX-4 · Battle 2 | Lucidscape | Spirit | Insight III Level 45 | 608,668 | 3 |
| Issue 21 EX-4 · Battle 1 | Lucidscape | Intellect | Insight III Level 45 | 608,668 | 4 |

## Description

> A critter lord who sees the smokestacks as the monuments of its achievements.
>
> To this ruler, nothing matters more than choosing the most majestic smokestack. In the ever-growing forest of smokestacks, it has outpaced even industry itself in its grand quest.

## Skill set 1

Issue 54 EX-7 · Battle 2 · Limbo

### Passive

**Moving Coal Furnace III**: At the end of the round, inflict 1 instance of \[Poison\] on all units on the field; Poison DMG +30%.

**Moving Coal Furnace IV**: At the start of the round, recovers (Max HP x10%) HP. At the end of the round, if holding at least 20 stacks of \[Burn\], loses (Max HP x30%) HP.

### Incantation

**Linear Slide · Rank 1**: 1-target attack. Deals 150% Mental DMG; after attacking, inflict 1 stack of \[Pollution\] on the target and inflict \[Corrode\] on the target for 2 rounds.

**Linear Slide · Rank 2**: 1-target attack. Deals 200% Mental DMG; after attacking, inflict 1 stack of \[Pollution\] on the target and inflict \[Corrode\] on the target for 2 rounds.

**Forest of Chimneys · Rank 1**: Mass attack. Deals 100% Mental DMG to 2 enemies.

**Forest of Chimneys · Rank 2**: Mass attack. Deals 140% Mental DMG to 2 enemies.

### Ultimate

**"Outstanding Chimney" Exhibition**: Mass attack. Deals 250% Mental DMG to all enemies; after attacking, for each type of \[Stats Down\], \[Neg Status\], or \[Control\] on a target, inflict 1 instance of \[Poison\] on that target.

## Skill set 2

Issue 1 EX-4 · Battle 1 · Lucidscape

### Passive

**Unified Cheers III**: After casting an ultimate, for each ally present, grant 1 stack of \[Rousing Morale\], 1 stack of \[Sturdiness\], and Moxie +1 to self.

**Moving Coal Furnace III**: At the end of the round, inflict 1 instance of \[Poison\] on all units on the field; Poison DMG +30%.

**Continuous Action I**: AP +1.

**Mocking Dream**: At the start of an even-numbered round, gain \[Taunt\] for 1 round.

### Incantation

**Linear Slide · Rank 1**: 1-target attack. Deals 150% Mental DMG; after attacking, inflict 1 stack of \[Pollution\] on the target and inflict \[Corrode\] on the target for 2 rounds.

**Linear Slide · Rank 2**: 1-target attack. Deals 200% Mental DMG; after attacking, inflict 1 stack of \[Pollution\] on the target and inflict \[Corrode\] on the target for 2 rounds.

**Forest of Chimneys · Rank 1**: Mass attack. Deals 100% Mental DMG to 2 enemies.

**Forest of Chimneys · Rank 2**: Mass attack. Deals 140% Mental DMG to 2 enemies.

### Ultimate

**"Outstanding Chimney" Exhibition**: Mass attack. Deals 250% Mental DMG to all enemies; after attacking, for each type of \[Stats Down\], \[Neg Status\], or \[Control\] on a target, inflict 1 instance of \[Poison\] on that target.

## Skill set 3

Issue 5 EX-2 · Battle 2 · Lucidscape, Issue 13 EX-3 · Battle 2 · Lucidscape, Issue 19 EX-4 · Battle 2 · Lucidscape

### Passive

**Unified Cheers III**: After casting an ultimate, for each ally present, grant 1 stack of \[Rousing Morale\], 1 stack of \[Sturdiness\], and Moxie +1 to self.

**Moving Coal Furnace III**: At the end of the round, inflict 1 instance of \[Poison\] on all units on the field; Poison DMG +30%.

### Incantation

**Linear Slide · Rank 1**: 1-target attack. Deals 150% Mental DMG; after attacking, inflict 1 stack of \[Pollution\] on the target and inflict \[Corrode\] on the target for 2 rounds.

**Linear Slide · Rank 2**: 1-target attack. Deals 200% Mental DMG; after attacking, inflict 1 stack of \[Pollution\] on the target and inflict \[Corrode\] on the target for 2 rounds.

**Forest of Chimneys · Rank 1**: Mass attack. Deals 100% Mental DMG to 2 enemies.

**Forest of Chimneys · Rank 2**: Mass attack. Deals 140% Mental DMG to 2 enemies.

### Ultimate

**"Outstanding Chimney" Exhibition**: Mass attack. Deals 250% Mental DMG to all enemies; after attacking, for each type of \[Stats Down\], \[Neg Status\], or \[Control\] on a target, inflict 1 instance of \[Poison\] on that target.

## Skill set 4

Issue 9 EX-4 · Battle 1 · Lucidscape, Issue 10 EX-3 · Battle 2 · Lucidscape, Issue 17 EX-3 · Battle 1 · Lucidscape, Issue 21 EX-4 · Battle 1 · Lucidscape

### Passive

**Unified Cheers III**: After casting an ultimate, for each ally present, grant 1 stack of \[Rousing Morale\], 1 stack of \[Sturdiness\], and Moxie +1 to self.

**Moving Coal Furnace III**: At the end of the round, inflict 1 instance of \[Poison\] on all units on the field; Poison DMG +30%.

### Incantation

**Linear Slide · Rank 1**: 1-target attack. Deals 150% Mental DMG; after attacking, inflict 1 stack of \[Pollution\] on the target and inflict \[Corrode\] on the target for 2 rounds.

**Linear Slide · Rank 2**: 1-target attack. Deals 200% Mental DMG; after attacking, inflict 1 stack of \[Pollution\] on the target and inflict \[Corrode\] on the target for 2 rounds.

**Forest of Chimneys · Rank 1**: Mass attack. Deals 100% Mental DMG to 2 enemies.

**Forest of Chimneys · Rank 2**: Mass attack. Deals 140% Mental DMG to 2 enemies.

### Ultimate

**"Outstanding Chimney" Exhibition**: Mass attack. Deals 250% Mental DMG to all enemies; after attacking, for each type of \[Stats Down\], \[Neg Status\], or \[Control\] on a target, inflict 1 instance of \[Poison\] on that target.

## Skill set 5

Issue 11 EX-3 · Battle 1 · Lucidscape

### Passive

**Unified Cheers III**: After casting an ultimate, for each ally present, grant 1 stack of \[Rousing Morale\], 1 stack of \[Sturdiness\], and Moxie +1 to self.

**Moving Coal Furnace III**: At the end of the round, inflict 1 instance of \[Poison\] on all units on the field; Poison DMG +30%.

### Incantation

**Linear Slide · Rank 1**: 1-target attack. Deals 150% Mental DMG; after attacking, inflict 1 stack of \[Pollution\] on the target and inflict \[Corrode\] on the target for 2 rounds.

**Linear Slide · Rank 2**: 1-target attack. Deals 200% Mental DMG; after attacking, inflict 1 stack of \[Pollution\] on the target and inflict \[Corrode\] on the target for 2 rounds.

**Forest of Chimneys · Rank 1**: Mass attack. Deals 100% Mental DMG to 2 enemies.

**Forest of Chimneys · Rank 2**: Mass attack. Deals 140% Mental DMG to 2 enemies.

### Ultimate

**"Outstanding Chimney" Exhibition**: Mass attack. Deals 250% Mental DMG to all enemies; after attacking, for each type of \[Stats Down\], \[Neg Status\], or \[Control\] on a target, inflict 1 instance of \[Poison\] on that target.

## Skill set 6

Issue 15 EX-3 · Battle 2 · Lucidscape, Issue 16 EX-4 · Battle 1 · Lucidscape

### Passive

**Unified Cheers III**: After casting an ultimate, for each ally present, grant 1 stack of \[Rousing Morale\], 1 stack of \[Sturdiness\], and Moxie +1 to self.

**Moving Coal Furnace III**: At the end of the round, inflict 1 instance of \[Poison\] on all units on the field; Poison DMG +30%.

### Incantation

**Linear Slide · Rank 1**: 1-target attack. Deals 150% Mental DMG; after attacking, inflict 1 stack of \[Pollution\] on the target and inflict \[Corrode\] on the target for 2 rounds.

**Linear Slide · Rank 2**: 1-target attack. Deals 200% Mental DMG; after attacking, inflict 1 stack of \[Pollution\] on the target and inflict \[Corrode\] on the target for 2 rounds.

**Forest of Chimneys · Rank 1**: Mass attack. Deals 100% Mental DMG to 2 enemies.

**Forest of Chimneys · Rank 2**: Mass attack. Deals 140% Mental DMG to 2 enemies.

### Ultimate

**"Outstanding Chimney" Exhibition**: Mass attack. Deals 250% Mental DMG to all enemies; after attacking, for each type of \[Stats Down\], \[Neg Status\], or \[Control\] on a target, inflict 1 instance of \[Poison\] on that target.

## Statuses

- **Poison**: At the end of the round, takes Genesis DMG based on the user's ATK (stackable).
- **Burn**: Healing Taken -15% (unstackable). At the end of the round, takes (the holder's ATK x4%) Genesis DMG (stackable up to 30 times, multiple stacks of Burn is regarded as 1 \[Neg Status\], removes 50% of the stacks when triggered).
- **Pollution**: After taking action, takes (the user's ATK x20%) Genesis DMG (stackable).
- **Corrode**: When a round ends, takes Genesis DMG based on the carrier's current HP.
- **Control**: Statuses that limit characters' actions: Daze, Petrify, Nightmare, Freeze, Disarm, Silence, Seal.
- **Rousing Morale**: DMG Bonus +50% when attacking (reduced by 1 stack on trigger).
- **Sturdiness**: When attacked, DMG Taken Reduction +25% (-1 stack after trigger).
- **Taunt**: Draws the enemy's attention. When taking certain attacks, becomes the priority of the attacks.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Lordbuncoal | 煤烟卡邦克鲁之主 | 煤煙卡邦克魯之主 | ロード・すすカーバンクル | 매연 카벙클의 왕 |
