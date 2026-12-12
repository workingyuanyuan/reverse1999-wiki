---
title: "Sotheby"
description: "Sotheby is a 6-star Plant arcanist who deals Reality DMG, poisons enemies and heals allies; she has Euphoria."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Her Euphoria opens only at Insight III level 30, and its first level replaces her Insight 3 passive with a longer Cure."
lastVerified: 2026-11-22
aliases:
  - "蘇芙比"
  - "苏芙比"
  - "サザビー"
  - "소더비"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Sotheby.png"
    url: https://reverse1999.fandom.com/wiki/File:Sotheby.png
  - title: "Image file, uploaded 2023-11-03"
    url: https://static.wikia.nocookie.net/reverse1999/images/8/80/Sotheby.png/revision/latest?cb=20231103041312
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
  - title: "Reverse: 1999 Wiki (Fandom), Sotheby, revision 85059"
    url: https://reverse1999.fandom.com/wiki/Sotheby?oldid=85059
  - title: "【重返未来1999】短板明显！苏芙比简单评测丨组合搭配 技能解析 教你避免短板 (Bilibili, 春风满马, 2023-05-31)"
    url: https://www.bilibili.com/video/BV1to4y1K77P/
---

![Sotheby, full-length art](/art/characters/sotheby.webp)

| Field | Value |
| --- | --- |
| Rarity | 6 stars |
| Afflatus | Plant |
| Damage | Reality |
| Tags | Heal, Poison |
| Birthday | April 15 |
| Resonance Patterns | [Z-shaped set](/systems/resonance/): Elucidation, Genuinity, Mercy, Equanimity, Equibalance |
| Psychubes recommended in game | [Your Friendly Exorcist](/psychubes/your-friendly-exorcist/), [Her Mournful Face](/psychubes/her-mournful-face/) |
| Mainland release | 2023-05-31 |
| Global release | 2023-10-26 |
| Garments | [Deep in the Curtains](/garments/store/), [The Red Thread of Fate](/garments/store/) |
| Profile | [Cover, items, stories, garments and voice lines](/arcanists/sotheby/profile/) |

## Stats

| Insight | Level | HP | ATK | Reality DEF | Mental DEF | Critical Technique |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,656 | 246 | 116 | 116 | 204 |
| 0 | 30 | 2,513 | 374 | 176 | 176 | 204 |
| 1 | 40 | 4,213 | 626 | 294 | 294 | 231 |
| 2 | 50 | 6,282 | 933 | 438 | 438 | 258 |
| 3 | 60 | 7,390 | 1,097 | 515 | 515 | 285 |

Each Insight stage adds 13.4% of the level 1 value, rounded down; the rows include it. Psychubes and Resonance add to these base values.

## Incantations

### Triple the Dose!

**Rank 1**: Mass attack. Deals 80% Reality DMG to 2 enemies. Inflicts \[Poison\] for 2 rounds on the targets hit: at the end of the round, deals (the user's ATK x30%) Genesis DMG to the target.

**Rank 2**: Mass attack. Deals 120% Reality DMG to 2 enemies. Inflicts \[Poison\] for 3 rounds on the targets hit: at the end of the round, deals (the user's ATK x30%) Genesis DMG to the target.

**Rank 3**: Mass attack. Deals 200% Reality DMG to 2 enemies. Inflicts \[Poison\] for 5 rounds on the targets hit: at the end of the round, deals (the user's ATK x30%) Genesis DMG to the target.

### Concentrated Essence!

**Rank 1**: Mass healing. Gives all allies 2 rounds of \[Cure\]: when a round starts, HP +(the caster's ATK ×50%).

**Rank 2**: Mass healing. Gives all allies 2 rounds of \[Cure\]: when a round starts, HP +(the caster's ATK ×75%).

**Rank 3**: Mass healing. Gives all allies 2 rounds of \[Cure\]: when a round starts, HP +(the caster's ATK ×125%).

## Ultimate: Mix Them All Up!

Mass attack. Deals 350% Reality DMG to all enemies and all active \[Poison\] and \[Cure\] statuses on every character take effect immediately.

## Inheritance

**Insight 1 · Genius Lady**: The duration of \[Poison\] inflicted by \[Triple the Dose!\] +1 round.

**Insight 2 · Genius Lady Ⅱ**: Healing Done +10% when entering battle.

**Insight 3 · Genius Lady Ⅲ**: Before \[Concentrated Essence!\] inflicts \[Cure\] status, the \[Cure\] statuses on all allies take effect immediately.

| Insight | Max level | Materials |
| --- | --- | --- |
| 1 | 40 | Sharpodonty 18,000; Page of Plantal Vimen ×6; Magnesia Crystal ×6; Esoteric Bones ×5 |
| 2 | 50 | Sharpodonty 40,000; Scroll of Plantal Vimen ×10; Rough Silver Ingot ×4; Prophetic Bird ×5 |
| 3 | 60 | Sharpodonty 200,000; Tome of Plantal Vimen ×16; Platinum Ouija ×5; Mistilteinn ×3 |

## Portrait

**Portrait 1**: **Mix Them All Up!**: The Reality DMG dealt is increased to 450%.

**Portrait 2**: **Triple the Dose!**'s effect changes to: \[Poison\] status inflicted by the skill deals (the caster's ATK ×40%) Genesis DMG.

**Portrait 3**: **Concentrated Essence!**'s effect changes to: HP +(the caster's ATK ×60/90/150%)

**Portrait 4**: **Mix Them All Up!**: Reality DMG increased to 500%.

**Portrait 5**: **Triple the Dose!**'s effect changes to: \[Poison\] status inflicted by the skill deals (the caster's ATK ×50%) Genesis DMG.

## Euphoria

**Epiphany 1, level 1**: \[Cure\] Enhancement: After being attacked, if own current HP is below 40%, this effect is triggered immediately and the duration is reduced by 1 round. This effect also becomes stackable.

**Genius Lady** Insight III upgrade: The \[Cure\] that is granted by \[Concentrated Essence!\] gains +1 round duration.

**Epiphany 1, level 2**: When entering battle, Sotheby gains Healing Done +7% for every 1000 Max HP she has.

**Epiphany 1, level 3**: When entering battle, Sotheby gains Poison DMG Bonus +2% for every 100 ATK she has.

**Epiphany 1, level 4**: At the start of the round, grant 1 stack of \[Duality Potion\] to self.

## Statuses

- **Poison**: At the end of the round, takes Genesis DMG based on the user's ATK (stackable).
- **Cure**: At the start of the round, recovers HP based on the user's ATK.
- **Duality Potion**: After attacking, consume all stacks; for each stack consumed, inflict 1 instance of \[Poison\] on the target for 2 rounds: at the end of the round, deal (the user's ATK x30%) Genesis DMG to the target; also grant \[Cure\] to all allies for 2 rounds (stacks up to 2 times).

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Sotheby | 苏芙比 | 蘇芙比 | サザビー | 소더비 |

## Mechanics in detail

- In version 1.0, the Genesis DMG of [Sotheby](/arcanists/sotheby/)'s Poison grows with her ATK only and gains from no damage increase, including allies' buffs that raise damage dealt and the extra damage from Afflatus advantage.[^1]
- In version 1.0, each Poison from [Sotheby](/arcanists/sotheby/)'s Triple the Dose! counts as a separate Neg Status instead of adding a stack to one, so an enemy that has taken her Poison twice carries two Neg Statuses and meets the at-least-2-Neg-Statuses condition of [Blasphemer of Night](/psychubes/blasphemer-of-night/).[^1]

[^1]: [【重返未来1999】短板明显！苏芙比简单评测丨组合搭配 技能解析 教你避免短板 (Bilibili, 春风满马, 2023-05-31)](https://www.bilibili.com/video/BV1to4y1K77P/)
