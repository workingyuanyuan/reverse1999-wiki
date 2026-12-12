---
title: "Drake"
description: "Drake is a 6-star Beast Lingering Glow arcanist who deals Mental DMG with Burn; out only on the mainland."
appliesTo: "Reverse: 1999, mainland China client 113.0.1422 (version 4.1); global client 111.0.1077 (version 3.9)"
caveat: "Drake is out only on the mainland China service: the global client 111.0.1077 does not contain him. His skill text exists only in Simplified Chinese, in the mainland client."
lastVerified: 2026-11-22
aliases:
  - "德雷克"
  - "ドレイク"
  - "드레이크"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Drake.png"
    url: https://reverse1999.fandom.com/wiki/File:Drake.png
  - title: "Image file, uploaded 2026-10-17"
    url: https://static.wikia.nocookie.net/reverse1999/images/d/da/Drake.png/revision/latest?cb=20261017235736
sources:
  - title: "re1999-data, mainland client 113.0.1422: character.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json/character.json
  - title: "re1999-data, mainland client 113.0.1422: skill.json and skill_effect.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data-global, global client 111.0.1077 (no entry for Drake)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/7308a19ec644c60fd539034c9815cfaa23237dda/data/json/character.json
  - title: "re1999-data, mainland client 113.0.1422: character_level.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json/character_level.json
  - title: "re1999-data, mainland client 113.0.1422: character_rank.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json/character_rank.json
  - title: "re1999-data, mainland client 113.0.1422: SkillConfig.lua (stats by level and Insight)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/SkillConfig.lua
  - title: "re1999-data, mainland client 113.0.1422: HeroMo.lua (base stats on the stats screen)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/model/HeroMo.lua
  - title: "Reverse: 1999 Wiki (Fandom), Drake, revision 101381"
    url: https://reverse1999.fandom.com/wiki/Drake?oldid=101381
  - title: "Mainland official site: version 4.1, updated 2026-11-05"
    url: https://re.bluepoch.com/
  - title: "【重返未来1999】助力余辉再度登顶！德雷克0塑造评测 | 技能讲解 配队实战 心相共鸣 玩法要点 (Bilibili, 春风满马, 2026-10-15)"
    url: https://www.bilibili.com/video/BV117JC6EEAr/
  - title: "德雷克机制测试 (NGA, 欧米嘉·风焰, 2026-10-15)"
    url: https://bbs.nga.cn/read.php?tid=47722642
---

![Drake, full-length art](/art/characters/drake.webp)

| Field | Value |
| --- | --- |
| Rarity | 6 stars |
| Afflatus | Beast |
| Damage | Mental |
| Tags | Support, Lingering Glow, DPS, Channel |
| Birthday | April 18 |
| Resonance Patterns | [Z-shaped set](/systems/resonance/): Elucidation, Genuinity, Mercy, Equanimity, Equibalance |
| Psychubes recommended in game | [To Choose Against Fate (not yet official)](/psychubes/to-choose-against-fate/) |
| Mainland release | version 4.0 |
| Global release | not yet |

## Stats

| Insight | Level | HP | ATK | Reality DEF | Mental DEF | Critical Technique |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,552 | 271 | 123 | 123 | 327 |
| 0 | 30 | 2,356 | 411 | 187 | 187 | 327 |
| 1 | 40 | 3,949 | 689 | 313 | 313 | 370 |
| 2 | 50 | 5,889 | 1,028 | 467 | 467 | 413 |
| 3 | 60 | 6,927 | 1,209 | 549 | 549 | 456 |

Each Insight stage adds 13.4% of the level 1 value, rounded down; the rows include it. Psychubes and Resonance add to these base values.

## Inheritance

| Insight | Max level | Materials |
| --- | --- | --- |
| 1 | 40 | Sharpodonty 18,000; Page of Beastly Thirst ×6; Spell of Banishing ×6; Sharp Needle ×5 |
| 2 | 50 | Sharpodonty 40,000; Scroll of Beastly Thirst ×10; Liquefied Terror ×5; Jeweled Egg ×6 |
| 3 | 60 | Sharpodonty 200,000; Tome of Beastly Thirst ×16; Glowing Mothwing ×6; Serpent Scepter ×3 |

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Drake | 德雷克 | 德雷克 (not yet official) | not yet official | not yet official |

## Mechanics in detail

- In version 4.0, since only one 蝰蛇之火 can exist at a time, the Lingering Glow from the Burn it adds falls as the number of enemies grows, while the number of enemies reduces neither the 100 Lingering Glow of Insight 3 for breaking 灵感耐受度, which goes straight into the counter, nor the 4 per Burn converted at the start of a round under 叛逆之行.[^1]
- In version 4.0, the 真实意志 that 所向唯真 grants takes its value from [Drake](/arcanists/drake/)'s own stats at the moment he casts the card; it does not update in real time or periodically as his stats change, and casting the card again only adds to its duration without updating the value.[^1]
- In version 4.0, [Drake](/arcanists/drake/)'s own cards count as a Lingering Glow arcanist's active actions for his Insight 1 passive: casting his Ultimate gives him 35 进度值 (20 from the Ultimate, 15 from the passive), and each incantation he casts outside 叛逆之心 gives him 2 Moxie in total.[^1]
- In version 4.0, when several enemies tie for the most Burn, [Drake](/arcanists/drake/) gains only the Burn that one of them loses at the end of the round: with two enemies at 6 Burn each, he gains 3.[^2]
- In version 4.0, under Immunity [Drake](/arcanists/drake/)'s Precognition cannot give him Burn when he has none, as with [J](/arcanists/j/), but keeps adding stacks once he has some, whereas 所向唯真 gives him no Burn under Immunity whether he has Burn or not.[^2]
- In version 4.0, the Lingering Glow converted from Burn at the start of a round under 叛逆之行 is gained directly, without an action, and is multiplied by [Marsha](/arcanists/marsha/)'s 1.08 coefficient, so 140 at Portrait 0 becomes 151.2.[^2]
- In version 4.0, the switch from 叛逆之心 to 叛逆之行 at the start of a round counts as an Ultimate action, and 心火不可囚 is checked after it, before the Lingering Glow converted from Burn is gained: at 250 Lingering Glow he follows up once and then gains 150 to reach 400, which brings no follow-up until another action.[^2]
- In version 4.0, when [Recoleta](/arcanists/recoleta/)'s special card triggers [Drake](/arcanists/drake/)'s Ultimate, it is not his active action, so he gets only the 20 进度值 of the Ultimate.[^2]
- In version 4.0, the Burn that 蝰蛇之火 adds when its target is attacked is applied after the attack resolves, so a follow-up attack of [Beryl](/arcanists/beryl/) or [Drake](/arcanists/drake/) gains nothing from it in that hit, and it is added whenever the target is attacked, even when the attack is dodged; likewise the 4 Burn in all that a 心火不可囚 hitting a 蝰蛇之火 target adds, its own 3 and the 1 of 蝰蛇之火, come after that hit.[^2]
- In version 4.0, recasting 一瞬野火 first removes the current 蝰蛇之火, which lowers both the Burn cap and the current Burn, and then applies the new one, which restores the cap: a target at 70 Burn drops to 55 and keeps 55 once the cap is back at 70.[^2]
- In version 4.0, the 16% DMG Bonus of [To Choose Against Fate](/psychubes/to-choose-against-fate/) is a lasting buff from entering battle and counts toward the DMG Bonus that 真实意志 takes from [Drake](/arcanists/drake/), while the 16% of [Shadows in the Subconscious](/psychubes/shadows-in-the-subconscious/) is gained only at the moment of attacking and does not.[^2]
- In version 4.0, the Lingering Glow cap rises from 750 to 1000 in a round under 叛逆之行, and at the start of the next round the cap first returns to 750, then the Lingering Glow buffs are settled, then it decays: 1000 at the end of the round gives 37.5% Critical Rate, not 50%, and decays to 375.[^2]
- In version 4.0, when [Drake](/arcanists/drake/) and [Beryl](/arcanists/beryl/) are in one team, the one placed earlier follows up first, each uses up all its current follow-ups before the other takes its turn, and then the first is checked again for new ones, so with [Beryl](/arcanists/beryl/) first a chain can run AAAABBAB, A being [Beryl](/arcanists/beryl/) and B [Drake](/arcanists/drake/).[^2]
- In version 4.0, the extra damage that 心火不可囚 gains from Lingering Glow rises only in steps of 10, so at 25 Lingering Glow its multiplier is 640%, not 645%.[^2]
- In version 4.0, whether Insight 3 lets [Drake](/arcanists/drake/)'s Ultimate cost no AP is checked only on entering battle, so losing Lingering Glow arcanists later does not take the effect away.[^2]

[^1]: [【重返未来1999】助力余辉再度登顶！德雷克0塑造评测 | 技能讲解 配队实战 心相共鸣 玩法要点 (Bilibili, 春风满马, 2026-10-15)](https://www.bilibili.com/video/BV117JC6EEAr/)
[^2]: [德雷克机制测试 (NGA, 欧米嘉·风焰, 2026-10-15)](https://bbs.nga.cn/read.php?tid=47722642)
