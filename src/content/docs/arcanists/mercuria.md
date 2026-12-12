---
title: "Mercuria"
description: "Mercuria is a 6-star Spirit arcanist who deals Mental DMG and stacks Cosmic Energy, a team damage buff."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Each stack of Cosmic Energy expires on its own after 2 rounds (3 from Portrait 5); her Insight 3 team buffs need 9 and 16 stacks at the start of the round."
lastVerified: 2026-11-22
aliases:
  - "環狀水星"
  - "环状水星"
  - "マーキュリア"
  - "머큐리아"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Mercuria.png"
    url: https://reverse1999.fandom.com/wiki/File:Mercuria.png
  - title: "Image file, uploaded 2024-07-05"
    url: https://static.wikia.nocookie.net/reverse1999/images/f/fa/Mercuria.png/revision/latest?cb=20240705093508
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
  - title: "Reverse: 1999 Wiki (Fandom), Mercuria, revision 85023"
    url: https://reverse1999.fandom.com/wiki/Mercuria?oldid=85023
  - title: "【重返未来1999】「新力场」下的泛用辅助？——环状水星0塑造全面评测丨机制详解 技能解析 角色定位 心相＆共鸣 (Bilibili, 春风满马, 2024-07-18)"
    url: https://www.bilibili.com/video/BV1Fr421M7Fo/
  - title: "环状水星机制测试 (NGA, 欧米嘉·风焰, 2024-07-20)"
    url: https://bbs.nga.cn/read.php?tid=40938525
  - title: "欧米嘉·风焰's reply in 环状水星机制测试 (NGA, 2024-07-20)"
    url: https://bbs.nga.cn/read.php?pid=771684763
---

![Mercuria, full-length art](/art/characters/mercuria.webp)

| Field | Value |
| --- | --- |
| Rarity | 6 stars |
| Afflatus | Spirit |
| Damage | Mental |
| Tags | Support, Rank Up, DPS |
| Birthday | February 18 |
| Resonance Patterns | [Cross-shaped set](/systems/resonance/): Elucidation, Genuinity, Stupefaction, Aspirational, Hyperphrenia |
| Psychubes recommended in game | [One with the Flow](/psychubes/one-with-the-flow/), [Starlight Wellspring](/psychubes/starlight-wellspring/) |
| Mainland release | 2024-07-18 |
| Global release | 2024-10-31 |
| Garments | [Midnight Mistmancer](/garments/pass/), [The Nightmare's Carol](/garments/store/) |
| Profile | [Cover, items, stories, garments and voice lines](/arcanists/mercuria/profile/) |

## Stats

| Insight | Level | HP | ATK | Reality DEF | Mental DEF | Critical Technique |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,419 | 256 | 115 | 120 | 409 |
| 0 | 30 | 2,154 | 389 | 174 | 181 | 409 |
| 1 | 40 | 3,611 | 652 | 291 | 304 | 463 |
| 2 | 50 | 5,385 | 972 | 434 | 453 | 517 |
| 3 | 60 | 6,336 | 1,143 | 510 | 533 | 571 |

Each Insight stage adds 13.4% of the level 1 value, rounded down; the rows include it. Psychubes and Resonance add to these base values.

## Incantations

### Restless Souls

**Rank 1**: 1-target attack. Deals 160% Mental DMG to an enemy and recovers (the user's ATK x50%) HP for the ally with the lowest HP. For each rank 2/3 incantation in the AP Area, deals an additional 30%/50% Mental DMG, up to a maximum of 250%.

**Rank 2**: 1-target attack. Deals 240% Mental DMG to an enemy and recovers (the user's ATK x50%) HP for the ally with the lowest HP. For each rank 2/3 incantation in the AP Area, deals an additional 30%/50% Mental DMG, up to a maximum of 250%.

**Rank 3**: 1-target attack. Deals 400% Mental DMG to an enemy and recovers (the user's ATK x50%) HP for the ally with the lowest HP. For each rank 2/3 incantation in the AP Area, deals an additional 30%/50% Mental DMG, up to a maximum of 250%.

### Self-Focusing

**Rank 1**: Mass buff. Grants Critical Rate +20% to all allies for 2 rounds. Gain 4 additional stacks of \[Cosmic Energy\] for self for 2 rounds.

**Rank 2**: Mass buff. Grants Critical Rate +25% to all allies for 2 rounds. Gain 5 additional stacks of \[Cosmic Energy\] for self for 2 rounds.

**Rank 3**: Mass buff. Grants Critical Rate +30% to all allies for 2 rounds. Gain 6 additional stacks of \[Cosmic Energy\] for self for 2 rounds.

## Ultimate: Morning Star for the Night

Mass attack. Dispels 2 random \[Stats Up\] and \[Pos Status\] effects on all enemies, then deals 400% Mental DMG to the targets. Grants \[Rank Up\] to all allies for 2 rounds.

## Inheritance

**Insight 1 · Lengthy Journey**: When entering battle, gain 8 stacks of \[Cosmic Energy\] for 2 rounds; after an ally casts a rank 1/2/3 incantation, gain 2/3/4 stacks of Cosmic Energy for self, to a maximum of 25 stacks.

When entering battle, for each ally of the Natural Afflatus, gain Moxie +1 for self, up to a maximum of Moxie +3.

**Insight 2 · Lengthy Journey II**: ATK +5% when entering battle.

**Insight 3 · Lengthy Journey III**: At the start of the round, if holding 9 or more stacks of \[Cosmic Energy\], grant Critical DMG +30% to all allies for 1 round; if holding 16 or more stacks of Cosmic Energy, grant an additional Incantation Might +20% to all allies for 2 rounds.

At the end of the round, if allies have casted two or more rank 3 incantations for that round, gain Moxie +1 for self.

| Insight | Max level | Materials |
| --- | --- | --- |
| 1 | 40 | Sharpodonty 18,000; Page of Plantal Vimen ×3; Page of Beastly Thirst ×3; Silver Ore ×6; Cicada Wings ×6 |
| 2 | 50 | Sharpodonty 40,000; Scroll of Plantal Vimen ×5; Scroll of Beastly Thirst ×5; Liquefied Terror ×5; Golden Grass Incense ×5 |
| 3 | 60 | Sharpodonty 200,000; Tome of Plantal Vimen ×8; Tome of Beastly Thirst ×8; Wyrmling Skeleton ×6; Serpent Scepter ×3 |

## Portrait

**Portrait 1**: **Lengthy Journey**: At the end of the round, now if allies have casted two or more rank 2 incantations for that round, gain Moxie +1 for self.

**Portrait 2**: **Lengthy Journey**: Critical DMG increase is now +50% and Incantation Might increase is now +30%.

**Portrait 3**: **Lengthy Journey**: \[Cosmic Energy\]'s stack limit is increased to 30. The DMG Dealt granted by each stack is increased to +2.5%.

**Portrait 4**: **Morning Star for the Night**: Mental DMG is increased to 475%, and extends \[Rank Up\] by +1 round.

**Portrait 5**: **Lengthy Journey**: Extends \[Cosmic Energy\] by +1 round. The DMG Dealt granted by each stack is increased to +3%.

## Euphoria

**Epiphany 1, level 1**: **Restless Souls**: For each rank 2/3 incantation in the AP Area, deals an additional 100%/200% Mental DMG, up to a maximum of 1000%.

Rank 3 **Restless Souls** New Effects Added: After attacking, gains \[Preparation · Mercuria\] and \[Simplified Ritual\].

**Epiphany 1, level 2**: **Self-Focusing**: The duration of all allies' Critical Rate buff increased to 3 rounds.

New Effects Added: At the start of the round, gains rank +1 for a random own incantation.

**Epiphany 1, level 3**: **Morning Star for the Night** New Effects Added: When attacking, for each stack of \[Cosmic Energy\], deals an additional (base Mental DMG x20%) Mental DMG and gains Ultimate Might +3%.

**Epiphany 1, level 4**: \[Rank Up\] New Effects Added: When attacking with a rank 3 incantation:

DMG Dealt +(DMG bonus gained from Mercuria's current \[Cosmic Energy\] x40%).

If under \[Incantation Might Up\], Incantation Might +(Incantation Might bonus gained from Mercuria's current \[Cosmic Energy\] x40%).

If under \[Critical DMG Up\], Critical DMG +(Critical DMG bonus from Mercuria's \[Cosmic Energy\] x40%).

## Statuses

- **Cosmic Energy**: \[Force Field\]: Each stack grants DMG Dealt +2% to all allies (stackable up to 25 times, each stack is timed independently, undispellable).
- **Rank Up**: When the incantation is subject to rank calculations, its rank is increased by an extra 1 (the incantation's inherent effects are unaffected).
- **Preparation · Mercuria**: At the start of the next round, generate a rank 2 Precast Incantation - Restless Souls.
- **Simplified Ritual**: When casting an Ultimate, no AP is consumed. Removed after actively casting an Ultimate.
- **Force Field**: The holder is granting effects to the relevant characters. Disappears when defeated.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Mercuria | 环状水星 | 環狀水星 | マーキュリア | 머큐리아 |

## Mechanics in detail

- In version 2.0, the DMG Bonus from Cosmic Energy stacks with the DMG Bonus that [An-an Lee](/arcanists/an-an-lee/) and [Necrologist](/arcanists/necrologist/) give.[^1]
- In version 2.0, a special incantation such as [Vila](/arcanists/vila/)'s Song of Inspiration shows rank 3 but adds no Cosmic Energy stacks through Insight 1 · Lengthy Journey.[^1]
- In version 2.0, Insight 1 · Lengthy Journey also counts extra actions that have a rank and are cast passively, so they give Cosmic Energy stacks: for example the incantations that [Windsong](/arcanists/windsong/) and [Kaalaa Baunaa](/arcanists/kaalaa-baunaa/) follow up with after their Ultimates, and the Conservation of Energy that [Lucy](/arcanists/lucy/) follows up with after her Ultimate or after defeating an enemy, and the Bottoms Up that [Jiu Niangzi](/arcanists/jiu-niangzi/) follows up with through Tipsy.[^1]
- In version 2.0, [37](/arcanists/37/)'s Supplementary Formula, [Getian](/arcanists/getian/)'s Admonition, [Isolde](/arcanists/isolde/)'s Intermezzo, [Semmelweis](/arcanists/semmelweis/)'s Truth Revealed and [J](/arcanists/j/)'s Tempering count as incantations but have no rank, so they give no Cosmic Energy stacks through Insight 1 · Lengthy Journey.[^1]
- In version 2.0, the Cosmic Energy gained when an incantation is cast takes effect at once, so it already raises the damage of the incantations cast after it.[^1]
- In version 2.0, at the start of a round the duration of Cosmic Energy stacks is settled first, so stacks whose duration has run out are lost before Insight 3 · Lengthy Journey III checks the stack count.[^1]
- In version 2.0, Rank Up shows as an extra blue cross-shaped star in the rank bar at the top of an incantation card; with it, a rank 1 incantation counts as rank 2 and a rank 2 as rank 3, while a rank 3 still counts as rank 3.[^1]
- In version 2.0, special incantations that cannot be placed in the AP Area and so use no action, such as [Vila](/arcanists/vila/)'s, do not count as AP Area incantations for the extra damage of Restless Souls.[^1]
- In version 2.0, the Critical DMG and Incantation Might increases of Insight 3 and the Critical Rate increase of Self-Focusing are Stats Up.[^2]
- In version 2.0, at the 25-stack limit, newly gained Cosmic Energy stacks with more rounds left replace older stacks with fewer, unlike a similar mechanic of [Ms. NewBabel](/arcanists/ms-newbabel/): with 20 stacks and 10 more gained, 10 remain at the start of the next round.[^2]
- In version 2.0, Insight 3 and [Jiu Niangzi](/arcanists/jiu-niangzi/)'s Insight 3 trigger in the same step at the start of the round, in team order; if Mercuria stands before a Portrait 5 [Jiu Niangzi](/arcanists/jiu-niangzi/), her 20% Incantation Might comes first, and the 25% that [Jiu Niangzi](/arcanists/jiu-niangzi/) gives does not replace it.[^2]
- In version 2.0, the Moxie of Insight 3 is checked only at the end of the allied round, so rank 3 incantations cast in the enemy round, such as [Lucy](/arcanists/lucy/)'s follow-ups set off by a riposte, do not count toward it.[^2]
- In version 2.0, a follow-up of [Lucy](/arcanists/lucy/) set off when [Getian](/arcanists/getian/)'s Admonition defeats an enemy at the end of the allied round still counts toward the Moxie of Insight 3.[^3]
- In version 2.0, the bonus of Restless Souls is fixed once the cards of the AP Area are chosen, whatever order they are played in, and the card counts itself: a rank 2 Restless Souls deals at least 270%.[^2]
- In version 2.0, two follow-ups of [Lucy](/arcanists/lucy/) under Rank Up count as rank 3 incantations for the Moxie of Insight 3, but a bug gives them the rank 2 bonus of [Vila](/arcanists/vila/)'s Song of Passion instead of the rank 3 one.[^2]

[^1]: [【重返未来1999】「新力场」下的泛用辅助？——环状水星0塑造全面评测丨机制详解 技能解析 角色定位 心相＆共鸣 (Bilibili, 春风满马, 2024-07-18)](https://www.bilibili.com/video/BV1Fr421M7Fo/)
[^2]: [环状水星机制测试 (NGA, 欧米嘉·风焰, 2024-07-20)](https://bbs.nga.cn/read.php?tid=40938525)
[^3]: [欧米嘉·风焰's reply in 环状水星机制测试 (NGA, 2024-07-20)](https://bbs.nga.cn/read.php?pid=771684763)

## Edition differences

- Epiphany 1, level 4: on the mainland client the Incantation Might and Critical DMG that Rank Up adds are 40% of Mercuria's own Incantation Might Up and Critical DMG Up; the global client's text takes both from her Cosmic Energy.
