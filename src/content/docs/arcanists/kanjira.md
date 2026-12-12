---
title: "Kanjira"
description: "Kanjira is a 5-star Plant arcanist who deals Mental DMG, poisons enemies and cycles three fortunes."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Her bonus effects depend on the fortune she holds that round: Emerald, Pearl and Agate Fortune come in turn, one per round, and each strengthens only one skill."
lastVerified: 2026-11-22
aliases:
  - "坎吉拉"
  - "カンジーラ"
  - "칸지라"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Kanjira.png"
    url: https://reverse1999.fandom.com/wiki/File:Kanjira.png
  - title: "Image file, uploaded 2023-11-18"
    url: https://static.wikia.nocookie.net/reverse1999/images/9/9b/Kanjira.png/revision/latest?cb=20231118210035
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
  - title: "Reverse: 1999 Wiki (Fandom), Kanjira, revision 85005"
    url: https://reverse1999.fandom.com/wiki/Kanjira?oldid=85005
---

![Kanjira, full-length art](/art/characters/kanjira.webp)

| Field | Value |
| --- | --- |
| Rarity | 5 stars |
| Afflatus | Plant |
| Damage | Mental |
| Tags | DPS, Poison, Support |
| Birthday | April 8 |
| Resonance Patterns | [Z-shaped set](/systems/resonance/): Elucidation, Genuinity, Mercy, Equanimity, Equibalance |
| Psychubes recommended in game | [Her Mournful Face](/psychubes/her-mournful-face/) |
| Mainland release | 2023-09-07 |
| Global release | 2024-01-18 |
| Garments | [The Night Visitor](/garments/pass/) |
| Profile | [Cover, items, stories, garments and voice lines](/arcanists/kanjira/profile/) |

## Stats

| Insight | Level | HP | ATK | Reality DEF | Mental DEF | Critical Technique |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,312 | 237 | 112 | 120 | 196 |
| 0 | 30 | 1,992 | 360 | 169 | 182 | 196 |
| 1 | 40 | 3,339 | 602 | 284 | 304 | 222 |
| 2 | 50 | 4,979 | 897 | 423 | 454 | 248 |
| 3 | 60 | 5,857 | 1,055 | 498 | 534 | 274 |

Each Insight stage adds 13.4% of the level 1 value, rounded down; the rows include it. Psychubes and Resonance add to these base values.

## Incantations

### Hey, Punji!

**Rank 1**: 1-target attack. Deals 150% Mental DMG. Inflicts \[Poison\] for 2 rounds on the target hit: at the end of the round, deals (the user's ATK x30%) Genesis DMG to the target. If the user is in the \[Emerald Fortune\] status, inflicts 1 additional instance of the same \[Poison\] on the target.

**Rank 2**: 1-target attack. Deals 250% Mental DMG. Inflicts \[Poison\] for 2 rounds on the target hit: at the end of the round, deals (the user's ATK x30%) Genesis DMG to the target. If the user is in the \[Emerald Fortune\] status, inflicts 1 additional instance of the same \[Poison\] on the target.

**Rank 3**: 1-target attack. Deals 450% Mental DMG. Inflicts \[Poison\] for 2 rounds on the target hit: at the end of the round, deals (the user's ATK x30%) Genesis DMG to the target. If the user is in the \[Emerald Fortune\] status, inflicts 1 additional instance of the same \[Poison\] on the target.

### Oh, Divination!

**Rank 1**: 1-target attack. Deals 200% Mental DMG. If the caster is in \[Pearl Fortune\] status, inflicts 1 additional stack of \[Confusion\] on the target.

**Rank 2**: 1-target attack. Deals 300% Mental DMG. If the caster is in \[Pearl Fortune\] status, inflicts 1 additional stack of \[Confusion\] on the target.

**Rank 3**: 1-target attack. Deals 500% Mental DMG. If the caster is in \[Pearl Fortune\] status, inflicts 1 additional stack of \[Confusion\] on the target.

## Ultimate: Song of Wandering

Mass attack. Deals 300% Mental DMG to all enemies. This attack enjoys Ultimate Might +10%. If the caster is in \[Agate Fortune\] status, gains additional Ultimate Might +15%.

## Inheritance

**Insight 1 · Seasoned Wanderer**: When a round starts, performs 1 Divination and acquires each of these every round in the sequence provided.

\[Emerald Fortune\], \[Pearl Fortune\], and \[Agate Fortune\].

**Insight 2 · Seasoned Wanderer Ⅱ**: DMG Taken -8% when entering battle.

**Insight 3 · Seasoned Wanderer Ⅲ**: When attacking a target in \[Neg Status\] Ultimate Might +10% for the caster.

| Insight | Max level | Materials |
| --- | --- | --- |
| 1 | 40 | Sharpodonty 12,000; Page of Plantal Vimen ×6; Trembling Tooth ×4; Milled Magnesia ×3 |
| 2 | 50 | Sharpodonty 30,000; Scroll of Plantal Vimen ×8; Esoteric Bones ×5; Holy Silver ×4 |
| 3 | 60 | Sharpodonty 120,000; Tome of Plantal Vimen ×12; Murmur of Insanity ×5; Fruit of Good and Evil ×2 |

## Portrait

**Portrait 1**: **Seasoned Wanderer**'s effect changes to: If the caster is in \[Emerald Fortune\] status, when casting \[Hey, Punji!\], inflicts \[Poison\] status with +1 round of duration.

**Portrait 2**: **Oh, Divination!**'s effect changes to: at 1/2/3 stars, deals 220/330/550% Mental DMG.

**Portrait 3**: **Seasoned Wanderer**'s effect changes to: if the caster is in \[Agate Fortune\] status, when casting \[Song of Wandering\], Ultimate Might +15%.

**Portrait 4**: **Hey, Punji!**: At Incantation rank 1/2/3, Mental DMG increased to 170/280/500%.

**Portrait 5**: **Song of Wandering**'s effect changes to: deals 350% Mental DMG.

## Statuses

- **Poison**: At the end of the round, takes Genesis DMG based on the user's ATK (stackable).
- **Emerald Fortune**: Enhances \[Hey, Punji!\] (cannot be dispelled).
- **Pearl Fortune**: Enhances \[Oh, Divination!\] (cannot be dispelled).
- **Confusion**: Critical Resist -25% (stackable, each stack timed independently).
- **Agate Fortune**: Enhances \[Song of Wandering\] (cannot be dispelled).

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Kanjira | 坎吉拉 | 坎吉拉 | カンジーラ | 칸지라 |
