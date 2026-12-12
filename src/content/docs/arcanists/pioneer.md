---
title: "Pioneer"
description: "Pioneer is a 3-star Spirit arcanist who deals Mental DMG, shields an ally and gains buffs by position."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Pioneer's Roving Salesman buff depends on the position he stands in (1 to 4) and is checked again at the start of each round and after every shift."
lastVerified: 2026-11-22
aliases:
  - "先驅者"
  - "先驱者"
  - "パイオニア"
  - "파이오니어"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Pioneer.png"
    url: https://reverse1999.fandom.com/wiki/File:Pioneer.png
  - title: "Image file, uploaded 2024-07-01"
    url: https://static.wikia.nocookie.net/reverse1999/images/2/2b/Pioneer.png/revision/latest?cb=20240701152347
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
  - title: "Reverse: 1999 Wiki (Fandom), Pioneer, revision 102344"
    url: https://reverse1999.fandom.com/wiki/Pioneer?oldid=102344
---

![Pioneer, full-length art](/art/characters/pioneer.webp)

| Field | Value |
| --- | --- |
| Rarity | 3 stars |
| Afflatus | Spirit |
| Damage | Mental |
| Tags | Shield, Shift, Support |
| Birthday | July 9 |
| Resonance Patterns | [U-shaped set](/systems/resonance/): Hyper, Overindulgence, Quiescence, Prudentiality, Equanimity |
| Psychubes recommended in game | [Long Night Talk](/psychubes/long-night-talk/), [Take the Hard Journey](/psychubes/take-the-hard-journey/), [Let's Set Sail](/psychubes/lets-set-sail/) |
| Mainland release | 2024-06-27 |
| Global release | 2024-10-31 |
| Garments | [Idol Fascinations](/garments/events/) |
| Profile | [Cover, items, stories, garments and voice lines](/arcanists/pioneer/profile/) |

## Stats

| Insight | Level | HP | ATK | Reality DEF | Mental DEF | Critical Technique |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,596 | 209 | 116 | 116 | 200 |
| 0 | 30 | 2,422 | 318 | 176 | 176 | 200 |
| 1 | 40 | 4,059 | 533 | 294 | 294 | 226 |
| 2 | 50 | 6,053 | 794 | 438 | 438 | 252 |

Each Insight stage adds 13.4% of the level 1 value, rounded down; the rows include it. Psychubes and Resonance add to these base values.

## Incantations

### Competitive Differentiation

**Rank 1**: 1-target attack. Deals 200% Mental DMG, then shifts 1 position forward.

**Rank 2**: 1-target attack. Deals 300% Mental DMG, then shifts 2 positions forward.

**Rank 3**: 1-target attack. Deals 500% Mental DMG, then shifts 3 positions forward.

### To Future Business

**Rank 1**: Self counter. Gains \[Taunt\], Reality DEF +25%, and Mental DEF +25% for 2 rounds, then shifts 1 position backward.

**Rank 2**: Self counter. Gains \[Taunt\], Reality DEF +30%, and Mental DEF +30% for 2 rounds, then shifts 2 positions backward.

**Rank 3**: Self counter. Gains \[Taunt\], Reality DEF +35%, and Mental DEF +35% for 3 rounds, then shifts 3 positions backward.

## Ultimate: Bridge the Gap

1-target buff. Grants an ally a Shield with (Pioneer's Max HP x50%) HP for 2 rounds. Pioneer swaps positions with the target and grants the target a \[Roving Salesman\] buff that matches their new position, with the duration of the buff extended by 1 round.

## Inheritance

**Insight 1 · Roving Salesman**: At the start of the round and after being shifted, gain a buff that matches the position:

Position #1: \[Hot Deal\];

Position #2: \[Promotional Package\];

Position #3: \[Risk Management\];

Position #4: \[After-Sales Service\].

**Insight 2 · Roving Salesman II**: DMG Taken -8% when entering battle.

| Insight | Max level | Materials |
| --- | --- | --- |
| 1 | 40 | Sharpodonty 5,000; Page of Plantal Vimen ×1; Page of Beastly Thirst ×1; Magnesia Crystal ×2 |
| 2 | 50 | Sharpodonty 20,000; Scroll of Plantal Vimen ×2; Scroll of Beastly Thirst ×2; Esoteric Bones ×2; Prophetic Bird ×2 |

## Portrait

**Portrait 1**: **Competitive Differentiation**: Mental DMG is increased to 230/350/570%.

**Portrait 2**: **To Future Business**: The Reality DEF and Mental DEF are increased to 30%/35%/40%.

**Portrait 3**: **Bridge the Gap**: The Shield granted is increased to (Max HP x70%) HP.

**Portrait 4**: **Roving Salesman**: \[Promotional Package\]'s DMG Bonus and DMG Reduction are increased to 25%.

**Portrait 5**: **Roving Salesman**: \[Hot Deal\]'s Critical Rate and Critical DMG are increased to 30%.

## Statuses

- **Taunt**: Draws the enemy's attention. When taking certain attacks, becomes the priority of the attacks.
- **Hot Deal**: Critical Rate +20%, Critical DMG +20%.
- **Promotional Package**: DMG Bonus +20%, DMG Taken Reduction +20%.
- **Risk Management**: DMG Taken Reduction +20%, DMG Heal +20%.
- **After-Sales Service**: After being attacked, reflect 30% of the damage of that attack. The damage cannot exceed 200% of own Max HP.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Pioneer | 先驱者 | 先驅者 | パイオニア | 파이오니어 |
