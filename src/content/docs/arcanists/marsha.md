---
title: "Marsha"
description: "Marsha is a 6-star Beast arcanist who deals Reality DMG, shields the team and burns enemies (Lingering Glow)."
appliesTo: "Reverse: 1999, global client 112.0.1112 (version 3.9) and mainland China client 113.0.1455 (version 4.1)"
caveat: "The Burden Unspoken that Frontline Care casts when an ally is hit is always rank 1 and gets no Critical Rate bonus; only her own cast adds it and removes debuffs."
lastVerified: 2026-11-22
aliases:
  - "瑪爾紗"
  - "玛尔纱"
  - "マルシャ"
  - "마샤"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Marsha.png"
    url: https://reverse1999.fandom.com/wiki/File:Marsha.png
  - title: "Image file, uploaded 2026-03-05"
    url: https://static.wikia.nocookie.net/reverse1999/images/c/cb/Marsha.png/revision/latest?cb=20260305202625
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
  - title: "Reverse: 1999 Wiki (Fandom), Marsha, revision 89026"
    url: https://reverse1999.fandom.com/wiki/Marsha?oldid=89026
  - title: "欧米嘉·风焰's reply in 回声谣机制测试 (NGA, 2026-06-19)"
    url: https://bbs.nga.cn/read.php?pid=872216260
---

![Marsha, full-length art](/art/characters/marsha.webp)

| Field | Value |
| --- | --- |
| Rarity | 6 stars |
| Afflatus | Beast |
| Damage | Reality |
| Tags | Shield, Lingering Glow, Support, Remove Debuffs |
| Birthday | April 10 |
| Resonance Patterns | [Z-shaped set](/systems/resonance/): Elucidation, Genuinity, Mercy, Equanimity, Equibalance |
| Psychubes recommended in game | [Singleness of Heart](/psychubes/singleness-of-heart/) |
| Mainland release | 2025-12-11 |
| Global release | 2026-03-05 |
| Garments | [The Ever-Burning Embrace](/garments/store/), [告慰尘与惘](/garments/pass/) |
| Profile | [Cover, items, stories, garments and voice lines](/arcanists/marsha/profile/) |

## Stats

| Insight | Level | HP | ATK | Reality DEF | Mental DEF | Critical Technique |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,419 | 261 | 129 | 127 | 360 |
| 0 | 30 | 2,154 | 396 | 196 | 193 | 360 |
| 1 | 40 | 3,611 | 664 | 329 | 323 | 408 |
| 2 | 50 | 5,385 | 989 | 490 | 482 | 456 |
| 3 | 60 | 6,336 | 1,163 | 577 | 567 | 504 |

Each Insight stage adds 13.4% of the level 1 value, rounded down; the rows include it. Psychubes and Resonance add to these base values.

## Incantations

### Virtue of Restraint

**Rank 1**: 1-target attack. Deals 200% Reality DMG. Inflicts 3 stacks of \[Burn\] on the target hit. Gains 1 stack of \[Pain's Recompense\] after attacking.

If the target has at least 8 stacks of Burn, this attack deals an additional 100% Reality DMG.

**Rank 2**: 1-target attack. Deals 300% Reality DMG. Inflicts 5 stacks of \[Burn\] on the target hit. Gains 1 stack of \[Pain's Recompense\] after attacking.

If the target has at least 8 stacks of Burn, this attack deals an additional 150% Reality DMG.

**Rank 3**: 1-target attack. Deals 500% Reality DMG. Inflicts 8 stacks of \[Burn\] on the target hit. Gains 1 stack of \[Pain's Recompense\] after attacking.

If the target has at least 8 stacks of Burn, this attack deals an additional 250% Reality DMG.

### Burden Unspoken

**Rank 1**: Mass buff. Grants a Shield with (Marsha's ATK x150%) HP to all allies for 3 rounds. When actively cast, consumes 1 stack of \[Frontline Care\] to increase the Shield Multiplier by (Marsha's Critical Rate x40%) and dispels 1 type of \[Stats Down\] or \[Neg Status\] from all allies. If a target is already holding a Shield, the value of this Shield is stacked on top of that target's existing Shield, up to a maximum Shield value of (Marsha's ATK x650%) HP, and their Shield's duration is extended to 3 rounds. While holding this Shield, allies gain DMG Taken Reduction +30%.

**Rank 2**: Mass buff. Grants a Shield with (Marsha's ATK x225%) HP to all allies for 3 rounds. When actively cast, consumes 1 stack of \[Frontline Care\] to increase the Shield Multiplier by (Marsha's Critical Rate x60%) and dispels 1 type of \[Stats Down\] or \[Neg Status\] from all allies. If a target is already holding a Shield, the value of this Shield is stacked on top of that target's existing Shield, up to a maximum Shield value of (Marsha's ATK x650%) HP, and their Shield's duration is extended to 3 rounds. While holding this Shield, allies gain DMG Taken Reduction +30%.

**Rank 3**: Mass buff. Grants a Shield with (Marsha's ATK x375%) HP to all allies for 3 rounds. When actively cast, consumes 1 stack of \[Frontline Care\] to increase the Shield Multiplier by (Marsha's Critical Rate x100%) and dispels 1 type of \[Stats Down\] or \[Neg Status\] from all allies. If a target is already holding a Shield, the value of this Shield is stacked on top of that target's existing Shield, up to a maximum Shield value of (Marsha's ATK x650%) HP, and their Shield's duration is extended to 3 rounds. While holding this Shield, allies gain DMG Taken Reduction +30%.

## Ultimate: Violence Begets Violence

Mass attack. Gains 1 stack of \[Pain's Recompense\] and deals 750% Reality DMG to all enemies. Inflicts 4 stacks of \[Burn\] on the targets hit. After attacking, consumes up to 5 stacks of \[Pain's Recompense\] and grants the same number of \[Discipline Forged\] stacks to all allies for 3 rounds.

## Inheritance

**Insight 0 · Precognition**: Accumulates \[Lingering Glow\] whenever an enemy is inflicted with \[Burn\] or \[Halo\].

**Insight 1 · Humanitarian Aid**: When Marsha enters battle, grants a Shield with (Marsha's ATK x150%) HP to all allies for 3 rounds (while holding this Shield, allies gain DMG Taken Reduction +30%) and gains a number of \[Morning Prayer\] stacks equal to the number of \[Lingering Glow\] characters on the field.

At the start of the round, Marsha gains 2 stacks of \[Frontline Care\], dispels 1 type of \[Control\] from any allies under \[Control\] effects, and grants \[Pardon\] to any other allies for 1 round.

**Insight 2 · Humanitarian Aid II**: Critical Rate +10% when entering battle.

**Insight 3 · Humanitarian Aid III**: Whenever 1 stack of \[Frontline Care\] is consumed, Marsha gains 1 stack of \[Pain's Recompense\].

At the start of the round, Marsha inflicts 3 stacks of \[Burn\] on all enemies.

After entering battle, Marsha gains Moxie +1. After Marsha scores a critical hit or consumes \[Frontline Care\], Marsha gains Moxie +1, up to +2 per round.

Marsha can reserve up to 2 excess Moxie (replenished at the end of the round if applicable).

| Insight | Max level | Materials |
| --- | --- | --- |
| 1 | 40 | Sharpodonty 18,000; Page of Beastly Thirst ×6; Magnesia Crystal ×6; Rough Silver Ingot ×5 |
| 2 | 50 | Sharpodonty 40,000; Scroll of Beastly Thirst ×10; Perpetual Cog ×5; Biting Box ×5 |
| 3 | 60 | Sharpodonty 200,000; Tome of Beastly Thirst ×16; Glowing Mothwing ×6; Serpent Scepter ×3 |

## Portrait

**Portrait 1**: **Precognition**: Moxie gained when entering battle increased to 3. \[Morning Prayer\] now increases all enemies' \[Burn\] stack limit by 10.

**Violence Begets Violence**: Critical Rate Bonus gained from \[Discipline Forged\] increased to 30%; excess Critical Rate to Critical DMG conversion ratio increased to 75%.

**Portrait 2**: **Violence Begets Violence**: The maximum amount of \[Pain's Recompense\] consumed increased to 7 stacks. \[Discipline Forged\] duration increased to 4 rounds.

**Portrait 3**: **Violence Begets Violence**: Reality DMG Dealt increased to 1000%. Stacks of \[Pain's Recompense\] gained increased to 2. Incantation Might gained for every stack of \[Discipline Forged\] increased to 2%.

**Portrait 4**: **Burden Unspoken**: At rank 1/2/3, the \[Shield\] granted to all allies increased to (Marsha's ATK x180%/270%/450%) HP. The additional Shield Multiplier when actively cast increased to (Marsha's Critical Rate x90%/130%/220%) HP.

**Precognition**: The \[Shield\] granted to all allies when entering battle increased to (Marsha's ATK x180%) HP.

**Portrait 5**: **Precognition**: \[Morning Prayer\] now increases \[Lingering Glow\] accumulation by 14% when at least 3 \[Lingering Glow\] allies are present.

**Violence Begets Violence**: Critical Rate Bonus gained from \[Discipline Forged\] increased to 40%. The excess Critical Rate to Critical DMG conversion ratio increased to 100%.

## Statuses

- **Burn**: Healing Taken -15% (unstackable). At the end of the round, takes (the holder's ATK x4%) Genesis DMG (stackable up to 30 times, multiple stacks of Burn is regarded as 1 \[Neg Status\], removes 50% of the stacks when triggered).
- **Pain's Recompense**: Critical Rate +2.5%, Critical DMG +2.5% (stackable up to 20 times, undispellable).
- **Frontline Care**: After any ally is attacked, Marsha consumes 1 stack of \[Frontline Care\] (stackable up to 2 times) to cast a rank 1 \[Burden Unspoken\].
- **Discipline Forged**: Critical Rate +20%. When dealing DMG, 50% excess Critical Rate is converted into Critical DMG. Each stack grants Incantation Might +1% and Critical DMG +2.5% (each stack timed independently, undispellable).
- **Lingering Glow**: Accumulates \[Lingering Glow\] whenever an enemy is inflicted with \[Burn\] or \[Halo\]. The fewer enemies there are, the more \[Lingering Glow\] is accumulated. Mutually exclusive with \[Bloodtithe\] and \[Pursuit Scope\].
- **Halo**: Healing Taken -25% (unstackable). At the end of the round, takes (the inflicter's ATK x4%) Genesis DMG (stackable up to 30 times, multiple stacks of Halo are regarded as 1 \[Neg Status\], removes 50% of the stacks when triggered).
- **Morning Prayer**: When 1/2/3 \[Lingering Glow\] allies are present, increases \[Lingering Glow\] accumulation by 3/5/8%.

  When 3 Lingering Glow allies are present: all enemies' \[Burn\] stack limits increase by 5. At the start of the round, for every 10 points of \[Lingering Glow\], grants Critical DMG +1% to all allies for the round, counting up to 100 points.
- **Control**: Statuses that limit characters' actions: Daze, Petrify, Nightmare, Freeze, Disarm, Silence, Seal.
- **Pardon**: While active, prevents the first \[Control\] effect inflicted on the carrier (removed after trigger, unstackable).
- **Shield**: Blocks certain DMG for a certain duration.
- **Bloodtithe**: Whenever allies lose 3000 HP combined, accumulate 1 point of Bloodtithe; HP lost from being attacked accumulates Bloodtithe at only 30% efficiency. Mutually exclusive with \[Lingering Glow\] and \[Pursuit Scope\].
- **Pursuit Scope**: Before casting incantations, if there are at least \[Pursuit Point\] x6, the Pursuit Scope can be activated to enter a \[Full Pursuit\]. Mutually exclusive with \[Lingering Glow\] and \[Bloodtithe\].
- **Pursuit Point**: Up to 15 points can be stored at a time.
- **Full Pursuit**: During this phase, \[Pursuit\] characters can consume \[Pursuit Point\] of their Afflatus to cast their \[Pursuit Incantation\] (up to \[Pursuit Point\] x10 per Full Pursuit).

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Marsha | 玛尔纱 | 瑪爾紗 | マルシャ | 마샤 |

## Mechanics in detail

- In version 3.8, the 30% DMG Taken Reduction of Marsha's Shield applies to the whole of a single attack that breaks the Shield: an ally with 10000 HP and a 5000 Shield who takes 14000 damage has all 14000 reduced.[^1]

[^1]: [欧米嘉·风焰's reply in 回声谣机制测试 (NGA, 2026-06-19)](https://bbs.nga.cn/read.php?pid=872216260)
