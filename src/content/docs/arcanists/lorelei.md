---
title: "Lorelei"
description: "Lorelei is a 5-star Star arcanist who deals Mental DMG and raises the team's Critical DMG."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Her Ultimate and Insight 1 depend on the kinds of incantations sitting in the team's Spelldock at that moment: attack, buff or debuff cards."
lastVerified: 2026-11-22
aliases:
  - "羅蕾萊"
  - "罗蕾莱"
  - "ローレライ"
  - "로렐라이"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Lorelei.png"
    url: https://reverse1999.fandom.com/wiki/File:Lorelei.png
  - title: "Image file, uploaded 2024-06-03"
    url: https://static.wikia.nocookie.net/reverse1999/images/d/d0/Lorelei.png/revision/latest?cb=20240603153851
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
  - title: "Reverse: 1999 Wiki (Fandom), Lorelei, revision 85015"
    url: https://reverse1999.fandom.com/wiki/Lorelei?oldid=85015
  - title: "【重返未来1999】手牌检索？挂机辅助！——罗蕾莱0塑造全面评测丨强度简评 技能解析 出牌思路 配队＆心相＆共鸣 (Bilibili, 春风满马, 2024-06-01)"
    url: https://www.bilibili.com/video/BV1Uw4m1i7Pf/
---

![Lorelei, full-length art](/art/characters/lorelei.webp)

| Field | Value |
| --- | --- |
| Rarity | 5 stars |
| Afflatus | Star |
| Damage | Mental |
| Tags | Support, DPS |
| Birthday | April 16 |
| Resonance Patterns | [Cross-shaped set](/systems/resonance/): Elucidation, Genuinity, Stupefaction, Aspirational, Hyperphrenia |
| Psychubes recommended in game | [Tiny Wish](/psychubes/tiny-wish/) |
| Mainland release | 2024-05-30 |
| Global release | 2024-09-19 |
| Garments | [礁骨回响](/garments/events/) |
| Profile | [Cover, items, stories, garments and voice lines](/arcanists/lorelei/profile/) |

## Stats

| Insight | Level | HP | ATK | Reality DEF | Mental DEF | Critical Technique |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,312 | 230 | 108 | 108 | 425 |
| 0 | 30 | 1,992 | 349 | 164 | 164 | 425 |
| 1 | 40 | 3,339 | 584 | 275 | 275 | 481 |
| 2 | 50 | 4,979 | 871 | 409 | 409 | 537 |
| 3 | 60 | 5,857 | 1,024 | 481 | 481 | 593 |

Each Insight stage adds 13.4% of the level 1 value, rounded down; the rows include it. Psychubes and Resonance add to these base values.

## Incantations

### On the Shore

**Rank 1**: Mass attack. Deals 120% Mental DMG to 2 enemies. Inflicts 1 stack of \[Weakness\] on the targets hit.

**Rank 2**: Mass attack. Deals 200% Mental DMG to 2 enemies. Inflicts 1 stack of \[Weakness\] on the targets hit.

**Rank 3**: Mass attack. Deals 300% Mental DMG to 2 enemies. Inflicts 1 stack of \[Weakness\] on the targets hit.

### The Call of the Sea

**Rank 1**: Mass buff. Grants Critical DMG +25% and DMG Taken Reduction +15% to all allies for 2 rounds.

**Rank 2**: Mass buff. Grants Critical DMG +35% and DMG Taken Reduction +20% to all allies for 2 rounds.

**Rank 3**: Mass buff. Grants Critical DMG +45% and DMG Taken Reduction +25% to all allies for 2 rounds.

## Ultimate: A Drifting Song

Mass attack. Deals 300% Mental DMG to all enemies; this attack gains bonuses based on the incantations present in the Spelldock:

Each attack incantation grants additional Mental DMG +20%

Each buff incantation grants Critical Rate +10%

Each debuff incantation grants Penetration Rate +20%.

## Inheritance

**Insight 1 · Melody of Hearts**: At the start of the round, triggers one effect for 1 round based on the most common type of incantation in the Spelldock:

Attack incantation: all allies gain DMG Dealt +15%

Buff incantation: all allies gain Critical Rate +15%

Debuff incantation: all enemies suffer DMG Dealt -15%

**Insight 2 · Melody of Hearts II**: Critical Rate +10% when entering battle.

**Insight 3 · Melody of Hearts III**: Right after casting an Ultimate, gain Moxie +1 if the attack scored a critical hit.

| Insight | Max level | Materials |
| --- | --- | --- |
| 1 | 40 | Sharpodonty 12,000; Page of Starlit Ascent ×6; Shattered Bones ×4; Perpetual Cog ×4 |
| 2 | 50 | Sharpodonty 30,000; Scroll of Starlit Ascent ×8; Milled Magnesia ×4; Biting Box ×3 |
| 3 | 60 | Sharpodonty 120,000; Tome of Starlit Ascent ×12; Watch Core ×4; Golden Fleece ×2 |

## Portrait

**Portrait 1**: **A Drifting Song**: The additional Mental DMG dealt from each attack-type incantation is increased to 40%.

**Portrait 2**: **A Drifting Song**: The Critical Rate gained from each buff-type incantation is increased to 20%.

**Portrait 3**: **Melody of Hearts**: The damage increase effect is increased to 20%.

**Portrait 4**: **A Drifting Song**: The Penetration Rate gained from each debuff-type incantation is increased to 30%.

**Portrait 5**: **Melody of Hearts**: The Critical Rate increase effect is increased to 20%.

## Statuses

- **Weakness**: DMG Bonus -25% when attacking (reduced by 1 stack on trigger).

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Lorelei | 罗蕾莱 | 羅蕾萊 | ローレライ | 로렐라이 |

## Mechanics in detail

- In version 1.9, an arcanist's Ultimate card is an incantation too, and Melody of Hearts (Insight 1) counts it along with the other incantations in the Spelldock.[^1]
- In version 1.9, the Critical DMG increase of The Call of the Sea is a buff on allies, so it does not overwrite the debuffs with which [Tooth Fairy](/arcanists/tooth-fairy/) and [Isolde](/arcanists/isolde/) lower enemies' Critical DEF, and it stacks with them.[^1]
- In version 1.9, A Drifting Song counts the arcanists' own incantations and Ultimates, and also incantations of the listed types gained from FAME Cards or Artefacts.[^1]

[^1]: [【重返未来1999】手牌检索？挂机辅助！——罗蕾莱0塑造全面评测丨强度简评 技能解析 出牌思路 配队＆心相＆共鸣 (Bilibili, 春风满马, 2024-06-01)](https://www.bilibili.com/video/BV1Uw4m1i7Pf/)
