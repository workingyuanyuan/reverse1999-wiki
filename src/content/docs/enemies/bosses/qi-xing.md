---
title: "Qi Xing"
description: "Qi Xing is a boss that deals Reality DMG, met in Limbo and Lucidscape."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "The skills of Qi Xing differ from stage to stage."
lastVerified: 2026-12-09
aliases:
  - "奇星"
  - "기성"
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
| Afflatus | Mineral, Beast, Plant, Spirit |
| Damage | Reality |
| Met in | [Limbo](/enemies/limbo/), [Lucidscape](/enemies/lucidscape/) |

## Stages

| Stage | Mode | Afflatus | Level | HP | Skill set |
| --- | --- | --- | --- | --- | --- |
| Issue 54 EX-6 · Battle 1 | Limbo | Mineral | Insight III Level 20 | 231,481 | 1 |
| Issue 60 EX-6 · Battle 1 | Limbo | Beast | Insight III Level 20 | 115,740 | 2 |
| Issue 62 EX-6 · Battle 2 | Limbo | Plant | Insight III Level 20 | 155,740 | — |
| Issue 9 EX-3 · Battle 1 | Lucidscape | Spirit | Insight III Level 20 | 140,759 | 3 |
| Issue 20 EX-3 · Battle 1 | Lucidscape | Mineral | Insight III Level 20 | 140,759 | 1 |

## Description

> An actress long retired from the limelight.
>
> She intends to bring the "justice" she once portrayed into reality—bringing justice to the strong and defending the weak. She means every word.

## Skill set 1

Issue 54 EX-6 · Battle 1 · Limbo, Issue 20 EX-3 · Battle 1 · Lucidscape

### Passive

**Continuous Action I**: AP +1.

**Form and Intent Disrupted**: If the enemies have more than 3 incantations inflicted with \[Qi Stagnation\], DMG Dealt +30%.

**Martial Supremacy**: After taking an action, grant 2 stacks of \[Choreographed Sequence\] to self; when attacking, if this unit has more than 3 stacks of \[Choreographed Sequence\], consume 3 stacks of \[Choreographed Sequence\] to enhance the attack.

### Incantation

**Flowing Needle · Rank 1**: 1-target attack. Deals 200% DMG; inflicts 1 effect from \[Collection of Neg Status\] on the target; while in the enhanced status, inflicts 2 additional effects.

**Flowing Needle · Rank 2**: 1-target attack. Deals 300% DMG; inflicts 1 effect from \[Collection of Neg Status\] on the target; while in the enhanced status, inflicts 2 additional effects.

**Primed Intent · Rank 1**: Self buff. Gains 2 stacks of \[Form and Intent\]: When being attacked, DMG Taken -50% for the attack, casts Flowing Needle on the attacker.

**Primed Intent · Rank 2**: Self buff. Gains 3 stacks of \[Form and Intent\]: When being attacked, DMG Taken -50% for the attack, casts Flowing Needle on the attacker.

### Ultimate

**For the Sake of "Justice"**: 1-target attack. Deals 400% DMG; inflicts \[Qi Stagnation\] onto 2 of the target's incantations for 2 rounds; if enhanced, inflict \[Qi Stagnation\] onto 1 additional incantation.

## Skill set 2

Issue 60 EX-6 · Battle 1 · Limbo

### Passive

**Continuous Action I**: AP +1.

**Form and Intent Disrupted**: If the enemies have more than 3 incantations inflicted with \[Qi Stagnation\], DMG Dealt +30%.

**Martial Supremacy**: After taking an action, grant 2 stacks of \[Choreographed Sequence\] to self; when attacking, if this unit has more than 3 stacks of \[Choreographed Sequence\], consume 3 stacks of \[Choreographed Sequence\] to enhance the attack.

### Incantation

**Flowing Needle · Rank 1**: 1-target attack. Deals 200% DMG; inflicts 1 effect from \[Collection of Neg Status\] on the target; while in the enhanced status, inflicts 2 additional effects.

**Flowing Needle · Rank 2**: 1-target attack. Deals 300% DMG; inflicts 1 effect from \[Collection of Neg Status\] on the target; while in the enhanced status, inflicts 2 additional effects.

**Primed Intent · Rank 1**: Self buff. Gains 2 stacks of \[Form and Intent\]: When being attacked, DMG Taken -50% for the attack, casts Flowing Needle on the attacker.

**Primed Intent · Rank 2**: Self buff. Gains 3 stacks of \[Form and Intent\]: When being attacked, DMG Taken -50% for the attack, casts Flowing Needle on the attacker.

### Ultimate

**For the Sake of "Justice"**: 1-target attack. Deals 400% DMG; inflicts \[Qi Stagnation\] onto 2 of the target's incantations for 2 rounds; if enhanced, inflict \[Qi Stagnation\] onto 1 additional incantation.

## Skill set 3

Issue 9 EX-3 · Battle 1 · Lucidscape

### Passive

**Continuous Action I**: AP +1.

**Form and Intent Disrupted**: If the enemies have more than 3 incantations inflicted with \[Qi Stagnation\], DMG Dealt +30%.

**Martial Supremacy**: After taking an action, grant 2 stacks of \[Choreographed Sequence\] to self; when attacking, if this unit has more than 3 stacks of \[Choreographed Sequence\], consume 3 stacks of \[Choreographed Sequence\] to enhance the attack.

### Incantation

**Flowing Needle · Rank 1**: 1-target attack. Deals 200% DMG; inflicts 1 effect from \[Collection of Neg Status\] on the target; while in the enhanced status, inflicts 2 additional effects.

**Flowing Needle · Rank 2**: 1-target attack. Deals 300% DMG; inflicts 1 effect from \[Collection of Neg Status\] on the target; while in the enhanced status, inflicts 2 additional effects.

**Primed Intent · Rank 1**: Self buff. Gains 2 stacks of \[Form and Intent\]: When being attacked, DMG Taken -50% for the attack, casts Flowing Needle on the attacker.

**Primed Intent · Rank 2**: Self buff. Gains 3 stacks of \[Form and Intent\]: When being attacked, DMG Taken -50% for the attack, casts Flowing Needle on the attacker.

### Ultimate

**For the Sake of "Justice"**: 1-target attack. Deals 400% DMG; inflicts \[Qi Stagnation\] onto 2 of the target's incantations for 2 rounds; if enhanced, inflict \[Qi Stagnation\] onto 1 additional incantation.

## Statuses

- **Qi Stagnation**: Rewrites the incantation's surface. Cannot gain Ultimate when held; when in the Spelldock, whenever the holder takes an action, loses (Current HP x10%) HP. (Does not stack with other effects that rewrite the incantation's surface.)
- **Choreographed Sequence**: Accumulate enough stacks and consume the stacks to enhance the next skill cast.
- **Collection of Neg Status**: There are 5 effects: \[Gash\], \[Pollution\], \[Poison\], \[Corrode\], and \[Bleed\]. Prioritizes effects not yet applied.
- **Form and Intent**: When being attacked, DMG Taken -50% for the attack, casts Flowing Needle on the attacker, and gains Moxie +1 for self.
- **Gash**: When attacked, take additional (own ATK x20%) Genesis DMG.
- **Pollution**: After taking action, takes (the user's ATK x20%) Genesis DMG (stackable).
- **Poison**: At the end of the round, takes Genesis DMG based on the user's ATK (stackable).
- **Corrode**: When a round ends, takes Genesis DMG based on the carrier's current HP.
- **Bleed**: After action, takes (the caster's ATK ×100%) Genesis DMG.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Qi Xing | 奇星 | 奇星 | 奇星 | 기성 |
