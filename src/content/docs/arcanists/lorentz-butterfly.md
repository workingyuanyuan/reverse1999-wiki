---
title: "Lorentz Butterfly"
description: "Lorentz Butterfly is a 6-star Intellect arcanist who deals Mental DMG and supports Lingering Glow teams."
appliesTo: "Reverse: 1999, global client 112.0.1112 (version 4.0) and mainland China client 113.0.1455 (version 4.2)"
caveat: "Her team bonus to DMG Bonus and Incantation Might grows with the number of Lingering Glow allies (1, 2 or 3) and counts at most 600 Lingering Glow."
lastVerified: 2026-11-22
aliases:
  - "洛倫茲蝴蝶"
  - "洛伦兹蝴蝶"
  - "ローレンツバタフライ"
  - "로렌츠 버터플라이"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Lorentz Butterfly.png"
    url: https://reverse1999.fandom.com/wiki/File:Lorentz_Butterfly.png
  - title: "Image file, uploaded 2026-03-25"
    url: https://static.wikia.nocookie.net/reverse1999/images/5/51/Lorentz_Butterfly.png/revision/latest?cb=20260325210807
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
  - title: "Reverse: 1999 Wiki (Fandom), Lorentz Butterfly, revision 100694"
    url: https://reverse1999.fandom.com/wiki/Lorentz_Butterfly?oldid=100694
  - title: "【重返未来1999】余辉队最后一块拼图！洛伦兹蝴蝶0塑造评测丨机制解析 出牌思路 配队建议 心相选择 共鸣摆放 (Bilibili, 春风满马, 2026-03-05)"
    url: https://www.bilibili.com/video/BV1R6PzzAE9k/
  - title: "洛伦兹蝴蝶机制测试 (NGA, 欧米嘉·风焰, 2026-03-09)"
    url: https://bbs.nga.cn/read.php?tid=46337593
---

![Lorentz Butterfly, full-length art](/art/characters/lorentz-butterfly.webp)

| Field | Value |
| --- | --- |
| Rarity | 6 stars |
| Afflatus | Intellect |
| Damage | Mental |
| Tags | Support, Lingering Glow, DPS, Rewrite |
| Birthday | September 19 |
| Resonance Patterns | [Cross-shaped set](/systems/resonance/): Elucidation, Genuinity, Stupefaction, Aspirational, Hyperphrenia |
| Psychubes recommended in game | [The Fluttering Moment](/psychubes/the-fluttering-moment/) |
| Mainland release | 2026-03-05 |
| Global release | 2026-05-28 |
| Garments | [Finale in Silver](/garments/store/), [我之野兽](/garments/store/) |
| Profile | [Cover, items, stories, garments and voice lines](/arcanists/lorentz-butterfly/profile/) |

## Stats

| Insight | Level | HP | ATK | Reality DEF | Mental DEF | Critical Technique |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,360 | 251 | 111 | 111 | 436 |
| 0 | 30 | 2,064 | 381 | 168 | 168 | 436 |
| 1 | 40 | 3,461 | 639 | 281 | 281 | 494 |
| 2 | 50 | 5,161 | 952 | 419 | 419 | 552 |
| 3 | 60 | 6,072 | 1,120 | 492 | 492 | 610 |

Each Insight stage adds 13.4% of the level 1 value, rounded down; the rows include it. Psychubes and Resonance add to these base values.

## Incantations

### The Primer's Flutter

**Rank 1**: 1-target attack. Deals 200% Mental DMG. Before attacking, inflicts 2 stacks of \[Burn\] on the target.

**Rank 2**: 1-target attack. Deals 400% Mental DMG. Before attacking, inflicts 2 stacks of \[Burn\] on the target. After hitting the target, deals an additional (DMG dealt by allied incantations to the target this round x3%) \[Static Genesis DMG\], increased by 0.5% for every 100 points of Lingering Glow, counting up to 600 points (triggers up to 10 times per round).

**Rank 3**: 1-target attack. Deals 800% Mental DMG. Before attacking, inflicts 3 stacks of \[Burn\] on the target. After hitting the target, deals an additional (DMG dealt by allied incantations to the target this round x6%) \[Static Genesis DMG\], increased by 1% for every 100 points of Lingering Glow, counting up to 600 points (triggers up to 10 times per round).

### Chaos Criteria

**Rank 1**: Self buff. Gains \[The Igniting Wingbeat\] for 2 rounds.

**Rank 2**: Mass buff. Gains \[The Igniting Wingbeat\] for 2 rounds and grants the same effect to all other \[Lingering Glow\] allies.

**Rank 3**: Mass buff. Gains \[The Igniting Wingbeat\] for 3 rounds and grants the same effect to all other \[Lingering Glow\] allies.

## Ultimate: The Unstable Dynamical System

Self buff. Gains \[Continuous Action I\] for 1 round. Before casting, selects 1 basic incantation in the Spelldock to print. After casting, prints 3 \[Precast Incantation\] duplicates, which are generated and rewritten with \[Fractal Dimension\] at the start of the next round.

## Inheritance

**Insight 0 · Nonperiodic Flow**: Accumulates \[Lingering Glow\] whenever an enemy is inflicted with \[Burn\] or \[Halo\].

**Insight 1 · Nonperiodic Flow**: Right before the AP Area resolves, each of Lorentz Butterfly's basic incantations gains rank +1 for every other basic incantation of the same type in the AP Area.

**Insight 2 · Nonperiodic Flow II**: Critical Rate +10% when entering battle.

**Insight 3 · Nonperiodic Flow III**: When entering battle, gains Moxie +2. At the end of the round, \[Lingering Glow\] allies who did not cast an Ultimate this round gain Moxie +1 (Lorentz Butterfly gains an additional Moxie +1). \[Lingering Glow\] allies' Ultimates do not take up the allied Incantation Draw Limit.

All enemies' \[Burn\] stack limits increase by 5. When at least 3 \[Lingering Glow\] allies are present, the Burn stack limits additionally increase by 15.

When 1/2/3 \[Lingering Glow\] allies are present: at the start of the round, for every 100 points of \[Lingering Glow\] (counting up to 600 points), grants DMG Bonus +2.5%/5%/15% and Incantation Might +1%/2%/6% to all allies for 1 round.

| Insight | Max level | Materials |
| --- | --- | --- |
| 1 | 40 | Sharpodonty 18,000; Page of Mineral Wealth ×3; Page of Starlit Ascent ×3; Shattered Bones ×6; Sharp Needle ×5 |
| 2 | 50 | Sharpodonty 40,000; Scroll of Mineral Wealth ×5; Scroll of Starlit Ascent ×5; Fox Tail ×5; Holy Silver ×5 |
| 3 | 60 | Sharpodonty 200,000; Tome of Mineral Wealth ×8; Tome of Starlit Ascent ×8; Bogeyman ×5; Golden Fleece ×3 |

## Portrait

**Portrait 1**: **The Unstable Dynamical System**: \[Continuous Action I\] now lasts 2 rounds.

**Nonperiodic Flow**: Lorentz Butterfly now gains an additional Moxie +2 at the end of the round if she did not cast an Ultimate this round.

**Nonperiodic Flow**: When 1/2/3 \[Lingering Glow\] allies are present, Lorentz Butterfly now grants Incantation Might +3%/4%/8% to all allies for every 100 points of \[Lingering Glow\] at the start of the round.

**The Primer's Flutter** now deals an additional 0.6%/1.2% \[Static Genesis DMG\] at rank 2/3 for every 100 points of Lingering Glow.

**Portrait 2**: **The Unstable Dynamical System** now prints 4 \[Precast Incantation\] duplicates.

**Nonperiodic Flow**: When 1/2/3 \[Lingering Glow\] allies are present, Lorentz Butterfly now grants DMG Bonus +5.5%/8%/18% to all allies for every 100 points of \[Lingering Glow\] at the start of the round.

**Portrait 3**: **Chaos Criteria**: At rank 1/2/3, \[The Igniting Wingbeat\] now lasts 3/3/4 rounds.

**Nonperiodic Flow**: When 1/2/3 \[Lingering Glow\] allies are present, Lorentz Butterfly now grants Incantation Might +5%/6%/10% to all allies for every 100 points of \[Lingering Glow\] at the start of the round.

**Portrait 4**: **Nonperiodic Flow**: When 1/2/3 \[Lingering Glow\] allies are present, Lorentz Butterfly now grants DMG Bonus +8.5%/11%/21% to all allies for every 100 points of \[Lingering Glow\] at the start of the round.

**Portrait 5**: **The Unstable Dynamical System** now prints 5 \[Precast Incantation\] duplicates.

**The Primer's Flutter** now deals an additional 0.7%/1.4% \[Static Genesis DMG\] at rank 2/3 for every 100 points of Lingering Glow.

## Statuses

- **Burn**: Healing Taken -15% (unstackable). At the end of the round, takes (the holder's ATK x4%) Genesis DMG (stackable up to 30 times, multiple stacks of Burn is regarded as 1 \[Neg Status\], removes 50% of the stacks when triggered).
- **Static Genesis DMG**: This type of Genesis DMG is not affected by relevant stat bonuses.
- **The Igniting Wingbeat**: When attacking, additionally inflicts 1 stack of \[Burn\].
- **Lingering Glow**: Accumulates \[Lingering Glow\] whenever an enemy is inflicted with \[Burn\] or \[Halo\]. The fewer enemies there are, the more \[Lingering Glow\] is accumulated. Mutually exclusive with \[Bloodtithe\] and \[Pursuit Scope\].
- **Continuous Action I**: AP +1.
- **Precast Incantation**: A \[Precast Incantation\] is regarded as an incantation of the same name. At the end of the round, all unused \[Precast Incantation\] are removed.
- **Fractal Dimension**: Rewrites the incantation's surface. When the incantation is played, it does not cost AP and does not grant Moxie. The incantation cannot be merged. (Does not stack with other effects that rewrite the incantation's surface.)
- **Halo**: Healing Taken -25% (unstackable). At the end of the round, takes (the inflicter's ATK x4%) Genesis DMG (stackable up to 30 times, multiple stacks of Halo are regarded as 1 \[Neg Status\], removes 50% of the stacks when triggered).
- **Bloodtithe**: Whenever allies lose 3000 HP combined, accumulate 1 point of Bloodtithe; HP lost from being attacked accumulates Bloodtithe at only 30% efficiency. Mutually exclusive with \[Lingering Glow\] and \[Pursuit Scope\].
- **Pursuit Scope**: Before casting incantations, if there are at least \[Pursuit Point\] x6, the Pursuit Scope can be activated to enter a \[Full Pursuit\]. Mutually exclusive with \[Lingering Glow\] and \[Bloodtithe\].
- **Pursuit Point**: Up to 15 points can be stored at a time.
- **Full Pursuit**: During this phase, \[Pursuit\] characters can consume \[Pursuit Point\] of their Afflatus to cast their \[Pursuit Incantation\] (up to \[Pursuit Point\] x10 per Full Pursuit).

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Lorentz Butterfly | 洛伦兹蝴蝶 | 洛倫茲蝴蝶 | ローレンツバタフライ | 로렌츠 버터플라이 |

## Mechanics in detail

- In version 3.5, the follow-up attacks of [Beryl](/arcanists/beryl/) and of [Isolde](/arcanists/isolde/) with Euphoria count as allied incantations for The Primer's Flutter although no incantation card is played for them, so their damage is included in the damage allied incantations dealt to the target this round.[^1]
- In version 3.5, Genesis DMG that comes with an incantation is left out of the damage The Primer's Flutter tallies, both its own Static Genesis DMG and ordinary Genesis DMG such as that of [37](/arcanists/37/).[^1]
- In version 3.5, the Precast Incantation duplicates printed by The Unstable Dynamical System keep the rank of the incantation they copy.[^1]
- In version 3.5, when The Unstable Dynamical System is cast by a special route, such as by Lorentz Butterfly as the bound ally of [Anjo Nala](/arcanists/anjo-nala/) or through [Recoleta](/arcanists/recoleta/)'s Flood of Fiction, it copies the rightmost copyable incantation in hand.[^1]
- In version 3.5, if the hand holds no basic incantation that The Unstable Dynamical System can copy when it is cast, it copies nothing.[^1]
- In version 3.5, for Insight 1 The Primer's Flutter counts the other debuff-type basic incantations and Chaos Criteria the other buff-type ones in the AP Area, Ultimate and extra cards excluded; her own copies count for one another, so three rank 1 The Primer's Flutter all become rank 3.[^2]
- In version 3.5, [Vila](/arcanists/vila/)'s extra card is classed as an extra card both as shown and internally, no longer as a buff, so it does not raise the rank of Chaos Criteria.[^2]
- In version 3.5, the rank-ups of Insight 1 and of [An-an Lee](/arcanists/an-an-lee/)'s Epiphany 2 are checked at the same moment in the team's position order, so with [An-an Lee](/arcanists/an-an-lee/) ahead, her rank-up can add a debuff card before Lorentz Butterfly's is checked; [Liang Yue](/arcanists/liang-yue/)'s rank-up always comes before both, whatever the positions.[^2]
- In version 3.5, [Aleph](/arcanists/aleph/) records the ranks of incantations before the rank-ups of Insight 1 and [An-an Lee](/arcanists/an-an-lee/) but adds the recorded cards in the next round after those rank-ups, so a The Primer's Flutter that rose to rank 3 comes back at rank 1 and the returned cards do not help that round's rank-ups; before cards are played in that round, Lorentz Butterfly's cards in hand wrongly show a rank-up hint.[^2]
- In version 3.5, the special cards of [Beryl](/arcanists/beryl/) and [Barbara](/arcanists/barbara/) take effect after the rank-ups of Insight 1 and [An-an Lee](/arcanists/an-an-lee/), always from left to right.[^2]
- In version 3.5, an arcanist who casts an Ultimate by any route, including through [Recoleta](/arcanists/recoleta/)'s extra card or as [Anjo Nala](/arcanists/anjo-nala/)'s bound ally, gets no Moxie from Insight 3 in the round that Ultimate resolves; the Moxie is given at the end of the allied round.[^2]
- In version 3.5, the DMG Bonus and Incantation Might of Insight 3 are set from Lingering Glow before it decays at the start of the round, and amounts under 100 points count proportionally; with 0 Lingering Glow allies still receive these Stats Up buffs, at 0%.[^2]
- In version 3.5, The Primer's Flutter inflicts its Burn before attacking whether or not it hits, but its later effects need the hit, so a dodged cast adds no Static Genesis DMG; its Lingering Glow bonus also counts amounts under 100 points proportionally.[^2]
- In version 3.5, the damage The Primer's Flutter tallies includes the Mental DMG of the same cast, but not additional damage such as that of [Flutterpage](/arcanists/flutterpage/) or [Sentinel](/arcanists/sentinel/), which is also how most effects that turn HP into ATK deal their damage, nor damage that removes a percentage of HP.[^2]
- In version 3.5, The Igniting Wingbeat is a Pos Status, and Chaos Criteria counts as a single-target buff at rank 1 but as a mass buff at ranks 2 and 3: [Dawn Is Coming](/psychubes/dawn-is-coming/) triggers on the rank 1 card and not on the rank 2 card.[^2]
- In version 3.5, the card The Unstable Dynamical System copies is chosen among the skill cards in hand, extra and Ultimate cards excluded; the chosen card stays in hand and can still be played after the Ultimate, the copies keep its rewrites other than the surface, and they are dealt at the start of the next round with the Precast Incantations, after [Flutterpage](/arcanists/flutterpage/)'s round-start follow-up attack, and [Cheng Heguang](/arcanists/cheng-heguang/) does not convert them.[^2]
- In version 3.5, frame rewrites and surface rewrites each do not stack, the later one replacing the earlier, but one card can carry a frame and a surface rewrite at once; a card in hand rewritten as frozen can still be chosen for The Unstable Dynamical System, and its copies carry only Fractal Dimension.[^2]
- In version 3.5, a Fractal Dimension card costs AP and grants Moxie when it is moved; when it is played its Moxie gain is forced to 0, even under [Willow](/arcanists/willow/)'s Ultimate, but the card's own Moxie effect, as on [A Knight](/arcanists/a-knight/)'s rank 2 Glory, and Moxie from other sources after it is played, as from [Marcus](/arcanists/marcus/), still apply; it cannot be merged with a card of the same name nor with the wildcard card from Tuning.[^2]
- In version 3.5, The Primer's Flutter tallies neither part of the damage of [Nautika](/arcanists/nautika/)'s Martyr of the Abyss: not the percentage HP loss, and not the Reality DMG that follows it either.[^2]
- In version 3.5, when The Unstable Dynamical System is the last action of the round, the card to copy can still be picked by hand after the Ultimate is placed in the AP Area, but at that point the step can no longer be undone.[^2]

[^1]: [【重返未来1999】余辉队最后一块拼图！洛伦兹蝴蝶0塑造评测丨机制解析 出牌思路 配队建议 心相选择 共鸣摆放 (Bilibili, 春风满马, 2026-03-05)](https://www.bilibili.com/video/BV1R6PzzAE9k/)
[^2]: [洛伦兹蝴蝶机制测试 (NGA, 欧米嘉·风焰, 2026-03-09)](https://bbs.nga.cn/read.php?tid=46337593)
