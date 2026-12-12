---
title: "Bkornblume"
description: "Bkornblume is a 5-star Plant arcanist who deals Reality DMG, weakens all enemies and seals Ultimates."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Her Ultimate seals the target for 3 rounds; a target immune to Seal loses 2 Moxie instead."
lastVerified: 2026-11-22
aliases:
  - "柏林以東"
  - "柏林以东"
  - "コーンブルメ"
  - "콘블룸"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Bkornblume.png"
    url: https://reverse1999.fandom.com/wiki/File:Bkornblume.png
  - title: "Image file, uploaded 2023-10-25"
    url: https://static.wikia.nocookie.net/reverse1999/images/a/ac/Bkornblume.png/revision/latest?cb=20231025015231
sources:
  - title: "re1999-data-global, global client 111.0.1077: character, skill and Euphoria tables"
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
  - title: "Reverse: 1999 Wiki (Fandom), Bkornblume, revision 98564"
    url: https://reverse1999.fandom.com/wiki/Bkornblume?oldid=98564
  - title: "【重返未来1999】夜色陷阱？洁西卡0塑造全面评测丨共鸣 技能 组合搭配 培养建议 (Bilibili, 春风满马, 2023-08-17)"
    url: https://www.bilibili.com/video/BV19N411q7LB/
---

![Bkornblume, full-length art](/art/characters/bkornblume.webp)

| Field | Value |
| --- | --- |
| Rarity | 5 stars |
| Afflatus | Plant |
| Damage | Reality |
| Tags | DPS, Support, Control |
| Birthday | February 9 |
| Resonance Patterns | [Z-shaped set](/systems/resonance/): Elucidation, Genuinity, Mercy, Equanimity, Equibalance |
| Psychubes recommended in game | [Blasphemer of Night](/psychubes/blasphemer-of-night/), [Luxurious Leisure](/psychubes/luxurious-leisure/) |
| Mainland release | 2023-05-31 |
| Global release | 2023-10-26 |
| Garments | [Truth Behind the Deep Red](/garments/pass/) |
| Profile | [Cover, items, stories, garments and voice lines](/arcanists/bkornblume/profile/) |

## Stats

| Insight | Level | HP | ATK | Reality DEF | Mental DEF | Critical Technique |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,326 | 255 | 100 | 115 | 140 |
| 0 | 30 | 2,013 | 387 | 152 | 175 | 140 |
| 1 | 40 | 3,374 | 649 | 254 | 292 | 158 |
| 2 | 50 | 5,031 | 968 | 379 | 436 | 176 |
| 3 | 60 | 5,919 | 1,139 | 445 | 512 | 194 |

Each Insight stage adds 13.4% of the level 1 value, rounded down; the rows include it. Psychubes and Resonance add to these base values.

## Incantations

### Watch Her Sleeves

**Rank 1**: Mass attack. Deals 135% Reality DMG to 2 enemies. If the target is in \[Stats Down\], \[Neg Status\], or \[Control\] statuses, this attack deals 30% more Reality DMG.

**Rank 2**: Mass attack. Deals 200% Reality DMG to 2 enemies. If the target is in \[Stats Down\], \[Neg Status\], or \[Control\] statuses, this attack deals 45% more Reality DMG.

**Rank 3**: Mass attack. Deals 335% Reality DMG to 2 enemies. If the target is in \[Stats Down\], \[Neg Status\], or \[Control\] statuses, this attack deals 75% more Reality DMG.

### Prying Ear

**Rank 1**: Mass debuff. All enemies suffer Reality DEF -15% and DMG Taken +15%. Lasts 2 rounds.

**Rank 2**: Mass debuff. All enemies suffer Reality DEF -20% and DMG Taken +20%. Lasts 2 rounds.

**Rank 3**: Mass debuff. All enemies suffer Reality DEF -25% and DMG Taken +25%. Lasts 3 rounds.

## Ultimate: Uninvited Reviewer

1-target attack. Deals 550% Reality DMG. Inflicts \[Seal\] for 3 rounds on the target hit. If the target is immune to \[Seal\], inflicts Moxie -2 on the target instead.

## Inheritance

**Insight 1 · Reverse Flow**: When the enemy is in \[Stats Down\], \[Neg Status\], or \[Control\] statuses, DMG Dealt +20% to the enemy.

**Insight 2 · Reverse Flow Ⅱ**: ATK +5% when entering battle.

**Insight 3 · Reverse Flow Ⅲ**: When the caster is attacked by an enemy in \[Stats Down\], \[Neg Status\], or \[Control\] statuses, DMG Taken -20%.

| Insight | Max level | Materials |
| --- | --- | --- |
| 1 | 40 | Sharpodonty 12,000; Page of Plantal Vimen ×6; Trembling Tooth ×4; Esoteric Bones ×3 |
| 2 | 50 | Sharpodonty 30,000; Scroll of Plantal Vimen ×8; Milled Magnesia ×4; Holy Silver ×3 |
| 3 | 60 | Sharpodonty 120,000; Tome of Plantal Vimen ×12; Murmur of Insanity ×6; Fruit of Good and Evil ×2 |

## Portrait

**Portrait 1**: **Uninvited Reviewer**'s effect changes to: deals 625% Reality DMG.

**Portrait 2**: **Watch Her Sleeves**'s effect changes to: at 1/2/3 stars, additionally deals 45/65/100% Reality DMG to enemies in \[Stats Down\], \[Neg Status\] or \[Control\] statuses.

**Portrait 3**: **Uninvited Reviewer**'s effect changes to: deals 675% Reality DMG.

**Portrait 4**: **Uninvited Reviewer**'s effect changes to: deals 750% Reality DMG.

**Portrait 5**: **Uninvited Reviewer**'s effect changes to: deals 800% Reality DMG.

## Euphoria

**Epiphany 1, level 1**: At the end of the round, if this unit was not attacked for the round, gain Moxie +1.

**Epiphany 1, level 2**: At the end of the round, inflict 1 stack of \[Weakness\] on enemy units that did not attack this unit during the round.

**Epiphany 1, level 3**: Gain an additional DMG Dealt +10% against enemies holding a \[Stats Down\], \[Neg Status\], or \[Control\] status.

**Epiphany 1, level 4**: When casting **Uninvited Reviewer**, Penetration Rate +30% for self. Right before casting **Uninvited Reviewer**, inflict Critical DEF -20% on the target for 2 rounds.

## Statuses

- **Control**: Statuses that limit characters' actions: Daze, Petrify, Nightmare, Freeze, Disarm, Silence, Seal.
- **Seal**: Cannot use Ultimate.
- **Weakness**: DMG Bonus -25% when attacking (reduced by 1 stack on trigger).

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Bkornblume | 柏林以东 | 柏林以東 | コーンブルメ | 콘블룸 |

## Mechanics in detail

- In version 1.2, the Reality DEF reduction from Prying Ear counts as Stats Down, not as a Neg Status.[^1]

[^1]: [【重返未来1999】夜色陷阱？洁西卡0塑造全面评测丨共鸣 技能 组合搭配 培养建议 (Bilibili, 春风满马, 2023-08-17)](https://www.bilibili.com/video/BV19N411q7LB/)
