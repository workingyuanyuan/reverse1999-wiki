---
title: "Pavia"
description: "Pavia is a 4-star Beast arcanist who deals Mental DMG to two enemies, with bonuses set by his own HP."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Dirty Thing deals its extra damage only while Pavia's HP is above 50%, and Poor Sod only while it is below 50%."
lastVerified: 2026-11-22
aliases:
  - "狼群"
  - "パヴィア"
  - "파비아"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Pavia.png"
    url: https://reverse1999.fandom.com/wiki/File:Pavia.png
  - title: "Image file, uploaded 2023-10-31"
    url: https://static.wikia.nocookie.net/reverse1999/images/c/ca/Pavia.png/revision/latest?cb=20231031190110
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
  - title: "Reverse: 1999 Wiki (Fandom), Pavia, revision 88277"
    url: https://reverse1999.fandom.com/wiki/Pavia?oldid=88277
---

![Pavia, full-length art](/art/characters/pavia.webp)

| Field | Value |
| --- | --- |
| Rarity | 4 stars |
| Afflatus | Beast |
| Damage | Mental |
| Tags | DPS |
| Birthday | July 24 |
| Resonance Patterns | [T-shaped set](/systems/resonance/): Elucidation, Genuinity, Hyper, Inspire, Delirament |
| Psychubes recommended in game | [A Satisfied Eater](/psychubes/a-satisfied-eater/), [Luxurious Leisure](/psychubes/luxurious-leisure/) |
| Mainland release | 2023-05-31 |
| Global release | 2023-10-26 |
| Garments | [The Leap of a Wolf](/garments/store/) |
| Profile | [Cover, items, stories, garments and voice lines](/arcanists/pavia/profile/) |

## Stats

| Insight | Level | HP | ATK | Reality DEF | Mental DEF | Critical Technique |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,064 | 264 | 99 | 83 | 250 |
| 0 | 30 | 1,615 | 401 | 150 | 125 | 250 |
| 1 | 40 | 2,706 | 672 | 252 | 210 | 283 |
| 2 | 50 | 4,035 | 1,002 | 376 | 313 | 316 |

Each Insight stage adds 13.4% of the level 1 value, rounded down; the rows include it. Psychubes and Resonance add to these base values.

## Incantations

### Dirty Thing

**Rank 1**: Mass attack. Deals 120% Mental DMG to 2 enemies. If the user's HP is above 50%, this attack deals an additional 50% Mental DMG.

**Rank 2**: Mass attack. Deals 180% Mental DMG to 2 enemies. If the user's HP is above 50%, this attack deals an additional 75% Mental DMG.

**Rank 3**: Mass attack. Deals 300% Mental DMG to 2 enemies. If the user's HP is above 50%, this attack deals an additional 125% Mental DMG.

### Poor Sod

**Rank 1**: Mass attack. Deals 135% Mental DMG to 2 enemies. If the user's HP is below 50%, deals an additional 40% Mental DMG.

**Rank 2**: Mass attack. Deals 200% Mental DMG to 2 enemies. If the user's HP is below 50%, deals an additional 60% Mental DMG.

**Rank 3**: Mass attack. Deals 330% Mental DMG to 2 enemies. If the user's HP is below 50%, deals an additional 100% Mental DMG.

## Ultimate: Nosier Than Me

1-target attack. Deals 400% Mental DMG. Enters the \[Self-healing\] status for 3 rounds: At the start of the round, recovers (Missing HP x25%) HP.

## Inheritance

**Insight 1 · A Great Thing**: Every time an ally dies, DMG Dealt, Critical Rate and Critical Resist Rate +10%, and DMG Taken -10%.

**Insight 2 · A Great Thing Ⅱ**: DMG Taken -8% when entering battle.

| Insight | Max level | Materials |
| --- | --- | --- |
| 1 | 40 | Sharpodonty 8,000; Page of Beastly Thirst ×4; Spell of Banishing ×4; Esoteric Bones ×2 |
| 2 | 50 | Sharpodonty 25,000; Scroll of Beastly Thirst ×8; Liquefied Terror ×3; Holy Silver ×2 |

## Portrait

**Portrait 1**: **Nosier Than Me**'s effect changes to: deals 475% Mental DMG.

**Portrait 2**: **Dirty Thing**'s effect changes to: at 1/2/3 stars, additionally deals 65/95/155% Mental DMG.

**Portrait 3**: **Poor Sod**'s effect changes to: at 1/2/3 stars, additionally deals 55/80/130% Mental DMG.

**Portrait 4**: **Nosier Than Me**'s effect changes to: deals 550% Mental DMG.

**Portrait 5**: **Nosier Than Me**'s effect changes to: Deals 600% Mental DMG. The \[Self-healing\] status now recovers (the user's Missing HP x35%) HP.

## Statuses

- **Self-healing**: At the start of the round, recover the holder's Missing HP.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Pavia | 狼群 | 狼群 | パヴィア | 파비아 |
