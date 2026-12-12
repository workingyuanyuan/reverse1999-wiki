---
title: "Argus"
description: "Argus is a 6-star Plant arcanist who deals Reality DMG, strips enemy buffs and lowers enemy defenses."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Her extra Grave Digger shot comes from the Insight III passive and is added only in a round whose incantations total 3 ranks or more."
lastVerified: 2026-11-22
aliases:
  - "阿爾古斯"
  - "阿尔古斯"
  - "アルゴス"
  - "아르고스"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Argus.png"
    url: https://reverse1999.fandom.com/wiki/File:Argus.png
  - title: "Image file, uploaded 2024-08-30"
    url: https://static.wikia.nocookie.net/reverse1999/images/2/26/Argus.png/revision/latest?cb=20240830025237
sources:
  - title: "re1999-data-global, global client 111.0.1077: character, skill and Euphoria tables"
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
  - title: "Reverse: 1999 Wiki (Fandom), Argus, revision 84951"
    url: https://reverse1999.fandom.com/wiki/Argus?oldid=84951
  - title: "【重返未来1999】马库斯与水星的连接桥梁？——阿尔古斯0塑造全面评测丨机制详解 技能解析 配队 心相＆共鸣 (Bilibili, 春风满马, 2024-08-29)"
    url: https://www.bilibili.com/video/BV1Rw4m1k7eL/
  - title: "阿尔古斯机制测试(3星追击无法被暴击溢出转暴击创伤影响) (NGA, 欧米嘉·风焰, 2024-08-29)"
    url: https://bbs.nga.cn/read.php?tid=41462414
  - title: "欧米嘉·风焰's reply in 阿尔古斯机制测试(3星追击无法被暴击溢出转暴击创伤影响) (NGA, 2024-08-29)"
    url: https://bbs.nga.cn/read.php?pid=779674081
  - title: "欧米嘉·风焰's reply in 阿尔古斯机制测试(3星追击无法被暴击溢出转暴击创伤影响) (NGA, 2024-08-29)"
    url: https://bbs.nga.cn/read.php?pid=779778373
---

![Argus, full-length art](/art/characters/argus.webp)

| Field | Value |
| --- | --- |
| Rarity | 6 stars |
| Afflatus | Plant |
| Damage | Reality |
| Tags | DPS, Rank Up, Support, Remove Buffs |
| Birthday | December 11 |
| Resonance Patterns | [Z-shaped set](/systems/resonance/): Elucidation, Genuinity, Mercy, Equanimity, Equibalance |
| Psychubes recommended in game | [Stray Off the Path](/psychubes/stray-off-the-path/), [Outside the City](/psychubes/outside-the-city/), [Thunderous Applause](/psychubes/thunderous-applause/) |
| Mainland release | 2024-08-29 |
| Global release | 2024-12-26 |
| Garments | [Starbound Bounty Hunter](/garments/store/) |
| Profile | [Cover, items, stories, garments and voice lines](/arcanists/argus/profile/) |

## Stats

| Insight | Level | HP | ATK | Reality DEF | Mental DEF | Critical Technique |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,508 | 241 | 121 | 117 | 368 |
| 0 | 30 | 2,289 | 367 | 183 | 178 | 368 |
| 1 | 40 | 3,837 | 614 | 307 | 297 | 417 |
| 2 | 50 | 5,722 | 916 | 458 | 443 | 466 |
| 3 | 60 | 6,732 | 1,077 | 538 | 520 | 515 |

Each Insight stage adds 13.4% of the level 1 value, rounded down; the rows include it. Psychubes and Resonance add to these base values.

## Incantations

### Shotgun Shower

**Rank 1**: 1-target attack. Deals 160% Reality DMG, then grants \[Empower Incantation I\] to self for 1 round.

**Rank 2**: 1-target attack. Deals 280% Reality DMG, then grants \[Empower Incantation II\] to self for 1 round.

**Rank 3**: 1-target attack. Deals 450% Reality DMG, then grants \[Empower Incantation II\] to self for 2 rounds.

### Penetrating Eye

**Rank 1**: 1-target debuff. Dispels all \[Stats Up\] and \[Pos Status\] on the target, then inflicts \[Pinpointed\] on the target for 3 rounds. Only 1 \[Pinpointed\] debuff can exist on the field at a time.

**Rank 2**: 1-target debuff. Dispels all \[Stats Up\] and \[Pos Status\] on the target, then inflicts 5 stacks of \[Pinpointed\] on the target for 3 rounds. Only 1 \[Pinpointed\] debuff can exist on the field at a time.

**Rank 3**: 1-target debuff. Dispels all \[Stats Up\] and \[Pos Status\] on the target, then inflicts 10 stacks of \[Pinpointed\] on the target for 3 rounds. Only 1 \[Pinpointed\] debuff can exist on the field at a time.

## Ultimate: No Mark Unstruck

1-target attack. Deals 500% Reality DMG to the target. Right before attacking, if the target is in the \[Pinpointed\] status, increase the \[Pinpointed\] status by 5 stacks, refresh the duration of the entire stack, and grant Penetration Rate +30% and Critical Rate +30% to this attack.

## Inheritance

**Insight 1 · Miracle of a Hundred Eyes**: After Argus casts a rank 1/2/3 incantation, grant DMG Dealt +10%/15%/25% to all allies for 2 rounds.

**Insight 2 · Miracle of a Hundred Eyes II**: Critical Rate +10% when entering battle.

**Insight 3 · Miracle of a Hundred Eyes III**: Right before the incantations in the AP Area resolve, add a ranked incantation \[Grave Digger\] to the spell queue based on the total ranks of the incantations played this round. This attack is considered an extra action and prioritizes targets with \[Pinpointed\].

3-4 Ranks: Adds a rank 1 incantation. 1-target attack, deals 100% Reality DMG.

5-6 Ranks: Adds a rank 2 incantation. 1-target attack, deals 150% Reality DMG and gains Moxie +1 for self.

7+ Ranks: Adds a rank 3 incantation. 1-target attack, deals 300% Reality DMG and gains Moxie +1 for self. This attack is always a critical hit.

| Insight | Max level | Materials |
| --- | --- | --- |
| 1 | 40 | Sharpodonty 18,000; Page of Plantal Vimen ×6; Shattered Bones ×6; Liquefied Terror ×5 |
| 2 | 50 | Sharpodonty 40,000; Scroll of Plantal Vimen ×10; Perpetual Cog ×5; Winged Key ×6 |
| 3 | 60 | Sharpodonty 200,000; Tome of Plantal Vimen ×16; Goldbell Spirit Bottle ×6; Fruit of Good and Evil ×3 |

## Portrait

**Portrait 1**: **Miracle of a Hundred Eyes**: At incantation rank 1/2/3, the Reality DMG of \[Grave Digger\] is increased to 150%/250%/400%.

**Portrait 2**: **Penetrating Eye**: The base effect of \[Pinpointed\] is increased to 20%, and each stack beyond the first now inflicts an additional DMG Taken Reduction -2.5% and Critical DEF -2.5%.

**Portrait 3**: **Miracle of a Hundred Eyes**: At incantation rank 1/2/3, the Reality DMG of \[Grave Digger\] is increased to 200%/350%/500%.

**Portrait 4**: **Penetrating Eye**: The base effect of \[Pinpointed\] is increased to 25%, and each stack beyond the first now inflicts an additional DMG Taken Reduction -3% and Critical DEF -3%.

**Portrait 5**: **No Mark Unstruck** now deals 700% Reality DMG.

## Euphoria

**Epiphany 1, level 1**: After actively taking an action, gains 5 stacks of \[Incantation Bullet\].

**Epiphany 1, level 2**: \[Grave Digger\] New Effect: After attacking, grants rank +1 to a random own incantation. At rank 3, \[Grave Digger\] grants rank +1 to an additional random own incantation.

**Epiphany 1, level 3**: **No Mark Unstruck** New Effect: Deals an additional (base Reality DMG x80%) Reality DMG to the target if they are \[Pinpointed\].

**Epiphany 1, level 4**: \[Grave Digger\] New Effect: For every rank in the AP Area (up to 10 counted), \[Grave Digger\] deals 50% additional Reality DMG, grants 1 stack of \[Ceremonious: Ultimate Might\] to self, and has a 10% chance to cast \[Grave Digger\] an extra time.

## Statuses

- **Empower Incantation I**: At the start of the round, a random incantation gains rank +1.
- **Empower Incantation II**: At the start of the round, 2 random incantations gain rank +1.
- **Pinpointed**: DMG Taken Reduction -15%, Critical DEF -15%.

  Each stack beyond the first inflicts an additional DMG Taken Reduction -2% and Critical DEF -2%.

  After being attacked by a rank 1/2/3/rankless incantation, 2/3/4/1 stacks are added to this status. The existing stacks do not refresh in duration when new stacks are added this way; stacks up to 15 times.
- **Grave Digger**: 1-target attack. At rank 1/2/3, deals 100%/150%/300% Reality DMG. At rank 2 and higher, gain Moxie +1 for self. At rank 3, this attack is always a critical hit.
- **Incantation Bullet**: When attacking, Incantation Might +25%.
- **Ceremonious: Ultimate Might**: Ultimate Might +3% (up to 100 stacks, undispellable, disappears after casting an Ultimate).

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Argus | 阿尔古斯 | 阿爾古斯 | アルゴス | 아르고스 |

## Mechanics in detail

- In version 2.1, a target with Pinpointed shows a crosshair-like icon with two numbers to its right: the upper one is Pinpointed's duration in rounds and the lower one is its stacks.[^1]
- In version 2.1, the rankless attacks that add 1 stack of Pinpointed are, in general, each arcanist's Ultimate and extra attacks such as [37](/arcanists/37/)'s Supplementary Formula, [Isolde](/arcanists/isolde/)'s Intermezzo and [J](/arcanists/j/)'s Tempering.[^1]
- In version 2.1, the DMG bonus of Miracle of a Hundred Eyes is a Stats Up that is applied only after Argus's action resolves, so it does not raise the damage of the incantation that triggers it.[^2]
- In version 2.1, Miracle of a Hundred Eyes needs only a ranked incantation to be used, not actively cast, so Grave Digger triggers it, while the Ultimate, which has no rank, does not.[^2]
- In version 2.1, when Miracle of a Hundred Eyes is triggered again, the higher bonus is kept first and the longer duration second, so a rank 1 Grave Digger cannot refresh the 15% bonus that a rank 2 one granted.[^2]
- In version 2.1, Grave Digger is never actively cast, so it earns no Moxie for being played and gives Moxie only through the +1 Moxie of its rank 2 and rank 3 effects.[^2]
- In version 2.1, Grave Digger counts among the incantations that raise the extra multiplier of [Mercuria](/arcanists/mercuria/)'s Restless Souls.[^2]
- In version 2.1, Grave Digger attacks a random enemy when no enemy is Pinpointed, and its preference for a Pinpointed target overrides Taunt.[^2]
- In version 2.1, [Vila](/arcanists/vila/)'s Precast Incantation Song of Inspiration shows as rank 3 but does not count toward the total rank that decides Grave Digger.[^2]
- In version 2.1, effects that convert overflowing Critical Rate into Critical DMG do not apply to the rank 3 Grave Digger, although its hit is a guaranteed critical.[^2]
- In version 2.1, Pinpointed is a Neg Status that can be dispelled; casting Penetrating Eye on a target that already has it resets the duration but keeps the stacks, and a rank 1 cast adds 1 stack to the 1 stack a target shows when it first gains Pinpointed.[^2]
- In version 2.1, 1 stack of Pinpointed lowers DMG Taken Reduction and Critical DEF by the base 15% only, not 17%, and 15 stacks lower DMG Taken Reduction by 43%, not 45%.[^2]
- In version 2.1, [Vila](/arcanists/vila/)'s Song of Passion works on Grave Digger, raising the multiplier of a rank 1 Grave Digger from 100% to 150%.[^3]
- In version 2.1, the rank of Grave Digger is fixed the moment it joins the spell queue at the start of the action, so ranks that [Mercuria](/arcanists/mercuria/)'s Rank Up raises later in that same queue do not count toward it.[^4]

[^1]: [【重返未来1999】马库斯与水星的连接桥梁？——阿尔古斯0塑造全面评测丨机制详解 技能解析 配队 心相＆共鸣 (Bilibili, 春风满马, 2024-08-29)](https://www.bilibili.com/video/BV1Rw4m1k7eL/)
[^2]: [阿尔古斯机制测试(3星追击无法被暴击溢出转暴击创伤影响) (NGA, 欧米嘉·风焰, 2024-08-29)](https://bbs.nga.cn/read.php?tid=41462414)
[^3]: [欧米嘉·风焰's reply in 阿尔古斯机制测试(3星追击无法被暴击溢出转暴击创伤影响) (NGA, 2024-08-29)](https://bbs.nga.cn/read.php?pid=779674081)
[^4]: [欧米嘉·风焰's reply in 阿尔古斯机制测试(3星追击无法被暴击溢出转暴击创伤影响) (NGA, 2024-08-29)](https://bbs.nga.cn/read.php?pid=779778373)
