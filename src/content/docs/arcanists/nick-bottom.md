---
title: "Nick Bottom"
description: "Nick Bottom is a 4-star Beast arcanist who deals Mental DMG and guards one ally with buffs and a shield."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "His Ultimate costs Nick Bottom 99% of his current HP, and the Shield it gives is counted from the HP he lost."
lastVerified: 2026-11-22
aliases:
  - "尼克·波頓"
  - "尼克·波顿"
  - "ニック・ボトム"
  - "닉 보텀"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Nick Bottom.png"
    url: https://reverse1999.fandom.com/wiki/File:Nick_Bottom.png
  - title: "Image file, uploaded 2023-11-05"
    url: https://static.wikia.nocookie.net/reverse1999/images/e/e9/Nick_Bottom.png/revision/latest?cb=20231105090934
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
  - title: "Reverse: 1999 Wiki (Fandom), Nick Bottom, revision 88298"
    url: https://reverse1999.fandom.com/wiki/Nick_Bottom?oldid=88298
---

![Nick Bottom, full-length art](/art/characters/nick-bottom.webp)

| Field | Value |
| --- | --- |
| Rarity | 4 stars |
| Afflatus | Beast |
| Damage | Mental |
| Tags | Support |
| Birthday | April 30 |
| Resonance Patterns | [U-shaped set](/systems/resonance/): Hyper, Overindulgence, Quiescence, Prudentiality, Equanimity |
| Psychubes recommended in game | [Brave New World](/psychubes/brave-new-world/), [Hopscotch](/psychubes/hopscotch/), [Her Second Life](/psychubes/her-second-life/) |
| Mainland release | 2023-05-31 |
| Global release | 2023-10-26 |
| Garments | ["Bottom's Dream"](/garments/events/) |
| Profile | [Cover, items, stories, garments and voice lines](/arcanists/nick-bottom/profile/) |

## Stats

| Insight | Level | HP | ATK | Reality DEF | Mental DEF | Critical Technique |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,596 | 200 | 132 | 99 | 175 |
| 0 | 30 | 2,422 | 304 | 201 | 150 | 175 |
| 1 | 40 | 4,059 | 509 | 336 | 252 | 198 |
| 2 | 50 | 6,053 | 759 | 500 | 376 | 221 |

Each Insight stage adds 13.4% of the level 1 value, rounded down; the rows include it. Psychubes and Resonance add to these base values.

## Incantations

### Wild Rose

**Rank 1**: 1-target attack. Deals 200% Mental DMG.

**Rank 2**: 1-target attack. Deals 250% Mental DMG. Inflicts Moxie -1 on the target hit.

**Rank 3**: 1-target attack. Deals 400% Mental DMG. Inflicts Moxie -2 on the target hit.

### Midsummer Vine

**Rank 1**: 1-target buff. Grants Reality DEF and Mental DEF +25% and DMG Taken -25% to the target for 2 rounds.

**Rank 2**: 1-target buff. Grants Reality DEF and Mental DEF +30% and DMG Taken -30% to the target for 2 rounds.

**Rank 3**: 1-target buff. Grants Reality DEF and Mental DEF +35% and DMG Taken -35% to the target for 3 rounds.

## Ultimate: Forest Eulogy

1-target buff. Loses (Current HP x99%) HP, dispels all \[Stats Down\], \[Neg Status\], and \[Control\] effects from an ally, gains a Shield with (HP Lost in this Action x100%) HP, and enters the \[Summer Dream\] status. Lasts 3 rounds.

## Inheritance

**Insight 1 · In the Dust**: When the caster dies, HP +(the target's Max HP ×50%) for the ally with the lowest HP percentage.

**Insight 2 · In the Dust Ⅱ**: Reality DEF and Mental DEF +10% when entering battle.

| Insight | Max level | Materials |
| --- | --- | --- |
| 1 | 40 | Sharpodonty 8,000; Page of Beastly Thirst ×4; Trembling Tooth ×4; Rough Silver Ingot ×2 |
| 2 | 50 | Sharpodonty 25,000; Scroll of Beastly Thirst ×8; Milled Magnesia ×4; Prophetic Bird ×2 |

## Portrait

**Portrait 1**: **Forest Eulogy**'s effect changes to: grants a \[Shield\] with (the user's Missing HP x125%) HP for all allies.

**Portrait 2**: **Wild Rose**'s effect changes to: at 1/2/3 stars, deals 220/280/450% Mental DMG.

**Portrait 3**: **Midsummer Vine**'s effect changes to: at 1/2/3 stars, Reality DEF, Mental DEF, and DMG Taken Reduction +30/35/40%.

**Portrait 4**: **Forest Eulogy**'s effect changes to: grants a \[Shield\] with (the user's Missing HP x150%) HP for all allies.

**Portrait 5**: **Forest Eulogy**'s effect changes to: grants a \[Shield\] with (the user's Missing HP x175%) HP for all allies.

## Statuses

- **Control**: Statuses that limit characters' actions: Daze, Petrify, Nightmare, Freeze, Disarm, Silence, Seal.
- **Summer Dream**: Immune to \[Stats Down\], \[Neg Status\], and \[Control\] statuses. DMG Taken Reduction +20%, Moxie +1 when a round starts.
- **Shield**: Blocks certain DMG for a certain duration.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Nick Bottom | 尼克·波顿 | 尼克·波頓 | ニック・ボトム | 닉 보텀 |

## Edition differences

- Insight 1: when Nick Bottom leaves the battle, the Chinese texts heal the ally with 50% of Nick Bottom's Max HP; the global client's English text uses 50% of that ally's Max HP.
