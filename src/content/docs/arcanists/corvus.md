---
title: "Corvus"
description: "Corvus is a 6-star Intellect arcanist who deals Mental DMG and builds a team-buffing array with Dynamo."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Her follow-up attack Sew It All Up deals its extra damage only at Pulsing Field Lv.2 and Lv.3, which need 50 and 120 Dynamo poured into the field."
lastVerified: 2026-11-22
aliases:
  - "告死鳥"
  - "告死鸟"
  - "コルヴス"
  - "코르부스"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Corvus.png"
    url: https://reverse1999.fandom.com/wiki/File:Corvus.png
  - title: "Image file, uploaded 2025-12-12"
    url: https://static.wikia.nocookie.net/reverse1999/images/f/f3/Corvus.png/revision/latest?cb=20251212035921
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
  - title: "Reverse: 1999 Wiki (Fandom), Corvus, revision 84975"
    url: https://reverse1999.fandom.com/wiki/Corvus?oldid=84975
  - title: "告死鸟机制测试及告死鸟电能队行动轴 (NGA, 欧米嘉·风焰, 2025-10-09)"
    url: https://bbs.nga.cn/read.php?tid=45302553
  - title: "欧米嘉·风焰's reply in 告死鸟机制测试及告死鸟电能队行动轴 (NGA, 2025-10-09)"
    url: https://bbs.nga.cn/read.php?pid=843270633
---

![Corvus, full-length art](/art/characters/corvus.webp)

| Field | Value |
| --- | --- |
| Rarity | 6 stars |
| Afflatus | Intellect |
| Damage | Mental |
| Tags | DPS, Dynamo, Channel, Array |
| Birthday | August 2 |
| Resonance Patterns | [Cross-shaped set](/systems/resonance/): Elucidation, Genuinity, Stupefaction, Aspirational, Hyperphrenia |
| Psychubes recommended in game | [Bitter March of the Living](/psychubes/bitter-march-of-the-living/) |
| Mainland release | 2025-10-09 |
| Global release | 2026-01-01 |
| Garments | [Burning Away Tears](/garments/store/) |
| Profile | [Cover, items, stories, garments and voice lines](/arcanists/corvus/profile/) |

## Stats

| Insight | Level | HP | ATK | Reality DEF | Mental DEF | Critical Technique |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,419 | 261 | 111 | 111 | 327 |
| 0 | 30 | 2,154 | 396 | 168 | 168 | 327 |
| 1 | 40 | 3,611 | 664 | 281 | 281 | 370 |
| 2 | 50 | 5,385 | 989 | 419 | 419 | 413 |
| 3 | 60 | 6,336 | 1,163 | 492 | 492 | 456 |

Each Insight stage adds 13.4% of the level 1 value, rounded down; the rows include it. Psychubes and Resonance add to these base values.

## Incantations

### Arc-Threaded Shot

**Rank 1**: 1-target attack. Deals 200% Mental DMG. Gains 2 stacks of \[Electric Arc\]. Inflicts 1 stack of \[Breaking Point\] on the target hit.

**Rank 2**: 1-target attack. Deals 300% Mental DMG. Gains 4 stacks of \[Electric Arc\]. Inflicts 1 stack of \[Breaking Point\] on the target hit.

**Rank 3**: 1-target attack. Deals 500% Mental DMG. Gains 8 stacks of \[Electric Arc\]. Inflicts 1 stack of \[Breaking Point\] on the target hit.

### Rosy Cracks

**Rank 1**: Self channel. Enters \[Stitching\] status for 2 rounds. Inflicts \[Welding\] on the enemy target.

If the target is already under \[Welding\], inflicts 1 stack of \[Breaking Point\] on them and grants 2 stacks of \[Electric Arc\] to self.

**Rank 2**: Self channel. Enters \[Stitching\] status for 2 rounds. Inflicts \[Welding\] on the enemy target.

If the target is already under \[Welding\], inflicts 1 stack of \[Breaking Point\] on them and grants 4 stacks of \[Electric Arc\] to self.

**Rank 3**: Self channel. Enters \[Stitching\] status for 2 rounds. Inflicts \[Welding\] on the enemy target.

If the target is already under \[Welding\], inflicts 1 stack of \[Breaking Point\] on them and grants 8 stacks of \[Electric Arc\] to self.

## Ultimate: Sewn into Forever

1-target attack. Deals 700% Mental DMG. Inflicts 1 stack of \[Breaking Point\] on the target. Triggers \[Sew It All Up\] 1 time.

## Inheritance

**Insight 0 · Precognition**: When entering battle, gains \[Amplified Surge\].

After actively taking an action, gains 10 stacks of \[Dynamo\].

At the start of the round, if not under a \[Pulsing Field\] of any level, deploy \[Pulsing Field Lv.1\].

Ultimate does not take up the allied Incantation Draw Limit.

**Insight 1 · Forward March**: When \[Pulsing Field Lv.3\] ends, every 2 stacks of \[Electric Arc\] are converted into 1 stack of \[Dynamo\] and 2 stacks of \[Flickering Arc\].

**Insight 2 · Forward March II**: Critical Rate +10% when entering battle.

**Insight 3 · Forward March III**: When the target under the \[Welding\] status retreats, inflicts \[Welding\] along with the same stacks of \[Breaking Point\] on the enemy with the lowest HP percentage (boss prioritized).

| Insight | Max level | Materials |
| --- | --- | --- |
| 1 | 40 | Sharpodonty 18,000; Page of Mineral Wealth ×3; Page of Starlit Ascent ×3; Spell of Banishing ×6; Cicada Wings ×6 |
| 2 | 50 | Sharpodonty 40,000; Scroll of Mineral Wealth ×5; Scroll of Starlit Ascent ×5; Rough Silver Ingot ×4; Red Lacquer Slab ×5 |
| 3 | 60 | Sharpodonty 200,000; Tome of Mineral Wealth ×8; Tome of Starlit Ascent ×8; Wyrmling Skeleton ×6; Rheingold ×3 |

## Portrait

**Portrait 1**: **Sewn into Forever**: Mental DMG dealt increased to 1200%. Stacks of \[Breaking Point\] inflicted increased to 2. \[Welding\]'s Mental DEF reduction effect increased to -2% for each attack, stackable up to -100%.

**Portrait 2**: **Sewn into Forever**: Triggers \[Sew It All Up\] 2 times.

**Portrait 3**: **Rosy Cracks**: \[Sew It All Up\]'s Mental DMG dealt increased to 500%; additional Mental DMG under \[Pulsing Field Lv.2\]/\[Pulsing Field Lv.3\] increased to 300%/700%.

**Portrait 4**: **Rosy Cracks**: \[Sew It All Up\]'s additional Mental DMG per \[Electric Arc\] stack under \[Pulsing Field Lv.2\] increased to 8%; additional Mental DMG per \[Electric Arc\] or \[Flickering Arc\] stack under \[Pulsing Field Lv.3\] increased to 8%.

**Portrait 5**: **Arc-Threaded Shot**: Stacks of \[Electric Arc\] gained at rank 1/2/3 **Rosy Cracks** increased to 4/8/16. \[Electric Arc\] stack limit raised to 80. \[Flickering Arc\] stack limit raised to 320.

## Statuses

- **Electric Arc**: ATK +0.3%, up to 60 stacks.
- **Breaking Point**: Consumed when being attacked by \[Sew It All Up\] to trigger an additional effect.
- **Stitching**: At the end of the round, triggers \[Sew It All Up\] (effect based on \[Pulsing Field\] level). When gained repeatedly, the duration of the status extends accordingly.
- **Welding**: When the carrier is attacked, Corvus gains 1 stack of \[Electric Arc\]; if the attack deals Mental DMG, suffers Mental DEF -1%, stackable up to -50%, and Corvus gains 1 extra stack of \[Electric Arc\]. \[Sew It All Up\] prioritizes the target with \[Welding\] (up to 1 at a time).
- **Sew It All Up**: 1-target attack. Deals 400% Mental DMG. This attack benefits from Ultimate Might at a 100% rate. Transfers up to 20 stacks of \[Dynamo\] into \[Pulsing Field\]. This attack counts as an extra action.

  If under \[Pulsing Field Lv.1\], consumes 1 stack of \[Breaking Point\] on the target to gain 3 stacks of \[Electric Arc\].

  If under \[Pulsing Field Lv.2\], deals an additional 200% Mental DMG; consumes 1 stack of \[Breaking Point\] on the target to deal 5% increased Mental DMG for every stack of \[Electric Arc\] owned.

  If under \[Pulsing Field Lv.3\], deals an additional 600% Mental DMG; consumes 1 stack of \[Breaking Point\] on the target to deal 5% increased Mental DMG and benefit from Ultimate Might at a +0.3% rate for every stack of \[Electric Arc\] or \[Flickering Arc\] owned.
- **Amplified Surge**: When reaching \[Pulsing Field Lv.3\], gains Moxie +3. When under \[Pulsing Field Lv.3\], gains Max Moxie +5 and immunity to Control effects.
- **Dynamo**: A product of technology used for meticulous machinery (up to 30 stacks, undispellable).
- **Pulsing Field**: At the start of the round, Pulsing Field upgrades based on the \[Dynamo\] transferred into it. At 50+, upgrades into \[Pulsing Field Lv.2\]. At 120+, upgrades into \[Pulsing Field Lv.3\]. When Pulsing Field disappears, all \[Dynamo\] transferred into it are also cleared.
- **Pulsing Field Lv.1**: All allies gain DMG Bonus +15% for 3 rounds.
- **Pulsing Field Lv.3**: All allies gain Ultimate Might +35%, Incantation Might +25%, and DMG Bonus +15% for 2 rounds.
- **Flickering Arc**: ATK +0.3%, up to 240 stacks (undispellable).
- **Pulsing Field Lv.2**: All allies gain Incantation Might +25% and DMG Bonus +15% for 3 rounds.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Corvus | 告死鸟 | 告死鳥 | コルヴス | 코르부스 |

## Mechanics in detail

- In version 3.1, on entering Pulsing Field Lv.3 Corvus's Max Moxie +5 applies before the Moxie +3 of Amplified Surge, so none of it is wasted; when the field leaves Lv.3, any Moxie above 5 is lost.[^1]
- In version 3.1, the immunity to Control from Amplified Surge also removes Control that Corvus already has when she gains it, unlike Immunity, which does not remove effects already inflicted; it is a hidden status with no icon, and Control that a stage effect inflicts on the team at the start of the round is removed from her when the field then upgrades to Lv.3.[^1]
- In version 3.1, Insight 1 converts Electric Arc whenever Pulsing Field Lv.3 ends by any means, including at once when another Array such as [Semmelweis](/arcanists/semmelweis/)'s replaces it, and the Dynamo is rounded down: 31 stacks of Electric Arc give 15 Dynamo.[^1]
- In version 3.1, Welding's Mental DEF reduction starts at 0% rather than at 1%; moving Welding to another enemy, by Insight 3 or by casting Rosy Cracks on a new target, resets its stacks, while Breaking Point moved by Insight 3 adds to the stacks the new target already has; once the current wave is cleared, Insight 3 cannot move Welding to the next wave.[^1]
- In version 3.1, the Electric Arc that Welding grants for an attack requires the target to survive it: Sew It All Up under Pulsing Field Lv.1 against a Welding target gives 5 stacks if the target survives and 3 if it dies.[^1]
- In version 3.1, Sew It All Up is Corvus's only way of transferring Dynamo into the field, and the 10 Dynamo Precognition gives her after she casts her Ultimate arrive before the Ultimate's Sew It All Up transfers up to 20: at 30 Dynamo those 10 are lost to the cap, the Ultimate's attack transfers 20 and the end-of-round attack the remaining 10.[^1]
- In version 3.1, the Ultimate's own hit and the Sew It All Up it triggers each count as a separate attack for Welding.[^1]
- In version 3.1, Welding grants Electric Arc per attack, not per instance of damage, so additional damage added to an attack, such as [Flutterpage](/arcanists/flutterpage/)'s, grants no more even when it is Mental.[^2]

[^1]: [告死鸟机制测试及告死鸟电能队行动轴 (NGA, 欧米嘉·风焰, 2025-10-09)](https://bbs.nga.cn/read.php?tid=45302553)
[^2]: [欧米嘉·风焰's reply in 告死鸟机制测试及告死鸟电能队行动轴 (NGA, 2025-10-09)](https://bbs.nga.cn/read.php?pid=843270633)
