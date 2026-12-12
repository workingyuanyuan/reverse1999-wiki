---
title: "TTT"
description: "TTT is a 4-star Star arcanist who deals Mental DMG, dispels Counter and stops enemies from gaining Moxie."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Cyber Defense dispels Counter only from rank 2 on; at rank 1 it is a plain attack."
lastVerified: 2026-11-22
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:TTT.png"
    url: https://reverse1999.fandom.com/wiki/File:TTT.png
  - title: "Image file, uploaded 2023-11-05"
    url: https://static.wikia.nocookie.net/reverse1999/images/5/5b/TTT.png/revision/latest?cb=20231105091253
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
  - title: "Reverse: 1999 Wiki (Fandom), TTT, revision 88274"
    url: https://reverse1999.fandom.com/wiki/TTT?oldid=88274
---

![TTT, full-length art](/art/characters/ttt.webp)

| Field | Value |
| --- | --- |
| Rarity | 4 stars |
| Afflatus | Star |
| Damage | Mental |
| Tags | DPS, Control, Remove Buffs |
| Birthday | March 12 |
| Resonance Patterns | [Z-shaped set](/systems/resonance/): Elucidation, Genuinity, Mercy, Equanimity, Equibalance |
| Psychubes recommended in game | [Long Night Talk](/psychubes/long-night-talk/), [Take the Hard Journey](/psychubes/take-the-hard-journey/), [Let's Set Sail](/psychubes/lets-set-sail/) |
| Mainland release | 2023-05-31 |
| Global release | 2023-10-26 |
| Garments | [Saturday Special](/garments/events/) |
| Profile | [Cover, items, stories, garments and voice lines](/arcanists/ttt/profile/) |

## Stats

| Insight | Level | HP | ATK | Reality DEF | Mental DEF | Critical Technique |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,330 | 220 | 110 | 121 | 200 |
| 0 | 30 | 2,018 | 334 | 167 | 184 | 200 |
| 1 | 40 | 3,383 | 560 | 280 | 308 | 226 |
| 2 | 50 | 5,045 | 835 | 416 | 459 | 252 |

Each Insight stage adds 13.4% of the level 1 value, rounded down; the rows include it. Psychubes and Resonance add to these base values.

## Incantations

### Cyber Defense

**Rank 1**: 1-target attack. Deals 200% Mental DMG.

**Rank 2**: 1-target attack. Deals 250% Mental DMG and dispels all \[Counter\] from the target.

**Rank 3**: 1-target attack. Deals 450% Mental DMG and dispels all \[Counter\] from the target.

### Electricity Security

**Rank 1**: 1-target attack. Deals 160% Mental DMG. This attack gains Penetration Rate +30%.

**Rank 2**: 1-target attack. Deals 240% Mental DMG. This attack gains Penetration Rate +30%.

**Rank 3**: 1-target attack. Deals 400% Mental DMG. This attack gains Penetration Rate +30%.

## Ultimate: Unplug It, Now!

Mass attack. Deals 200% Mental DMG to all enemies. Inflicts the \[Disconcert\] status for 2 rounds on the targets hit.

## Inheritance

**Insight 1 · Privacy Policy**: At the start of the round, if the user's HP is below 50%, enters the \[Concealment\] status for 2 rounds (only triggers 1 time).

**Insight 2 · Privacy Policy Ⅱ**: ATK +5% when entering battle.

| Insight | Max level | Materials |
| --- | --- | --- |
| 1 | 40 | Sharpodonty 8,000; Page of Starlit Ascent ×4; Magnesia Crystal ×3; Spell of Fortune ×2 |
| 2 | 50 | Sharpodonty 25,000; Scroll of Starlit Ascent ×8; Esoteric Bones ×2; Biting Box ×2 |

## Portrait

**Portrait 1**: **Unplug It, Now!**'s effect changes to: deals 225% Mental DMG.

**Portrait 2**: **Cyber Defense**'s effect changes to: at 1/2/3 stars, deals 220/280/500% Mental DMG.

**Portrait 3**: **Unplug It, Now!**'s effect changes to: deals 275% Mental DMG.

**Portrait 4**: **Electricity Security**'s effect changes to: this attack enjoys Penetration Rate +40%.

**Portrait 5**: **Unplug It, Now!**'s effect changes to: deals 300% Mental DMG.

## Statuses

- **Counter**: Grants continuous Counter. Effect is triggered When the caster is attacked.
- **Disconcert**: Cannot gain Moxie.
- **Concealment**: Dodges Reality DMG dealt by non-Ultimate attacks.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| TTT | TTT | TTT | TTT | TTT |
