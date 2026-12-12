---
title: "Dikke"
description: "Dikke is a 5-star Beast arcanist who deals Mental DMG with Genesis DMG added and heals the whole team."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Power adds Genesis DMG only from rank 2; at rank 1 it is a plain 200% Mental DMG hit."
lastVerified: 2026-11-22
aliases:
  - "帕米埃"
  - "パミエ"
  - "디케"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Dikke.png"
    url: https://reverse1999.fandom.com/wiki/File:Dikke.png
  - title: "Image file, uploaded 2023-11-03"
    url: https://static.wikia.nocookie.net/reverse1999/images/b/b9/Dikke.png/revision/latest?cb=20231103040402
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
  - title: "Reverse: 1999 Wiki (Fandom), Dikke, revision 84980"
    url: https://reverse1999.fandom.com/wiki/Dikke?oldid=84980
---

![Dikke, full-length art](/art/characters/dikke.webp)

| Field | Value |
| --- | --- |
| Rarity | 5 stars |
| Afflatus | Beast |
| Damage | Mental |
| Tags | Heal |
| Birthday | October 10 |
| Resonance Patterns | [Z-shaped set](/systems/resonance/): Elucidation, Genuinity, Mercy, Equanimity, Equibalance |
| Psychubes recommended in game | [Take the Hard Journey](/psychubes/take-the-hard-journey/) |
| Mainland release | 2023-05-31 |
| Global release | 2023-10-26 |
| Garments | [The Pointy End Up](/garments/pass/) |
| Profile | [Cover, items, stories, garments and voice lines](/arcanists/dikke/profile/) |

## Stats

| Insight | Level | HP | ATK | Reality DEF | Mental DEF | Critical Technique |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,381 | 235 | 106 | 124 | 216 |
| 0 | 30 | 2,097 | 356 | 161 | 188 | 216 |
| 1 | 40 | 3,515 | 596 | 269 | 315 | 244 |
| 2 | 50 | 5,242 | 889 | 401 | 470 | 272 |
| 3 | 60 | 6,167 | 1,046 | 472 | 553 | 300 |

Each Insight stage adds 13.4% of the level 1 value, rounded down; the rows include it. Psychubes and Resonance add to these base values.

## Incantations

### Power

**Rank 1**: 1-target attack. Deals 200% Mental DMG.

**Rank 2**: 1-target attack. Deals 200% Mental DMG plus (the caster's ATK ×50%) Genesis DMG.

**Rank 3**: 1-target attack. Deals 300% Mental DMG plus (the caster's ATK ×100%) Genesis DMG.

### Justice

**Rank 1**: Mass healing. Recovers (the user's ATK x60%) HP for all allies; if a target's HP is below 50%, additionally recovers (the user's ATK x30%) HP for the target.

**Rank 2**: Mass healing. Recovers (the user's ATK x90%) HP for all allies. If a target's HP is below 50%, additionally recovers (the user's ATK x45%) HP for the target.

**Rank 3**: Mass healing. Recovers (the user's ATK x150%) HP for all allies. If a target's HP is below 50%, additionally recovers (the user's ATK x75%) HP for the target.

## Ultimate: Maverick Judge

1-target attack. Dispels all \[Stats Down\], \[Neg Status\], and \[Control\] effects from self and gains \[Immunity\] for 1 round. Deals 400% Mental DMG and an additional (ATK x100%) Genesis DMG to the target.

## Inheritance

**Insight 1 · Fairness**: When the caster attacks, if the caster's HP percentage is higher than the target's, ATK +15%.

**Insight 2 · Fairness Ⅱ**: ATK +5% when entering battle.

**Insight 3 · Fairness Ⅲ**: When the caster attacks, if the caster's HP percentage is lower than the target, Leech Rate +15%.

| Insight | Max level | Materials |
| --- | --- | --- |
| 1 | 40 | Sharpodonty 12,000; Page of Beastly Thirst ×6; Magnesia Crystal ×4; Rough Silver Ingot ×4 |
| 2 | 50 | Sharpodonty 30,000; Scroll of Beastly Thirst ×8; Esoteric Bones ×4; Prophetic Bird ×3 |
| 3 | 60 | Sharpodonty 120,000; Tome of Beastly Thirst ×12; Platinum Ouija ×4; Golden Fleece ×2 |

## Portrait

**Portrait 1**: **Maverick Judge**'s effect changes to: deals (the caster's ATK ×130%) Genesis DMG.

**Portrait 2**: **Power**'s effect changes to: at 1/2/3 stars, deals 220/230/350% Mental DMG.

**Portrait 3**: **Maverick Judge**'s effect changes to: deals (the caster's ATK ×170%) Genesis DMG.

**Portrait 4**: **Justice**'s effect changes to: at 1/2/3 stars, HP +(the caster's ATK ×70/105/175%).

**Portrait 5**: **Maverick Judge**'s effect changes to: deals (the caster's ATK ×210%) Genesis DMG.

## Statuses

- **Control**: Statuses that limit characters' actions: Daze, Petrify, Nightmare, Freeze, Disarm, Silence, Seal.
- **Immunity**: Immune to \[Stats Down\], \[Neg Status\], and \[Control\] statuses.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Dikke | 帕米埃 | 帕米埃 | パミエ | 디케 |
