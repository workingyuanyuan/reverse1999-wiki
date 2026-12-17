---
title: "Sentinel"
description: "Sentinel is a 6-star Mineral arcanist who deals Reality DMG based on Max HP and gives allies Dread Bullets."
appliesTo: "Reverse: 1999, global client 112.0.1112 (version 3.9) and mainland China client 113.0.1455 (version 4.1)"
caveat: "Sentinel's Retribution attacks and the Dread Bullets count their damage from 20% of Max HP instead of ATK."
lastVerified: 2026-11-22
aliases:
  - "瑪麗安娜"
  - "玛丽安娜"
  - "センティネル"
  - "센티널"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Sentinel.png"
    url: https://reverse1999.fandom.com/wiki/File:Sentinel.png
  - title: "Image file, uploaded 2025-06-27"
    url: https://static.wikia.nocookie.net/reverse1999/images/9/91/Sentinel.png/revision/latest?cb=20250627014815
sources:
  - title: "re1999-data-global, global client 112.0.1112: character and skill tables"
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
  - title: "Reverse: 1999 Wiki (Fandom), Sentinel, revision 91285"
    url: https://reverse1999.fandom.com/wiki/Sentinel?oldid=91285
  - title: "【重返未来1999】薪血+子弹！体系专拐更有输出实力！玛丽安娜0塑造全面评测丨机制详解 体系分析 配队思路 心相选择 共鸣摆放 (Bilibili, 春风满马, 2025-06-26)"
    url: https://www.bilibili.com/video/BV1uEKdzgEHx/
  - title: "玛丽安娜机制测试 (NGA, 欧米嘉·风焰, 2025-06-28)"
    url: https://bbs.nga.cn/read.php?tid=44480264
---

![Sentinel, full-length art](/art/characters/sentinel.webp)

| Field | Value |
| --- | --- |
| Rarity | 6 stars |
| Afflatus | Mineral |
| Damage | Reality |
| Tags | Support, Bloodtithe, DPS, Bullet |
| Birthday | December 22 |
| Resonance Patterns | [Z-shaped set](/systems/resonance/): Elucidation, Genuinity, Mercy, Equanimity, Equibalance |
| Psychubes recommended in game | [Homecoming Lament](/psychubes/homecoming-lament/), [Outside the City](/psychubes/outside-the-city/) |
| Mainland release | 2025-06-26 |
| Global release | 2025-10-30 |
| Garments | [By Reflections Witnessed](/garments/store/), [Weighing Sin and Justice](/garments/store/) |
| Profile | [Cover, items, stories, garments and voice lines](/arcanists/sentinel/profile/) |

## Stats

| Insight | Level | HP | ATK | Reality DEF | Mental DEF | Critical Technique |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,700 | 246 | 99 | 99 | 327 |
| 0 | 30 | 2,581 | 374 | 150 | 150 | 327 |
| 1 | 40 | 4,326 | 626 | 251 | 251 | 370 |
| 2 | 50 | 6,450 | 933 | 374 | 374 | 413 |
| 3 | 60 | 7,588 | 1,097 | 439 | 439 | 456 |

Each Insight stage adds 13.4% of the level 1 value, rounded down; the rows include it. Psychubes and Resonance add to these base values.

## Incantations

### Expiation

**Rank 1**: 1-target attack. Deals 130% Reality DMG. This attack counts as a \[Retribution\]. After attacking, gains 2 stacks of \[Fresh Wound\]; gains an extra \[Bloodtithe\] +1 if actively used.

**Rank 2**: 1-target attack. Deals 195% Reality DMG. This attack counts as a \[Retribution\]. After attacking, gains 3 stacks of \[Fresh Wound\]; gains an extra \[Bloodtithe\] +1 if actively used.

**Rank 3**: 1-target attack. Deals 325% Reality DMG. This attack counts as a \[Retribution\]. After attacking, gains 5 stacks of \[Fresh Wound\]; gains an extra \[Bloodtithe\] +1 if actively used.

### Night Watch

**Rank 1**: Self channel. Enters the \[Hour of Repentance\] status and gains 6 stacks of \[Dread Bullet\]; additionally gains 2 stacks of \[Locked On\] if not already under \[Hour of Repentance\]. Consumes 1 point of Bloodtithe to grant 6 stacks of \[Dread Bullet\] to the adjacent ally in front.

**Rank 2**: Self channel. Enters the \[Hour of Repentance\] status and gains 9 stacks of \[Dread Bullet\]; additionally gains 2 stacks of \[Locked On\] if not already under \[Hour of Repentance\]. Consumes 1 point of Bloodtithe to grant 9 stacks of \[Dread Bullet\] to the adjacent ally in front.

**Rank 3**: Self channel. Enters the \[Hour of Repentance\] status and gains 15 stacks of \[Dread Bullet\]; additionally gains 2 stacks of \[Locked On\] if not already under \[Hour of Repentance\]. Consumes 1 point of Bloodtithe to grant 15 stacks of \[Dread Bullet\] to the adjacent ally in front.

## Ultimate: Infernal Mercy

Mass attack. Deals 300% Reality DMG to all enemies. This attack counts as a \[Retribution\]; does not take up the allied Incantation Draw Limit.

For every stack of \[Fresh Wound\] owned, \[Retribution\] multiplier +2%.

Removes all stacks of \[Fresh Wound\] from self; each stack of \[Fresh Wound\] removed restores (Missing HP x5%) HP.

## Inheritance

**Insight 1 · Sin Brought to Light**: The team accumulates \[Bloodtithe\] when losing HP.

When an ally has \[Dread Bullet\], they gain Critical Rate +30%.

When an ally triggers \[Dread Bullet\], they gain DMG Bonus +(carrier's Max HP x0.25%), with excess Critical Rate converted into 80% Critical DMG.

**Insight 2 · Sin Brought to Light II**: DMG Dealt +8% when entering battle.

**Insight 3 · Sin Brought to Light III**: When triggering Bullet effect, has a 50% chance to trigger this effect: If below 5 Moxie, gains Moxie +1; gains 1 stack of \[Fresh Wound\] otherwise.

| Insight | Max level | Materials |
| --- | --- | --- |
| 1 | 40 | Sharpodonty 18,000; Page of Mineral Wealth ×6; Shattered Bones ×6; Luminite Ore ×5 |
| 2 | 50 | Sharpodonty 40,000; Scroll of Mineral Wealth ×10; Spell of Fortune ×6; Biting Box ×5 |
| 3 | 60 | Sharpodonty 200,000; Tome of Mineral Wealth ×16; Goldbell Spirit Bottle ×6; Mistilteinn ×3 |

## Portrait

**Portrait 1**: **Sin Brought to Light**: \[Dread Bullet\]'s Critical Rate bonus is increased to 40%; when attacking, DMG Bonus multiplier based on Max HP is increased to 0.3%. The ratio of Bloodtithe points increased from \[Fresh Wound\] is increased to 100%.

**Portrait 2**: **Night Watch**: The number of \[Dread Bullet\] stacks granted to self and the adjacent ally in front is increased to 9/12/18. At the start of the round, the number of \[Locked On\] stacks granted by \[Hour of Repentance\] is increased to 3.

**Portrait 3**: **Expiation**: The Reality DMG dealt is increased to 150/225/375%. \[Retribution\] multiplier granted by \[Hour of Repentance\] is increased to 15%.

**Portrait 4**: **Infernal Mercy**: The Reality DMG dealt is increased to 450%.

**Portrait 5**: **Sin Brought to Light**: \[Dread Bullet\]'s Critical Rate bonus is increased to 60%; when attacking, DMG Bonus multiplier based on Max HP is increased to 0.4%; the "excess Critical Rate to Critical DMG" conversion rate is increased to 100%.

## Statuses

- **Retribution**: Deals DMG based on 20% of the user's Max HP instead of ATK.
- **Fresh Wound**: At the start of the round, loses (own Max HP x1.5% x the number of stacks of this status) HP. Gains 50% increased points of Bloodtithe gained by this HP loss (stackable up to 20 times; the HP loss cannot exceed Current HP).
- **Bloodtithe**: Whenever allies lose 3000 HP combined, accumulate 1 point of Bloodtithe; HP lost from being attacked accumulates Bloodtithe at only 30% efficiency. Mutually exclusive with \[Lingering Glow\] and \[Pursuit Scope\].
- **Hour of Repentance**: At the start of the round, gains 2 stacks of \[Locked On\]. After an enemy takes an action, consumes 1 stack of \[Locked On\] to cast rank 1 \[Expiation\] on them 1 time.

  At the end of the enemy round, consumes all stacks of \[Locked On\]. For every stack consumed, casts rank 1 \[Expiation\] on a random enemy (boss prioritized) 1 time.

  \[Expiation\] cast this way gains \[Retribution\] multiplier +10%.

  This channel status ends when using up \[Dread Bullet\] after attacking.
- **Dread Bullet**: When attacking, deals 75% additional Reality/Mental DMG (based on user's DMG type). This DMG is based on 20% of the user's Max HP instead of ATK. -1 stack after attacking.
- **Locked On**: Consumed to trigger certain effects.
- **Lingering Glow**: Accumulates \[Lingering Glow\] whenever an enemy is inflicted with \[Burn\] or \[Halo\]. The fewer enemies there are, the more \[Lingering Glow\] is accumulated. Mutually exclusive with \[Bloodtithe\] and \[Pursuit Scope\].
- **Pursuit Scope**: Before casting incantations, if there are at least \[Pursuit Point\] x6, the Pursuit Scope can be activated to enter a \[Full Pursuit\]. Mutually exclusive with \[Lingering Glow\] and \[Bloodtithe\].
- **Expiation**: 1-target attack. Deals 130% Reality DMG. This attack counts as a \[Retribution\]. After attacking, gains 2 stacks of \[Fresh Wound\]; gains an extra \[Bloodtithe\] +1 if actively used.
- **Burn**: Healing Taken -15% (unstackable). At the end of the round, takes (the holder's ATK x4%) Genesis DMG (stackable up to 30 times, multiple stacks of Burn is regarded as 1 \[Neg Status\], removes 50% of the stacks when triggered).
- **Halo**: Healing Taken -25% (unstackable). At the end of the round, takes (the inflicter's ATK x4%) Genesis DMG (stackable up to 30 times, multiple stacks of Halo are regarded as 1 \[Neg Status\], removes 50% of the stacks when triggered).
- **Pursuit Point**: Up to 15 points can be stored at a time.
- **Full Pursuit**: During this phase, \[Pursuit\] characters can consume \[Pursuit Point\] of their Afflatus to cast their \[Pursuit Incantation\] (up to \[Pursuit Point\] x10 per Full Pursuit).

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Sentinel | 玛丽安娜 | 瑪麗安娜 | センティネル | 센티널 |

## Mechanics in detail

- In version 3.0, Dread Bullet stacks have no upper limit.[^1]
- In version 3.0, the damage a Dread Bullet adds is shown in gold numbers, set apart from the holder's own damage.[^1]
- In version 3.0, the damage a Dread Bullet adds is Added Damage, as is the damage [Flutterpage](/arcanists/flutterpage/) adds, and the two stack on the same attack.[^1]
- In version 3.0, against an enemy whose damage taken is fixed at 1, one attack by an arcanist holding a Dread Bullet takes 1 more HP off it.[^1]
- In version 3.0, when a mass attack triggers a Dread Bullet, the added damage hits every enemy that the attack hits.[^1]
- In version 3.0, the damage of a Dread Bullet is computed from the stats of the arcanist whose attack triggers it, buffs included, and it benefits from every buff the holder gains when attacking.[^1]
- In version 3.0, every Riposte by [J](/arcanists/j/) triggers a Dread Bullet he holds.[^1]
- In version 3.0, Dread Bullet is a bullet status classed as a Pos Status, and [Lopera](/arcanists/lopera/)'s Crucible Arsenal can keep the last Dread Bullet from being used up.[^2]
- In version 3.0, the DMG Bonus of Insight 1 follows the holder's exact Max HP rather than steps: at Portrait 0, a holder with 10,000 Max HP gains 25%, and one with 30,000 gains 75%.[^2]
- In version 3.0, the conversion of excess Critical Rate into Critical DMG from Insight 1 does not add to other such conversions, that of [Lopera](/arcanists/lopera/)'s Crucible Arsenal included: when several are active only the highest applies, to both the attack and the Dread Bullet's added damage.[^2]
- In version 3.0, the Critical Rate +30% of Insight 1 is an effect held for as long as a Dread Bullet is carried, not one applied on attack, so it counts toward [Flutterpage](/arcanists/flutterpage/)'s Adieu, Mother Earth.[^2]
- In version 3.0, the added damage of a Dread Bullet takes the Afflatus advantage of the attacking arcanist, and it rolls its critical hit apart from the added damage of [Flutterpage](/arcanists/flutterpage/) or [Nautika](/arcanists/nautika/): when all of them crit or none does, the numbers show merged, otherwise they show apart.[^2]
- In version 3.0, [Nautika](/arcanists/nautika/)'s Ultimate and the attack card of her second incantation do not trigger a Dread Bullet's added damage, but they still use up a Dread Bullet and trigger the effects of Insight 1.[^2]
- In version 3.0, only Dread Bullets trigger Insight 3, although its text names any bullet, so holding several kinds of bullet does not trigger it more than once.[^2]
- In version 3.0, while Sentinel has Fresh Wound, HP lost to attacks counts toward Bloodtithe at 1.5 times its amount instead of 30%, so 2,000 damage from attacks already gives 1 Bloodtithe.[^2]
- In version 3.0, Expiation grants Fresh Wound after the attack, so it does so whether it is cast or triggered, and its after-attack effects apply even when the attack is dodged.[^2]
- In version 3.0, while Sentinel has Locked On, every Expiation uses 30% of her Max HP in place of ATK, whether cast from the hand, as a riposte or as a follow-up attack, although the text gives the extra 10% only to Expiations triggered by Hour of Repentance.[^2]
- In version 3.0, when the channel of Hour of Repentance ends because Sentinel's Dread Bullets run out, any Locked On she still holds stays; her next Night Watch adds 2 more stacks to it, and all are used up in that round.[^2]
- In version 3.0, an Expiation that Locked On triggers after an enemy acts is a riposte among Extra Actions and benefits from the Euphoria of [Ms. NewBabel](/arcanists/ms-newbabel/), while one triggered at the end of the enemy round is a follow-up attack among Extra Actions and does not.[^2]
- In version 3.0, Infernal Mercy heals for each Fresh Wound stack in turn, each time 5% of the HP lost at that moment, so with half her HP lost, 20 stacks bring Sentinel back to 82% rather than to full HP.[^2]
- In version 3.0, Insight 3 gives Moxie or Fresh Wound strictly by whether Moxie is below 5, whatever the Moxie cap: with the cap and the Ultimate's cost lowered to 4 in the roguelike mode it still gives Moxie at 4 Moxie, and with a cap of 7 it gives Fresh Wound at 5 Moxie.[^2]

[^1]: [【重返未来1999】薪血+子弹！体系专拐更有输出实力！玛丽安娜0塑造全面评测丨机制详解 体系分析 配队思路 心相选择 共鸣摆放 (Bilibili, 春风满马, 2025-06-26)](https://www.bilibili.com/video/BV1uEKdzgEHx/)
[^2]: [玛丽安娜机制测试 (NGA, 欧米嘉·风焰, 2025-06-28)](https://bbs.nga.cn/read.php?tid=44480264)
