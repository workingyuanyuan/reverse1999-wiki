---
title: "Sputnik"
description: "Sputnik is a 3-star Star arcanist who deals Mental DMG, drains Moxie with a counter, and disarms and silences."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Revolving Momentum's extra damage needs Sputnik's HP above 50%; Portrait 2 lowers the threshold to 40% and Portrait 4 to 30%."
lastVerified: 2026-11-22
aliases:
  - "斯普特尼克"
  - "スプートニク"
  - "스푸트니크"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Sputnik.png"
    url: https://reverse1999.fandom.com/wiki/File:Sputnik.png
  - title: "Image file, uploaded 2023-11-11"
    url: https://static.wikia.nocookie.net/reverse1999/images/7/7a/Sputnik.png/revision/latest?cb=20231111012045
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
  - title: "Reverse: 1999 Wiki (Fandom), Sputnik, revision 88268"
    url: https://reverse1999.fandom.com/wiki/Sputnik?oldid=88268
---

![Sputnik, full-length art](/art/characters/sputnik.webp)

| Field | Value |
| --- | --- |
| Rarity | 3 stars |
| Afflatus | Star |
| Damage | Mental |
| Tags | DPS, Control |
| Birthday | October 4 |
| Resonance Patterns | [U-shaped set](/systems/resonance/): Hyper, Overindulgence, Quiescence, Prudentiality, Equanimity |
| Psychubes recommended in game | [Long Night Talk](/psychubes/long-night-talk/), [Take the Hard Journey](/psychubes/take-the-hard-journey/), [Let's Set Sail](/psychubes/lets-set-sail/) |
| Mainland release | 2023-05-31 |
| Global release | 2023-10-26 |
| Garments | [Eek, Eek!](/garments/events/) |
| Profile | [Cover, items, stories, garments and voice lines](/arcanists/sputnik/profile/) |

## Stats

| Insight | Level | HP | ATK | Reality DEF | Mental DEF | Critical Technique |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,473 | 200 | 100 | 130 | 162 |
| 0 | 30 | 2,236 | 304 | 152 | 198 | 162 |
| 1 | 40 | 3,748 | 508 | 255 | 331 | 183 |
| 2 | 50 | 5,588 | 758 | 379 | 494 | 204 |

Each Insight stage adds 13.4% of the level 1 value, rounded down; the rows include it. Psychubes and Resonance add to these base values.

## Incantations

### Revolving Momentum

**Rank 1**: 1-target attack. Deals 160% Mental DMG. If the user's HP is above 50%, this attack deals an additional 60% Mental DMG.

**Rank 2**: 1-target attack. Deals 240% Mental DMG. If the user's HP is above 50%, this attack deals an additional 90% Mental DMG.

**Rank 3**: 1-target attack. Deals 400% Mental DMG. If the user's HP is above 50%, this attack deals an additional 150% Mental DMG.

### Silent Observation

**Rank 1**: Self counter for 2 rounds. When the caster is attacked, Moxie -1 for the attacker.

**Rank 2**: Self counter for 3 rounds. When the caster is attacked, Moxie -1 for the attacker.

**Rank 3**: Self counter for 3 rounds. When the caster is attacked, Moxie -1 for the attacker and Moxie +1 for the caster.

## Ultimate: NDA Keeper

1-target attack. Deals 350% Mental DMG. Inflicts \[Disarm\] and \[Silence\] for 2 rounds on the target hit.

## Inheritance

**Insight 1 · Returning Home**: When the caster is in \[Counter\], DMG Taken -30%.

**Insight 2 · Returning Home Ⅱ**: DMG Dealt +8% when entering battle.

| Insight | Max level | Materials |
| --- | --- | --- |
| 1 | 40 | Sharpodonty 5,000; Page of Starlit Ascent ×2; Spell of Banishing ×2 |
| 2 | 50 | Sharpodonty 20,000; Scroll of Starlit Ascent ×4; Liquefied Terror ×2; Holy Silver ×2 |

## Portrait

**Portrait 1**: **NDA Keeper**: Mental DMG increased to 400%.

**Portrait 2**: **Revolving Momentum**'s effect changes to: additionally deals Mental DMG when the caster's HP is above 40%.

**Portrait 3**: **NDA Keeper**: Mental DMG increased to 450%.

**Portrait 4**: **Revolving Momentum**'s effect changes to: additionally deals Mental DMG when the caster's HP is above 30%.

**Portrait 5**: **NDA Keeper**: Mental DMG increased to 500%.

## Statuses

- **Disarm**: Cannot cast Attack-type incantations.
- **Silence**: Cannot cast Buff, Debuff, Heal, or Counter-type incantations.
- **Counter**: Grants continuous Counter. Effect is triggered When the caster is attacked.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Sputnik | 斯普特尼克 | 斯普特尼克 | スプートニク | 스푸트니크 |
