---
title: "Ramona"
description: "Ramona is a 6-star Plant arcanist who deals Mental DMG through Poison and rewrites allied incantations."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Marigold Method fires only when an ally actively casts an incantation rewritten with Possessed, and each rewrite lasts 1 round."
lastVerified: 2026-11-22
aliases:
  - "拉莫納"
  - "拉莫纳"
  - "ラモナ"
  - "라모나"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Ramona.png"
    url: https://reverse1999.fandom.com/wiki/File:Ramona.png
  - title: "Image file, uploaded 2026-04-10"
    url: https://static.wikia.nocookie.net/reverse1999/images/3/3a/Ramona.png/revision/latest?cb=20260410015002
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
  - title: "Reverse: 1999 Wiki (Fandom), Ramona, revision 93271"
    url: https://reverse1999.fandom.com/wiki/Ramona?oldid=93271
  - title: "【重返未来1999】毒队重获新生！拉莫纳0塑造评测丨机制解析 出牌思路 配队建议 心相选择 共鸣摆放 (Bilibili, 春风满马, 2026-03-26)"
    url: https://www.bilibili.com/video/BV13AXHBLEpW/
  - title: "拉莫纳机制测试 (NGA, 欧米嘉·风焰, 2026-03-27)"
    url: https://bbs.nga.cn/read.php?tid=46454377
---

![Ramona, full-length art](/art/characters/ramona.webp)

| Field | Value |
| --- | --- |
| Rarity | 6 stars |
| Afflatus | Plant |
| Damage | Mental |
| Tags | DPS, Poison, Rewrite |
| Birthday | April 13 |
| Resonance Patterns | [Cross-shaped set](/systems/resonance/): Elucidation, Genuinity, Stupefaction, Aspirational, Hyperphrenia |
| Psychubes recommended in game | [Drown Out the Hustle](/psychubes/drown-out-the-hustle/) |
| Mainland release | 2026-03-26 |
| Global release | 2026-06-18 |
| Profile | [Cover, items, stories, garments and voice lines](/arcanists/ramona/profile/) |

## Stats

| Insight | Level | HP | ATK | Reality DEF | Mental DEF | Critical Technique |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,449 | 271 | 120 | 120 | 382 |
| 0 | 30 | 2,199 | 411 | 181 | 181 | 382 |
| 1 | 40 | 3,687 | 689 | 304 | 304 | 433 |
| 2 | 50 | 5,498 | 1,028 | 453 | 453 | 484 |
| 3 | 60 | 6,468 | 1,209 | 533 | 533 | 535 |

Each Insight stage adds 13.4% of the level 1 value, rounded down; the rows include it. Psychubes and Resonance add to these base values.

## Incantations

### Purifying Incense

**Rank 1**: Mass attack. Deals 180% Mental DMG to 2 enemies and inflicts 1 instance of \[Poison\] on the targets for 2 rounds: at the end of the round, deals (the user's ATK x40%) Genesis DMG.

After attacking, gains 1 stack of \[Exorcist-for-Hire\].

**Rank 2**: Mass attack. Deals 270% Mental DMG to 2 enemies and inflicts 1 instance of \[Poison\] on the targets for 2 rounds: at the end of the round, deals (the user's ATK x40%) Genesis DMG.

After attacking, gains 1 stack of \[Exorcist-for-Hire\].

**Rank 3**: Mass attack. Deals 450% Mental DMG to 2 enemies and inflicts 1 instance of \[Poison\] on the targets for 2 rounds: at the end of the round, deals (the user's ATK x40%) Genesis DMG.

After attacking, gains 1 stack of \[Exorcist-for-Hire\].

### Ghost-Be-Gone

**Rank 1**: 1-target attack. Deals 200% Mental DMG and inflicts 1 instance of \[Poison\] on the target for 2 rounds: at the end of the round, deals (the user's ATK x40%) Genesis DMG. Immediately resolves 1 round of \[Poison\] effects on the target, dealing 100% of their original DMG; the remaining rounds of Poison do not decrease when resolved this way.

**Rank 2**: 1-target attack. Deals 300% Mental DMG and inflicts 1 instance of \[Poison\] on the target for 2 rounds: at the end of the round, deals (the user's ATK x40%) Genesis DMG. Immediately resolves 1 round of \[Poison\] effects on the target, dealing 125% of their original DMG; the remaining rounds of Poison do not decrease when resolved this way.

**Rank 3**: 1-target attack. Deals 500% Mental DMG and inflicts 1 instance of \[Poison\] on the target for 2 rounds: at the end of the round, deals (the user's ATK x40%) Genesis DMG. Immediately resolves 1 round of \[Poison\] effects on the target, dealing 160% of their original DMG; the remaining rounds of Poison do not decrease when resolved this way.

## Ultimate: For the Peace of Both Worlds

Mass attack. Deals 500% Mental DMG to all enemies and transforms up to 6 instances of Poison on each target into 1 instance of \[Expellant\], which lasts 2 rounds.

After attacking, gains \[Efficient Exorcist\] for 2 rounds.

## Inheritance

**Insight 0 · Precognition**: At the start of the round, Ramona removes all of her \[Exorcist-for-Hire\] stacks and rewrites an allied basic incantation with the \[Possessed\] effect for each stack removed (prioritizing Ramona's incantations).

When an incantation rewritten with \[Possessed\] is actively cast, Ramona casts \[Marigold Method\] 1 time.

**Insight 1 · Clear Shadow**: At the start of the round, Ramona gains 1 stack of \[Exorcist-for-Hire\].

When entering battle/when an enemy enters battle, inflicts 2 instances of \[Poison\] on all enemies/the enemy for 2 rounds: at the end of the round, deals (the user's ATK x40%) Genesis DMG.

**Insight 2 · Clear Shadow II**: ATK +5% when entering battle.

**Insight 3 · Clear Shadow III**: When entering battle, Ramona gains Moxie +2. After Ramona casts \[Marigold Method\] for the first time each round, she gains Moxie +1.

For each enemy target defeated within a single round, at the start of the next round, Ramona inflicts 1 stack of \[Spirit Repellent\] on all enemies for 2 rounds.

| Insight | Max level | Materials |
| --- | --- | --- |
| 1 | 40 | Sharpodonty 18,000; Page of Plantal Vimen ×6; Silver Ore ×6; Liquefied Terror ×5 |
| 2 | 50 | Sharpodonty 40,000; Scroll of Plantal Vimen ×10; Esoteric Bones ×6; Jeweled Egg ×6 |
| 3 | 60 | Sharpodonty 200,000; Tome of Plantal Vimen ×16; Goldbell Spirit Bottle ×6; Serpent Scepter ×3 |

## Portrait

**Portrait 1**: **Precognition**: Ramona now gains Moxie +3 when entering battle. \[Marigold Method\] now deals 400% Mental DMG and inflicts 2 instances of \[Poison\] and 2 stacks of \[Spirit Repellent\].

**Portrait 2**: **For the Peace of Both Worlds**: \[Expellant\] now deals (number of transformed \[Poison\] instances x the user's ATK x75%) Genesis DMG. \[Expellant\] now gains resolve DMG +35% for each round it has lasted, and it now deals (number of rounds lasted x the user's ATK x550%) Genesis DMG at the end of its duration.

\[Efficient Exorcist\] now lasts 3 rounds.

**Portrait 3**: **Purifying Incense** and **Ghost-Be-Gone** now inflict 2 instances of \[Poison\].

All \[Poison\] inflicted by Ramona now deals (the user's ATK x50%) Genesis DMG.

**Portrait 4**: When **Ghost-Be-Gone** resolves \[Poison\] at rank 1/2/3, each instance now deals 140%/165%/200% of its original DMG.

**For the Peace of Both Worlds**: \[Expellant\] now deals (number of rounds lasted x the user's ATK x750%) Genesis DMG at the end of its duration.

**Portrait 5**: **For the Peace of Both Worlds**: \[Expellant\] now deals (number of transformed \[Poison\] instances x the user's ATK x100%) Genesis DMG. \[Expellant\] now gains resolve DMG +45% for each round it has lasted.

**Precognition**: At the start of the round, Ramona now gains 2 stacks of \[Exorcist-for-Hire\]. \[Spirit Repellent\] stack limit increased to 8.

## Statuses

- **Poison**: At the end of the round, takes Genesis DMG based on the user's ATK (stackable).
- **Exorcist-for-Hire**: Removed at the start of the round to trigger special effects (stackable up to 6 times).
- **Expellant**: Counts as a type of Poison. At the end of the round, takes (number of transformed \[Poison\] instances x the user's ATK x50%) Genesis DMG. For each round this instance of \[Expellant\] has lasted, resolve DMG +25%. At the end of its duration, deals an additional (number of rounds lasted x the user's ATK x350%) Genesis DMG (counts as Poison DMG).
- **Efficient Exorcist**: At the start of the round, generates 1 rank 3 Precast Incantation - Ghost-Be-Gone rewritten with \[Possessed\] (undispellable, reapplying this status extends its duration).
- **Possessed**: Rewrites the incantation's surface. When an ally actively casts an incantation rewritten with \[Possessed\], Ramona casts \[Marigold Method\] 1 time. \[Possessed\] lasts 1 round. (Does not stack with other effects that rewrite the incantation's surface.)
- **Marigold Method**: Mass attack. Deals 250% Mental DMG to all enemies and inflicts 1 instance of \[Poison\] on the targets for 2 rounds: at the end of the round, deals (the user's ATK x40%) Genesis DMG. After attacking, inflicts 1 stack of \[Spirit Repellent\] on the targets hit for 2 rounds.

  This attack counts as 1 follow-up attack.
- **Spirit Repellent**: At the end of the round, each stack of \[Spirit Repellent\] resolves the target's \[Poison\] effects 1 additional time (the remaining rounds do not decrease when resolved this way; stackable up to 6 times, each stack timed independently).

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Ramona | 拉莫纳 | 拉莫納 | ラモナ | 라모나 |

## Mechanics in detail

- In version 3.5, the resolve DMG +25% that Expellant gains for each round it has lasted is a separate multiplier, and the bonuses of further rounds add to one another rather than multiplying.[^1]
- In version 3.5, the additional Genesis DMG that Expellant deals at the end of its duration does not gain the resolve DMG bonus from the rounds it has lasted: at Portrait 0 it is at most a fixed 1050% of the user's ATK.[^1]
- In version 3.5, a rewrite given at the end of the round comes before rewrites end and cards are dealt, and unlike Arrays a new rewrite cannot take the place of an existing one: a rewrite goes to an eligible card not yet rewritten and fails only when there is none, so while the hand has enough cards Ramona's several stacks of Exorcist-for-Hire never rewrite the same card.[^2]
- In version 3.5, Possessed rewrites Ramona's skill cards in hand from right to left; when none are left, other debuff skill cards from right to left; and when there are none of those, other skill cards from right to left.[^2]
- In version 3.5, merging two cards combines rewrites that do not conflict, such as a surface and a frame rewrite, without stacking identical ones; when both cards have a rewrite in the same place, the merged card takes the one of the card on the right.[^2]
- In version 3.5, only a Possessed card that an ally actively casts triggers Marigold Method; a rewritten card fired passively by another effect does not.[^2]
- In version 3.5, Expellant, like [Willow](/arcanists/willow/)'s Hag's Bane, converts Poison without dealing damage, taking first the Poison with the fewest rounds left and, among equal ones, the one with the lowest multiplier; Expellant and Hag's Bane do not convert each other, and an enemy immune to Poison is not immune to them, as they are not actually treated as Poison when inflicted.[^2]
- In version 3.5, Ramona's round-start Exorcist-for-Hire from Insight 1 comes before Precognition removes it to rewrite cards, so from round 1 at least one card in hand is rewritten; when a new enemy enters, only that enemy gets the 2 Poison.[^2]
- In version 3.5, Spirit Repellent is a Neg Status; the stacks Insight 3 inflicts come after replacement enemies have entered, so the new enemies get them too, and stacks given this way can exceed the cap: defeating 7 enemies in one round gives 7 stacks the next round.[^2]
- In version 3.5, Purifying Incense inflicts its Poison only after its damage hits, so that Poison does not count for the same attack, as for [Blasphemer of Night](/psychubes/blasphemer-of-night/), and a dodged attack inflicts none.[^2]
- In version 3.5, Ghost-Be-Gone resolves in the order damage, Poison, settlement, so the Poison it inflicts is settled at once; the Poison needs the hit, but the settlement happens even when the attack misses.[^2]
- In version 3.5, the Precast Incantation of Efficient Exorcist is dealt earlier than ordinary Precast Incantations and before status durations count down, so 2 rounds of Efficient Exorcist give two rank 3 Ghost-Be-Gone, rather than falling short by one as [Vila](/arcanists/vila/)'s does.[^2]
- In version 3.5, the end-of-duration damage of Expellant counts as Poison DMG and gains Poison DMG bonuses, but when it ends together with [Tuesday](/arcanists/tuesday/)'s Array, Expellant, Hag's Bane and Poison are settled and the Array removed before it, so it misses the Poison DMG bonuses from Hag's Bane and [And the Maid Says](/psychubes/and-the-maid-says/) and usually keeps only the one from In Mother's Arms.[^2]
- In version 3.5, a rewrite that lasts 1 round is removed at the end of the round.[^2]

[^1]: [【重返未来1999】毒队重获新生！拉莫纳0塑造评测丨机制解析 出牌思路 配队建议 心相选择 共鸣摆放 (Bilibili, 春风满马, 2026-03-26)](https://www.bilibili.com/video/BV13AXHBLEpW/)
[^2]: [拉莫纳机制测试 (NGA, 欧米嘉·风焰, 2026-03-27)](https://bbs.nga.cn/read.php?tid=46454377)
