---
title: "Yenisei"
description: "Yenisei is a 5-star Star arcanist who deals Mental DMG, heals and shields the team and grants Immunity."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Her Ultimate's Immunity lasts only 1 round, while its Shield lasts 2 rounds."
lastVerified: 2026-11-22
aliases:
  - "小葉尼塞"
  - "小叶尼塞"
  - "エニセイ"
  - "예니세이"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Yenisei.png"
    url: https://reverse1999.fandom.com/wiki/File:Yenisei.png
  - title: "Image file, uploaded 2024-01-15"
    url: https://static.wikia.nocookie.net/reverse1999/images/f/f4/Yenisei.png/revision/latest?cb=20240115155415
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
  - title: "Reverse: 1999 Wiki (Fandom), Yenisei, revision 85079"
    url: https://reverse1999.fandom.com/wiki/Yenisei?oldid=85079
---

![Yenisei, full-length art](/art/characters/yenisei.webp)

| Field | Value |
| --- | --- |
| Rarity | 5 stars |
| Afflatus | Star |
| Damage | Mental |
| Tags | Heal, Immunity |
| Birthday | March 4 |
| Resonance Patterns | [U-shaped set](/systems/resonance/): Hyper, Overindulgence, Quiescence, Prudentiality, Equanimity |
| Psychubes recommended in game | [Long Night Talk](/psychubes/long-night-talk/), [Take the Hard Journey](/psychubes/take-the-hard-journey/), [Let's Set Sail](/psychubes/lets-set-sail/) |
| Mainland release | 2024-01-11 |
| Global release | 2024-05-30 |
| Garments | [Around the Riverbend](/garments/pass/) |
| Profile | [Cover, items, stories, garments and voice lines](/arcanists/yenisei/profile/) |

## Stats

| Insight | Level | HP | ATK | Reality DEF | Mental DEF | Critical Technique |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,575 | 207 | 120 | 120 | 275 |
| 0 | 30 | 2,390 | 314 | 182 | 182 | 275 |
| 1 | 40 | 4,008 | 526 | 304 | 304 | 311 |
| 2 | 50 | 5,976 | 784 | 454 | 454 | 347 |
| 3 | 60 | 7,031 | 922 | 534 | 534 | 383 |

Each Insight stage adds 13.4% of the level 1 value, rounded down; the rows include it. Psychubes and Resonance add to these base values.

## Incantations

### Action Taker

**Rank 1**: 1-target attack. Deals 200% Mental DMG.

**Rank 2**: 1-target attack. Deals 200% Mental DMG. Inflicts DMG Dealt -20% for 2 rounds on the target hit.

**Rank 3**: 1-target attack. Deals 350% Mental DMG. Inflicts DMG Dealt -25% for 2 rounds on the target hit.

### Words of Water

**Rank 1**: 1-target heal. Recovers (the user's Max HP x15%) HP to an ally and grants 1 stack of \[Sturdiness\] to the target. Then, recovers (the user's Max HP x10%) HP to the ally with the lowest HP percentage.

**Rank 2**: 1-target heal. Recovers (the user's Max HP x25%) HP to an ally and grants 1 stack of \[Sturdiness\] to the target. Then, recovers (the user's Max HP x15%) HP to the ally with the lowest HP percentage and grants 1 stack of \[Sturdiness\] to the target.

**Rank 3**: 1-target heal. Recovers (the user's Max HP x40%) HP to an ally and grants 1 stack of \[Sturdiness\] to the target. Then, recovers (the user's Max HP x25%) HP to the ally with the lowest HP percentage and grants 1 stack of \[Sturdiness\] to the target.

## Ultimate: The Rapids Know All

Mass buff. Grants a Shield with (the user's Max HP x25%) HP to all allies for 2 rounds. Grants \[Immunity\] to the targets for 1 round. Grants 2 additional stacks of \[Flow\] to self.

## Inheritance

**Insight 1 · Overprotective**: When casting a rank 2 or rank 3 Debuff-type basic incantation, consume 1 stack of \[Flow\] and grant Moxie +1 to self. When entering battle, instantly gain 2 stacks of \[Flow\].

**Insight 2 · Overprotective II**: Healing Done +10% when entering battle.

**Insight 3 · Overprotective III**: When casting a Heal-type basic incantation, consume 1 stack of \[Flow\] and enter the \[Empower Incantation I\] status for 1 round (only effective when not in the \[Empower Incantation I\] status).

| Insight | Max level | Materials |
| --- | --- | --- |
| 1 | 40 | Sharpodonty 12,000; Page of Starlit Ascent ×6; Shattered Bones ×4; Milled Magnesia ×4 |
| 2 | 50 | Sharpodonty 30,000; Scroll of Starlit Ascent ×8; Spell of Fortune ×5; Clawed Pendulum ×2 |
| 3 | 60 | Sharpodonty 120,000; Tome of Starlit Ascent ×12; Silver Bullet ×4; Mistilteinn ×2 |

## Portrait

**Portrait 1**: **Action Taker**: at rank 1/2/3, deals 220/230/400% Mental DMG.

**Portrait 2**: **Overprotective**: When entering battle, gain 1 extra stack of \[Flow\].

**Portrait 3**: **The Rapids Know All**: The \[Shield\] granted to all allies is increased to (Yenisei's Max HP x30%) HP.

**Portrait 4**: **Overprotective**: When entering battle, additional Healing Done +8%.

**Portrait 5**: **The Rapids Know All**: The \[Shield\] granted to all allies is increased to (Yenisei's Max HP x35%) HP.

## Statuses

- **Sturdiness**: When attacked, DMG Taken Reduction +25% (-1 stack after trigger).
- **Immunity**: Immune to \[Stats Down\], \[Neg Status\], and \[Control\] statuses.
- **Flow**: After consumption, gain Moxie or Empower Incantation (up to 3 stacks).
- **Empower Incantation I**: At the start of the round, a random incantation gains rank +1.
- **Shield**: Blocks certain DMG for a certain duration.
- **Control**: Statuses that limit characters' actions: Daze, Petrify, Nightmare, Freeze, Disarm, Silence, Seal.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Yenisei | 小叶尼塞 | 小葉尼塞 | エニセイ | 예니세이 |
