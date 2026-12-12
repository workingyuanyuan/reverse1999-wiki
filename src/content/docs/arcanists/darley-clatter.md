---
title: "Darley Clatter"
description: "Darley Clatter is a 3-star Beast arcanist who deals Mental DMG, heals and gives allies Moxie and DMG Bonus."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "The Moxie and DMG Bonus of his Ultimate go to the other allies only; Darley Clatter himself gets a heal from it instead."
lastVerified: 2026-11-22
aliases:
  - "噠噠達利"
  - "哒哒达利"
  - "ダーレータッタ"
  - "다그닥 달리"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Darley Clatter.png"
    url: https://reverse1999.fandom.com/wiki/File:Darley_Clatter.png
  - title: "Image file, uploaded 2023-11-05"
    url: https://static.wikia.nocookie.net/reverse1999/images/0/0b/Darley_Clatter.png/revision/latest?cb=20231105084444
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
  - title: "Reverse: 1999 Wiki (Fandom), Darley Clatter, revision 88266"
    url: https://reverse1999.fandom.com/wiki/Darley_Clatter?oldid=88266
---

![Darley Clatter, full-length art](/art/characters/darley-clatter.webp)

| Field | Value |
| --- | --- |
| Rarity | 3 stars |
| Afflatus | Beast |
| Damage | Mental |
| Tags | Support |
| Birthday | January 19 |
| Resonance Patterns | [U-shaped set](/systems/resonance/): Hyper, Overindulgence, Quiescence, Prudentiality, Equanimity |
| Psychubes recommended in game | [Her Second Life](/psychubes/her-second-life/) |
| Mainland release | 2023-05-31 |
| Global release | 2023-10-26 |
| Garments | [Dressage](/garments/events/) |
| Profile | [Cover, items, stories, garments and voice lines](/arcanists/darley-clatter/profile/) |

## Stats

| Insight | Level | HP | ATK | Reality DEF | Mental DEF | Critical Technique |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,105 | 221 | 123 | 123 | 139 |
| 0 | 30 | 1,677 | 336 | 187 | 187 | 139 |
| 1 | 40 | 2,811 | 562 | 313 | 313 | 157 |
| 2 | 50 | 4,192 | 838 | 466 | 466 | 175 |

Each Insight stage adds 13.4% of the level 1 value, rounded down; the rows include it. Psychubes and Resonance add to these base values.

## Incantations

### Clatter Trample

**Rank 1**: 1-target attack. Deals 160% Mental DMG. This attack gains Penetration Rate +30%.

**Rank 2**: 1-target attack. Deals 240% Mental DMG. This attack gains Penetration Rate +30%.

**Rank 3**: 1-target attack. Deals 400% Mental DMG. This attack gains Penetration Rate +30%.

### Commanding Aura

**Rank 1**: 1-target attack. Deals 150% Mental DMG. HP +(the caster's ATK ×40%) for the ally with the lowest HP.

**Rank 2**: 1-target attack. Deals 225% Mental DMG. HP +(the caster's ATK ×60%) for the ally with the lowest HP.

**Rank 3**: 1-target attack. Deals 375% Mental DMG. HP +(the caster's ATK ×100%) for the ally with the lowest HP.

## Ultimate: Great Inspirer

Mass buff. Grants Moxie +1 for other allies; grants DMG Bonus +30% for other allies for 3 rounds. Recovers (Missing HP x15%) HP for self.

## Inheritance

**Insight 1 · Glory Restored**: If the caster's HP goes below 50% after being attacked, Moxie +3 (only triggers 1 time).

**Insight 2 · Glory Restored Ⅱ**: DMG Heal +10% when entering battle.

| Insight | Max level | Materials |
| --- | --- | --- |
| 1 | 40 | Sharpodonty 5,000; Page of Beastly Thirst ×2; Shattered Bones ×2 |
| 2 | 50 | Sharpodonty 20,000; Scroll of Beastly Thirst ×4; Rough Silver Ingot ×2; Salted Mandrake ×2 |

## Portrait

**Portrait 1**: **Great Inspirer**'s effect changes to: Moxie +2 for other allies.

**Portrait 2**: **Clatter Trample**'s effect changes to: Penetration Rate +40%.

**Portrait 3**: **Great Inspirer**'s effect changes to: DMG Dealt +35% for all allies.

**Portrait 4**: **Commanding Aura**'s effect changes to: at 1/2/3 stars, HP +(the caster's ATK ×56/84/140%) for the ally with the lowest HP percentage.

**Portrait 5**: **Great Inspirer**'s effect changes to: After casting, recovers (Missing HP x25%) HP for self.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Darley Clatter | 哒哒达利 | 噠噠達利 | ダーレータッタ | 다그닥 달리 |
