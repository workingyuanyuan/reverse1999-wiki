---
title: "Alexios"
description: "Alexios is a 5-star Beast assassin who deals Reality DMG and builds Adrenaline instead of Moxie."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Alexios has no Moxie: his Ultimate casts itself at the start of a round once he holds 8 Adrenaline, which then resets to 0."
lastVerified: 2026-11-22
aliases:
  - "亞歷克西歐斯"
  - "阿利克西欧斯"
  - "アレクシオス"
  - "알렉시오스"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Alexios.png"
    url: https://reverse1999.fandom.com/wiki/File:Alexios.png
  - title: "Image file, uploaded 2025-08-08"
    url: https://static.wikia.nocookie.net/reverse1999/images/b/bd/Alexios.png/revision/latest?cb=20250808061052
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
  - title: "Reverse: 1999 Wiki (Fandom), Alexios, revision 84947"
    url: https://reverse1999.fandom.com/wiki/Alexios?oldid=84947
---

![Alexios, full-length art](/art/characters/alexios.webp)

| Field | Value |
| --- | --- |
| Rarity | 5 stars |
| Afflatus | Beast |
| Damage | Reality |
| Tags | DPS, Ritual, Assassination |
| Birthday | August 7 |
| Resonance Patterns | [Cross-shaped set](/systems/resonance/): Elucidation, Genuinity, Stupefaction, Aspirational, Hyperphrenia |
| Psychubes recommended in game | [Blasphemer of Night](/psychubes/blasphemer-of-night/) |
| Mainland release | 2025-08-28 |
| Global release | 2025-08-28 |
| Profile | [Cover, items, stories, garments and voice lines](/arcanists/alexios/profile/) |

## Stats

| Insight | Level | HP | ATK | Reality DEF | Mental DEF | Critical Technique |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,381 | 241 | 92 | 92 | 637 |
| 0 | 30 | 2,097 | 367 | 140 | 140 | 637 |
| 1 | 40 | 3,515 | 614 | 234 | 234 | 722 |
| 2 | 50 | 5,242 | 916 | 348 | 348 | 807 |
| 3 | 60 | 6,167 | 1,077 | 410 | 410 | 892 |

Each Insight stage adds 13.4% of the level 1 value, rounded down; the rows include it. Psychubes and Resonance add to these base values.

## Incantations

### "Stronger than Ares."

**Rank 1**: 1-target attack. Deals 200% Reality DMG. Gains Adrenaline +1.

**Rank 2**: 1-target attack. Deals 300% Reality DMG. Gains Adrenaline +2.

**Rank 3**: 1-target attack. Deals 500% Reality DMG. Gains Adrenaline +4.

### "Better than Apollo!"

**Rank 1**: Mass attack. Deals 120% Reality DMG to 2 enemies. If this attack scores a critical hit, gains Adrenaline +1.

**Rank 2**: Mass attack. Deals 180% Reality DMG to 2 enemies. If this attack scores a critical hit, gains Adrenaline +2.

**Rank 3**: Mass attack. Deals 300% Reality DMG to 2 enemies. If this attack scores a critical hit, gains Adrenaline +4.

## Ultimate: Sun of Fear

Mass attack. Deals 400% Reality DMG to all enemies. Gains 1 stack of \[Blood of Isu\]. This attack counts as an \[Assassination\].

## Inheritance

**Insight 0 · Precognition**: Replaces Moxie with Adrenaline. At the start of the round, if Adrenaline reaches 8, casts Ultimate and resets Adrenaline to 0.

**Insight 1 · Blood or Wail**: At the start of the round, gains Adrenaline +1.

**Insight 2 · Blood or Wail II**: DMG Dealt +8% when entering battle.

**Insight 3 · Blood or Wail III**: After an allied attack triggers \[Assassination\], gains Adrenaline +1.

After an allied attack triggers \[Assassination\], if there are other \[Assassination\] characters on the team, 5% chance to cast Ultimate, up to 1 time per round; if Kassandra is on the team, the chance is increased to 10%.

| Insight | Max level | Materials |
| --- | --- | --- |
| 1 | 40 | Sharpodonty 12,000; Page of Beastly Thirst ×6; Spell of Banishing ×4; Perpetual Cog ×4 |
| 2 | 50 | Sharpodonty 30,000; Scroll of Beastly Thirst ×8; Liquefied Terror ×4; Holy Silver ×3 |
| 3 | 60 | Sharpodonty 120,000; Tome of Beastly Thirst ×12; Glowing Mothwing ×4; Mistilteinn ×2 |

## Portrait

**Portrait 1**: At rank 1/2/3, **"Stronger than Ares."** now deals 240%/360%/600% Reality DMG.

**Portrait 2**: **Precognition**: At the start of the round, the number of Adrenaline gained is increased to 2.

**Portrait 3**: At rank 1/2/3, **"Better than Apollo!"** now deals 150%/225%/375% Reality DMG.

**Portrait 4**: **Sun of Fear**: \[Blood of Isu\]'s additional Reality DMG is increased to 100%.

**Portrait 5**: **Sun of Fear**: Reality DMG increased to 500%.

## Statuses

- **Blood of Isu**: \[Sun of Fear\] deals an additional 80% Reality DMG, stackable up to 5 times.
- **Assassination**: For every 100 points of Critical Technique the attacker has more than the target, the attack gains an additional Final DMG Dealt +5%.
- **Sun of Fear**: Mass attack. Deals 400% Reality DMG to all enemies. Gains 1 stack of \[Blood of Isu\]. This attack counts as an \[Assassination\].

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Alexios | 阿利克西欧斯 | 亞歷克西歐斯 | アレクシオス | 알렉시오스 |
