---
title: "Lopera"
description: "Lopera is a 6-star Beast support who deals Reality DMG, inflicts Burn and arms allies with Bullets."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Double Backups gives Incantation Bullets only to allies in front of Lopera and Ritual Bullets only to allies behind her, and it makes them from her own Flaming Bullets."
lastVerified: 2026-11-22
aliases:
  - "洛佩拉"
  - "ロペラ"
  - "로페라"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Lopera.png"
    url: https://reverse1999.fandom.com/wiki/File:Lopera.png
  - title: "Image file, uploaded 2024-11-04"
    url: https://static.wikia.nocookie.net/reverse1999/images/b/be/Lopera.png/revision/latest?cb=20241104102111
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
  - title: "Reverse: 1999 Wiki (Fandom), Lopera, revision 87281"
    url: https://reverse1999.fandom.com/wiki/Lopera?oldid=87281
  - title: "【重返未来1999】全民「溢出暴转爆」时代来临？洛佩拉0塑造全面评测！丨机制解析 角色定位 适配队友 心相＆共鸣 (Bilibili, 春风满马, 2024-10-10)"
    url: https://www.bilibili.com/video/BV1ER2TYGEP3/
  - title: "洛佩拉机制测试 (NGA, 欧米嘉·风焰, 2024-10-10)"
    url: https://bbs.nga.cn/read.php?tid=42002124
  - title: "欧米嘉·风焰's reply in 洛佩拉机制测试 (NGA, 2024-10-19)"
    url: https://bbs.nga.cn/read.php?pid=789678573
  - title: "【重返未来1999】全新体系！全新机制！一起来组乐队吧！芭卡洛儿0塑造全面评测 | 启示机制 即兴咒语 技能解析 出牌思路 配队组合 心相共鸣 (Bilibili, 春风满马, 2024-12-12)"
    url: https://www.bilibili.com/video/BV1Y4qbYBEQH/
---

![Lopera, full-length art](/art/characters/lopera.webp)

| Field | Value |
| --- | --- |
| Rarity | 6 stars |
| Afflatus | Beast |
| Damage | Reality |
| Tags | Support, Burn, Channel, Bullet, Array |
| Birthday | May 6 |
| Resonance Patterns | [Cross-shaped set](/systems/resonance/): Elucidation, Genuinity, Stupefaction, Aspirational, Hyperphrenia |
| Psychubes recommended in game | [The Third Commitment](/psychubes/the-third-commitment/), [Family Mentor](/psychubes/family-mentor/), [Stray Off the Path](/psychubes/stray-off-the-path/) |
| Mainland release | 2024-10-10 |
| Global release | 2025-01-30 |
| Garments | [Friend of the Splintercat](/garments/store/) |
| Profile | [Cover, items, stories, garments and voice lines](/arcanists/lopera/profile/) |

## Stats

| Insight | Level | HP | ATK | Reality DEF | Mental DEF | Critical Technique |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,419 | 222 | 111 | 111 | 409 |
| 0 | 30 | 2,154 | 337 | 168 | 168 | 409 |
| 1 | 40 | 3,611 | 564 | 281 | 281 | 463 |
| 2 | 50 | 5,385 | 840 | 419 | 419 | 517 |
| 3 | 60 | 6,336 | 988 | 492 | 492 | 571 |

Each Insight stage adds 13.4% of the level 1 value, rounded down; the rows include it. Psychubes and Resonance add to these base values.

## Incantations

### Double Backups

**Rank 1**: 1-target attack. Deals 200% Reality DMG to the target; Lopera converts her own \[Flaming Bullet\] into \[Incantation Bullet\]/\[Ritual Bullet\] and distributes them to allies in front/behind, respectively; each ally can gain 1 bullet at most this way.

**Rank 2**: 1-target attack. Deals 300% Reality DMG to the target; Lopera converts her own \[Flaming Bullet\] into \[Incantation Bullet\]/\[Ritual Bullet\] and distributes them to allies in front/behind, respectively; each ally can gain 1 bullet at most this way.

**Rank 3**: 1-target attack. Deals 500% Reality DMG to the target; Lopera converts her own \[Flaming Bullet\] into \[Incantation Bullet\]/\[Ritual Bullet\] and distributes them to allies in front/behind, respectively; each ally can gain 1 bullet at most this way.

### Winning Chips

**Rank 1**: Self channel. Grants 5 stacks of \[Flaming Bullet\] to self and enters the \[Ready to Shoot\] status.

**Rank 2**: Self channel. Grants 8 stacks of \[Flaming Bullet\] to self and enters the \[Ready to Shoot\] status.

**Rank 3**: Self channel. Grants 12 stacks of \[Flaming Bullet\] to self and enters the \[Ready to Shoot\] status.

## Ultimate: More Than Alchemy

Self buff. Creates array \[Crucible Arsenal\] for 3 rounds.

## Inheritance

**Insight 1 · Diverse Expertise**: When an attack triggers a Bullet effect, gain Moxie +1 and recover (Missing HP x50%) HP to the ally with the lowest HP percentage.

**Insight 2 · Diverse Expertise II**: Critical DMG +15% when entering battle.

**Insight 3 · Diverse Expertise III**: When entering battle, gain Moxie +1. For every other Beast, Spirit, or Intellect ally present, gain Moxie +1, up to Moxie +2.

| Insight | Max level | Materials |
| --- | --- | --- |
| 1 | 40 | Sharpodonty 18,000; Page of Beastly Thirst ×6; Magnesia Crystal ×6; Solidus ×4 |
| 2 | 50 | Sharpodonty 40,000; Scroll of Beastly Thirst ×10; Fox Tail ×5; Winged Key ×6 |
| 3 | 60 | Sharpodonty 200,000; Tome of Beastly Thirst ×16; Bogeyman ×5; Golden Fleece ×3 |

## Portrait

**Portrait 1**: **More Than Alchemy**: \[Crucible Arsenal\]'s Critical Rate is increased to 50%; when converting excess Critical Rate into Critical DMG, the base conversion rate is increased to 65%.

**Portrait 2**: **Winning Chips**: The number of \[Flaming Bullet\] granted is increased to 6/10/15. \[Right on Target\]'s Critical DMG multiplier is increased to 15%.

**Portrait 3**: **More Than Alchemy**: \[Crucible Arsenal\]'s duration is increased to 4 rounds.

**Portrait 4**: **Winning Chips**: \[Bull's Eye\]'s Reality DMG is increased to 250%.

**Portrait 5**: **Double Backups**: Reality DMG is increased to 230/345/575%, and \[Incantation Bullet\]'s and \[Ritual Bullet\]'s Incantation Might/Ultimate Might are increased to 35/35%.

## Euphoria

**Epiphany 1, level 1**: **More Than Alchemy** New Effects Added: Removes all of Lopera's basic incantations from the Spelldock; for each incantation removed, based on its rank, gains 4/6/10 stacks of \[Flaming Bullet\].

**Epiphany 1, level 2**: **Double Backups** New Effects Added: Deals (base Reality DMG x20%) additional Reality DMG and is guaranteed to crit.

\[Bull's Eye\] New Effects Added: Deals (base Reality DMG x20%) additional Reality DMG and is guaranteed to crit.

**Epiphany 1, level 3**: **More Than Alchemy** New Effects Added: Gains Moxie +1 after acting.

**Epiphany 1, level 4**: \[Crucible Arsenal\]: Bullet type count is increased to 8. New Effects Added: When attacking, for each type of Bullet, DMG Dealt +5%, Incantation Might +5%, and Ultimate Might +5%, up to 8 times.

## Statuses

- **Flaming Bullet**: After attacking, inflicts 3 stacks of Burn.
- **Incantation Bullet**: When attacking, Incantation Might +25%.
- **Ritual Bullet**: When attacking, Ultimate Might +25%.
- **Ready to Shoot**: If this channel status is still active at the end of the round, cast 1 \[Bull's Eye\]. (After casting, if Flaming Bullet is at 0, remove this status).
- **Crucible Arsenal**: Critical Rate +40%. When triggering a Bullet effect, retain the final Bullet of that Bullet type, and convert excess Critical Rate into Critical DMG at a 40% rate; for each type of Bullet, this conversion rate increases by 10%, up to 5 times. Lasts 3 rounds.
- **Right on Target**: Gain (Lopera's Critical DMG x10%) Critical DMG.
- **Bull's Eye**: 1-target attack. Deals 150% Reality DMG. Grants \[Right on Target\] to all allies for 2 rounds. If the target has at least 20 stacks of Burn, \[Right on Target\]'s effect is doubled.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Lopera | 洛佩拉 | 洛佩拉 | ロペラ | 로페라 |

## Mechanics in detail

- In version 2.2, the Critical Rate +40% of Crucible Arsenal, as an Array effect, neither overwrites nor is overwritten by any other effect that raises Critical Rate.[^1]
- In version 2.2, the excess Critical Rate conversion of Crucible Arsenal stacks with the similar conversion of [Shamane](/arcanists/shamane/) and not with those of [Regulus](/arcanists/regulus/) or [Eagle](/arcanists/eagle/). For [Windsong](/arcanists/windsong/)'s, 春风满马's guide video has the two stacking, while 欧米嘉·风焰's test thread lists it with those where only the larger conversion applies.[^1][^2]
- In version 2.2, the Bullet types that raise the conversion rate of Crucible Arsenal are counted on the attacking arcanist alone; Bullets on other allies do not count, and an attacker holding no Bullet gets no conversion.[^1]
- In version 2.2, each Bull's Eye spends 1 Flaming Bullet, and Bull's Eye counts as an extra action, for the effects of [37](/arcanists/37/) as well.[^1]
- In version 2.2, Bull's Eye by default targets the enemy with the most Burn stacks at that moment.[^1]
- In version 2.2, Right on Target uses Lopera's Critical DMG at the moment of Bull's Eye, so Critical DMG increases she receives before it, such as from [Vila](/arcanists/vila/), [Mercuria](/arcanists/mercuria/) or [Lorelei](/arcanists/lorelei/), raise what it gives the team, while Critical DEF reductions on the enemy, such as from [Tooth Fairy](/arcanists/tooth-fairy/) or [Argus](/arcanists/argus/), are not counted: only Critical DMG increases given to Lopera herself count.[^1]
- In version 2.2, while Crucible Arsenal lasts, Double Backups still gives Bullets to every ally even when Lopera holds only 1 Flaming Bullet.[^1]
- In version 2.2, Crucible Arsenal disappears if Lopera is defeated.[^1]
- In version 2.2, Diverse Expertise responds only to bullets that Lopera's own attacks trigger, not to those triggered by allies, and since the Bull's Eye at the end of the round also triggers a bullet, it sets off Diverse Expertise too.[^2]
- In version 2.2, an attack that triggers several kinds of bullets at once still gives Lopera only 1 Moxie through Diverse Expertise, and the healing of Diverse Expertise can be a critical hit.[^2]
- In version 2.2, Double Backups first resolves its damage and the 1 Flaming Bullet it uses, then hands bullets to allies from front to back, so when Crucible Arsenal is not in place and bullets run short, the allies furthest back can receive none.[^2]
- In version 2.2, Flaming Bullet, Incantation Bullet and Ritual Bullet are all Pos Statuses, and Flaming Bullet loses 1 stack with each attack.[^2]
- In version 2.2, the Ready to Shoot channel is not interrupted by an enemy's Ultimate, but a Control that stops Lopera from acting removes it.[^2]
- In version 2.2, Right on Target is a Stats Up, not a Pos Status.[^2]
- In version 2.2, Right on Target is computed from Lopera's Critical DMG without the share that her Critical Technique adds to it.[^2]
- In version 2.2, the value of Right on Target for the next round is set at the end of the round before Bull's Eye fires, so Critical DMG from the effect of [The Third Commitment](/psychubes/the-third-commitment/) reaches Right on Target only in the round after next when Bull's Eye triggers it, and in the next round when Double Backups triggers it.[^2]
- In version 2.2, Crucible Arsenal keeps the last stack of each kind of bullet, not one bullet in total.[^2]
- In version 2.2, after a change announced in October 2024, the excess Critical Rate conversion of Crucible Arsenal no longer stacks with any similar conversion, [Shamane](/arcanists/shamane/)'s included.[^3]
- In version 2.4, [Lopera](/arcanists/lopera/)'s Bullets do not boost Impromptu Incantation.[^4]

[^1]: [【重返未来1999】全民「溢出暴转爆」时代来临？洛佩拉0塑造全面评测！丨机制解析 角色定位 适配队友 心相＆共鸣 (Bilibili, 春风满马, 2024-10-10)](https://www.bilibili.com/video/BV1ER2TYGEP3/)
[^2]: [洛佩拉机制测试 (NGA, 欧米嘉·风焰, 2024-10-10)](https://bbs.nga.cn/read.php?tid=42002124)
[^3]: [欧米嘉·风焰's reply in 洛佩拉机制测试 (NGA, 2024-10-19)](https://bbs.nga.cn/read.php?pid=789678573)
[^4]: [【重返未来1999】全新体系！全新机制！一起来组乐队吧！芭卡洛儿0塑造全面评测 | 启示机制 即兴咒语 技能解析 出牌思路 配队组合 心相共鸣 (Bilibili, 春风满马, 2024-12-12)](https://www.bilibili.com/video/BV1Y4qbYBEQH/)
