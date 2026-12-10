---
title: "Cocooned Being"
description: "Cocooned Being is a Beast and Plant boss that deals Mental DMG, met in Limbo."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "The skills of Cocooned Being differ from stage to stage."
lastVerified: 2026-12-09
aliases:
  - "繭中物"
  - "茧中物"
  - "繭の中のもの"
  - "고치 속 존재"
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
| Afflatus | Beast, Plant |
| Damage | Mental |
| Met in | [Limbo](/enemies/limbo/) |

## Stages

| Stage | Mode | Afflatus | Level | HP | Skill set |
| --- | --- | --- | --- | --- | --- |
| Issue 43 EX-7 · Battle 1 | Limbo | Beast | Insight III Level 45 | 154,210 | 1 |
| Issue 43 EX-7 · Battle 1 | Limbo | Beast | Insight III Level 45 | 154,210 | 2 |
| Issue 50 EX-7 · Battle 2 | Limbo | Beast | Insight III Level 45 | 224,210 | 1 |
| Issue 50 EX-7 · Battle 2 | Limbo | Beast | Insight III Level 45 | 224,210 | 2 |
| Issue 62 EX-7 · Battle 2 | Limbo | Plant | Insight III Level 45 | 334,210 | — |

## Description

> Encased in a cocoon formed by the dark sea wind.
>
> This fragile chrysalis is like fine silk intricately woven with patterns of black and blue. The force stirring within the cocoon can shatter the sun like a ship wrecked on a treacherous reef. All things fade, even sunlight; from the dying glow, she emerges, wreathed in the sun's burning halo.

## Skill set 1

Issue 43 EX-7 · Battle 1 · Limbo, Issue 50 EX-7 · Battle 2 · Limbo

### Passive

**Pupae's Cradle**: When entering battle and at the start of the round, for each ally present on the field or in the Backfield, gains DMG Taken Reduction +5% for self for 1 round (stacks up to 5 times).

**Lepidopteran Sequence I**: After entering phase 2, at the end of each round, if this unit is not in the \[Metamorphosis\] status, randomly summons 2 Manus Vindictae members to the Backfield. After an ally dies, extends the channeling duration of \[Metamorphosis\] by 1 round.

### Incantation

**Collateral Impact · Rank 1**: Mass attack. Deals 100% Mental DMG plus (own ATK x50%) Genesis DMG to 2 enemies.

**Collateral Impact · Rank 2**: Mass attack. Deals 150% Mental DMG plus (own ATK x50%) Genesis DMG to 2 enemies.

**Beguiling Thrum · Rank 1**: Mass buff. Grants DMG Taken -15% to all allies for 2 rounds. If no allies are present, summons a Nukutai. If an ally is present, summons the unit to the Backfield.

**Beguiling Thrum · Rank 2**: Mass buff. Grants DMG Taken -20% to all allies for 2 rounds. If no allies are present, summons a Nukutai. If an ally is present, summons the unit to the Backfield.

### Ultimate

**Slit in the Cocoon**: Mass attack. Deals 300% Mental DMG to 2 enemies. Inflicts \[Chaos\] for 1 round on the targets hit.

## Skill set 2

Issue 43 EX-7 · Battle 1 · Limbo, Issue 50 EX-7 · Battle 2 · Limbo

### Passive

**Pupae's Cradle**: When entering battle and at the start of the round, for each ally present on the field or in the Backfield, gains DMG Taken Reduction +5% for self for 1 round (stacks up to 5 times).

**Lepidopteran Sequence I**: After entering phase 2, at the end of each round, if this unit is not in the \[Metamorphosis\] status, summons 2 Manus Vindictae members to the Backfield. After an ally dies, extends the channeling duration of \[Metamorphosis\] by 1 round.

### Incantation

**Strained Breakout · Rank 1**: 1-target attack. Deals 200% Mental DMG to enemy #4; if the target is holding \[Chaos\], deals an additional (the target's Max HP x10%) Genesis DMG.

**Strained Breakout · Rank 2**: 1-target attack. Deals 250% Mental DMG to enemy #4; if the target is holding \[Chaos\], deals an additional (the target's Max HP x10%) Genesis DMG.

**Struggling Free · Rank 1**: Mass attack. Deals 150% Mental DMG to 2 enemies. If this unit is not in the \[Metamorphosis\] status, gains +1 Moxie.

**Struggling Free · Rank 2**: Mass attack. Deals 200% Mental DMG to 2 enemies. If this unit is not in the \[Metamorphosis\] status, gains +1 Moxie.

### Ultimate

**Sea Wind's Burial I**: Self channel. If this unit is in the \[Metamorphosis\] channel status, then end the \[Metamorphosis\] status, immediately cast \[Born of Unadorned Darkness\], and then re-enter the \[Metamorphosis\] status for 3 rounds.

If this unit is not in the \[Metamorphosis\] channel status, then enter the \[Metamorphosis\] status for 1 round.

## Statuses

- **Metamorphosis**: Channels for 3 rounds; when the channel ends, cast \[Born of Unadorned Darkness\] on all enemies.
- **Chaos**: When there are 3 stacks, enters \[DMG Bonus Down Ⅰ\] status for 2 rounds.
- **Born of Unadorned Darkness**: Mass attack. Causes all allies to lose 50% of their current HP, deals 300% Mental DMG to all enemies, and inflicts \[Chaos\] on enemies #3 and #4 for 2 rounds. If no allies are present, also inflicts \[Chaos\] on enemies #1 and #2 for 2 rounds.
- **DMG Bonus Down Ⅰ**: DMG Bonus -40%.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Cocooned Being | 茧中物 | 繭中物 | 繭の中のもの | 고치 속 존재 |
