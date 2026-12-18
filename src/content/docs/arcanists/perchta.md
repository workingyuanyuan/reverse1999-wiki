---
title: "Perchta"
description: "Perchta is a 6-star Star healer and Pursuit support, out on the mainland China service since 4.1."
appliesTo: "Reverse: 1999, mainland China client 113.0.1422 (version 4.1); global client 111.0.1077 (version 3.9)"
caveat: "Perchta is out only on the mainland China service: the global client 111.0.1077 does not contain her. Her skill text exists only in Simplified Chinese, in the mainland client."
lastVerified: 2026-11-22
aliases:
  - "佩施塔"
  - "ペルヒタ"
  - "페르히타"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Perchta.png"
    url: https://reverse1999.fandom.com/wiki/File:Perchta.png
  - title: "Image file, uploaded 2026-11-17"
    url: https://static.wikia.nocookie.net/reverse1999/images/6/6c/Perchta.png/revision/latest?cb=20261117201105
sources:
  - title: "re1999-data, mainland client 113.0.1422: character.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json/character.json
  - title: "re1999-data, mainland client 113.0.1422: skill.json and skill_effect.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data-global, global client 111.0.1077 (no entry for Perchta)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/7308a19ec644c60fd539034c9815cfaa23237dda/data/json/character.json
  - title: "re1999-data, mainland client 113.0.1422: character_level.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json/character_level.json
  - title: "re1999-data, mainland client 113.0.1422: character_rank.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json/character_rank.json
  - title: "re1999-data, mainland client 113.0.1422: SkillConfig.lua (stats by level and Insight)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/SkillConfig.lua
  - title: "re1999-data, mainland client 113.0.1422: HeroMo.lua (base stats on the stats screen)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/model/HeroMo.lua
  - title: "Reverse: 1999 Wiki (Fandom), Perchta, revision 108771"
    url: https://reverse1999.fandom.com/wiki/Perchta?oldid=108771
  - title: "Mainland official site: version 4.1, updated 2026-11-05"
    url: https://re.bluepoch.com/
  - title: "【重返未来1999】超越盾辅的一击线！佩施塔0塑造评测 | 技能讲解 配队实战 心相共鸣 玩法要点 (Bilibili, 春风满马, 2026-11-05)"
    url: https://www.bilibili.com/video/BV1DL446cEmx/
---

![Perchta, full-length art](/art/characters/perchta.webp)

| Field | Value |
| --- | --- |
| Rarity | 6 stars |
| Afflatus | Star |
| Damage | Reality |
| Tags | Heal, Pursuit, Support, Remove Debuffs |
| Birthday | December 7 |
| Resonance Patterns | [U-shaped set](/systems/resonance/): Hyper, Overindulgence, Quiescence, Prudentiality, Equanimity |
| Mainland release | 2026-11-05 |
| Global release | not yet |

## Stats

| Insight | Level | HP | ATK | Reality DEF | Mental DEF | Critical Technique |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,493 | 222 | 117 | 117 | 267 |
| 0 | 30 | 2,266 | 337 | 178 | 178 | 267 |
| 1 | 40 | 3,800 | 564 | 297 | 297 | 302 |
| 2 | 50 | 5,666 | 840 | 443 | 443 | 337 |
| 3 | 60 | 6,666 | 988 | 520 | 520 | 372 |

Each Insight stage adds 13.4% of the level 1 value, rounded down; the rows include it. Psychubes and Resonance add to these base values.

## Inheritance

| Insight | Max level | Materials |
| --- | --- | --- |
| 1 | 40 | Sharpodonty 18,000; Page of Starlit Ascent ×6; Trembling Tooth ×5; Luminite Ore ×5 |
| 2 | 50 | Sharpodonty 40,000; Scroll of Starlit Ascent ×10; Cicada Wings ×6; Biting Box ×5 |
| 3 | 60 | Sharpodonty 200,000; Tome of Starlit Ascent ×16; Bogeyman ×5; Mistilteinn ×3 |

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Perchta | 佩施塔 | 佩施塔 (not yet official) | not yet official | not yet official |

## Mechanics in detail

- In version 4.1, while 七友人守护 is present, 七友人 does not get its emergency heal partway through resolving an attack's damage, so it takes 70% of every hit however large, and whether an ally falls to one attack depends only on whether the ally's own HP covers the 30% the ally takes: at full HP, an arcanist with just over 10,000 Max HP falls only to a hit of more than about 33,000.[^1]
- In version 4.1, the Full Pursuit phase ends only once no skill can still be cast, and [Huntsworn Lilya](/arcanists/huntsworn-lilya/)'s finishing attack comes after it, so when the last attack of [37](/arcanists/37/) with Euphoria triggers a zero-cost action of [Perchta](/arcanists/perchta/), [Perchta](/arcanists/perchta/)'s attack has to be played before the finishing attack, and the large Genesis DMG gain from [37](/arcanists/37/) goes to [Perchta](/arcanists/perchta/)'s attack instead of the finishing attack.[^1]

[^1]: [【重返未来1999】超越盾辅的一击线！佩施塔0塑造评测 | 技能讲解 配队实战 心相共鸣 玩法要点 (Bilibili, 春风满马, 2026-11-05)](https://www.bilibili.com/video/BV1DL446cEmx/)
