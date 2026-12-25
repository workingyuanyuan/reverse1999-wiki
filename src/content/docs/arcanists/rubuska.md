---
title: "Rubuska"
description: "Rubuska is a 6-star Mineral healer and Bloodtithe support who deals Reality DMG based on her Max HP."
appliesTo: "Reverse: 1999, global client 112.0.1112 (version 4.0) and mainland China client 113.0.1455 (version 4.2)"
caveat: "While Rubuska is on the field, Shadow Friend costs every ally 10% of current HP at the start of each round; that HP loss feeds Shadow Cloak and Bloodtithe."
lastVerified: 2026-11-22
aliases:
  - "野樹莓"
  - "野树莓"
  - "ルブシカ"
  - "루부스카"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Rubuska.png"
    url: https://reverse1999.fandom.com/wiki/File:Rubuska.png
  - title: "Image file, uploaded 2026-03-11"
    url: https://static.wikia.nocookie.net/reverse1999/images/8/89/Rubuska.png/revision/latest?cb=20260311162440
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
  - title: "Reverse: 1999 Wiki (Fandom), Rubuska, revision 85051"
    url: https://reverse1999.fandom.com/wiki/Rubuska?oldid=85051
  - title: "【重返未来1999】全队免死+高额回血！安全感满满的强力奶妈！野树梅0塑造评测丨机制详解 体系分析 配队思路 心相选择 共鸣摆放 (Bilibili, 春风满马, 2025-09-19)"
    url: https://www.bilibili.com/video/BV1eKWgzaEdC/
  - title: "野树莓机制测试 (NGA, 欧米嘉·风焰, 2025-09-19)"
    url: https://bbs.nga.cn/read.php?tid=45155007
  - title: "欧米嘉·风焰's reply in 野树莓机制测试 (NGA, 2025-09-19)"
    url: https://bbs.nga.cn/read.php?pid=840948700
---

![Rubuska, full-length art](/art/characters/rubuska.webp)

| Field | Value |
| --- | --- |
| Rarity | 6 stars |
| Afflatus | Mineral |
| Damage | Reality |
| Tags | Heal, Bloodtithe, Support |
| Birthday | May 29 |
| Resonance Patterns | [U-shaped set](/systems/resonance/): Hyper, Overindulgence, Quiescence, Prudentiality, Equanimity |
| Psychubes recommended in game | [The Wandering Improviser](/psychubes/the-wandering-improviser/) |
| Mainland release | 2025-09-19 |
| Global release | 2025-12-11 |
| Garments | [Song of the Shadow Dancer](/garments/store/), [直到传奇成真](/garments/pass/) |
| Profile | [Cover, items, stories, garments and voice lines](/arcanists/rubuska/profile/) |

## Stats

| Insight | Level | HP | ATK | Reality DEF | Mental DEF | Critical Technique |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,774 | 241 | 86 | 86 | 273 |
| 0 | 30 | 2,693 | 367 | 131 | 131 | 273 |
| 1 | 40 | 4,514 | 614 | 219 | 219 | 309 |
| 2 | 50 | 6,731 | 916 | 326 | 326 | 345 |
| 3 | 60 | 7,918 | 1,077 | 383 | 383 | 381 |

Each Insight stage adds 13.4% of the level 1 value, rounded down; the rows include it. Psychubes and Resonance add to these base values.

## Incantations

### Midnight Mischief

**Rank 1**: 1-target attack. Loses (Current HP x10%) HP to deal 120% Reality DMG. This attack counts as a \[Retribution\].

Grants (the user's Max HP x3%) points of \[Shadow Cloak\] to all allies' \[Shadow Friend\].

**Rank 2**: 1-target attack. Loses (Current HP x10%) HP to deal 180% Reality DMG. This attack counts as a \[Retribution\].

Grants (the user's Max HP x6%) points of \[Shadow Cloak\] to all allies' \[Shadow Friend\].

**Rank 3**: 1-target attack. Loses (Current HP x10%) HP to deal 300% Reality DMG. This attack counts as a \[Retribution\].

Grants (the user's Max HP x9%) points of \[Shadow Cloak\] to all allies' \[Shadow Friend\].

### Shadow Sentry

**Rank 1**: Mass heal. Restores (Missing HP x25% + the user's Max HP x20%) to all allies. No critical chance for the healing.

Grants (the user's Current HP x4%) points of \[Shadow Cloak\] to all allies' \[Shadow Friend\].

**Rank 2**: Mass heal. Restores (Missing HP x25% + the user's Max HP x25%) to all allies. No critical chance for the healing.

Grants (the user's Current HP x8%) points of \[Shadow Cloak\] to all allies' \[Shadow Friend\].

**Rank 3**: Mass heal. Restores (Missing HP x25% + the user's Max HP x30%) to all allies. No critical chance for the healing.

Grants (the user's Current HP x12%) points of \[Shadow Cloak\] to all allies' \[Shadow Friend\].

## Ultimate: All Hail Rubuska the First

1-target buff. Grants \[Shadow Feast\] to the target for 1 round. Restores (the user's Max HP x10%) HP to all allies.

## Inheritance

**Insight 0 · Precognition**: Whenever an ally loses HP, accumulate points of \[Bloodtithe\].

**Insight 1 · The Perky Piper**: All allies have \[Shadow Friend\] when Rubuska is present.

Whenever an ally reaches full capacity of \[Shadow Cloak\], Rubuska gains Moxie +1.

Rubuska can reserve up to 3 excess Moxie (replenished at the end of the round if applicable).

**Insight 2 · The Perky Piper II**: When entering battle, Max HP +5%.

**Insight 3 · The Perky Piper III**: When entering battle, grants all allies \[Grace of Rubuska I\].

After an ally is attacked, Rubuska restores (own Max HP x12%) HP to all allies, triggering up to 3 times per round. No critical chance for the healing.

| Insight | Max level | Materials |
| --- | --- | --- |
| 1 | 40 | Sharpodonty 18,000; Page of Mineral Wealth ×6; Trembling Tooth ×5; Perpetual Cog ×5 |
| 2 | 50 | Sharpodonty 40,000; Scroll of Mineral Wealth ×10; Spell of Fortune ×6; Bifurcated Skeleton ×6 |
| 3 | 60 | Sharpodonty 200,000; Tome of Mineral Wealth ×16; Glowing Mothwing ×6; Fruit of Good and Evil ×3 |

## Portrait

**Portrait 1**: **All Hail Rubuska the First**: \[Shadow Feast\]'s duration increased to 2 rounds; transfer ratio of \[Shadow Cloak\] points increased to 35%. Critical DMG/Ultimate Might bonuses gained from the additional \[Shadow Cloak\] granted by \[Shadow Feast\] increased to 100% as normal.

**Portrait 2**: **Precognition**: \[Shadow Cloak\]'s full capacity increased to 18% of Rubuska's Max HP when she enters battle. \[Shadow Friend\]'s \[Shadow Cloak\] conversion rate increased to 100%.

**Portrait 3**: **Midnight Mischief**: Reality DMG dealt increased to 180%/270%/450%.

**Portrait 4**: **Precognition**: After an ally is attacked, Rubuska restores (own Max HP x16%) HP to all allies.

**Portrait 5**: **Precognition**: For every 100/200 points of \[Shadow Cloak\] owned, allies under \[Shadow Friend\] gain Critical DMG/Ultimate Might +1%.

## Statuses

- **Retribution**: Deals DMG based on 20% of the user's Max HP instead of ATK.
- **Shadow Cloak**: For every point of \[Shadow Cloak\] owned, gains Max HP +1. For every 200/300 points of \[Shadow Cloak\] owned, gains Critical DMG/Ultimate Might +1%.
- **Shadow Friend**: At the start of the round, loses (Current HP x10%) HP to convert (Rubuska's HP depleted by this effect x70%) HP into \[Shadow Cloak\] points, with an upper limit equal to 15% of Rubuska's Max HP when she enters battle.

  \[Shadow Friend\] removes when Rubuska retreats.
- **Shadow Feast**: Empties all allies' points of \[Shadow Cloak\] except the target's. The target then gains 20% of all the emptied points of \[Shadow Cloak\] combined. \[Shadow Cloak\] points gained this way do not affect the target's normal gains of \[Shadow Cloak\] points and can exceed the upper limit.

  \[Shadow Cloak\] points gained this way grant 80% Critical DMG/Ultimate Might bonuses as normal.

  \[Shadow Cloak\] points gained this way are removed when this status ends.
- **Bloodtithe**: Whenever allies lose 3000 HP combined, accumulate 1 point of Bloodtithe; HP lost from being attacked accumulates Bloodtithe at only 30% efficiency. Mutually exclusive with \[Lingering Glow\] and \[Pursuit Scope\].
- **Grace of Rubuska I**: Survive a lethal attack and recover (Rubuska's Max HP x30%) HP. Removes upon trigger, unstackable, undispellable.
- **Lingering Glow**: Accumulates \[Lingering Glow\] whenever an enemy is inflicted with \[Burn\] or \[Halo\]. The fewer enemies there are, the more \[Lingering Glow\] is accumulated. Mutually exclusive with \[Bloodtithe\] and \[Pursuit Scope\].
- **Pursuit Scope**: Before casting incantations, if there are at least \[Pursuit Point\] x6, the Pursuit Scope can be activated to enter a \[Full Pursuit\]. Mutually exclusive with \[Lingering Glow\] and \[Bloodtithe\].
- **Burn**: Healing Taken -15% (unstackable). At the end of the round, takes (the holder's ATK x4%) Genesis DMG (stackable up to 30 times, multiple stacks of Burn is regarded as 1 \[Neg Status\], removes 50% of the stacks when triggered).
- **Halo**: Healing Taken -25% (unstackable). At the end of the round, takes (the inflicter's ATK x4%) Genesis DMG (stackable up to 30 times, multiple stacks of Halo are regarded as 1 \[Neg Status\], removes 50% of the stacks when triggered).
- **Pursuit Point**: Up to 15 points can be stored at a time.
- **Full Pursuit**: During this phase, \[Pursuit\] characters can consume \[Pursuit Point\] of their Afflatus to cast their \[Pursuit Incantation\] (up to \[Pursuit Point\] x10 per Full Pursuit).

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Rubuska | 野树莓 | 野樹莓 | ルブシカ | 루부스카 |

## Mechanics in detail

- In version 3.1, Rubuska's Insight 3 healing of all allies after an ally is attacked still triggers while she is under Control.[^1]
- In version 3.1, Shadow Friend is a status with no category, not a Special status, so it does not count toward the two Special statuses [Steps Forward](/psychubes/steps-forward/) checks for; while Rubuska is present, allies who enter later as substitutes also receive it.[^2]
- In version 3.1, when battle starts, percentage Max HP increases apply first and flat Max HP bonuses from allies such as [Semmelweis](/arcanists/semmelweis/) after them, and only then is the cap of Shadow Cloak set at 15% of Rubuska's resulting Max HP: 10000 Max HP becomes 10500 with Insight 2 and 12000 with a 1500 bonus, for a cap of 1800; Max HP gained later in battle, her own Shadow Cloak included, does not change the cap.[^2]
- In version 3.1, Shadow Cloak gained during battle raises only Max HP, not current HP: an ally at 10000/10000 HP who gains 1000 points is at 10000/11000.[^2]
- In version 3.1, Rubuska's Moxie reserve works like those of [Tuesday](/arcanists/tuesday/) and [Melania](/arcanists/melania/) but brings no hidden Force Field, so [One with the Flow](/psychubes/one-with-the-flow/) gives her no extra Moxie through it; with either of them also present, her reserve cap rises to 5 whatever their positions, and it does not add up to 8.[^2]
- In version 3.1, Grace of Rubuska I is a Pos Status given only once, when battle starts, so allies who enter later as substitutes do not get it; it can coexist with other effects that keep an ally from retreating, and [Nautika](/arcanists/nautika/)'s always triggers before it.[^2]
- In version 3.1, the healing of Grace of Rubuska I uses Rubuska's Max HP including temporary bonuses such as Shadow Cloak, and her Healing Done; if she has already retreated, it uses the values she had when she retreated, and it cannot crit.[^2]
- In version 3.1, the Insight 3 healing triggers on being attacked even when the ally dodges the attack, and an enemy attack that hits several allies at once triggers it only once.[^2]
- In version 3.1, Shadow Sentry adds its two healing parts into one heal and counts as one action and one incantation; missing HP is taken first, so the heal is always at its full amount, and the Shadow Cloak it grants is calculated from Rubuska's current HP after the heal.[^2]
- In version 3.1, an effect that prevents crits takes priority over a guaranteed crit: Shadow Sentry cast as an extra action through [Brimley](/arcanists/brimley/) while [Flutterpage](/arcanists/flutterpage/)'s Adieu, Mother Earth is active still does not crit.[^2]
- In version 3.1, a 1-round Shadow Feast ends at the start of the next round later than the round-start effects of [Eternity](/arcanists/eternity/)'s Epiphany 2 and [A Knight](/arcanists/a-knight/)'s Euphoria but earlier than those of [Anjo Nala](/arcanists/anjo-nala/) and [Ezio Auditore](/arcanists/ezio-auditore/), so [Ezio Auditore](/arcanists/ezio-auditore/) never benefits from a 1-round Shadow Feast.[^2]
- In version 3.1, the extra Shadow Cloak from Shadow Feast does not count as the target's own Shadow Cloak: when the target's own Shadow Cloak is not full, it does not trigger the Moxie of Insight 1.[^2]
- In version 3.1, an ally can hold only one Shadow Feast, and the one with the longer duration always replaces the shorter one, even when the shorter one carries more Shadow Cloak.[^2]
- In version 3.1, damage an ally takes as a share of the team's damage counts as taking damage for [The Wandering Improviser](/psychubes/the-wandering-improviser/), so it also adds to the Psychube's Ultimate Might stacks.[^3]
- In version 3.1, the healing of Rubuska's Insight 3 counts neither as an action nor as an incantation.[^2]
- In version 3.1, the Critical DMG and Ultimate Might from Shadow Cloak keep their decimals rather than going up in whole percents: 700 points give 3.5% Critical DMG and 2.33% Ultimate Might.[^2]

[^1]: [【重返未来1999】全队免死+高额回血！安全感满满的强力奶妈！野树梅0塑造评测丨机制详解 体系分析 配队思路 心相选择 共鸣摆放 (Bilibili, 春风满马, 2025-09-19)](https://www.bilibili.com/video/BV1eKWgzaEdC/)
[^2]: [野树莓机制测试 (NGA, 欧米嘉·风焰, 2025-09-19)](https://bbs.nga.cn/read.php?tid=45155007)
[^3]: [欧米嘉·风焰's reply in 野树莓机制测试 (NGA, 2025-09-19)](https://bbs.nga.cn/read.php?pid=840948700)

## Edition differences

- Rubuska's Euphoria is out only on the mainland China service.
