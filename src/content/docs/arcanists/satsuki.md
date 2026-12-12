---
title: "Satsuki"
description: "Satsuki is a 5-star Plant arcanist who deals Mental DMG and petrifies enemies by stacking Rigidity."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Rigidity petrifies only at 2 stacks, and Petrify ends when the target takes a Reality DMG attack, so her own Mental hits keep it."
lastVerified: 2026-11-22
aliases:
  - "五色月"
  - "사츠키"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Satsuki.png"
    url: https://reverse1999.fandom.com/wiki/File:Satsuki.png
  - title: "Image file, uploaded 2023-10-31"
    url: https://static.wikia.nocookie.net/reverse1999/images/e/e9/Satsuki.png/revision/latest?cb=20231031032734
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
  - title: "Reverse: 1999 Wiki (Fandom), Satsuki, revision 85052"
    url: https://reverse1999.fandom.com/wiki/Satsuki?oldid=85052
---

![Satsuki, full-length art](/art/characters/satsuki.webp)

| Field | Value |
| --- | --- |
| Rarity | 5 stars |
| Afflatus | Plant |
| Damage | Mental |
| Tags | DPS, Control |
| Birthday | May 1 |
| Resonance Patterns | [Cross-shaped set](/systems/resonance/): Elucidation, Genuinity, Stupefaction, Aspirational, Hyperphrenia |
| Psychubes recommended in game | [Blasphemer of Night](/psychubes/blasphemer-of-night/), [Luxurious Leisure](/psychubes/luxurious-leisure/) |
| Mainland release | 2023-05-31 |
| Global release | 2023-10-26 |
| Garments | [Silver Rose](/garments/pass/) |
| Profile | [Cover, items, stories, garments and voice lines](/arcanists/satsuki/profile/) |

## Stats

| Insight | Level | HP | ATK | Reality DEF | Mental DEF | Critical Technique |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,381 | 244 | 115 | 92 | 254 |
| 0 | 30 | 2,097 | 370 | 175 | 140 | 254 |
| 1 | 40 | 3,515 | 620 | 292 | 234 | 288 |
| 2 | 50 | 5,242 | 924 | 436 | 348 | 322 |
| 3 | 60 | 6,167 | 1,086 | 512 | 410 | 356 |

Each Insight stage adds 13.4% of the level 1 value, rounded down; the rows include it. Psychubes and Resonance add to these base values.

## Incantations

### Handcuffed Thief

**Rank 1**: 1-target attack. Deals 200% Mental DMG.

**Rank 2**: 1-target attack. Deals 220% Mental DMG. Inflicts 1 stack of \[Rigidity\] on the target hit.

**Rank 3**: 1-target attack. Deals 330% Mental DMG. Inflicts 2 stacks of \[Rigidity\] on the target hit.

### Dancer of Izu

**Rank 1**: Mass attack. Deals 120% Mental DMG to 2 enemies. This attack enjoys Penetration Rate +30%.

**Rank 2**: Mass attack. Deals 180% Mental DMG to 2 enemies. This attack enjoys Penetration Rate +30%.

**Rank 3**: Mass attack. Deals 300% Mental DMG to 2 enemies. This attack enjoys Penetration Rate +30%.

## Ultimate: Walk Down the Sakura

1-target attack. Deals 550% Mental DMG. Inflicts 2 stacks of \[Rigidity\] on the target hit.

## Inheritance

**Insight 1 · Taisho Maid**: When entering battle, inflicts 1 stack of \[Rigidity\] on all enemies (only triggers 1 time). When defeated, inflicts \[Petrify\] on the enemy with the highest ATK for 2 rounds.

**Insight 2 · Taisho Maid Ⅱ**: Penetration Rate +10% when entering battle.

**Insight 3 · Taisho Maid Ⅲ**: Attacks against enemies with \[Rigidity\] or \[Petrify\] statuses enjoy Penetration Rate +15%. When the caster is attacked by enemies with \[Rigidity\] status, DMG Taken -15%.

| Insight | Max level | Materials |
| --- | --- | --- |
| 1 | 40 | Sharpodonty 12,000; Page of Plantal Vimen ×6; Trembling Tooth ×4; Milled Magnesia ×3 |
| 2 | 50 | Sharpodonty 30,000; Scroll of Plantal Vimen ×8; Esoteric Bones ×5; Holy Silver ×4 |
| 3 | 60 | Sharpodonty 120,000; Tome of Plantal Vimen ×12; Murmur of Insanity ×5; Fruit of Good and Evil ×2 |

## Portrait

**Portrait 1**: **Walk Down the Sakura**: Mental DMG increased to 600%.

**Portrait 2**: **Handcuffed Thief**'s effect changes to: at 1/2/3 stars, deals 220/250/380% Mental DMG.

**Portrait 3**: **Walk Down the Sakura**'s effect changes to: deals 650% Mental DMG.

**Portrait 4**: **Dancer of Izu**'s effect changes to: Penetration Rate +40%.

**Portrait 5**: **Walk Down the Sakura**'s effect changes to: deals 750% Mental DMG.

## Statuses

- **Rigidity**: When there are 2 stacks, turns into Petrify status or extends the duration of existing Petrify status for 1 round.
- **Petrify**: Cannot act. Dispels the effect after taking Reality DMG attack.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Satsuki | 五色月 | 五色月 | 五色月 | 사츠키 |
