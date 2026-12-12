---
title: "NORA"
description: "NORA is a 4-star Spirit arcanist who deals Reality DMG and recycles lost Precast incantations for the team."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "NORA stores only Precast incantations that an ally loses unused; a stored card comes back on its own at the start of the 3rd round after, or at once with her Ultimate."
lastVerified: 2026-11-22
aliases:
  - "諾拉"
  - "诺拉"
  - "ノラ"
  - "노라"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:NORA.png"
    url: https://reverse1999.fandom.com/wiki/File:NORA.png
  - title: "Image file, uploaded 2026-07-26"
    url: https://static.wikia.nocookie.net/reverse1999/images/9/93/NORA.png/revision/latest?cb=20260726014247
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
  - title: "Reverse: 1999 Wiki (Fandom), NORA, revision 92540"
    url: https://reverse1999.fandom.com/wiki/NORA?oldid=92540
---

![NORA, full-length art](/art/characters/nora.webp)

| Field | Value |
| --- | --- |
| Rarity | 4 stars |
| Afflatus | Spirit |
| Damage | Reality |
| Tags | Support, DPS, Rewrite |
| Birthday | April 22 |
| Resonance Patterns | [T-shaped set](/systems/resonance/): Elucidation, Genuinity, Hyper, Inspire, Delirament |
| Psychubes recommended in game | [Balance, Please](/psychubes/balance-please/) |
| Mainland release | 2026-07-23 |
| Global release | 2026-07-23 |
| Profile | [Cover, items, stories, garments and voice lines](/arcanists/nora/profile/) |

## Stats

| Insight | Level | HP | ATK | Reality DEF | Mental DEF | Critical Technique |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,197 | 242 | 105 | 105 | 276 |
| 0 | 30 | 1,816 | 368 | 159 | 159 | 276 |
| 1 | 40 | 3,045 | 616 | 266 | 266 | 312 |
| 2 | 50 | 4,540 | 919 | 397 | 397 | 348 |

Each Insight stage adds 13.4% of the level 1 value, rounded down; the rows include it. Psychubes and Resonance add to these base values.

## Incantations

### Lasher

**Rank 1**: 1-target attack. Deals 200% Reality DMG.

**Rank 2**: 1-target attack. Deals 300% Reality DMG. This attack gains Penetration Rate +15%.

**Rank 3**: 1-target attack. Deals 500% Reality DMG. This attack gains Penetration Rate +30%.

### Insatiable Appetite

**Rank 1**: Self buff. Gains 1 stack of \[Preparation · NORA I\].

**Rank 2**: Self buff. Gains 1 stack of \[Preparation · NORA II\].

**Rank 3**: Self buff. Gains 1 stack of \[Preparation · NORA III\].

## Ultimate: Obsessive Love

Mass attack. Deals 550% Reality DMG to all enemies. After attacking, returns all stored incantations to the Spelldock and grants \[Pink Armory\] to all allies for 2 rounds.

## Inheritance

**Insight 1 · The Best Repair Vendor**: Whenever an ally loses an unused Precast Incantation, NORA creates a duplicate of the incantation, stores it, and gains Moxie +1 (triggers up to 2 times per round). At the start of the 3rd round after an incantation is stored, the stored incantation returns to the Spelldock, gains rank +1, and is rewritten with the \[Preservation\] effect. Up to 4 incantations can be stored at a time.

**Insight 2 · The Best Repair Vendor II**: DMG Dealt +8% when entering battle.

| Insight | Max level | Materials |
| --- | --- | --- |
| 1 | 40 | Sharpodonty 8,000; Page of Plantal Vimen ×2; Page of Beastly Thirst ×2; Silver Ore ×4; Milled Magnesia ×2 |
| 2 | 50 | Sharpodonty 25,000; Scroll of Plantal Vimen ×4; Scroll of Beastly Thirst ×4; Spell of Fortune ×5; Bifurcated Skeleton ×2 |

## Portrait

**Portrait 1**: At rank 1/2/3, **Lasher** now deals 240%/360%/600% Reality DMG.

**Portrait 2**: The duration of \[Pink Armory\] is extended to 3 rounds.

**Portrait 3**: **Obsessive Love** now deals 700% Reality DMG.

**Portrait 4**: **The Best Repair Vendor** can now preserve up to 6 incantations.

**Portrait 5**: \[Pink Armory\]: When casting a rank 1/2/3 incantation, Incantation Might +20%/30%/40%, DMG Dealt +20%/30%/40%.

## Statuses

- **Preparation · NORA I**: At the start of the next round, generates a rank 1 Precast Incantation - Lasher (stackable).
- **Preparation · NORA II**: At the start of the next round, generates a rank 2 Precast Incantation - Lasher (stackable).
- **Preparation · NORA III**: At the start of the next round, generates a rank 3 Precast Incantation - Lasher (stackable).
- **Pink Armory**: When casting a rank 1/2/3 incantation, Incantation Might +15%/20%/30%, DMG Dealt +15%/20%/30%.
- **Preservation**: Rewrites the incantation's surface. The incantation does not take up the allied Incantation Draw Limit. (Does not stack with other effects that rewrite the incantation's surface.)

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| NORA | 诺拉 | 諾拉 | ノラ | 노라 |
