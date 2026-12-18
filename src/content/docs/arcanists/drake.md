---
title: "Drake"
description: "Drake is a 6-star Beast Lingering Glow arcanist who deals Mental DMG with Burn."
appliesTo: "Reverse: 1999, global client 112.0.1112 (version 3.9) and mainland China client 113.0.1455 (version 4.1)"
caveat: "Drake's Ultimate is a channel: Inner Flame Unleashed is cast only in Rebellious Act, which starts the round after Rebelliousness reaches 100."
lastVerified: 2026-11-22
aliases:
  - "德雷克"
  - "ドレーク"
  - "드레이크"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Drake.png"
    url: https://reverse1999.fandom.com/wiki/File:Drake.png
  - title: "Image file, uploaded 2026-10-17"
    url: https://static.wikia.nocookie.net/reverse1999/images/d/da/Drake.png/revision/latest?cb=20261017235736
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
  - title: "Reverse: 1999 Wiki (Fandom), Drake, revision 113914"
    url: https://reverse1999.fandom.com/wiki/Drake?oldid=113914
  - title: "【重返未来1999】助力余辉再度登顶！德雷克0塑造评测 | 技能讲解 配队实战 心相共鸣 玩法要点 (Bilibili, 春风满马, 2026-10-15)"
    url: https://www.bilibili.com/video/BV117JC6EEAr/
  - title: "德雷克机制测试 (NGA, 欧米嘉·风焰, 2026-10-15)"
    url: https://bbs.nga.cn/read.php?tid=47722642
---

![Drake, full-length art](/art/characters/drake.webp)

| Field | Value |
| --- | --- |
| Rarity | 6 stars |
| Afflatus | Beast |
| Damage | Mental |
| Tags | Support, Lingering Glow, DPS, Channel |
| Birthday | April 18 |
| Resonance Patterns | [Z-shaped set](/systems/resonance/): Elucidation, Genuinity, Mercy, Equanimity, Equibalance |
| Psychubes recommended in game | [To Choose Against Fate](/psychubes/to-choose-against-fate/) |
| Mainland release | 2026-10-16 |
| Global release | 2027-01-07 |
| Profile | [Cover, items, stories, garments and voice lines](/arcanists/drake/profile/) |

## Stats

| Insight | Level | HP | ATK | Reality DEF | Mental DEF | Critical Technique |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,552 | 271 | 123 | 123 | 327 |
| 0 | 30 | 2,356 | 411 | 187 | 187 | 327 |
| 1 | 40 | 3,949 | 689 | 313 | 313 | 370 |
| 2 | 50 | 5,889 | 1,028 | 467 | 467 | 413 |
| 3 | 60 | 6,927 | 1,209 | 549 | 549 | 456 |

Each Insight stage adds 13.4% of the level 1 value, rounded down; the rows include it. Psychubes and Resonance add to these base values.

## Incantations

### Flash Fire

**Rank 1**: 1-target attack. Deals 200% Mental DMG. Inflicts \[Adder's Fire\] for 3 rounds and 8 stacks of \[Burn\] on the target hit.

**Rank 2**: 1-target attack. Deals 300% Mental DMG. Inflicts \[Adder's Fire\] for 3 rounds and 10 stacks of \[Burn\] on the target hit.

**Rank 3**: 1-target attack. Deals 500% Mental DMG. Inflicts \[Adder's Fire\] for 3 rounds and 12 stacks of \[Burn\] on the target hit.

### The Sole Pursuit

**Rank 1**: Mass buff. Grants \[True Will\] to all allies for 2 rounds. Gains 12 stacks of \[Burn\].

**Rank 2**: Mass buff. Grants \[True Will\] to all allies for 2 rounds. Gains 14 stacks of \[Burn\].

**Rank 3**: Mass buff. Grants \[True Will\] to all allies for 2 rounds. Gains 16 stacks of \[Burn\].

## Ultimate: Between Will and Destiny

Self channel. Enters the \[Rebellious Heart\] status. Gains Rebelliousness +20.

## Inheritance

**Insight 0 · Precognition**: Accumulates \[Lingering Glow\] whenever an enemy is inflicted with \[Burn\] or \[Halo\].

At the end of the round, gains a number of \[Burn\] stacks equal to the \[Burn\] stacks removed from the enemy with the highest \[Burn\] stacks when resolved. Drake is immune to \[Burn\] DMG, and his \[Burn\] stacks are not removed when resolved and cannot be dispelled as a \[Neg Status\].

If in the \[Rebellious Act\] status at the start of the round, for each stack of \[Burn\] on Drake, accumulates 4 points of \[Lingering Glow\], then removes all \[Burn\] stacks from Drake.

**Insight 1 · Flaming Adder**: At the end of the round, if in the \[Rebellious Heart\] status, gains Rebelliousness +20; if in the \[Rebellious Act\] status, casts \[Inner Flame Unleashed\] 1 time instead.

When a \[Lingering Glow\] ally actively takes an action, if in the \[Rebellious Heart\] status, gains Rebelliousness +15; otherwise, gains Moxie +1 instead.

**Insight 2 · Flaming Adder II**: DMG Dealt +8% when entering battle.

**Insight 3 · Flaming Adder III**: When entering battle, if at least 3 \[Lingering Glow\] allies are present, Drake's Ultimate does not consume AP.

Drake's \[Burn\] stack limit increases by 5.

After a \[Lingering Glow\] ally breaks an enemy's Afflatus Guard, accumulates 100 points of \[Lingering Glow\] (up to 1 time per round).

| Insight | Max level | Materials |
| --- | --- | --- |
| 1 | 40 | Sharpodonty 18,000; Page of Beastly Thirst ×6; Spell of Banishing ×6; Sharp Needle ×5 |
| 2 | 50 | Sharpodonty 40,000; Scroll of Beastly Thirst ×10; Liquefied Terror ×5; Jeweled Egg ×6 |
| 3 | 60 | Sharpodonty 200,000; Tome of Beastly Thirst ×16; Glowing Mothwing ×6; Serpent Scepter ×3 |

## Portrait

**Portrait 1**: **Between Will and Destiny**: While in \[Rebellious Act\], Max \[Lingering Glow\] now increases by 450 and Drake now casts \[Inner Flame Unleashed\] for every 150 points of \[Lingering Glow\] accumulated. **Precognition**: Drake's \[Burn\] stack limit now increases by 30. After a \[Lingering Glow\] ally breaks an enemy's Afflatus Guard, now accumulates 185 points of \[Lingering Glow\].

**Portrait 2**: **The Sole Pursuit**: \[True Will\] now grants Critical DMG +60%, DMG Bonus +(Drake's DMG Bonus x160%), up to 90%.

**Portrait 3**: **Flash Fire**: \[Adder's Fire\] now decreases DMG Taken Reduction by 25%, inflicts 2 stacks of \[Burn\] when the holder is attacked, and increases the holder's \[Burn\] stack limit by 20.

**Portrait 4**: **Flash Fire** now deals 240/360/600% Mental DMG at rank 1/2/3. **Between Will and Destiny**: \[Inner Flame Unleashed\] now deals 1000% Mental DMG and gains Incantation Might +1.2% for each stack of \[Burn\] on the target.

**Portrait 5**: **Between Will and Destiny**: While in \[Rebellious Act\], Max \[Lingering Glow\] now increases by 750. At the start of the round, if Drake is in \[Rebellious Act\], now accumulates 6 points of \[Lingering Glow\] for each stack of \[Burn\] on Drake. After a \[Lingering Glow\] ally breaks an enemy's Afflatus Guard, now accumulates 325 points of \[Lingering Glow\]. \[Inner Flame Unleashed\] now deals an additional 35% Mental DMG for every 10 points of \[Lingering Glow\].

## Statuses

- **Adder's Fire**: DMG Taken Reduction -20%. When being attacked, the attack additionally inflicts 1 stack of \[Burn\]. \[Burn\] stack limit +15. Only 1 instance of \[Adder's Fire\] can exist at a time.
- **Burn**: Healing Taken -15% (unstackable). At the end of the round, takes (the holder's ATK x4%) Genesis DMG (stackable up to 30 times, multiple stacks of Burn is regarded as 1 \[Neg Status\], removes 50% of the stacks when triggered).
- **True Will**: Critical DMG +48%, DMG Bonus +(Drake's DMG Bonus x140%), up to 78% (reapplying this status extends its duration).
- **Rebellious Heart**: Cannot gain Moxie while channeling. Starts with 0 Rebelliousness.

  When the Rebelliousness bar reaches 100, at the start of the next round, enters \[Rebellious Act\] for 1 round and dispels all \[Control\] effects from Drake.
- **Lingering Glow**: Accumulates \[Lingering Glow\] whenever an enemy is inflicted with \[Burn\] or \[Halo\]. The fewer enemies there are, the more \[Lingering Glow\] is accumulated. Mutually exclusive with \[Bloodtithe\] and \[Pursuit Scope\].
- **Halo**: Healing Taken -25% (unstackable). At the end of the round, takes (the inflicter's ATK x4%) Genesis DMG (stackable up to 30 times, multiple stacks of Halo are regarded as 1 \[Neg Status\], removes 50% of the stacks when triggered).
- **Rebellious Act**: Immune to \[Control\] effects. Max \[Lingering Glow\] +250. For every 200 points of \[Lingering Glow\] accumulated, after an allied action, Drake casts \[Inner Flame Unleashed\] 1 time. Cannot gain \[Rebellious Heart\] in this channel status.
- **Inner Flame Unleashed**: Mass attack. Deals 600% Mental DMG to all enemies. For each stack of \[Burn\] on the target, this attack gains Incantation Might +1%; for every 10 points of \[Lingering Glow\], this attack deals an additional 20% Mental DMG. When hitting a target afflicted with \[Adder's Fire\], inflicts 3 stacks of \[Burn\] on the target and Drake.
- **Control**: Statuses that limit characters' actions: Daze, Petrify, Nightmare, Freeze, Disarm, Silence, Seal.
- **Bloodtithe**: Whenever allies lose 3000 HP combined, accumulate 1 point of Bloodtithe; HP lost from being attacked accumulates Bloodtithe at only 30% efficiency. Mutually exclusive with \[Lingering Glow\] and \[Pursuit Scope\].
- **Pursuit Scope**: Before casting incantations, if there are at least \[Pursuit Point\] x6, the Pursuit Scope can be activated to enter a \[Full Pursuit\]. Mutually exclusive with \[Lingering Glow\] and \[Bloodtithe\].
- **Pursuit Point**: Up to 15 points can be stored at a time.
- **Full Pursuit**: During this phase, \[Pursuit\] characters can consume \[Pursuit Point\] of their Afflatus to cast their \[Pursuit Incantation\] (up to \[Pursuit Point\] x10 per Full Pursuit).

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Drake | 德雷克 | 德雷克 | ドレーク | 드레이크 |

## Mechanics in detail

- In version 4.0, since only one Adder's Fire can exist at a time, the Lingering Glow from the Burn it adds falls as the number of enemies grows, while the number of enemies reduces neither the 100 Lingering Glow of Insight 3 for breaking Afflatus Guard, which goes straight into the counter, nor the 4 per Burn converted at the start of a round under Rebellious Act.[^1]
- In version 4.0, the True Will that The Sole Pursuit grants takes its value from [Drake](/arcanists/drake/)'s own stats at the moment he casts the card; it does not update in real time or periodically as his stats change, and casting the card again only adds to its duration without updating the value.[^1]
- In version 4.0, [Drake](/arcanists/drake/)'s own cards count as a Lingering Glow arcanist's active actions for his Insight 1 passive: casting his Ultimate gives him 35 Rebelliousness (20 from the Ultimate, 15 from the passive), and each incantation he casts outside Rebellious Heart gives him 2 Moxie in total.[^1]
- In version 4.0, when several enemies tie for the most Burn, [Drake](/arcanists/drake/) gains only the Burn that one of them loses at the end of the round: with two enemies at 6 Burn each, he gains 3.[^2]
- In version 4.0, under Immunity [Drake](/arcanists/drake/)'s Precognition cannot give him Burn when he has none, as with [J](/arcanists/j/), but keeps adding stacks once he has some, whereas The Sole Pursuit gives him no Burn under Immunity whether he has Burn or not.[^2]
- In version 4.0, the Lingering Glow converted from Burn at the start of a round under Rebellious Act is gained directly, without an action, and is multiplied by [Marsha](/arcanists/marsha/)'s 1.08 coefficient, so 140 at Portrait 0 becomes 151.2.[^2]
- In version 4.0, the switch from Rebellious Heart to Rebellious Act at the start of a round counts as an Ultimate action, and Inner Flame Unleashed is checked after it, before the Lingering Glow converted from Burn is gained: at 250 Lingering Glow he follows up once and then gains 150 to reach 400, which brings no follow-up until another action.[^2]
- In version 4.0, when [Recoleta](/arcanists/recoleta/)'s special card triggers [Drake](/arcanists/drake/)'s Ultimate, it is not his active action, so he gets only the 20 Rebelliousness of the Ultimate.[^2]
- In version 4.0, the Burn that Adder's Fire adds when its target is attacked is applied after the attack resolves, so a follow-up attack of [Beryl](/arcanists/beryl/) or [Drake](/arcanists/drake/) gains nothing from it in that hit, and it is added whenever the target is attacked, even when the attack is dodged; likewise the 4 Burn in all that an Inner Flame Unleashed hitting an Adder's Fire target adds, its own 3 and the 1 of Adder's Fire, come after that hit.[^2]
- In version 4.0, recasting Flash Fire first removes the current Adder's Fire, which lowers both the Burn cap and the current Burn, and then applies the new one, which restores the cap: a target at 70 Burn drops to 55 and keeps 55 once the cap is back at 70.[^2]
- In version 4.0, the 16% DMG Bonus of [To Choose Against Fate](/psychubes/to-choose-against-fate/) is a lasting buff from entering battle and counts toward the DMG Bonus that True Will takes from [Drake](/arcanists/drake/), while the 16% of [Shadows in the Subconscious](/psychubes/shadows-in-the-subconscious/) is gained only at the moment of attacking and does not.[^2]
- In version 4.0, the Lingering Glow cap rises from 750 to 1000 in a round under Rebellious Act, and at the start of the next round the cap first returns to 750, then the Lingering Glow buffs are settled, then it decays: 1000 at the end of the round gives 37.5% Critical Rate, not 50%, and decays to 375.[^2]
- In version 4.0, when [Drake](/arcanists/drake/) and [Beryl](/arcanists/beryl/) are in one team, the one placed earlier follows up first, each uses up all its current follow-ups before the other takes its turn, and then the first is checked again for new ones, so with [Beryl](/arcanists/beryl/) first a chain can run AAAABBAB, A being [Beryl](/arcanists/beryl/) and B [Drake](/arcanists/drake/).[^2]
- In version 4.0, the extra damage that Inner Flame Unleashed gains from Lingering Glow rises only in steps of 10, so at 25 Lingering Glow its multiplier is 640%, not 645%.[^2]
- In version 4.0, whether Insight 3 lets [Drake](/arcanists/drake/)'s Ultimate cost no AP is checked only on entering battle, so losing Lingering Glow arcanists later does not take the effect away.[^2]

[^1]: [【重返未来1999】助力余辉再度登顶！德雷克0塑造评测 | 技能讲解 配队实战 心相共鸣 玩法要点 (Bilibili, 春风满马, 2026-10-15)](https://www.bilibili.com/video/BV117JC6EEAr/)
[^2]: [德雷克机制测试 (NGA, 欧米嘉·风焰, 2026-10-15)](https://bbs.nga.cn/read.php?tid=47722642)
