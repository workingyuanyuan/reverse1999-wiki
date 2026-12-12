---
title: "Avgust"
description: "Avgust is a 5-star Plant arcanist who deals Mental DMG, heals over time and buffs allies by their position."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Avgust's buffs depend on team order: damage buffs go to him and the allies in front of him, healing and defence buffs to him and the allies behind him."
lastVerified: 2026-11-22
aliases:
  - "阿夫西維"
  - "阿夫西维"
  - "アヴグスト"
  - "아브구스트"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Avgust.png"
    url: https://reverse1999.fandom.com/wiki/File:Avgust.png
  - title: "Image file, uploaded 2024-04-19"
    url: https://static.wikia.nocookie.net/reverse1999/images/1/18/Avgust.png/revision/latest?cb=20240419011512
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
  - title: "Reverse: 1999 Wiki (Fandom), Avgust, revision 84952"
    url: https://reverse1999.fandom.com/wiki/Avgust?oldid=84952
  - title: "春风满马's comment under 【重返未来1999】站位辅助首次实装！新时代五星辅助阿夫西维角色评测 (Bilibili, 2024-04-12)"
    url: https://www.bilibili.com/video/BV1dD421n7ro/#reply216498879248
  - title: "阿夫西维机制测试 (NGA, 欧米嘉·风焰, 2024-04-11)"
    url: https://bbs.nga.cn/read.php?tid=39831598
  - title: "欧米嘉·风焰's reply in 阿夫西维机制测试 (NGA, 2024-04-11)"
    url: https://bbs.nga.cn/read.php?pid=752843369
  - title: "欧米嘉·风焰's reply in 阿夫西维机制测试 (NGA, 2024-04-12)"
    url: https://bbs.nga.cn/read.php?pid=753108146
---

![Avgust, full-length art](/art/characters/avgust.webp)

| Field | Value |
| --- | --- |
| Rarity | 5 stars |
| Afflatus | Plant |
| Damage | Mental |
| Tags | Heal, Support, Remove Buffs |
| Birthday | August 7 |
| Resonance Patterns | [Z-shaped set](/systems/resonance/): Elucidation, Genuinity, Mercy, Equanimity, Equibalance |
| Psychubes recommended in game | [Your Friendly Exorcist](/psychubes/your-friendly-exorcist/), [Her Second Life](/psychubes/her-second-life/) |
| Mainland release | 2024-04-11 |
| Global release | 2024-08-15 |
| Profile | [Cover, items, stories, garments and voice lines](/arcanists/avgust/profile/) |

## Stats

| Insight | Level | HP | ATK | Reality DEF | Mental DEF | Critical Technique |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,312 | 225 | 109 | 121 | 254 |
| 0 | 30 | 1,992 | 342 | 166 | 183 | 254 |
| 1 | 40 | 3,339 | 573 | 277 | 307 | 288 |
| 2 | 50 | 4,979 | 855 | 413 | 458 | 322 |
| 3 | 60 | 5,857 | 1,006 | 486 | 538 | 356 |

Each Insight stage adds 13.4% of the level 1 value, rounded down; the rows include it. Psychubes and Resonance add to these base values.

## Incantations

### Greetings!

**Rank 1**: Mass attack. Deals 120% Mental DMG to 2 enemies; then grants DMG Dealt +10% to self and allies in front for 2 rounds.

**Rank 2**: Mass attack. Deals 200% Mental DMG to 2 enemies. Dispels all \[Stats Up\] and \[Pos Status\] from the targets hit, then grants DMG Dealt +10% to self and allies in front for 2 rounds.

**Rank 3**: Mass attack. Deals 300% Mental DMG to 2 enemies. Dispels all \[Stats Up\] and \[Pos Status\] from the targets hit, then grants DMG Dealt +10% to self and allies in front for 2 rounds.

### Wish You Good Health

**Rank 1**: Mass buff. Grants the \[Cure\] status to all allies for 1 round: at the start of each round, recovers (the user's ATK x50%) HP; then grants DMG Heal +10% to self and allies behind for 2 rounds.

**Rank 2**: Mass buff. Grants the \[Cure\] status to all allies for 2 rounds: at the start of each round, recovers (the user's ATK x50%) HP; then grants DMG Heal +10% to self and allies behind for 2 rounds.

**Rank 3**: Mass buff. Grants the \[Cure\] status to all allies for 3 rounds: at the start of each round, recovers (the user's ATK x50%) HP; then grants DMG Heal +10% to self and allies behind for 2 rounds.

## Ultimate: One Stroke After Another

Mass attack. Deals 300% Mental DMG to all enemies; then grants 1 stack of \[Rousing Morale\] to self and allies in front, and 1 stack of \[Sturdiness\] to self and allies behind.

## Inheritance

**Insight 1 · Sunflower Bodyguards**: When entering battle, grant DMG Dealt +10% to allies in front, and grant DMG Taken -10% to allies behind.

**Insight 2 · Sunflower Bodyguards II**: DMG Dealt +8% when entering battle.

**Insight 3 · Sunflower Bodyguards III**: When entering battle, gain ATK +5% for every ally in front, and gain DMG Taken -8% for every ally behind.

| Insight | Max level | Materials |
| --- | --- | --- |
| 1 | 40 | Sharpodonty 12,000; Page of Plantal Vimen ×6; Shattered Bones ×4; Rough Silver Ingot ×4 |
| 2 | 50 | Sharpodonty 30,000; Scroll of Plantal Vimen ×8; Spell of Fortune ×6; Clawed Pendulum ×2 |
| 3 | 60 | Sharpodonty 120,000; Tome of Plantal Vimen ×12; Bogeyman ×4; Golden Fleece ×2 |

## Portrait

**Portrait 1**: **Greetings!**: At Incantation rank 1/2/3, Mental DMG is increased to 140/230/350%.

**Portrait 2**: **Wish You Good Health**: At Incantation rank 1/2/3, \[Cure\] duration is increased to 2/3/4 rounds.

**Portrait 3**: **One Stroke After Another**'s effect changes to: deals 350% Mental DMG.

**Portrait 4**: **Wish You Good Health**: The DMG Heal increase is now 15% to self and allies behind.

**Portrait 5**: **Greetings!**: The DMG Dealt increase is now 15% to self and allies in front.

## Statuses

- **Cure**: At the start of the round, recovers HP based on the user's ATK.
- **Rousing Morale**: DMG Bonus +50% when attacking (reduced by 1 stack on trigger).
- **Sturdiness**: When attacked, DMG Taken Reduction +25% (-1 stack after trigger).

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Avgust | 阿夫西维 | 阿夫西維 | アヴグスト | 아브구스트 |

## Mechanics in detail

- In version 1.8, the DMG Dealt increase that Avgust's Insight 1 grants to the allies in front of him does not end when he retreats.[^1]
- In version 1.8, Avgust's Insight 1 has no effect on NPC allies, and his Insight 3 does not count them, so an NPC behind him adds no DMG Taken reduction.[^2]
- In version 1.8, Insight 3 is not affected when other allies retreat: with the ally in position 1 gone and no one taking the place, Avgust in position 3 keeps his ATK +10%.[^2]
- In version 1.8, Greetings! deals its damage before it checks the dispel, unlike dispelling skills that dispel first, so it cannot damage an enemy that has Dodge.[^2]
- In version 1.8, Greetings! grants its DMG Dealt increase, a Stats Up, only after its damage and dispel resolve, so the cast that grants it does not benefit from it.[^2]
- In version 1.8, a rank 1 Wish You Good Health cast after [Sotheby](/arcanists/sotheby/)'s rank 1 Concentrated Essence! wrongly grants 2 rounds of Cure instead of 1 and replaces her Cure, which then heals by 50% of Avgust's ATK; casting Avgust's own rank 2 or 3 Wish You Good Health before his rank 1 causes the same error.[^2]
- In version 1.8, the Cure of a rank 3 Wish You Good Health (3 rounds at 50%) does not replace the Cure of [Sotheby](/arcanists/sotheby/)'s rank 2 Concentrated Essence! (2 rounds at 75%), since a buff with a stronger effect takes precedence before a longer duration is considered.[^2]
- In version 1.8, the DMG Heal increase that Wish You Good Health grants is a Stats Up.[^2]
- In version 1.8, a buff of the same kind, such as the DMG Dealt increase of Greetings!, does not overwrite the DMG Dealt increase of Insight 1.[^3]
- In version 1.8, Insight 1 raises the DMG Dealt of every ally in front of Avgust, not only of one.[^4]

[^1]: [春风满马's comment under 【重返未来1999】站位辅助首次实装！新时代五星辅助阿夫西维角色评测 (Bilibili, 2024-04-12)](https://www.bilibili.com/video/BV1dD421n7ro/#reply216498879248)
[^2]: [阿夫西维机制测试 (NGA, 欧米嘉·风焰, 2024-04-11)](https://bbs.nga.cn/read.php?tid=39831598)
[^3]: [欧米嘉·风焰's reply in 阿夫西维机制测试 (NGA, 2024-04-11)](https://bbs.nga.cn/read.php?pid=752843369)
[^4]: [欧米嘉·风焰's reply in 阿夫西维机制测试 (NGA, 2024-04-12)](https://bbs.nga.cn/read.php?pid=753108146)
