---
title: "Beryl"
description: "Beryl is a 6-star Intellect arcanist who deals Mental DMG, spreads Halo and casts the follow-up Destined Doom."
appliesTo: "Reverse: 1999, global client 112.0.1112 (version 3.9) and mainland China client 113.0.1455 (version 4.1)"
caveat: "Beryl's Euphoria lets each Emanation spend 3 stacks of Vision to strengthen Destined Doom; its last level strengthens Destined Doom outright."
lastVerified: 2026-11-22
aliases:
  - "貝麗爾"
  - "贝丽尔"
  - "ベリル"
  - "베릴"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Beryl.png"
    url: https://reverse1999.fandom.com/wiki/File:Beryl.png
  - title: "Image file, uploaded 2026-01-29"
    url: https://static.wikia.nocookie.net/reverse1999/images/9/98/Beryl.png/revision/latest?cb=20260129135005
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
  - title: "Reverse: 1999 Wiki (Fandom), Beryl, revision 97396"
    url: https://reverse1999.fandom.com/wiki/Beryl?oldid=97396
  - title: "贝丽尔机制测试 (NGA, 欧米嘉·风焰, 2025-10-30)"
    url: https://bbs.nga.cn/read.php?tid=45468098
---

![Beryl, full-length art](/art/characters/beryl.webp)

| Field | Value |
| --- | --- |
| Rarity | 6 stars |
| Afflatus | Intellect |
| Damage | Mental |
| Tags | DPS, Lingering Glow, Extra Action, Rank Up |
| Birthday | December 21 |
| Resonance Patterns | [Cross-shaped set](/systems/resonance/): Elucidation, Genuinity, Stupefaction, Aspirational, Hyperphrenia |
| Psychubes recommended in game | [The Thousandfold Fate](/psychubes/the-thousandfold-fate/) |
| Mainland release | 2025-10-30 |
| Global release | 2026-01-20 |
| Garments | [释命运以弦音](/garments/store/) |
| Profile | [Cover, items, stories, garments and voice lines](/arcanists/beryl/profile/) |

## Stats

| Insight | Level | HP | ATK | Reality DEF | Mental DEF | Critical Technique |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,212 | 261 | 111 | 111 | 464 |
| 0 | 30 | 1,840 | 396 | 168 | 168 | 464 |
| 1 | 40 | 3,084 | 664 | 281 | 281 | 526 |
| 2 | 50 | 4,599 | 989 | 419 | 419 | 588 |
| 3 | 60 | 5,411 | 1,163 | 492 | 492 | 650 |

Each Insight stage adds 13.4% of the level 1 value, rounded down; the rows include it. Psychubes and Resonance add to these base values.

## Incantations

### Blaze Through the Lens

**Rank 1**: 1-target attack. Deals 200% Mental DMG. When attacking, if the target has less than 20 stacks of \[Halo\] or there is only 1 target present, inflicts 4 stacks of \[Halo\] on the target; otherwise, inflicts \[Halo\] on every other enemy equal to 50% of the target's stacks of \[Halo\].

**Rank 2**: 1-target attack. Deals 300% Mental DMG. When attacking, if the target has less than 20 stacks of \[Halo\] or there is only 1 target present, inflicts 6 stacks of \[Halo\] on the target; otherwise, inflicts \[Halo\] on another enemy equal to 50% of the target's stacks of \[Halo\].

**Rank 3**: 1-target attack. Deals 500% Mental DMG. When attacking, if the target has less than 20 stacks of \[Halo\] or there is only 1 target present, inflicts 10 stacks of \[Halo\] on the target; otherwise, inflicts \[Halo\] on another enemy equal to 50% of the target's stacks of \[Halo\].

### Nothing Unexpected

**Rank 1**: Self buff. Gains 3 stacks of \[Vision\].

**Rank 2**: Self buff. Gains 5 stacks of \[Vision\].

**Rank 3**: Self buff. Gains 8 stacks of \[Vision\].

## Ultimate: A Shimmering Night

Mass attack. Deals 600% Mental DMG to all enemies. Before attacking, redistributes all enemies' \[Halo\] stacks based on their Current HP (up to \[Halo\]'s stack limit).

## Inheritance

**Insight 0 · Precognition**: Accumulates \[Lingering Glow\] whenever an enemy is inflicted with \[Burn\] or \[Halo\].

When entering battle, if \[Lingering Glow\] is active, Beryl selects up to 2 Emanation crystals and up to 2 of each type.

For every 150 points of \[Lingering Glow\] accumulated, after any allied action, Beryl casts \[Destined Doom\] 1 time.

**Insight 1 · Prism Mirror**: When entering battle, Beryl gains \[Mirrored from Above\].

Starting from round 2, at the start of the round, Beryl generates 1 Precast Incantation \[Clairvoyant Prism\].

**Insight 2 · Prism Mirror II**: Critical Rate +10% when entering battle.

**Insight 3 · Prism Mirror III**: When entering battle, Beryl gains Moxie +1 and accumulates 20 points of \[Lingering Glow\].

At the end of the round, if there are at least 60 points of \[Lingering Glow\], Beryl gains Moxie +1.

| Insight | Max level | Materials |
| --- | --- | --- |
| 1 | 40 | Sharpodonty 18,000; Page of Mineral Wealth ×3; Page of Starlit Ascent ×3; Silver Ore ×6; Liquefied Terror ×5 |
| 2 | 50 | Sharpodonty 40,000; Scroll of Mineral Wealth ×5; Scroll of Starlit Ascent ×5; Esoteric Bones ×6; Prophetic Bird ×6 |
| 3 | 60 | Sharpodonty 200,000; Tome of Mineral Wealth ×8; Tome of Starlit Ascent ×8; Watch Core ×6; Golden Fleece ×3 |

## Portrait

**Portrait 1**: **Precognition**: The accumulation count of \[Lingering Glow\] required to cast \[Destined Doom\] is reduced to 125.

**Portrait 2**: **Precognition**: The number of selectable Emanation crystals at the start of the battle increased to 3. \[Halo\] stack limit increased to 35.

**Portrait 3**: **Precognition**: Moxie gained when entering battle increased to 3. The base Mental DMG of \[Destined Doom\] and \[Destined Doom · Emanation of Blue\] increased to 125%; additional Mental DMG increased to 150%. \[Emanation of Purple\]'s additional Mental DMG for every point of \[Lingering Glow\] owned increased to 0.5% and 0.5%. \[Emanation of Green\]'s additional Mental DMG at rank 1/2/3 increased to 100%/150%/187.5% and 100%/150%/187.5%.

**Portrait 4**: At rank 1/2/3, **Blaze Through the Lens**'s Mental DMG increased to 300%/450%/750%, \[Halo\] stacks inflicted increased to 6/9/15. At rank 1/2/3, **Nothing Unexpected**'s \[Vision\] stacks granted to self increased to 4/6/10.

**Portrait 5**: **Precognition**: The number of selectable Emanation crystals at the start of the battle increased to 4 (up to 3 of each kind). \[Halo\] stack limit increased to 40.

## Euphoria

**Epiphany 1, level 1**: **Nothing Unexpected** now grants an additional (base number of stacks x100%) stacks of \[Vision\] and grants \[Prevision\] for 2 rounds.

**Epiphany 1, level 2**: \[Clairvoyant Prism\] New Effects:

\[Emanation of Blue\]: Consumes 3 stacks of \[Vision\] to enable \[Destined Doom\] to deal an additional (original base Mental DMG x35%) Mental DMG for the round, up to 1/2/3 times at rank 1/2/3. At the end of the round, gains Moxie +1.

\[Emanation of Purple\]: Extends the duration of \[Prevision\] by 1/1/2 rounds. Consumes 3 stacks of \[Vision\] to increase \[Destined Doom\]'s additional Mental DMG dealt for each point of \[Lingering Glow\] by 100%, up to 1/2/3 times at rank 1/2/3. At the end of the round, gains Moxie +1.

\[Emanation of Green\]: Consumes 3 stacks of \[Vision\] to increase rank 1/2/3 \[Destined Doom\]'s additional Mental DMG dealt by 150%, up to 1/2/3 times at rank 1/2/3. At the end of the round, gains Moxie +1.

**Epiphany 1, level 3**: **A Shimmering Night** now deals an additional (base Mental DMG x100%) Mental DMG and gains new effects: This attack benefits from Incantation Might at a 100% rate. For each point of \[Lingering Glow\], deals an additional 2% Mental DMG. After attacking, gains 10 stacks of \[Vision\].

**Precognition** New Effect: When entering battle, gains 10 stacks of \[Vision\].

**Epiphany 1, level 4**: \[Destined Doom\] now deals an additional (base Mental DMG x20%) Mental DMG. For each stack of \[Vision\], this attack gains ATK +0.2% (counting up to 20 stacks).

## Statuses

- **Halo**: Healing Taken -25% (unstackable). At the end of the round, takes (the inflicter's ATK x4%) Genesis DMG (stackable up to 30 times, multiple stacks of Halo are regarded as 1 \[Neg Status\], removes 50% of the stacks when triggered).
- **Vision**: The accumulation count of \[Lingering Glow\] required to cast \[Destined Doom\] is reduced by 50 (unstackable). -1 stack upon casting \[Destined Doom\]. Undispellable.
- **Lingering Glow**: Accumulates \[Lingering Glow\] whenever an enemy is inflicted with \[Burn\] or \[Halo\]. The fewer enemies there are, the more \[Lingering Glow\] is accumulated. Mutually exclusive with \[Bloodtithe\] and \[Pursuit Scope\].
- **Burn**: Healing Taken -15% (unstackable). At the end of the round, takes (the holder's ATK x4%) Genesis DMG (stackable up to 30 times, multiple stacks of Burn is regarded as 1 \[Neg Status\], removes 50% of the stacks when triggered).
- **Destined Doom**: Mass attack. Deals 500% Mental DMG to all enemies; deals an additional 500% Mental DMG to the enemy with the highest \[Halo\] stacks. For every stack of \[Vision\] held, this follow-up attack gains Incantation Might +1% (counts up to 20 stacks). Enhancements from each Emanation crystal:

  \[Emanation of Blue\]: +33% chance to cast \[Destined Doom · Emanation of Blue\] 1 additional time.

  \[Emanation of Purple\]: Additionally inflicts 2 stacks of \[Halo\]; for every point of \[Lingering Glow\], deals an additional 0.4% Mental DMG (+0.4% Mental DMG to the enemy with the highest \[Halo\] stacks).

  \[Emanation of Green\]: Rank +1 to this attack; at rank 1/2/3, deals an additional 80%/120%/150% Mental DMG (additionally +80%/120%/150% Mental DMG to the enemy with the highest \[Halo\] stacks).
- **Mirrored from Above**: \[Force Field\] Enhancements from each Emanation crystal:

  \[Emanation of Blue\]: Extra action attacks inflict 1 stack of \[Halo\] on the target.

  \[Emanation of Purple\]: Actively cast attacks inflict 2 stacks of \[Halo\] on the target.

  \[Emanation of Green\]: Rank 2/3 incantations inflict 1/2 stacks of \[Halo\] on the target.
- **Clairvoyant Prism**: Randomly generates a rank 1/2/3 incantation at a 40%/50%/10% chance; for every selected Emanation crystal of 1 type, -10% chance to generate a rank 1 incantation and +10% chance to generate a rank 3 incantation.

  The type of generated incantation is based on the distribution of Emanation crystals.

  \[Emanation of Blue\]: Increases \[Destined Doom\]'s accumulation count by 30/45/75.

  \[Emanation of Purple\]: Grants 2/3/5 stacks of \[Vision\] to Beryl.

  \[Emanation of Green\]: Right before the AP Area resolves, grants rank +1 to 1/2/3 incantations behind this incantation.

  The generated incantation is a \[Sovereign Incantation\].
- **Destined Doom · Emanation of Blue**: Mass attack. Deals 100% Mental DMG to all enemies; deals an additional 100% Mental DMG to the enemy with the highest \[Halo\] stacks. Only subject to \[Emanation of Blue\]. For every \[Emanation of Blue\] selected, deals an additional 120% Mental DMG (additionally +120% Mental DMG to the enemy with the highest \[Halo\] stacks). For every stack of \[Vision\] held, this follow-up attack gains Incantation Might +1% (counts up to 20 stacks).
- **Prevision**: At the end of the round, gains a number of \[Vision\] stacks equal to the \[Vision\] stacks granted by rank 1 \[Nothing Unexpected\] at base.
- **Bloodtithe**: Whenever allies lose 3000 HP combined, accumulate 1 point of Bloodtithe; HP lost from being attacked accumulates Bloodtithe at only 30% efficiency. Mutually exclusive with \[Lingering Glow\] and \[Pursuit Scope\].
- **Pursuit Scope**: Before casting incantations, if there are at least \[Pursuit Point\] x6, the Pursuit Scope can be activated to enter a \[Full Pursuit\]. Mutually exclusive with \[Lingering Glow\] and \[Bloodtithe\].
- **Force Field**: The holder is granting effects to the relevant characters. Disappears when defeated.
- **Sovereign Incantation**: Casting this incantation counts as the character actively taking an action.
- **Pursuit Point**: Up to 15 points can be stored at a time.
- **Full Pursuit**: During this phase, \[Pursuit\] characters can consume \[Pursuit Point\] of their Afflatus to cast their \[Pursuit Incantation\] (up to \[Pursuit Point\] x10 per Full Pursuit).

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Beryl | 贝丽尔 | 貝麗爾 | ベリル | 베릴 |

## Mechanics in detail

- In version 3.2, the Lingering Glow gained equals (stacks of Burn + stacks of Halo inflicted) × 5 ÷ the number of enemies, and stacks inflicted beyond the Burn or Halo cap give none; the amount that pops up can be off when the values are complex, but the amount gained is correct.[^1]
- In version 3.2, Lingering Glow itself gives the team Critical Rate (1.7% at 35 points, at most 37.5% at 750 points), after which Lingering Glow is halved and rounded down, as Burn is; this Critical Rate is a Stats Up and replaces a buff of the same name.[^1]
- In version 3.2, when battle starts, the team's position order decides whether Lingering Glow or Bloodtithe is set up: with a Bloodtithe arcanist ahead of Beryl, Bloodtithe is used and Beryl skips choosing her Emanation crystals.[^1]
- In version 3.2, Vision is a Pos Status; when Destined Doom consumes a stack of Vision, the stack is removed first and the Incantation Might is counted from the stacks left; Destined Doom · Emanation of Blue consumes no Vision but still gains that Incantation Might.[^1]
- In version 3.2, Clairvoyant Prism is generated from the round after Beryl chooses her Emanation crystals, not from round 2: a Beryl who enters in round 4 does not get one at once.[^1]
- In version 3.2, the Halo that Blaze Through the Lens inflicts on its target is applied after that attack's damage.[^1]
- In version 3.2, Burn that [Noire](/arcanists/noire/) moves from one enemy to another counts as inflicted and accumulates Lingering Glow: with 2 enemies, moving 3 stacks and inflicting 3 more gives (6 × 5) ÷ 2 = 15.[^1]
- In version 3.2, before its damage A Shimmering Night removes all Halo and inflicts it again, which accumulates Lingering Glow; because this happens before the damage, enemies the attack defeats do not waste that Lingering Glow.[^1]

[^1]: [贝丽尔机制测试 (NGA, 欧米嘉·风焰, 2025-10-30)](https://bbs.nga.cn/read.php?tid=45468098)
