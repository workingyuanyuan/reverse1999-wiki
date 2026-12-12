---
title: "Charlie"
description: "Charlie is a 5-star Star arcanist who deals single-target Mental DMG and strips buffs from every enemy."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Her two attacks add damage under different conditions: Thunder to Thee! while she holds a Stats Up or Pos Status effect, Tempest to Thee! while her HP is below 50% (80% from Portrait 3)."
lastVerified: 2026-11-22
aliases:
  - "夏利"
  - "チャーリー"
  - "찰리"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Charlie.png"
    url: https://reverse1999.fandom.com/wiki/File:Charlie.png
  - title: "Image file, uploaded 2023-10-21"
    url: https://static.wikia.nocookie.net/reverse1999/images/c/c9/Charlie.png/revision/latest?cb=20231021215215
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
  - title: "Reverse: 1999 Wiki (Fandom), Charlie, revision 84966"
    url: https://reverse1999.fandom.com/wiki/Charlie?oldid=84966
---

![Charlie, full-length art](/art/characters/charlie.webp)

| Field | Value |
| --- | --- |
| Rarity | 5 stars |
| Afflatus | Star |
| Damage | Mental |
| Tags | DPS, Remove Buffs |
| Birthday | April 23 |
| Resonance Patterns | [T-shaped set](/systems/resonance/): Elucidation, Genuinity, Hyper, Inspire, Delirament |
| Psychubes recommended in game | [A Satisfied Eater](/psychubes/a-satisfied-eater/), [Thunderous Applause](/psychubes/thunderous-applause/) |
| Mainland release | 2023-05-31 |
| Global release | 2023-10-26 |
| Garments | [Through Mirrors and Curtains](/garments/pass/) |
| Profile | [Cover, items, stories, garments and voice lines](/arcanists/charlie/profile/) |

## Stats

| Insight | Level | HP | ATK | Reality DEF | Mental DEF | Critical Technique |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,312 | 264 | 109 | 92 | 129 |
| 0 | 30 | 1,992 | 401 | 166 | 140 | 129 |
| 1 | 40 | 3,339 | 673 | 277 | 234 | 146 |
| 2 | 50 | 4,979 | 1,003 | 413 | 348 | 163 |
| 3 | 60 | 5,857 | 1,179 | 486 | 410 | 180 |

Each Insight stage adds 13.4% of the level 1 value, rounded down; the rows include it. Psychubes and Resonance add to these base values.

## Incantations

### Thunder to Thee!

**Rank 1**: 1-target attack. Deals 180% Mental DMG. If the user has a \[Stats Up\] or \[Pos Status\] effect, this attack deals an additional 40% Mental DMG.

**Rank 2**: 1-target attack. Deals 270% Mental DMG. If the user has a \[Stats Up\] or \[Pos Status\] effect, this attack deals an additional 60% Mental DMG.

**Rank 3**: 1-target attack. Deals 450% Mental DMG. If the user has a \[Stats Up\] or \[Pos Status\] effect, this attack deals an additional 100% Mental DMG.

### Tempest to Thee!

**Rank 1**: 1-target attack. Deals 180% Mental DMG. If the user's HP is below 50%, deals an additional 60% Mental DMG.

**Rank 2**: 1-target attack. Deals 270% Mental DMG. If the user's HP is below 50%, deals an additional 90% Mental DMG.

**Rank 3**: 1-target attack. Deals 450% Mental DMG. If the user's HP is below 50%, deals an additional 150% Mental DMG.

## Ultimate: I Stand Alone on the Stage

Mass attack. Dispels all \[Stats Up\], \[Pos Status\], and \[Counter\] statuses from all enemies and then deals 300% Mental DMG to them.

## Inheritance

**Insight 1 · Troupe Owner**: At the start of the round, if own HP is below 50%, gain DMG Taken -20% and Critical DEF +20% for 1 round.

**Insight 2 · Troupe Owner Ⅱ**: ATK +5% when entering battle.

**Insight 3 · Troupe Owner Ⅲ**: At the start of the round, if own HP is above 50%, gain DMG Dealt +20% for 1 round.

| Insight | Max level | Materials |
| --- | --- | --- |
| 1 | 40 | Sharpodonty 12,000; Page of Starlit Ascent ×6; Spell of Banishing ×5; Solidus ×3 |
| 2 | 50 | Sharpodonty 30,000; Scroll of Starlit Ascent ×8; Liquefied Terror ×5; Salted Mandrake ×2 |
| 3 | 60 | Sharpodonty 120,000; Tome of Starlit Ascent ×12; Wyrmling Skeleton ×5; Golden Fleece ×2 |

## Portrait

**Portrait 1**: **I Stand Alone on the Stage**'s effect changes to: deals 350% Mental DMG.

**Portrait 2**: **Thunder to Thee!**'s effect changes to: at 1/2/3 stars, additionally deals 60/90/150% Mental DMG.

**Portrait 3**: **Tempest to Thee!**'s effect changes to: additionally deals Mental DMG when the caster's HP is below 80%.

**Portrait 4**: **I Stand Alone on the Stage**'s effect changes to: deals 425% Mental DMG.

**Portrait 5**: **I Stand Alone on the Stage**: Mental DMG increased to 500%.

## Statuses

- **Counter**: Grants continuous Counter. Effect is triggered When the caster is attacked.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Charlie | 夏利 | 夏利 | チャーリー | 찰리 |
