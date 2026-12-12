---
title: "Huntsworn Lilya"
description: "Huntsworn Lilya is a 6-star Star Pursuit DPS who deals Reality DMG; out only on the mainland China service."
appliesTo: "Reverse: 1999, mainland China client 113.0.1422 (version 4.1); global client 111.0.1077 (version 3.9)"
caveat: "Huntsworn Lilya is out only on the mainland China service: the global client 111.0.1077 does not contain her. Her skill text exists only in Simplified Chinese, in the mainland client. She is a separate arcanist from Lilya, the 6-star Star arcanist out on both services."
lastVerified: 2026-11-22
aliases:
  - "狩勳女巫紅弩箭"
  - "狩勋女巫红弩箭"
  - "狩勲の魔女リーリャ"
  - "사냥 훈장의 마녀 릴리아"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Huntsworn Lilya.png"
    url: https://reverse1999.fandom.com/wiki/File:Huntsworn_Lilya.png
  - title: "Image file, uploaded 2026-10-16"
    url: https://static.wikia.nocookie.net/reverse1999/images/7/75/Huntsworn_Lilya.png/revision/latest?cb=20261016200009
sources:
  - title: "re1999-data, mainland client 113.0.1422: character.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json/character.json
  - title: "re1999-data, mainland client 113.0.1422: skill.json and skill_effect.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data-global, global client 111.0.1077 (no entry for Huntsworn Lilya)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/7308a19ec644c60fd539034c9815cfaa23237dda/data/json/character.json
  - title: "re1999-data, mainland client 113.0.1422: character_level.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json/character_level.json
  - title: "re1999-data, mainland client 113.0.1422: character_rank.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json/character_rank.json
  - title: "re1999-data, mainland client 113.0.1422: SkillConfig.lua (stats by level and Insight)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/SkillConfig.lua
  - title: "re1999-data, mainland client 113.0.1422: HeroMo.lua (base stats on the stats screen)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/model/HeroMo.lua
  - title: "Reverse: 1999 Wiki (Fandom), Huntsworn Lilya, revision 101270"
    url: https://reverse1999.fandom.com/wiki/Huntsworn_Lilya?oldid=101270
  - title: "Mainland official site: version 4.1, updated 2026-11-05"
    url: https://re.bluepoch.com/
  - title: "狩勋女巫红弩箭机制测试 (NGA, 欧米嘉·风焰, 2026-09-24)"
    url: https://bbs.nga.cn/read.php?tid=47617442
---

![Huntsworn Lilya, full-length art](/art/characters/huntsworn-lilya.webp)

| Field | Value |
| --- | --- |
| Rarity | 6 stars |
| Afflatus | Star |
| Damage | Reality |
| Tags | DPS, 洞知, Channel |
| Birthday | November 14 |
| Resonance Patterns | [Cross-shaped set](/systems/resonance/): Elucidation, Genuinity, Stupefaction, Aspirational, Hyperphrenia |
| Psychubes recommended in game | [Atop the Tempest (not yet official)](/psychubes/atop-the-tempest/) |
| Mainland release | 2026-09-24 |
| Global release | not yet |
| Garments | [虹色冠冕](/garments/store/) |

## Stats

| Insight | Level | HP | ATK | Reality DEF | Mental DEF | Critical Technique |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,331 | 296 | 111 | 111 | 409 |
| 0 | 30 | 2,020 | 449 | 168 | 168 | 409 |
| 1 | 40 | 3,386 | 752 | 281 | 281 | 463 |
| 2 | 50 | 5,049 | 1,121 | 419 | 419 | 517 |
| 3 | 60 | 5,939 | 1,318 | 492 | 492 | 571 |

Each Insight stage adds 13.4% of the level 1 value, rounded down; the rows include it. Psychubes and Resonance add to these base values.

## Inheritance

| Insight | Max level | Materials |
| --- | --- | --- |
| 1 | 40 | Sharpodonty 18,000; Page of Starlit Ascent ×6; Shattered Bones ×6; Fox Tail ×6 |
| 2 | 50 | Sharpodonty 40,000; Scroll of Starlit Ascent ×10; Perpetual Cog ×5; Winged Key ×6 |
| 3 | 60 | Sharpodonty 200,000; Tome of Starlit Ascent ×16; Silver Bullet ×6; Fruit of Good and Evil ×3 |

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Huntsworn Lilya | 狩勋女巫红弩箭 | 狩勳女巫紅弩箭 (not yet official) | not yet official | not yet official |

## Mechanics in detail

- In version 4.0, of 洞知, Bloodtithe and Lingering Glow only one is active at a time and the frontmost arcanist decides which, and once no 洞知 arcanist is left on the field, tapping the 洞知点 no longer enters 弱点洞穿.[^1]
- In version 4.0, [Huntsworn Lilya](/arcanists/huntsworn-lilya/) enters 极限速度 before the Precast cards of the round are dealt, so its 2 rounds give 2 rank-3 Precast 极限俯冲 cards in all.[^1]
- In version 4.0, 试试杀手锏 deals its damage with the 弹药装填 stacks still held and removes the stacks it consumes only afterwards, so the attack always gains the Ultimate Might of the count before the removal.[^1]
- In version 4.0, the extra damage of 极限俯冲 applies only while [Huntsworn Lilya](/arcanists/huntsworn-lilya/) is in 雷鸣引擎 or 极限速度, so outside them only the second 极限俯冲 of the sequence 极限俯冲, 眼镜蛇机动, 极限俯冲 is enhanced, while in them the first 极限俯冲 of the round is enhanced however it is cast, including one [Brimley](/arcanists/brimley/) makes her cast.[^1]
- In version 4.0, an enhanced 极限俯冲 is a single hit with a raised multiplier, not two hits, so against an enemy that takes only 1 damage per hit it deals 1 in total.[^1]
- In version 4.0, attacks in 弱点洞穿 have no Might multiplier; 洞知创伤 takes its place as a new multiplier, separate from DMG Bonus and from every other known final multiplier.[^1]
- In version 4.0, targets can be switched during 弱点洞穿.[^1]
- In version 4.0, 洞知 attacks are active actions rather than Extra Actions, so each one gives [Enigma](/arcanists/enigma/) Loop Chain: 6 actions of [37](/arcanists/37/) and the finishing attack of [Huntsworn Lilya](/arcanists/huntsworn-lilya/) in one 弱点洞穿 give 7 stacks.[^1]
- In version 4.0, 洞知 attacks count as rankless incantations: 6 actions of [37](/arcanists/37/) and the finishing attack of [Huntsworn Lilya](/arcanists/huntsworn-lilya/) add 7 stacks to the Pinpointed that [Argus](/arcanists/argus/) inflicts, taking it from 1 to 8.[^1]
- In version 4.0, no 洞知 attack of [37](/arcanists/37/) or [Huntsworn Lilya](/arcanists/huntsworn-lilya/) counts as an Ultimate, so none of them gives [Recoleta](/arcanists/recoleta/) Moxie.[^1]
- In version 4.0, 洞知 attacks can be dodged.[^1]

[^1]: [狩勋女巫红弩箭机制测试 (NGA, 欧米嘉·风焰, 2026-09-24)](https://bbs.nga.cn/read.php?tid=47617442)
