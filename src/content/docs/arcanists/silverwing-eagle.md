---
title: "Silverwing Eagle"
description: "Silverwing Eagle is a 5-star Plant arcanist who deals Reality DMG in follow-up attacks and buffs Plant allies."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Her follow-up after each active attack comes from her Insight I passive; before Insight I, only an Ultimate that breaks the Afflatus Guard casts it."
lastVerified: 2026-11-22
aliases:
  - "銀裝小春雀兒"
  - "银装小春雀儿"
  - "イーグル"
  - "은빛 이글"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Silverwing Eagle.png"
    url: https://reverse1999.fandom.com/wiki/File:Silverwing_Eagle.png
  - title: "Image file, uploaded 2026-05-20"
    url: https://static.wikia.nocookie.net/reverse1999/images/9/9c/Silverwing_Eagle.png/revision/latest?cb=20260520191708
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
  - title: "Reverse: 1999 Wiki (Fandom), Silverwing Eagle, revision 103308"
    url: https://reverse1999.fandom.com/wiki/Silverwing_Eagle?oldid=103308
---

![Silverwing Eagle, full-length art](/art/characters/silverwing-eagle.webp)

| Field | Value |
| --- | --- |
| Rarity | 5 stars |
| Afflatus | Plant |
| Damage | Reality |
| Tags | DPS, Ritual, Support, Follow-Up |
| Birthday | July 21 |
| Resonance Patterns | [T-shaped set](/systems/resonance/): Elucidation, Genuinity, Hyper, Inspire, Delirament |
| Psychubes recommended in game | [Growing Pains](/psychubes/growing-pains/) |
| Mainland release | 2026-04-30 |
| Global release | 2026-08-13 |
| Profile | [Cover, items, stories, garments and voice lines](/arcanists/silverwing-eagle/profile/) |

## Stats

| Insight | Level | HP | ATK | Reality DEF | Mental DEF | Critical Technique |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,243 | 276 | 103 | 103 | 229 |
| 0 | 30 | 1,887 | 419 | 157 | 157 | 229 |
| 1 | 40 | 3,163 | 701 | 262 | 262 | 259 |
| 2 | 50 | 4,717 | 1,045 | 391 | 391 | 289 |
| 3 | 60 | 5,549 | 1,229 | 459 | 459 | 319 |

Each Insight stage adds 13.4% of the level 1 value, rounded down; the rows include it. Psychubes and Resonance add to these base values.

## Incantations

### Chaos Blaster

**Rank 1**: 1-target attack. Deals 200% Reality DMG. Inflicts \[Weakness Exposed\] on the target hit for 3 rounds.

**Rank 2**: 1-target attack. Deals 300% Reality DMG. Inflicts \[Weakness Exposed\] on the target hit for 3 rounds.

**Rank 3**: 1-target attack. Deals 500% Reality DMG. Inflicts \[Weakness Exposed\] on the target hit for 3 rounds.

### 3, 2, 1, BOOM

**Rank 1**: Mass attack. Deals 160% Reality DMG to 2 enemies. Inflicts \[Nasty Wound\] on the targets hit for 3 rounds.

**Rank 2**: Mass attack. Deals 240% Reality DMG to 2 enemies. Inflicts \[Nasty Wound\] on the targets hit for 3 rounds.

**Rank 3**: Mass attack. Deals 400% Reality DMG to 2 enemies. Inflicts \[Nasty Wound\] on the targets hit for 3 rounds.

## Ultimate: Energy Transfer Theory

1-target attack. Deals 600% Reality DMG. For each type of \[Neg Status\] effect on the target, deals an additional 180% Reality DMG (counting up to 4 types). If this attack breaks the enemy's Afflatus Guard, after attacking, casts \[Lorentz Tracking System\] 1 time as a follow-up attack.

## Inheritance

**Insight 1 · Environmental Perceiver**: After Silverwing Eagle actively attacks, casts \[Lorentz Tracking System\] 1 time as a follow-up attack on the main target.

**Insight 2 · Environmental Perceiver II**: ATK +5% when entering battle.

**Insight 3 · Environmental Perceiver III**: When entering battle, Silverwing Eagle gains Moxie +2.

Whenever a \[Plant\] Afflatus ally attacks, for each type of \[Neg Status\] effect on the target, this attack gains Ultimate Might +8%, Critical Rate +8%, and Critical DMG +15% (counting up to 4 types).

| Insight | Max level | Materials |
| --- | --- | --- |
| 1 | 40 | Sharpodonty 12,000; Page of Plantal Vimen ×6; Shattered Bones ×4; Perpetual Cog ×4 |
| 2 | 50 | Sharpodonty 30,000; Scroll of Plantal Vimen ×8; Solidus ×3; Biting Box ×3 |
| 3 | 60 | Sharpodonty 120,000; Tome of Plantal Vimen ×12; Watch Core ×4; Golden Fleece ×2 |

## Portrait

**Portrait 1**: **Chaos Blaster** now deals 300%/450%/750% Reality DMG at rank 1/2/3.

**Portrait 2**: **3, 2, 1, BOOM** now deals 240%/360%/600% Reality DMG at rank 1/2/3.

**Portrait 3**: **Environmental Perceiver**: \[Lorentz Tracking System\] now deals 300% Reality DMG.

**Portrait 4**: **Energy Transfer Theory** now deals 1000% Reality DMG, plus an additional 250% Reality DMG for each type of \[Neg Status\] on the enemy.

**Portrait 5**: **Environmental Perceiver**: Silverwing Eagle now gains Moxie +3 when entering battle. Plant allies' attacks now gain Ultimate Might +10%, Critical Rate +10%, and Critical DMG +18% for each type of \[Neg Status\] on the enemy.

## Statuses

- **Weakness Exposed**: At the end of the round, takes (own Max HP x15%) \[Static Genesis DMG\], up to (the user's ATK x7000%).
- **Nasty Wound**: Healing Taken -50%.
- **Lorentz Tracking System**: 1-target attack. Deals 200% Reality DMG. This attack counts as an Ultimate and a follow-up attack.

  Gains Moxie +1 and grants Moxie +1 to another \[Plant\] Afflatus ally with the lowest Moxie.
- **Static Genesis DMG**: This type of Genesis DMG is not affected by relevant stat bonuses.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Silverwing Eagle | 银装小春雀儿 | 銀裝小春雀兒 | イーグル | 은빛 이글 |
