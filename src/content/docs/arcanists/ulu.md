---
title: "Ulu"
description: "Ulu is a 5-star Mineral arcanist who deals Mental DMG, spreads Burn and buffs the whole team."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Her Ultimate doubles only its DMG Dealt bonus, and only while the enemies carry 15 or more stacks of Burn in total; the DMG Taken reduction stays at 15%."
lastVerified: 2026-11-22
aliases:
  - "和平烏魯"
  - "和平乌鲁"
  - "ウル"
  - "울루"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Ulu.png"
    url: https://reverse1999.fandom.com/wiki/File:Ulu.png
  - title: "Image file, uploaded 2023-12-24"
    url: https://static.wikia.nocookie.net/reverse1999/images/3/38/Ulu.png/revision/latest?cb=20231224053153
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
  - title: "Reverse: 1999 Wiki (Fandom), Ulu, revision 85205"
    url: https://reverse1999.fandom.com/wiki/Ulu?oldid=85205
---

![Ulu, full-length art](/art/characters/ulu.webp)

| Field | Value |
| --- | --- |
| Rarity | 5 stars |
| Afflatus | Mineral |
| Damage | Mental |
| Tags | DPS, Burn, Support |
| Birthday | January 12 |
| Resonance Patterns | [T-shaped set](/systems/resonance/): Elucidation, Genuinity, Hyper, Inspire, Delirament |
| Psychubes recommended in game | [Her Second Life](/psychubes/her-second-life/) |
| Mainland release | 2023-11-30 |
| Global release | 2024-04-18 |
| Profile | [Cover, items, stories, garments and voice lines](/arcanists/ulu/profile/) |

## Stats

| Insight | Level | HP | ATK | Reality DEF | Mental DEF | Critical Technique |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,538 | 241 | 129 | 128 | 248 |
| 0 | 30 | 2,334 | 367 | 196 | 194 | 248 |
| 1 | 40 | 3,913 | 614 | 329 | 326 | 281 |
| 2 | 50 | 5,835 | 916 | 490 | 486 | 314 |
| 3 | 60 | 6,864 | 1,077 | 577 | 572 | 347 |

Each Insight stage adds 13.4% of the level 1 value, rounded down; the rows include it. Psychubes and Resonance add to these base values.

## Incantations

### Opening Ceremony

**Rank 1**: 1-target attack. Deals 160% Mental DMG. This attack gains Penetration Rate +25% against targets afflicted with \[Burn\].

**Rank 2**: 1-target attack. Deals 240% Mental DMG. This attack gains Penetration Rate +30% against targets afflicted with \[Burn\].

**Rank 3**: 1-target attack. Deals 400% Mental DMG. This attack gains Penetration Rate +35% against targets afflicted with \[Burn\].

### Beating Heart

**Rank 1**: Mass attack. Deals 120% Mental DMG to 2 enemies. After attacking, inflicts 1 stack of \[Burn\] on the targets.

**Rank 2**: Mass attack. Deals 180% Mental DMG to 2 enemies. After attacking, inflicts 2 stacks of \[Burn\] on the targets.

**Rank 3**: Mass attack. Deals 300% Mental DMG to 2 enemies. After attacking, inflicts 3 stacks of \[Burn\] on the targets.

## Ultimate: Indomitable Fire, Scorching Heart

Mass buff. All allies gain DMG Dealt +15% and DMG Taken -15% for 3 rounds. If enemies have 15 or more stacks of \[Burn\] in total, the DMG Dealt effect is doubled.

## Inheritance

**Insight 1 · Fire Worship**: After attacking an enemy that's in the \[Burn\] status, recover (Missing HP x8%) HP for all allies. Triggers only 1 time per round.

**Insight 2 · Fire Worship II**: DMG Taken -8% when entering battle.

**Insight 3 · Fire Worship III**: At the start of the round, inflicts 3 stacks of \[Burn\] on all enemies.

| Insight | Max level | Materials |
| --- | --- | --- |
| 1 | 40 | Sharpodonty 12,000; Page of Mineral Wealth ×6; Magnesia Crystal ×4; Rough Silver Ingot ×4 |
| 2 | 50 | Sharpodonty 30,000; Scroll of Mineral Wealth ×8; Esoteric Bones ×4; Prophetic Bird ×3 |
| 3 | 60 | Sharpodonty 120,000; Tome of Mineral Wealth ×12; Platinum Ouija ×4; Golden Fleece ×2 |

## Portrait

**Portrait 1**: **Opening Ceremony**: At Incantation rank 1/2/3, Mental DMG increased to 180/270/450%.

**Portrait 2**: **Opening Ceremony**: At Incantation rank 1/2/3, Penetration Rate increased to 30/35/40%.

**Portrait 3**: **Beating Heart**: At Incantation rank 1/2/3, Mental DMG increased to 140/210/350%.

**Portrait 4**: **Fire Worship**: Recovery increased to (Missing HP x10%) HP for all allies.

**Portrait 5**: **Indomitable Fire, Scorching Heart**: DMG Dealt increased to +20% for all allies.

## Statuses

- **Burn**: Healing Taken -15% (unstackable). At the end of the round, takes (the holder's ATK x4%) Genesis DMG (stackable up to 30 times, multiple stacks of Burn is regarded as 1 \[Neg Status\], removes 50% of the stacks when triggered).

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Ulu | 和平乌鲁 | 和平烏魯 | ウル | 울루 |
