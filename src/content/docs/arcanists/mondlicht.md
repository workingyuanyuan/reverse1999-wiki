---
title: "Mondlicht"
description: "Mondlicht is a 4-star Mineral arcanist who deals Reality DMG to two enemies at once and loads Silver Bullets."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "A Silver Bullet adds damage only to targets above 50% HP and A Dance only to targets below 50%; Portrait levels move these thresholds to 40% and 60%."
lastVerified: 2026-11-22
aliases:
  - "紅斗篷"
  - "红斗篷"
  - "モントリヒト"
  - "빨간 망토"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Mondlicht.png"
    url: https://reverse1999.fandom.com/wiki/File:Mondlicht.png
  - title: "Image file, uploaded 2023-11-04"
    url: https://static.wikia.nocookie.net/reverse1999/images/3/3b/Mondlicht.png/revision/latest?cb=20231104185712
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
  - title: "Reverse: 1999 Wiki (Fandom), Mondlicht, revision 88285"
    url: https://reverse1999.fandom.com/wiki/Mondlicht?oldid=88285
---

![Mondlicht, full-length art](/art/characters/mondlicht.webp)

| Field | Value |
| --- | --- |
| Rarity | 4 stars |
| Afflatus | Mineral |
| Damage | Reality |
| Tags | DPS, Bullet |
| Birthday | January 1 |
| Resonance Patterns | [Z-shaped set](/systems/resonance/): Elucidation, Genuinity, Mercy, Equanimity, Equibalance |
| Psychubes recommended in game | [Luxurious Leisure](/psychubes/luxurious-leisure/), [His Bounden Duty](/psychubes/his-bounden-duty/) |
| Mainland release | 2023-05-31 |
| Global release | 2023-10-26 |
| Garments | [Silver Schirm](/garments/events/) |
| Profile | [Cover, items, stories, garments and voice lines](/arcanists/mondlicht/profile/) |

## Stats

| Insight | Level | HP | ATK | Reality DEF | Mental DEF | Critical Technique |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,237 | 242 | 99 | 121 | 150 |
| 0 | 30 | 1,877 | 368 | 150 | 184 | 150 |
| 1 | 40 | 3,146 | 616 | 252 | 308 | 170 |
| 2 | 50 | 4,691 | 919 | 376 | 459 | 190 |

Each Insight stage adds 13.4% of the level 1 value, rounded down; the rows include it. Psychubes and Resonance add to these base values.

## Incantations

### A Silver Bullet

**Rank 1**: Mass attack. Deals 120% Reality DMG to 2 enemies. If the target's HP is above 50%, this attack also deals 50% more Reality DMG.

**Rank 2**: Mass attack. Deals 180% Reality DMG to 2 enemies. If the target's HP is above 50%, this attack also deals 75% more Reality DMG.

**Rank 3**: Mass attack. Deals 300% Reality DMG to 2 enemies. If the target's HP is above 50%, this attack also deals 125% more Reality DMG.

### A Dance

**Rank 1**: Mass attack. Deals 120% Reality DMG to 2 enemies. If the target's HP is below 50%, this attack also deals 50% more Reality DMG.

**Rank 2**: Mass attack. Deals 180% Reality DMG to 2 enemies. If the target's HP is below 50%, this attack also deals 75% more Reality DMG.

**Rank 3**: Mass attack. Deals 300% Reality DMG to 2 enemies. If the target's HP is below 50%, this attack also deals 125% more Reality DMG.

## Ultimate: More Deadly than the Big Bad Wolves

1-target attack. Deals 450% Reality DMG. HP +(this attack's DMG ×50%).

## Inheritance

**Insight 1 · Hunter Instinct**: After entering battle and for every 3 rounds afterwards, loads 1 \[Silver Bullet\].

**Insight 2 · Hunter Instinct Ⅱ**: ATK +5% when entering battle.

| Insight | Max level | Materials |
| --- | --- | --- |
| 1 | 40 | Sharpodonty 8,000; Page of Mineral Wealth ×4; Magnesia Crystal ×3; Spell of Fortune ×2 |
| 2 | 50 | Sharpodonty 25,000; Scroll of Mineral Wealth ×8; Esoteric Bones ×2; Biting Box ×2 |

## Portrait

**Portrait 1**: **More Deadly than the Big Bad Wolves**: Reality DMG increased to 500%.

**Portrait 2**: **A Silver Bullet**'s effect changes to: additionally deals Reality DMG when the target's HP is above 40%.

**Portrait 3**: **A Dance**'s effect changes to: additionally deals Reality DMG when the target's HP is below 60%.

**Portrait 4**: **More Deadly than the Big Bad Wolves**: Reality DMG increased to 550%.

**Portrait 5**: **More Deadly than the Big Bad Wolves**'s effect changes to: deals 600% Reality DMG.

## Statuses

- **Silver Bullet**: After attacking, reduces the primary target’s Reality DEF by 20% (reduced by 1 stack on trigger).

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Mondlicht | 红斗篷 | 紅斗篷 | モントリヒト | 빨간 망토 |
