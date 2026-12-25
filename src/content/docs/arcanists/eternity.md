---
title: "Eternity"
description: "Eternity is a 6-star Mineral arcanist who deals Reality DMG, pays HP for her attacks and heals by Leech Rate."
appliesTo: "Reverse: 1999, global client 112.0.1112 (version 4.0) and mainland China client 113.0.1455 (version 4.2)"
caveat: "Each of her incantations costs her 10% of her current HP at every rank; her Ultimate costs none and heals her through Leech Rate +50%."
lastVerified: 2026-11-22
aliases:
  - "溫妮弗雷德"
  - "温妮弗雷德"
  - "エターニティ"
  - "이터니티"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Eternity.png"
    url: https://reverse1999.fandom.com/wiki/File:Eternity.png
  - title: "Image file, uploaded 2023-10-21"
    url: https://static.wikia.nocookie.net/reverse1999/images/3/38/Eternity.png/revision/latest?cb=20231021220432
sources:
  - title: "re1999-data-global, global client 112.0.1112: character, skill and Euphoria tables"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/f62368e408c79bc76cfcb35af3209aa4caed9380/data/json
  - title: "re1999-data-global, global client 112.0.1112: English text"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/configs/language/language_en.json
  - title: "re1999-data, mainland client 113.0.1455: character.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/4ebd80c77aa9a039c66af13dfede16aba3404620/data/json/character.json
  - title: "re1999-data, mainland client 113.0.1455: character_level.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/4ebd80c77aa9a039c66af13dfede16aba3404620/data/json/character_level.json
  - title: "re1999-data, mainland client 113.0.1455: character_rank.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/4ebd80c77aa9a039c66af13dfede16aba3404620/data/json/character_rank.json
  - title: "re1999-data, mainland client 113.0.1455: SkillConfig.lua (stats by level and Insight)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/4ebd80c77aa9a039c66af13dfede16aba3404620/data/lua/modules/logic/character/config/SkillConfig.lua
  - title: "re1999-data, mainland client 113.0.1455: HeroMo.lua (base stats on the stats screen)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/4ebd80c77aa9a039c66af13dfede16aba3404620/data/lua/modules/logic/character/model/HeroMo.lua
  - title: "Reverse: 1999 Wiki (Fandom), Eternity, revision 89894"
    url: https://reverse1999.fandom.com/wiki/Eternity?oldid=89894
  - title: "【重返未来1999】开服废物？温妮0塑造全面评测丨共鸣 技能 组合搭配 操作教学 (Bilibili, 春风满马, 2023-09-02)"
    url: https://www.bilibili.com/video/BV1EG411o74j/
---

![Eternity, full-length art](/art/characters/eternity.webp)

| Field | Value |
| --- | --- |
| Rarity | 6 stars |
| Afflatus | Mineral |
| Damage | Reality |
| Tags | DPS |
| Birthday | December 25 |
| Resonance Patterns | [Z-shaped set](/systems/resonance/): Elucidation, Genuinity, Mercy, Equanimity, Equibalance |
| Psychubes recommended in game | [The Fighter's Best Wishes](/psychubes/the-fighters-best-wishes/), [A Satisfied Eater](/psychubes/a-satisfied-eater/), [Night After Night](/psychubes/night-after-night/), [Into the Gentle Current](/psychubes/into-the-gentle-current/) |
| Mainland release | 2023-05-31 |
| Global release | 2023-10-26 |
| Garments | [A Visit to the Arctic](/garments/store/), [The Golden Nurturer](/garments/pass/) |
| Profile | [Cover, items, stories, garments and voice lines](/arcanists/eternity/profile/) |

## Stats

| Insight | Level | HP | ATK | Reality DEF | Mental DEF | Critical Technique |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,538 | 251 | 136 | 111 | 182 |
| 0 | 30 | 2,334 | 381 | 206 | 168 | 182 |
| 1 | 40 | 3,913 | 639 | 345 | 281 | 206 |
| 2 | 50 | 5,835 | 952 | 514 | 419 | 230 |
| 3 | 60 | 6,864 | 1,120 | 605 | 492 | 254 |

Each Insight stage adds 13.4% of the level 1 value, rounded down; the rows include it. Psychubes and Resonance add to these base values.

## Incantations

### Vigor Handbag

**Rank 1**: 1-target attack. Loses (Current HP x10%) HP and deals 200% Reality DMG. Inflicts \[Nasty Wound\] for 1 round on the target hit.

**Rank 2**: 1-target attack. Loses (Current HP x10%) HP and deals 300% Reality DMG. Inflicts \[Nasty Wound\] for 1 round on the target hit.

**Rank 3**: 1-target attack. Loses (Current HP x10%) HP and deals 500% Reality DMG. Inflicts \[Nasty Wound\] for 1 round on the target hit.

### Vintage Handfan

**Rank 1**: Mass attack. HP -(current HP ×10%) and deals 160% Reality DMG to 2 enemies.

**Rank 2**: Mass attack. HP -(current HP ×10%) and deals 240% Reality DMG to 2 enemies.

**Rank 3**: Mass attack. HP -(current HP ×10%) and deals 400% Reality DMG to 2 enemies.

## Ultimate: Anecdotes in Exeter

Mass attack. Deals 300% Reality DMG to all enemies. This attack enjoys Leech Rate +50%.

## Inheritance

**Insight 1 · Solitude for 100 Years**: Immune to \[Bleed\], \[Corrode\], and \[Poison\]. At the start of each round, gains 1 stack of \[Blood of Longevity\]: Deals 3% increased damage and damage recovery increases by 3% (cannot be dispelled, and the effect is stackable up to 5 times).

**Insight 2 · Solitude for 100 Years Ⅱ**: DMG Dealt +8% when entering battle.

**Insight 3 · Solitude for 100 Years Ⅲ**: Enhanced \[Blood of Longevity\] effect: DMG Dealt +5% and DMG Heal +5%. At 5 stacks of Blood of Longevity, this effect transforms to \[Blood of Immortality\].

| Insight | Max level | Materials |
| --- | --- | --- |
| 1 | 40 | Sharpodonty 18,000; Page of Mineral Wealth ×6; Silver Ore ×6; Liquefied Terror ×4 |
| 2 | 50 | Sharpodonty 40,000; Scroll of Mineral Wealth ×10; Milled Magnesia ×5; Bifurcated Skeleton ×6 |
| 3 | 60 | Sharpodonty 200,000; Tome of Mineral Wealth ×16; Silver Bullet ×6; Fruit of Good and Evil ×3 |

## Portrait

**Portrait 1**: **Anecdotes in Exeter**: Reality DMG increased to 350%.

**Portrait 2**: **Vigor Handbag**: At Incantation rank 1/2/3, Reality DMG increased to 220/330/550%.

**Portrait 3**: **Vintage Handfan**'s effect changes to: at 1/2/3 stars, deals 180/270/450% Reality DMG.

**Portrait 4**: **Anecdotes in Exeter**'s effect changes to: Leech Rate +60%.

**Portrait 5**: **Anecdotes in Exeter**: Reality DMG increased to 400%.

## Euphoria

**Epiphany 1, level 1**: After attacking, consume (their own Max HP x10%) HP from all allies to deal an additional (the team's combined Max HP x7%) Genesis DMG to the target; if an ally's HP is already below 50%, that ally does not lose HP this way.

**Epiphany 1, level 2**: When entering battle, grant (Eternity's Max HP x5%) Max HP to other allies.

**Epiphany 1, level 3**: At the start of the round, for every 10% missing Max HP on an ally, grant DMG Taken -5% to that ally, stacking up to 25%.

**Epiphany 1, level 4**: When an ally attacks, for every 10% Missing Max HP the ally has, the ally gains Critical Rate +4% and Critical DMG +6% (stacks up to 5 times); if the ally's HP is below 50%, then the ally's excess Critical Rate is converted to Critical DMG.

**Epiphany 2, level 1**: Whenever an ally loses HP, accumulate points of \[Bloodtithe\]. When entering battle, gain \[Blood of Immortality\]. \[Blood of Immortality\] Enhancement: At the start of the round, consume all allies' (Current HP x20%) HP; if there are 10/20/30 Bloodtithe points, consume them to upgrade \[Blood of Immortality\]; at rank I/II/III, \[Blood of Immortality\] grants Max HP +10/30/60%, and ATK +50/70/120 for every 1000 Max HP owned.

**Epiphany 2, level 2**: When \[Blood of Immortality\] reaches rank II, **Vigor Handbag** **Vintage Handfan** grants Moxie +1.

**Epiphany 2, level 3**: When \[Blood of Immortality\] reaches rank III, **Anecdotes in Exeter** is guaranteed to crit and deals an additional (base Reality DMG x100%) Reality DMG.

**Epiphany 2, level 4**: At the start of the round, if \[Blood of Immortality\] is at rank III, consumes 10 \[Bloodtithe\] points to cast **Anecdotes in Exeter**.

## Statuses

- **Nasty Wound**: Healing Taken -50%.
- **Bleed**: After action, takes (the caster's ATK ×100%) Genesis DMG.
- **Corrode**: When a round ends, takes Genesis DMG based on the carrier's current HP.
- **Poison**: At the end of the round, takes Genesis DMG based on the user's ATK (stackable).
- **Blood of Longevity**: Minor increase to DMG Bonus and DMG Heal.
- **Blood of Immortality**: DMG Bonus +25%, DMG Heal +25%. Immune to \[Stats Down\] (cannot be dispelled).
- **Bloodtithe**: Whenever allies lose 3000 HP combined, accumulate 1 point of Bloodtithe; HP lost from being attacked accumulates Bloodtithe at only 30% efficiency. Mutually exclusive with \[Lingering Glow\] and \[Pursuit Scope\].
- **Lingering Glow**: Accumulates \[Lingering Glow\] whenever an enemy is inflicted with \[Burn\] or \[Halo\]. The fewer enemies there are, the more \[Lingering Glow\] is accumulated. Mutually exclusive with \[Bloodtithe\] and \[Pursuit Scope\].
- **Pursuit Scope**: Before casting incantations, if there are at least \[Pursuit Point\] x6, the Pursuit Scope can be activated to enter a \[Full Pursuit\]. Mutually exclusive with \[Lingering Glow\] and \[Bloodtithe\].
- **Burn**: Healing Taken -15% (unstackable). At the end of the round, takes (the holder's ATK x4%) Genesis DMG (stackable up to 30 times, multiple stacks of Burn is regarded as 1 \[Neg Status\], removes 50% of the stacks when triggered).
- **Halo**: Healing Taken -25% (unstackable). At the end of the round, takes (the inflicter's ATK x4%) Genesis DMG (stackable up to 30 times, multiple stacks of Halo are regarded as 1 \[Neg Status\], removes 50% of the stacks when triggered).
- **Pursuit Point**: Up to 15 points can be stored at a time.
- **Full Pursuit**: During this phase, \[Pursuit\] characters can consume \[Pursuit Point\] of their Afflatus to cast their \[Pursuit Incantation\] (up to \[Pursuit Point\] x10 per Full Pursuit).

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Eternity | 温妮弗雷德 | 溫妮弗雷德 | エターニティ | 이터니티 |

## Mechanics in detail

- In version 1.2, Insight 3 replaces the 3% DMG Dealt and 3% DMG Heal per stack of Blood of Longevity from Insight 1 with 5% each, rather than adding 5% to them.[^1]

[^1]: [【重返未来1999】开服废物？温妮0塑造全面评测丨共鸣 技能 组合搭配 操作教学 (Bilibili, 春风满马, 2023-09-02)](https://www.bilibili.com/video/BV1EG411o74j/)

## Edition differences

- Epiphany 1, level 1: on the mainland client an ally at or below 50% HP loses no HP; the global client's text says below 50%.
