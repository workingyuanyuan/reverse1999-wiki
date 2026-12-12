---
title: "Cristallo"
description: "Cristallo is a 4-star Mineral support who deals Reality DMG, raises team DEF and lowers enemy DEF."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Caged Bird lowers Reality DEF only from rank 2; at rank 1 it is a plain 200% hit."
lastVerified: 2026-11-22
aliases:
  - "鉛玻璃"
  - "铅玻璃"
  - "クリスタッロ"
  - "크리스탈로"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Cristallo.png"
    url: https://reverse1999.fandom.com/wiki/File:Cristallo.png
  - title: "Image file, uploaded 2023-11-04"
    url: https://static.wikia.nocookie.net/reverse1999/images/8/8f/Cristallo.png/revision/latest?cb=20231104161833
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
  - title: "Reverse: 1999 Wiki (Fandom), Cristallo, revision 89899"
    url: https://reverse1999.fandom.com/wiki/Cristallo?oldid=89899
---

![Cristallo, full-length art](/art/characters/cristallo.webp)

| Field | Value |
| --- | --- |
| Rarity | 4 stars |
| Afflatus | Mineral |
| Damage | Reality |
| Tags | Support |
| Birthday | December 30 |
| Resonance Patterns | [U-shaped set](/systems/resonance/): Hyper, Overindulgence, Quiescence, Prudentiality, Equanimity |
| Psychubes recommended in game | [Long Night Talk](/psychubes/long-night-talk/), [Take the Hard Journey](/psychubes/take-the-hard-journey/), [Let's Set Sail](/psychubes/lets-set-sail/) |
| Mainland release | 2023-05-31 |
| Global release | 2023-10-26 |
| Garments | [A Dream in Stained Glass](/garments/events/) |
| Profile | [Cover, items, stories, garments and voice lines](/arcanists/cristallo/profile/) |

## Stats

| Insight | Level | HP | ATK | Reality DEF | Mental DEF | Critical Technique |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,662 | 231 | 77 | 77 | 150 |
| 0 | 30 | 2,523 | 351 | 117 | 117 | 150 |
| 1 | 40 | 4,229 | 588 | 196 | 196 | 170 |
| 2 | 50 | 6,305 | 876 | 292 | 292 | 190 |

Each Insight stage adds 13.4% of the level 1 value, rounded down; the rows include it. Psychubes and Resonance add to these base values.

## Incantations

### Caged Bird

**Rank 1**: 1-target attack. Deals 200% Reality DMG.

**Rank 2**: 1-target attack. Deals 200% Reality DMG. Inflicts Reality DEF -25% for 2 rounds on the target hit.

**Rank 3**: 1-target attack. Deals 350% Reality DMG. Inflicts Reality DEF -35% for 3 rounds on the target hit.

### Dustless Blossom

**Rank 1**: Mass buff. Inflicts 1 stack of \[Sturdiness\] on all allies. Reality DEF and Mental DEF +10% for them for 2 rounds.

**Rank 2**: Mass buff. Grants 1 stack of \[Sturdiness\] to all allies. Grants Reality DEF and Mental DEF +15% to all allies for 2 rounds.

**Rank 3**: Mass buff. Grants 1 stack of \[Sturdiness\] to all allies. Grants Reality DEF and Mental DEF +20% to all allies for 2 rounds.

## Ultimate: This Is Radiotherapy

Mass debuff. Inflicts \[Nasty Wound\] and \[Radiation Therapy\] statuses on all enemies for 2 rounds. When the round ends, deals (the caster's ATK ×100%) Genesis DMG to them.

## Inheritance

**Insight 1 · Page of Prayers**: When the caster is attacked, HP +(the caster's ATK ×40%) for another ally with the lowest HP percentage.

**Insight 2 · Page of Prayers Ⅱ**: DMG Heal +10% when entering battle.

| Insight | Max level | Materials |
| --- | --- | --- |
| 1 | 40 | Sharpodonty 8,000; Page of Mineral Wealth ×4; Shattered Bones ×2; Liquefied Terror ×2 |
| 2 | 50 | Sharpodonty 25,000; Scroll of Mineral Wealth ×8; Rough Silver Ingot ×5; Salted Mandrake ×2 |

## Portrait

**Portrait 1**: **This Is Radiotherapy**'s effect changes to: deals (the caster's ATK ×110%) Genesis DMG.

**Portrait 2**: **Caged Bird**'s effect changes to: at 2/3 stars, Reality DEF -30/40%.

**Portrait 3**: **This Is Radiotherapy**'s effect changes to: deals (the caster's ATK ×120%) Genesis DMG.

**Portrait 4**: **This Is Radiotherapy**'s effect changes to: deals (the caster's ATK ×130%) Genesis DMG.

**Portrait 5**: **This Is Radiotherapy**'s effect changes to: deals (the caster's ATK ×140%) Genesis DMG.

## Statuses

- **Sturdiness**: When attacked, DMG Taken Reduction +25% (-1 stack after trigger).
- **Nasty Wound**: Healing Taken -50%.
- **Radiation Therapy**: DMG Taken Reduction -15%. At the end of the round, takes Genesis DMG based on the user's ATK.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Cristallo | 铅玻璃 | 鉛玻璃 | クリスタッロ | 크리스탈로 |
