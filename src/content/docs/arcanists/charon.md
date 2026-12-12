---
title: "Charon"
description: "Charon is a 6-star Spirit arcanist who deals Mental DMG through a channel and raises the team's crits."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "In his Ultimate's channel the first Day of Remorse costs no Shock Wave, each later one costs 50 stacks more, and the channel ends when he runs short."
lastVerified: 2026-11-22
aliases:
  - "卡戎"
  - "カローン"
  - "카론"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Charon.png"
    url: https://reverse1999.fandom.com/wiki/File:Charon.png
  - title: "Image file, uploaded 2025-06-27"
    url: https://static.wikia.nocookie.net/reverse1999/images/e/e2/Charon.png/revision/latest?cb=20250627013806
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
  - title: "Reverse: 1999 Wiki (Fandom), Charon, revision 84968"
    url: https://reverse1999.fandom.com/wiki/Charon?oldid=84968
  - title: "【重返未来1999】超级快充上线！电能专辅降临！卡戎0塑造全面评测丨机制详解 体系分析 配队思路 心相选择 共鸣摆放 (Bilibili, 春风满马, 2025-07-17)"
    url: https://www.bilibili.com/video/BV15AgcziEnV/
  - title: "卡戎机制测试 (NGA, 欧米嘉·风焰, 2025-07-17)"
    url: https://bbs.nga.cn/read.php?tid=44628301
---

![Charon, full-length art](/art/characters/charon.webp)

| Field | Value |
| --- | --- |
| Rarity | 6 stars |
| Afflatus | Spirit |
| Damage | Mental |
| Tags | Support, Dynamo, DPS, Channel, Array |
| Birthday | June 27 |
| Resonance Patterns | [U-shaped set](/systems/resonance/): Hyper, Overindulgence, Quiescence, Prudentiality, Equanimity |
| Psychubes recommended in game | [Buds Yet to Bloom](/psychubes/buds-yet-to-bloom/), [Transcendent Love](/psychubes/transcendent-love/), [On the Hand of Time](/psychubes/on-the-hand-of-time/) |
| Mainland release | 2025-07-17 |
| Global release | 2025-11-20 |
| Garments | [Gift of the Dead](/garments/store/) |
| Profile | [Cover, items, stories, garments and voice lines](/arcanists/charon/profile/) |

## Stats

| Insight | Level | HP | ATK | Reality DEF | Mental DEF | Critical Technique |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,331 | 251 | 111 | 111 | 491 |
| 0 | 30 | 2,020 | 381 | 168 | 168 | 491 |
| 1 | 40 | 3,386 | 639 | 281 | 281 | 556 |
| 2 | 50 | 5,049 | 952 | 419 | 419 | 621 |
| 3 | 60 | 5,939 | 1,120 | 492 | 492 | 686 |

Each Insight stage adds 13.4% of the level 1 value, rounded down; the rows include it. Psychubes and Resonance add to these base values.

## Incantations

### From the Void

**Rank 1**: Mass attack. Deals 200% Mental DMG to all enemies. Gains 20 stacks of \[Shock Wave\]. Inflicts \[Fear of Death\] on the targets hit for 2 rounds.

**Rank 2**: Mass attack. Deals 300% Mental DMG to all enemies. Gains 30 stacks of \[Shock Wave\]. Inflicts \[Fear of Death\] on the targets hit for 2 rounds.

**Rank 3**: Mass attack. Deals 500% Mental DMG to all enemies. Gains 50 stacks of \[Shock Wave\]. Inflicts \[Fear of Death\] on the targets hit for 2 rounds.

### Advice from the Dead

**Rank 1**: Mass buff. Gains 20 stacks of \[Shock Wave\]. All allies gain \[Peaceful Soul\] for 2 rounds.

**Rank 2**: Mass buff. Gains 30 stacks of \[Shock Wave\]. All allies gain \[Peaceful Soul\] for 2 rounds.

**Rank 3**: Mass buff. Gains 50 stacks of \[Shock Wave\]. All allies gain \[Peaceful Soul\] for 2 rounds.

## Ultimate: New Blooms of Life

Self channel. Gains Moxie +1. Removes all \[From the Void\] and \[Advice from the Dead\] incantations from the Spelldock; for each incantation removed, based on its rank, gains 20/30/50 stacks of \[Shock Wave\].

Enters \[Shadow of the Past\] status. When cast under \[Shadow of the Past\] status, resets \[Shock Wave\] consumption count.

## Inheritance

**Insight 1 · Spasming Brainwave**: At the start of the round, if not under a \[Pulsing Field\] of any level, deploys \[Pulsing Field Lv.1\].

Gains \[Amplified Surge\].

At the end of the round, transfers up to 20 stacks of \[Dynamo\] into the \[Pulsing Field\].

For every excess stack of \[Dynamo\] over \[Pulsing Field Lv.3\], gains 1 stack of \[Shock Wave\]. For every excess Moxie owned by the team, gains 20 stacks of \[Shock Wave\] (mutually exclusive with stored Moxie). Whenever an enemy/ally retreats, gains 20/40 stacks of \[Shock Wave\].

For every 40 stacks of \[Shock Wave\] gained, gains 1 stack of \[Consternation\] for 4 rounds.

**Insight 2 · Spasming Brainwave II**: ATK +5% when entering battle.

**Insight 3 · Spasming Brainwave III**: Inflicts \[Fear of Death\] for 2 rounds on enemies whenever they enter battle.

When entering battle, gains 20 stacks of \[Dynamo\] and 50 stacks of \[Shock Wave\].

Gains Moxie +2. For every other Spirit or Intellect ally present, gains an extra Moxie +1 (triggers up to 2 times).

| Insight | Max level | Materials |
| --- | --- | --- |
| 1 | 40 | Sharpodonty 18,000; Page of Plantal Vimen ×3; Page of Beastly Thirst ×3; Magnesia Crystal ×6; Rough Silver Ingot ×5 |
| 2 | 50 | Sharpodonty 40,000; Scroll of Plantal Vimen ×5; Scroll of Beastly Thirst ×5; Fox Tail ×5; Goose Neck ×5 |
| 3 | 60 | Sharpodonty 200,000; Tome of Plantal Vimen ×8; Tome of Beastly Thirst ×8; Emerald Slate ×6; Serpent Scepter ×3 |

## Portrait

**Portrait 1**: **Advice from the Dead**: \[Peaceful Soul\]'s extra Critical Rate bonus gained from every stack of \[Consternation\] is increased to 7.5% (up to 30%); the "excess Critical Rate to Critical DMG" conversion rate is increased to 100% when Charon has 4 or more stacks of \[Consternation\].

**Portrait 2**: **Spasming Brainwave**: When entering battle, the stacks of \[Dynamo\] gained are increased to 30, the stacks of \[Shock Wave\] gained are increased to 90, and Moxie gained is increased to 3.

**Portrait 3**: **New Blooms of Life**: \[Day of Remorse\] now deals 400% Mental DMG and benefits from Ultimate Might at a 70% rate.

**Portrait 4**: **From the Void**: When an enemy has \[Fear of Death\], for every stack of \[Consternation\] on Charon, that enemy's Critical DEF reduction is increased to 7.5% (up to 30%); when Charon has 4 or more stacks of \[Consternation\], that enemy's DMG Taken bonus is increased to 40%.

**Portrait 5**: **New Blooms of Life**: For every stack of \[Consternation\] owned, \[Day of Remorse\] now deals an extra 100% Mental DMG and benefits from Ultimate Might at a +12% rate.

## Statuses

- **Shock Wave**: Consumed to trigger some of Charon's incantations. Stackable.
- **Fear of Death**: After being attacked, if the current HP is below 20% of Max HP (current HP ≤ Charon's ATK x4000%) when Fear of Death is inflicted, takes significant \[Static Genesis DMG\].

  Critical DEF -20%. When being attacked, for every stack of \[Consternation\] Charon has, gets an extra Critical DEF -5% (up to -20%). Gets DMG Taken +30% if Charon has 4 or more stacks of \[Consternation\].
- **Peaceful Soul**: Critical Rate +30%. When attacking, for every 1 stack of \[Consternation\] Charon has, gains an extra Critical Rate +5% (up to +20%). 80% excess Critical Rate is converted into Critical DMG if Charon has 4 or more stacks of \[Consternation\].
- **From the Void**: Mass attack. Deals 200% Mental DMG to all enemies. Gains 20 stacks of \[Shock Wave\]. Inflicts \[Fear of Death\] on the targets hit for 2 rounds.
- **Advice from the Dead**: Mass buff. Gains 20 stacks of \[Shock Wave\]. All allies gain \[Peaceful Soul\] for 2 rounds.
- **Shadow of the Past**: At the end of the round, triggers \[Day of Remorse\] at no cost of \[Shock Wave\] stacks. Each trigger increases the next trigger's consumption of \[Shock Wave\] by 50 stacks. When running short of \[Shock Wave\], the channel status ends.
- **Pulsing Field**: At the start of the round, Pulsing Field upgrades based on the \[Dynamo\] transferred into it. At 50+, upgrades into \[Pulsing Field Lv.2\]. At 120+, upgrades into \[Pulsing Field Lv.3\]. When Pulsing Field disappears, all \[Dynamo\] transferred into it are also cleared.
- **Pulsing Field Lv.1**: All allies gain DMG Bonus +15% for 3 rounds.
- **Amplified Surge**: \[Pulsing Field Lv.1\] is directly upgraded to \[Pulsing Field Lv.3\]. Gain 40 Dynamo to upgrade \[Pulsing Field Lv.1\].

  After activating \[Pulsing Field Lv.3\], grant \[Simplified Ritual\] to self and the adjacent character in front.

  After activating \[Pulsing Field Lv.3\], Penetration Rate +50%.
- **Dynamo**: A product of technology used for meticulous machinery (up to 30 stacks, undispellable).
- **Pulsing Field Lv.3**: All allies gain Ultimate Might +35%, Incantation Might +25%, and DMG Bonus +15% for 2 rounds.
- **Consternation**: Penetration Rate +5% (stackable up to 10 times, each stack timed independently).
- **Day of Remorse**: Mass attack. Deals 150% Mental DMG to all enemies. This attack benefits from Ultimate Might at a 60% rate. For every stack of \[Consternation\] owned, deals an extra 50% Mental DMG and benefits from Ultimate Might at a +10% rate.

  For every 5 stacks of \[Shock Wave\] owned, gains 1 stack of \[Dynamo\].

  Increases the duration of \[Fear of Death\] on enemies and \[Peaceful Soul\] on allies by 1 round. Gains Moxie +1.
- **Static Genesis DMG**: This type of Genesis DMG is not affected by relevant stat bonuses.
- **Pulsing Field Lv.2**: All allies gain Incantation Might +25% and DMG Bonus +15% for 3 rounds.
- **Simplified Ritual**: When casting an Ultimate, no AP is consumed. Removed after actively casting an Ultimate.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Charon | 卡戎 | 卡戎 | カローン | 카론 |

## Mechanics in detail

- In version 3.0, the Static Genesis DMG of Fear of Death depends on the enemy's remaining HP: 9,999 when it is below 10,000, 99,999 when it is above 10,000 and below 100,000, and 999,999 when it is above 100,000 and below 1,000,000; effects that raise or lower Genesis DMG do not change it.[^1]
- In version 3.0, each HP bar of a Mane's Bulletin boss holds 100,000 HP, so the 20% line of Fear of Death lies at 20,000 HP; the part of the Static Genesis DMG beyond what is left of the bar carries on into the boss's further shared HP bars.[^1]
- In version 3.0, Pulsing Field is an Array, and when several arcanists in the team can deploy it, the frontmost one does.[^2]
- In version 3.0, Insight 1 transfers Dynamo at the end of the allies' round and only from the Dynamo Charon holds; while Charon channels the Ultimate, Day of Remorse first gives Dynamo, counted from the Shock Wave left after that round's cost (90 stacks less 50 leaves 40, which gives 8 Dynamo), and that Dynamo is then transferred at once.[^2]
- In version 3.0, at the end of the round, whatever the positions, [Ulrich](/arcanists/ulrich/) gains his Decryption Key before Charon transfers Dynamo, and [Ezra](/arcanists/ezra/) transfers Dynamo before [Ulrich](/arcanists/ulrich/) gains his Decryption Key.[^2]
- In version 3.0, Shock Wave from excess Dynamo counts only once the field is already Pulsing Field Lv.3: Dynamo transferred beyond 90 while it is still Lv.1 gives none, nor does Dynamo that overflows an arcanist's own stacks rather than the field.[^2]
- In version 3.0, stored Moxie always takes excess Moxie first, whatever the positions, so an ally gives Charon Shock Wave only once both their Moxie and their store are full; but an ally at 4 Moxie with 5 stored who acts 3 times still gives 60 stacks, as if 3 Moxie overflowed instead of 2.[^2]
- In version 3.0, Consternation is a Pos Status that can be dispelled, and at its cap of 10 stacks a new stack replaces one with fewer rounds left.[^2]
- In version 3.0, Fear of Death checks the target's HP after each attack, whatever it was before the attack, and added damage is not a separate attack, so it does not trigger a second Static Genesis DMG.[^2]
- In version 3.0, the Static Genesis DMG of Fear of Death counts toward the damage that [Kakania](/arcanists/kakania/) records.[^2]
- In version 3.0, a target whose HP is below the Fear of Death line but which holds a large Shield takes the Static Genesis DMG again on every attack, and the amount is still set by its HP and Charon's ATK, not by its Shield.[^2]
- In version 3.0, Charon's Ultimate destroys only the cards still in the hand, not those already placed in the round's casting queue, and the destroyed cards give their Shock Wave without their own effects.[^2]
- In version 3.0, at the end of each round the channel of Shadow of the Past checks Shock Wave before Day of Remorse attacks: if the stacks fall short, the channel ends without the attack and the stacks are kept; like other channels, it also ends early when a Control effect stops Charon from acting.[^2]
- In version 3.0, Day of Remorse is a follow-up attack that benefits from Incantation Might as well as from its share of Ultimate Might, and the two Mights belong to the same multiplier, so they add together.[^2]

[^1]: [【重返未来1999】超级快充上线！电能专辅降临！卡戎0塑造全面评测丨机制详解 体系分析 配队思路 心相选择 共鸣摆放 (Bilibili, 春风满马, 2025-07-17)](https://www.bilibili.com/video/BV15AgcziEnV/)
[^2]: [卡戎机制测试 (NGA, 欧米嘉·风焰, 2025-07-17)](https://bbs.nga.cn/read.php?tid=44628301)
