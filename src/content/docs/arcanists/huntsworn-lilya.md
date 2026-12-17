---
title: "Huntsworn Lilya"
description: "Huntsworn Lilya is a 6-star Star Pursuit DPS who deals Reality DMG."
appliesTo: "Reverse: 1999, global client 112.0.1112 (version 3.9) and mainland China client 113.0.1455 (version 4.1)"
caveat: "Huntsworn Lilya is a separate arcanist from Lilya, another 6-star Star arcanist."
lastVerified: 2026-11-22
aliases:
  - "狩勳女巫紅弩箭"
  - "狩勋女巫红弩箭"
  - "狩勲ウィッチ リーリャ"
  - "사냥 서약의 마녀 릴리아"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Huntsworn Lilya.png"
    url: https://reverse1999.fandom.com/wiki/File:Huntsworn_Lilya.png
  - title: "Image file, uploaded 2026-10-16"
    url: https://static.wikia.nocookie.net/reverse1999/images/7/75/Huntsworn_Lilya.png/revision/latest?cb=20261016200009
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
  - title: "Reverse: 1999 Wiki (Fandom), Huntsworn Lilya, revision 113912"
    url: https://reverse1999.fandom.com/wiki/Huntsworn_Lilya?oldid=113912
  - title: "狩勋女巫红弩箭机制测试 (NGA, 欧米嘉·风焰, 2026-09-24)"
    url: https://bbs.nga.cn/read.php?tid=47617442
---

![Huntsworn Lilya, full-length art](/art/characters/huntsworn-lilya.webp)

| Field | Value |
| --- | --- |
| Rarity | 6 stars |
| Afflatus | Star |
| Damage | Reality |
| Tags | DPS, Pursuit, Channel |
| Birthday | November 14 |
| Resonance Patterns | [Cross-shaped set](/systems/resonance/): Elucidation, Genuinity, Stupefaction, Aspirational, Hyperphrenia |
| Psychubes recommended in game | [Atop the Tempest](/psychubes/atop-the-tempest/) |
| Mainland release | 2026-09-24 |
| Global release | 2026-12-17 |
| Garments | [虹色冠冕](/garments/store/) |
| Profile | [Cover, items, stories, garments and voice lines](/arcanists/huntsworn-lilya/profile/) |

## Stats

| Insight | Level | HP | ATK | Reality DEF | Mental DEF | Critical Technique |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,331 | 296 | 111 | 111 | 409 |
| 0 | 30 | 2,020 | 449 | 168 | 168 | 409 |
| 1 | 40 | 3,386 | 752 | 281 | 281 | 463 |
| 2 | 50 | 5,049 | 1,121 | 419 | 419 | 517 |
| 3 | 60 | 5,939 | 1,318 | 492 | 492 | 571 |

Each Insight stage adds 13.4% of the level 1 value, rounded down; the rows include it. Psychubes and Resonance add to these base values.

## Incantations

### Maximum Dive

**Rank 1**: 1-target attack. Deals 200% Reality DMG. \[Maximum Dive\] gains additional effects based on which channel status is active (up to 1 time per round):

\[Thunderous Rev\]: This attack deals an additional 400% Reality DMG and gains DMG Dealt +10%.

\[Hyper Velocity\]: This attack deals an additional 800% Reality DMG and gains DMG Dealt +20%.

**Rank 2**: 1-target attack. Deals 400% Reality DMG. \[Maximum Dive\] gains additional effects based on which channel status is active (up to 1 time per round):

\[Thunderous Rev\]: This attack deals an additional 800% Reality DMG and gains DMG Dealt +20%.

\[Hyper Velocity\]: This attack deals an additional 1600% Reality DMG and gains DMG Dealt +40%.

**Rank 3**: 1-target attack. Deals 600% Reality DMG. \[Maximum Dive\] gains additional effects based on which channel status is active (up to 1 time per round):

\[Thunderous Rev\]: This attack deals an additional 1200% Reality DMG and gains DMG Dealt +30%.

\[Hyper Velocity\]: This attack deals an additional 2400% Reality DMG and gains DMG Dealt +60%.

### Cobra Drive

**Rank 1**: Self channel. Enters the \[Thunderous Rev\] status.

If already in the \[Thunderous Rev\] status, gains 1 stack of \[Ammo Loading\] instead.

If already in the \[Hyper Velocity\] status, gains 2 stacks of \[Ammo Loading\] instead.

**Rank 2**: Self channel. Enters the \[Thunderous Rev\] status.

If already in the \[Thunderous Rev\] status, gains 2 stacks of \[Ammo Loading\] instead.

If already in the \[Hyper Velocity\] status, gains 4 stacks of \[Ammo Loading\] instead.

**Rank 3**: Self channel. Enters the \[Thunderous Rev\] status.

If already in the \[Thunderous Rev\] status, gains 3 stacks of \[Ammo Loading\] instead.

If already in the \[Hyper Velocity\] status, gains 6 stacks of \[Ammo Loading\] instead.

## Ultimate: Try My Ace Card

Mass attack. Deals 900% Reality DMG to all enemies, plus an additional 900% Reality DMG to the main target.

Consumes 6 stacks of \[Ammo Loading\] to deal an additional 1800% Reality DMG and grant Ultimate Might +100%, Critical DMG +100%, and Penetration Rate +20% to this attack.

When cast in the \[Hyper Velocity\] status, this attack grants \[Star Pursuit Point\] +4 (triggers up to 1 time per \[Hyper Velocity\] duration).

## Inheritance

**Insight 0 · Precognition**: When entering battle, gains \[Pursuit Scope\] and \[Star Pursuit Point\] +4.

**Insight 1 · Perpetual Engine**: In the \[Thunderous Rev\] status, after casting \[Maximum Dive\] for the first time each round, gains 1 stack of \[Supercharger\].

When entering the \[Hyper Velocity\] status, gains Moxie +2. In the \[Hyper Velocity\] status, generates 1 rank 3 \[Precast - Maximum Dive\] at the start of each round.

**Insight 2 · Perpetual Engine II**: DMG Dealt +8% when entering battle.

**Insight 3 · Perpetual Engine III**: After casting \[Cobra Drive\] for the first time in battle, gains 3 stacks of \[Supercharger\], 6 stacks of \[Ammo Loading\], and Moxie +1.

For each action taken during a \[Full Pursuit\], gains 1 stack of \[Ammo Loading\].

| Insight | Max level | Materials |
| --- | --- | --- |
| 1 | 40 | Sharpodonty 18,000; Page of Starlit Ascent ×6; Shattered Bones ×6; Fox Tail ×6 |
| 2 | 50 | Sharpodonty 40,000; Scroll of Starlit Ascent ×10; Perpetual Cog ×5; Winged Key ×6 |
| 3 | 60 | Sharpodonty 200,000; Tome of Starlit Ascent ×16; Silver Bullet ×6; Fruit of Good and Evil ×3 |

## Portrait

**Portrait 1**: **Precognition**: Huntsworn Lilya now gains \[Star Pursuit Point\] +6 when entering battle.

**Precognition** \[Obliterate\]:

\[Pursuit Incantation\] now deals 1500% Reality DMG.

\[Pursuit Ability 1\]: Every 3rd action now deals 3200% Reality DMG.

\[Pursuit Ability 2\]: The Finisher Attack now deals 5000% Reality DMG plus an additional 250% Reality DMG for each allied action.

**Portrait 2**: **Precognition**: In the \[Thunderous Rev\] status, after casting \[Maximum Dive\] for the first time each round, Huntsworn Lilya now gains 2 stacks of \[Supercharger\]. After casting \[Cobra Drive\] for the first time in battle, Huntsworn Lilya now gains 5 stacks of \[Supercharger\].

At rank 1/2/3, **Maximum Dive** now deals 300%/600%/900% Reality DMG,

deals an additional 600%/1200%/1800% Reality DMG and gains DMG Dealt +30%/40%/50% when in the \[Thunderous Rev\] status,

and deals an additional 1200%/2400%/3600% Reality DMG and gains DMG Dealt +60%/80%/100% when in the \[Hyper Velocity\] status.

**Portrait 3**: **Try My Ace Card** now deals 1800% Reality DMG, plus an additional 1800% Reality DMG to the main target.

When consuming \[Ammo Loading\] stacks, the Ultimate now deals an additional 3600% Reality DMG and gains Ultimate Might +180%, Critical DMG +180%, and Penetration Rate +50%.

**Portrait 4**: **Cobra Drive**: \[Thunderous Rev\] now grants Incantation Might +100%. \[Hyper Velocity\] now grants Incantation Might +200%. \[Supercharger\] now grants Incantation Might +10%. \[Ammo Loading\] now grants Ultimate Might +5%.

**Portrait 5**: **Try My Ace Card** now grants \[Star Pursuit Point\] +5 when cast in the \[Hyper Velocity\] status.

**Precognition** \[Obliterate\]:

\[Pursuit Incantation\] now deals 2200% Reality DMG, and this attack now gains Critical DMG +80%.

\[Pursuit Ability 1\]: Every 3rd action now deals 4800% Reality DMG, and this attack now gains Critical DMG +100%.

\[Pursuit Ability 2\]: The Finisher Attack now deals 7000% Reality DMG, plus an additional 350% Reality DMG for each allied action, and this attack now gains Critical DMG +125%.

## Statuses

- **Thunderous Rev**: Incantation Might +60%. At the end of the round, gains 3 stacks of \[Supercharger\]. If at 10 stacks of \[Supercharger\] or above at the start of the round, \[Thunderous Rev\] is upgraded to \[Hyper Velocity\], lasting for 2 rounds.
- **Hyper Velocity**: Incantation Might +120%. Removes all stacks of \[Supercharger\] when this status ends.
- **Ammo Loading**: Ultimate Might +2.5% (stackable up to 20 times, undispellable).
- **Pursuit Scope**: Before casting incantations, if there are at least \[Pursuit Point\] x6, the Pursuit Scope can be activated to enter a \[Full Pursuit\]. Mutually exclusive with \[Lingering Glow\] and \[Bloodtithe\].
- **Supercharger**: Incantation Might +6% (stackable up to 10 times, undispellable).
- **Full Pursuit**: During this phase, \[Pursuit\] characters can consume \[Pursuit Point\] of their Afflatus to cast their \[Pursuit Incantation\] (up to \[Pursuit Point\] x10 per Full Pursuit).
- **Pursuit Point**: Up to 15 points can be stored at a time.
- **Lingering Glow**: Accumulates \[Lingering Glow\] whenever an enemy is inflicted with \[Burn\] or \[Halo\]. The fewer enemies there are, the more \[Lingering Glow\] is accumulated. Mutually exclusive with \[Bloodtithe\] and \[Pursuit Scope\].
- **Bloodtithe**: Whenever allies lose 3000 HP combined, accumulate 1 point of Bloodtithe; HP lost from being attacked accumulates Bloodtithe at only 30% efficiency. Mutually exclusive with \[Lingering Glow\] and \[Pursuit Scope\].
- **Burn**: Healing Taken -15% (unstackable). At the end of the round, takes (the holder's ATK x4%) Genesis DMG (stackable up to 30 times, multiple stacks of Burn is regarded as 1 \[Neg Status\], removes 50% of the stacks when triggered).
- **Halo**: Healing Taken -25% (unstackable). At the end of the round, takes (the inflicter's ATK x4%) Genesis DMG (stackable up to 30 times, multiple stacks of Halo are regarded as 1 \[Neg Status\], removes 50% of the stacks when triggered).

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Huntsworn Lilya | 狩勋女巫红弩箭 | 狩勳女巫紅弩箭 | 狩勲ウィッチ リーリャ | 사냥 서약의 마녀 릴리아 |

## Mechanics in detail

- In version 4.0, of Pursuit, Bloodtithe and Lingering Glow only one is active at a time and the frontmost arcanist decides which, and once no Pursuit arcanist is left on the field, tapping the Pursuit Point no longer enters Full Pursuit.[^1]
- In version 4.0, [Huntsworn Lilya](/arcanists/huntsworn-lilya/) enters Hyper Velocity before the Precast cards of the round are dealt, so its 2 rounds give 2 rank-3 Precast Maximum Dive cards in all.[^1]
- In version 4.0, Try My Ace Card deals its damage with the Ammo Loading stacks still held and removes the stacks it consumes only afterwards, so the attack always gains the Ultimate Might of the count before the removal.[^1]
- In version 4.0, the extra damage of Maximum Dive applies only while [Huntsworn Lilya](/arcanists/huntsworn-lilya/) is in Thunderous Rev or Hyper Velocity, so outside them only the second Maximum Dive of the sequence Maximum Dive, Cobra Drive, Maximum Dive is enhanced, while in them the first Maximum Dive of the round is enhanced however it is cast, including one [Brimley](/arcanists/brimley/) makes her cast.[^1]
- In version 4.0, an enhanced Maximum Dive is a single hit with a raised multiplier, not two hits, so against an enemy that takes only 1 damage per hit it deals 1 in total.[^1]
- In version 4.0, attacks in Full Pursuit have no Might multiplier; Pursuit DMG takes its place as a new multiplier, separate from DMG Bonus and from every other known final multiplier.[^1]
- In version 4.0, targets can be switched during Full Pursuit.[^1]
- In version 4.0, Pursuit attacks are active actions rather than Extra Actions, so each one gives [Enigma](/arcanists/enigma/) Loop Chain: 6 actions of [37](/arcanists/37/) and the finishing attack of [Huntsworn Lilya](/arcanists/huntsworn-lilya/) in one Full Pursuit give 7 stacks.[^1]
- In version 4.0, Pursuit attacks count as rankless incantations: 6 actions of [37](/arcanists/37/) and the finishing attack of [Huntsworn Lilya](/arcanists/huntsworn-lilya/) add 7 stacks to the Pinpointed that [Argus](/arcanists/argus/) inflicts, taking it from 1 to 8.[^1]
- In version 4.0, no Pursuit attack of [37](/arcanists/37/) or [Huntsworn Lilya](/arcanists/huntsworn-lilya/) counts as an Ultimate, so none of them gives [Recoleta](/arcanists/recoleta/) Moxie.[^1]
- In version 4.0, Pursuit attacks can be dodged.[^1]

[^1]: [狩勋女巫红弩箭机制测试 (NGA, 欧米嘉·风焰, 2026-09-24)](https://bbs.nga.cn/read.php?tid=47617442)
