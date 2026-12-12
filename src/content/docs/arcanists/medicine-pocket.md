---
title: "Medicine Pocket"
description: "Medicine Pocket is a 6-star Beast arcanist who deals Mental DMG, heals the team and dazes; they have Euphoria."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Their Euphoria trades HP for power: from level 2 their casts cost a share of their own current HP, and at level 3 each Alchemy Ware costs every ally 10% of current HP."
lastVerified: 2026-11-22
aliases:
  - "兔毛手袋"
  - "メディスンポケット"
  - "메디슨 포켓"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Medicine Pocket.png"
    url: https://reverse1999.fandom.com/wiki/File:Medicine_Pocket.png
  - title: "Image file, uploaded 2023-10-25"
    url: https://static.wikia.nocookie.net/reverse1999/images/f/fd/Medicine_Pocket.png/revision/latest?cb=20231025005710
sources:
  - title: "re1999-data-global, global client 111.0.1077: character, skill and Euphoria tables"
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
  - title: "Reverse: 1999 Wiki (Fandom), Medicine Pocket, revision 88067"
    url: https://reverse1999.fandom.com/wiki/Medicine_Pocket?oldid=88067
---

![Medicine Pocket, full-length art](/art/characters/medicine-pocket.webp)

| Field | Value |
| --- | --- |
| Rarity | 6 stars |
| Afflatus | Beast |
| Damage | Mental |
| Tags | Heal, Support, Control |
| Birthday | November 24 |
| Resonance Patterns | [U-shaped set](/systems/resonance/): Hyper, Overindulgence, Quiescence, Prudentiality, Equanimity |
| Psychubes recommended in game | [Cracks in the Shell](/psychubes/cracks-in-the-shell/), [Melodies Old and New](/psychubes/melodies-old-and-new/), [You Deserve It](/psychubes/you-deserve-it/) |
| Mainland release | 2023-05-31 |
| Global release | 2023-10-26 |
| Garments | [The Cosmos Photographer](/garments/store/), [Forever Is Too Short](/garments/pass/) |
| Profile | [Cover, items, stories, garments and voice lines](/arcanists/medicine-pocket/profile/) |

## Stats

| Insight | Level | HP | ATK | Reality DEF | Mental DEF | Critical Technique |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,508 | 241 | 126 | 126 | 273 |
| 0 | 30 | 2,289 | 367 | 191 | 191 | 273 |
| 1 | 40 | 3,837 | 614 | 319 | 319 | 309 |
| 2 | 50 | 5,722 | 916 | 475 | 475 | 345 |
| 3 | 60 | 6,732 | 1,077 | 559 | 559 | 381 |

Each Insight stage adds 13.4% of the level 1 value, rounded down; the rows include it. Psychubes and Resonance add to these base values.

## Incantations

### Inherent Habit

**Rank 1**: 1-target attack. Deals 150% Mental DMG. Inflicts DMG Taken +20% for 1 round on the target hit.

**Rank 2**: 1-target attack. Deals 250% Mental DMG. Inflicts DMG Taken +20% for 1 round on the target hit.

**Rank 3**: 1-target attack. Deals 450% Mental DMG. Inflicts DMG Taken +20% for 1 round on the target hit.

### Alchemy Ware

**Rank 1**: Mass healing. Grants HP +(the caster's ATK x80%) and 1 stack of \[Sturdiness\] to all allies.

**Rank 2**: Mass healing. Grants HP +(the caster's ATK x120%) and 1 stack of \[Sturdiness\] to all allies.

**Rank 3**: Mass healing. Grants HP +(the caster's ATK x200%) and 1 stack of \[Sturdiness\] to all allies.

## Ultimate: 26 Secondary Reactions

1-target attack. Deals 450% Mental DMG. Inflicts \[Daze\] for 1 round on the target hit. After attacking, grant Moxie +1 to self.

## Inheritance

**Insight 1 · Bell of the Forest**: Right after casting an Ultimate, recovers (Medicine Pocket's ATK x80%) HP for all allies.

**Insight 2 · Bell of the Forest Ⅱ**: DMG Dealt +8% when entering battle.

**Insight 3 · Bell of the Forest Ⅲ**: If the caster's HP percentage is below 50%, Healing Done +10%.

| Insight | Max level | Materials |
| --- | --- | --- |
| 1 | 40 | Sharpodonty 18,000; Page of Beastly Thirst ×6; Shattered Bones ×6; Rough Silver Ingot ×5 |
| 2 | 50 | Sharpodonty 40,000; Scroll of Beastly Thirst ×10; Spell of Fortune ×6; Clawed Pendulum ×3 |
| 3 | 60 | Sharpodonty 200,000; Tome of Beastly Thirst ×16; Bogeyman ×5; Golden Fleece ×3 |

## Portrait

**Portrait 1**: **Bell of the Forest**: HP +(Medicine Pocket's ATK x120%) for all allies.

**Portrait 2**: **Alchemy Ware**: At Incantation rank 1/2/3, HP +(the caster's ATK x90/135/220%) for all allies.

**Portrait 3**: **Inherent Habit**: At Incantation rank 1/2/3, Mental DMG increased to 170/280/500%.

**Portrait 4**: **26 Secondary Reactions**: Mental DMG increased to 500%.

**Portrait 5**: **Inherent Habit**: DMG Taken increased to 30% for the target.

## Euphoria

**Epiphany 1, level 1**: **Alchemy Ware**: If a target is at 50% HP or below, recover (the user's ATK x Healing Multiplier) HP to that target; if a target is above 50% HP, that target gains a Shield with (the user's ATK x Healing Multiplier x 120%) HP for 2 rounds.

**Epiphany 1, level 2**: **Inherent Habit**: When cast, lose (own Current HP x10%) HP and inflict Critical Resist Rate -30% and Critical DEF -40% on the target for 2 rounds.

**Epiphany 1, level 3**: After an ally is attacked, this unit casts a rank 1 **Alchemy Ware** as a follow-up attack (can trigger up to 2 times per round);

When casting **Alchemy Ware**, cause all allies to lose (Current HP x10%) HP; and if a target is at 50% HP or below, recover an additional (the user's Missing HP x25%) HP for that target.

**Epiphany 1, level 4**: **26 Secondary Reactions**: When cast, lose (own current HP x20%) HP and deal an additional (own Missing HP x150%) Genesis DMG.

## Statuses

- **Sturdiness**: When attacked, DMG Taken Reduction +25% (-1 stack after trigger).
- **Daze**: Cannot act.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Medicine Pocket | 兔毛手袋 | 兔毛手袋 | メディスンポケット | 메디슨 포켓 |
