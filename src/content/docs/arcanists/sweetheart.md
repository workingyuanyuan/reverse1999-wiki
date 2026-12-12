---
title: "Sweetheart"
description: "Sweetheart is a 5-star Beast arcanist who deals Reality DMG, lowers enemy DEF and dazes with her Ultimate."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Slight Breeze deals its extra damage only to a target under a Stats Down, Neg Status or Control effect."
lastVerified: 2026-11-22
aliases:
  - "瑪麗蓮"
  - "玛丽莲"
  - "スイートハート"
  - "마릴린"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Sweetheart.png"
    url: https://reverse1999.fandom.com/wiki/File:Sweetheart.png
  - title: "Image file, uploaded 2023-10-23"
    url: https://static.wikia.nocookie.net/reverse1999/images/c/c2/Sweetheart.png/revision/latest?cb=20231023062517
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
  - title: "Reverse: 1999 Wiki (Fandom), Sweetheart, revision 85062"
    url: https://reverse1999.fandom.com/wiki/Sweetheart?oldid=85062
---

![Sweetheart, full-length art](/art/characters/sweetheart.webp)

| Field | Value |
| --- | --- |
| Rarity | 5 stars |
| Afflatus | Beast |
| Damage | Reality |
| Tags | DPS, Control |
| Birthday | June 1 |
| Resonance Patterns | [Cross-shaped set](/systems/resonance/): Elucidation, Genuinity, Stupefaction, Aspirational, Hyperphrenia |
| Psychubes recommended in game | [Luxurious Leisure](/psychubes/luxurious-leisure/), [Family Mentor](/psychubes/family-mentor/) |
| Mainland release | 2023-05-31 |
| Global release | 2023-10-26 |
| Garments | [The Preaching of Venus](/garments/pass/) |
| Profile | [Cover, items, stories, garments and voice lines](/arcanists/sweetheart/profile/) |

## Stats

| Insight | Level | HP | ATK | Reality DEF | Mental DEF | Critical Technique |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,312 | 241 | 115 | 92 | 356 |
| 0 | 30 | 1,992 | 367 | 175 | 140 | 356 |
| 1 | 40 | 3,339 | 614 | 292 | 234 | 403 |
| 2 | 50 | 4,979 | 916 | 436 | 348 | 450 |
| 3 | 60 | 5,857 | 1,077 | 512 | 410 | 497 |

Each Insight stage adds 13.4% of the level 1 value, rounded down; the rows include it. Psychubes and Resonance add to these base values.

## Incantations

### Dud

**Rank 1**: 1-target attack. Deals 200% Reality DMG.

**Rank 2**: 1-target attack. Deals 300% Reality DMG.

**Rank 3**: 1-target attack. Deals 500% Reality DMG.

### Slight Breeze

**Rank 1**: Mass attack. Deals 135% Reality DMG to 2 enemies. If the target is in \[Stats Down\], \[Neg Status\], or \[Control\] statuses, this attack deals 30% more Reality DMG.

**Rank 2**: Mass attack. Deals 200% Reality DMG to 2 enemies. If the target is in \[Stats Down\], \[Neg Status\], or \[Control\] statuses, this attack deals 45% more Reality DMG.

**Rank 3**: Mass attack. Deals 335% Reality DMG to 2 enemies. If the target is in \[Stats Down\], \[Neg Status\], or \[Control\] statuses, this attack deals 75% more Reality DMG.

## Ultimate: A Good Dream Tonight

1-target attack. Deals 400% Reality DMG. Inflicts Reality DEF -20% and Mental DEF -20% for 3 rounds and \[Daze\] for 1 round on the target hit.

## Inheritance

**Insight 1 · A Low Whisper**: When the user is attacked, inflicts 1 stack of \[Enchanted\] on the target for 2 rounds. If the attacker is of the opposite gender, inflicts 1 additional stack of \[Enchanted\] for 2 rounds.

**Insight 2 · A Low Whisper Ⅱ**: Critical Rate +10% when entering battle.

**Insight 3 · A Low Whisper Ⅲ**: When attacking, inflicts 1 stack of \[Enchanted\] for 2 rounds on the target hit. If the target is of the opposite gender, inflicts 1 additional stack of \[Enchanted\] on the target.

| Insight | Max level | Materials |
| --- | --- | --- |
| 1 | 40 | Sharpodonty 12,000; Page of Beastly Thirst ×6; Shattered Bones ×4; Rough Silver Ingot ×4 |
| 2 | 50 | Sharpodonty 30,000; Scroll of Beastly Thirst ×8; Spell of Fortune ×6; Clawed Pendulum ×2 |
| 3 | 60 | Sharpodonty 120,000; Tome of Beastly Thirst ×12; Bogeyman ×4; Golden Fleece ×2 |

## Portrait

**Portrait 1**: **A Good Dream Tonight**'s effect changes to: deals 450% Reality DMG. Reality DEF and Mental DEF -30%.

**Portrait 2**: **Dud**: At Incantation rank 1/2/3, Reality DMG increased to 220/330/550%.

**Portrait 3**: **Slight Breeze**'s effect changes to: at 1/2/3 stars, additionally deals 50/75/125% Reality DMG to enemies in \[Stats Down\], \[Neg Status\] or \[Control\].

**Portrait 4**: **A Good Dream Tonight**: Reality DMG increased to 500%.

**Portrait 5**: **A Good Dream Tonight**'s effect changes to: deals 600% Reality DMG.

## Statuses

- **Control**: Statuses that limit characters' actions: Daze, Petrify, Nightmare, Freeze, Disarm, Silence, Seal.
- **Daze**: Cannot act.
- **Enchanted**: DMG Dealt -10% to Sweetheart (stackable, each stack timed independently).

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Sweetheart | 玛丽莲 | 瑪麗蓮 | スイートハート | 마릴린 |
