---
title: "The Fool"
description: "The Fool is a 3-star Star arcanist who deals Mental DMG, drains enemy Moxie and counters attacks with Corrode."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Corrode deals a share of the enemy's current HP each round, but never more than the same share of The Fool's own Max HP."
lastVerified: 2026-11-22
aliases:
  - "弄臣"
  - "ジェスター"
  - "광대"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:The Fool.png"
    url: https://reverse1999.fandom.com/wiki/File:The_Fool.png
  - title: "Image file, uploaded 2023-10-22"
    url: https://static.wikia.nocookie.net/reverse1999/images/8/81/The_Fool.png/revision/latest?cb=20231022003331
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
  - title: "Reverse: 1999 Wiki (Fandom), The Fool, revision 88261"
    url: https://reverse1999.fandom.com/wiki/The_Fool?oldid=88261
---

![The Fool, full-length art](/art/characters/the-fool.webp)

| Field | Value |
| --- | --- |
| Rarity | 3 stars |
| Afflatus | Star |
| Damage | Mental |
| Tags | DPS |
| Birthday | September 4 |
| Resonance Patterns | [U-shaped set](/systems/resonance/): Hyper, Overindulgence, Quiescence, Prudentiality, Equanimity |
| Psychubes recommended in game | [Brave New World](/psychubes/brave-new-world/), [Hopscotch](/psychubes/hopscotch/), [Her Second Life](/psychubes/her-second-life/) |
| Mainland release | 2023-05-31 |
| Global release | 2023-10-26 |
| Garments | [The Shadow Play Master](/garments/events/) |
| Profile | [Cover, items, stories, garments and voice lines](/arcanists/the-fool/profile/) |

## Stats

| Insight | Level | HP | ATK | Reality DEF | Mental DEF | Critical Technique |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,460 | 198 | 112 | 125 | 151 |
| 0 | 30 | 2,216 | 301 | 169 | 190 | 151 |
| 1 | 40 | 3,715 | 503 | 284 | 318 | 171 |
| 2 | 50 | 5,540 | 750 | 424 | 474 | 191 |

Each Insight stage adds 13.4% of the level 1 value, rounded down; the rows include it. Psychubes and Resonance add to these base values.

## Incantations

### The Sage

**Rank 1**: 1-target attack. Deals 200% Mental DMG.

**Rank 2**: 1-target attack. Deals 250% Mental DMG. Inflicts Moxie -1 on the target hit.

**Rank 3**: 1-target attack. Deals 400% Mental DMG. Inflicts Moxie -2 on the target hit.

### The Fool

**Rank 1**: Self counter. Enters \[Taunt\] for 1 round. When attacked, inflicts \[Corrode\] on the attacker for 2 rounds: at the end of the round, takes (the holder's Current HP ×15%) Genesis DMG, up to (the user's Max HP x15%) Genesis DMG.

**Rank 2**: Self counter. Enters \[Taunt\] for 1 round. When attacked, inflicts \[Corrode\] on the attacker for 2 rounds: at the end of the round, takes (the holder's Current HP ×25%) Genesis DMG, up to (the user's Max HP x25%) Genesis DMG.

**Rank 3**: Self counter. Enters \[Taunt\] for 1 round. When attacked, inflicts \[Corrode\] on the attacker for 2 rounds: at the end of the round, takes (the holder's Current HP ×35%) Genesis DMG, up to (the user's Max HP x35%) Genesis DMG.

## Ultimate: Unexpected and Improvised

Mass attack. Deals 250% Mental DMG to all enemies. If the target hit is in the \[Corrode\] status, extends the status duration by 1 round.

## Inheritance

**Insight 1 · Before Curtains Are Drawn**: When entering battle, enters \[Fool in the Play\] status for 2 rounds (only triggers 1 time).

**Insight 2 · Before Curtains Are Drawn Ⅱ**: Reality DEF and Mental DEF +10% when entering battle.

| Insight | Max level | Materials |
| --- | --- | --- |
| 1 | 40 | Sharpodonty 5,000; Page of Starlit Ascent ×2; Shattered Bones ×2 |
| 2 | 50 | Sharpodonty 20,000; Scroll of Starlit Ascent ×4; Rough Silver Ingot ×2; Salted Mandrake ×2 |

## Portrait

**Portrait 1**: **Unexpected and Improvised**'s effect changes to: deals 280% Mental DMG.

**Portrait 2**: **The Sage**'s effect changes to: at 1/2/3 stars, deals 220/280/450% Mental DMG.

**Portrait 3**: **The Fool**'s effect changes to: at 1/2 stars, \[Corrode\] deals (current HP ×20/30%) Genesis DMG.

**Portrait 4**: **Unexpected and Improvised**'s effect changes to: deals 310% Mental DMG.

**Portrait 5**: **Unexpected and Improvised**'s effect changes to: deals 350% Mental DMG.

## Statuses

- **Taunt**: Draws the enemy's attention. When taking certain attacks, becomes the priority of the attacks.
- **Corrode**: When a round ends, takes Genesis DMG based on the carrier's current HP.
- **Fool in the Play**: DMG Taken Reduction and Critical Resist Rate +25%.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| The Fool | 弄臣 | 弄臣 | ジェスター | 광대 |
