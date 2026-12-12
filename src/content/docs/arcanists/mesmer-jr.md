---
title: "Mesmer Jr."
description: "Mesmer Jr. is a 4-star Intellect arcanist who deals Mental DMG, dispels enemy buffs and dazes with Paralyze."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Magnetic Current dispels the target's Stats Up and Pos Status effects only from rank 2; at rank 1 it only deals damage."
lastVerified: 2026-11-22
aliases:
  - "小梅斯梅爾"
  - "小梅斯梅尔"
  - "メスメル・Jr."
  - "메스머 주니어"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Mesmer Jr..png"
    url: https://reverse1999.fandom.com/wiki/File:Mesmer_Jr..png
  - title: "Image file, uploaded 2023-11-18"
    url: https://static.wikia.nocookie.net/reverse1999/images/d/da/Mesmer_Jr..png/revision/latest?cb=20231118191921
sources:
  - title: "re1999-data-global, global client 111.0.1077: character and skill tables"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
  - title: "re1999-data-global, global client 111.0.1077: English text"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/7308a19ec644c60fd539034c9815cfaa23237dda/data/configs/language/language_en.json
  - title: "re1999-data, mainland client 113.0.1422: character.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json/character.json
  - title: "re1999-data, mainland client 113.0.1422: character_level.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json/character_level.json
  - title: "re1999-data, mainland client 113.0.1422: character_rank.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json/character_rank.json
  - title: "re1999-data, mainland client 113.0.1422: SkillConfig.lua (stats by level and Insight)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/SkillConfig.lua
  - title: "re1999-data, mainland client 113.0.1422: HeroMo.lua (base stats on the stats screen)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/model/HeroMo.lua
  - title: "Reverse: 1999 Wiki (Fandom), Mesmer Jr., revision 88279"
    url: https://reverse1999.fandom.com/wiki/Mesmer_Jr.?oldid=88279
---

![Mesmer Jr., full-length art](/art/characters/mesmer-jr.webp)

| Field | Value |
| --- | --- |
| Rarity | 4 stars |
| Afflatus | Intellect |
| Damage | Mental |
| Tags | DPS, Control |
| Birthday | September 20 |
| Resonance Patterns | [Z-shaped set](/systems/resonance/): Elucidation, Genuinity, Mercy, Equanimity, Equibalance |
| Psychubes recommended in game | [The Severed and the Rest](/psychubes/the-severed-and-the-rest/) |
| Mainland release | 2023-05-31 |
| Global release | 2023-10-26 |
| Garments | [A Day to Rest](/garments/events/) |
| Profile | [Cover, items, stories, garments and voice lines](/arcanists/mesmer-jr/profile/) |

## Stats

| Insight | Level | HP | ATK | Reality DEF | Mental DEF | Critical Technique |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,197 | 245 | 110 | 132 | 276 |
| 0 | 30 | 1,816 | 371 | 167 | 201 | 276 |
| 1 | 40 | 3,045 | 622 | 280 | 336 | 312 |
| 2 | 50 | 4,540 | 926 | 416 | 500 | 348 |

Each Insight stage adds 13.4% of the level 1 value, rounded down; the rows include it. Psychubes and Resonance add to these base values.

## Incantations

### Magnetic Current

**Rank 1**: 1-target attack. Deals 200% Mental DMG.

**Rank 2**: 1-target attack. Deals 250% Mental DMG and dispels all \[Stats Up\] and \[Pos Status\] statuses from the target.

**Rank 3**: 1-target attack. Deals 450% Mental DMG and dispels all \[Stats Up\] and \[Pos Status\] statuses from the target.

### Inhibition Ring

**Rank 1**: Mass buff. Mental DEF +10% for all allies for 2 rounds and gives the caster 1 stack of \[Stabilize\].

**Rank 2**: Mass buff. Mental DEF +15% for all allies for 2 rounds and gives the caster 1 stack of \[Stabilize\].

**Rank 3**: Mass buff. Mental DEF +20% for all allies for 2 rounds and inflicts 2 stacks of \[Stabilize\] on them.

## Ultimate: Artificial Somnambulism Therapy

Mass attack. Deals 200% Mental DMG to all enemies. Inflicts 1 stack of \[Paralyze\] on the targets hit and 1 additional stack of \[Paralyze\] on the main target.

## Inheritance

**Insight 1 · Blocking Agent**: At the end of every 2 rounds, inflicts 1 stack of \[Stabilize\] on the ally with the lowest HP percentage.

**Insight 2 · Blocking Agent Ⅱ**: Reality DEF and Mental DEF +10% when entering battle.

| Insight | Max level | Materials |
| --- | --- | --- |
| 1 | 40 | Sharpodonty 8,000; Page of Mineral Wealth ×2; Page of Starlit Ascent ×2; Shattered Bones ×2; Liquefied Terror ×2 |
| 2 | 50 | Sharpodonty 25,000; Scroll of Mineral Wealth ×4; Scroll of Starlit Ascent ×4; Rough Silver Ingot ×5; Salted Mandrake ×2 |

## Portrait

**Portrait 1**: **Artificial Somnambulism Therapy**'s effect changes to: deals 225% Mental DMG.

**Portrait 2**: **Magnetic Current**'s effect changes to: at 1/2/3 stars, deals 220/280/500% Mental DMG.

**Portrait 3**: **Artificial Somnambulism Therapy**'s effect changes to: deals 250% Mental DMG.

**Portrait 4**: **Artificial Somnambulism Therapy**'s effect changes to: deals 275% Mental DMG.

**Portrait 5**: **Artificial Somnambulism Therapy**'s effect changes to: deals 325% Mental DMG.

## Statuses

- **Stabilize**: When attacked by Mental DMG, DMG Taken Reduction +30% (-1 stack after trigger).
- **Paralyze**: When there are 2 stacks, turns into Daze status or extends the duration of existing Daze status for 1 round.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Mesmer Jr. | 小梅斯梅尔 | 小梅斯梅爾 | メスメル・Jr. | 메스머 주니어 |
