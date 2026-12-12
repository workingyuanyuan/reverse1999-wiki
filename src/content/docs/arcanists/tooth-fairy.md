---
title: "Tooth Fairy"
description: "Tooth Fairy is a 6-star Star arcanist who deals Mental DMG, heals the team and lowers enemy Critical defences."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Song for the Bad Tooth removes Stats Down, Neg Status and Control effects from the team only when it lands a critical hit."
lastVerified: 2026-11-22
aliases:
  - "牙仙"
  - "トゥースフェアリー"
  - "투스 페어리"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Tooth Fairy.png"
    url: https://reverse1999.fandom.com/wiki/File:Tooth_Fairy.png
  - title: "Image file, uploaded 2023-11-18"
    url: https://static.wikia.nocookie.net/reverse1999/images/f/f8/Tooth_Fairy.png/revision/latest?cb=20231118205757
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
  - title: "Reverse: 1999 Wiki (Fandom), Tooth Fairy, revision 85068"
    url: https://reverse1999.fandom.com/wiki/Tooth_Fairy?oldid=85068
  - title: "春风满马's comment under 【重返未来1999】干货满满！牙仙0塑造全面评测丨共鸣 技能 组合搭配 操作教学 (Bilibili, 2023-07-27)"
    url: https://www.bilibili.com/video/BV1ch4y157hN/#reply177779264400
  - title: "【重返未来1999】不绑可燃点能玩？伊索尔德0塑造全面评测丨机制详解 技能解析 循环建议  副本表现 (Bilibili, 春风满马, 2024-02-22)"
    url: https://www.bilibili.com/video/BV15v421C7AR/
---

![Tooth Fairy, full-length art](/art/characters/tooth-fairy.webp)

| Field | Value |
| --- | --- |
| Rarity | 6 stars |
| Afflatus | Star |
| Damage | Mental |
| Tags | Heal, Support, Remove Debuffs |
| Birthday | November 27 |
| Resonance Patterns | [Cross-shaped set](/systems/resonance/): Elucidation, Genuinity, Stupefaction, Aspirational, Hyperphrenia |
| Psychubes recommended in game | [Beyond Wonderland](/psychubes/beyond-wonderland/), [Addio Coda](/psychubes/addio-coda/) |
| Mainland release | 2023-07-27 |
| Global release | 2023-12-07 |
| Garments | [Ace Through the Bagel](/garments/store/), [Fairies Dancing at Dawn](/garments/store/), [The Woven Legend](/garments/store/) |
| Profile | [Cover, items, stories, garments and voice lines](/arcanists/tooth-fairy/profile/) |

## Stats

| Insight | Level | HP | ATK | Reality DEF | Mental DEF | Critical Technique |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,375 | 251 | 116 | 131 | 313 |
| 0 | 30 | 2,087 | 381 | 176 | 198 | 313 |
| 1 | 40 | 3,499 | 639 | 294 | 332 | 354 |
| 2 | 50 | 5,217 | 952 | 438 | 495 | 395 |
| 3 | 60 | 6,138 | 1,120 | 515 | 582 | 436 |

Each Insight stage adds 13.4% of the level 1 value, rounded down; the rows include it. Psychubes and Resonance add to these base values.

## Incantations

### Empty Gums

**Rank 1**: 1-target attack. Deals 150% Mental DMG. After attacking, inflicts 1 stack of \[Confusion\] on the target for 1 round.

**Rank 2**: 1-target attack. Deals 250% Mental DMG. After attacking, inflicts 1 stack of \[Confusion\] on the target for 1 round.

**Rank 3**: 1-target attack. Deals 450% Mental DMG. After attacking, inflicts 1 stack of \[Confusion\] on the target for 1 round.

### Lullaby

**Rank 1**: Mass healing. HP +(the caster's ATK x80%) for all allies. This healing effect gains an additional 30% Critical Rate.

**Rank 2**: Mass healing. HP +(the caster's ATK x120%) for all allies. This healing effect gains an additional 30% Critical Rate.

**Rank 3**: Mass healing. HP +(the caster's ATK x200%) for all allies. This healing effect gains an additional 30% Critical Rate.

## Ultimate: Song for the Bad Tooth

1-target attack. Deals 500% Mental DMG. This attack gains Critical Rate +30%. After this attack scores a critical hit, dispels \[Stats Down\], \[Neg Status\], and \[Control\] effects from all allies.

## Inheritance

**Insight 1 · Baby Tooth Collector**: When entering battle, instantly gains 3 \[Baby Tooth\]. When any team member actively uses a character incantation, collects 1 \[Baby Tooth\]. At the start of the round, consumes 5 \[Baby Tooth\] to reduce the enemy team's Critical Resist and Critical DEF by 15%. Lasts 1 round. (Cannot trigger if Baby Tooth are insufficient.)

**Insight 2 · Baby Tooth Collector II**: Healing Done +10% when entering battle.

**Insight 3 · Baby Tooth Collector III**: When triggering the \[Baby Tooth\] Stats Down effect, all allies recover (Missing HP x10%) HP. When entering battle, gain additional \[Baby Tooth\] +2.

| Insight | Max level | Materials |
| --- | --- | --- |
| 1 | 40 | Sharpodonty 18,000; Page of Starlit Ascent ×6; Spell of Banishing ×6; Solidus ×4 |
| 2 | 50 | Sharpodonty 40,000; Scroll of Starlit Ascent ×10; Liquefied Terror ×5; Salted Mandrake ×4 |
| 3 | 60 | Sharpodonty 200,000; Tome of Starlit Ascent ×16; Wyrmling Skeleton ×6; Golden Fleece ×3 |

## Portrait

**Portrait 1**: **Song for the Bad Tooth**: Mental DMG increased to 600%.

**Portrait 2**: **Baby Tooth Collector**: Critical Resist and Critical DEF decrease +1 round for target.

**Portrait 3**: **Empty Gums**: At Incantation rank 1/2/3, Mental DMG increased to 170/280/500%.

**Portrait 4**: **Lullaby**: At Incantation rank 1/2/3, HP +(the caster's ATK x90/135/225%) for all allies.

**Portrait 5**: **Baby Tooth Collector**: Critical Resist and Critical DEF -25% for target.

## Euphoria

**Epiphany 1, level 1**: Gains Max Eureka +5. At the start of the round, gains Eureka +2. Whenever an ally consumes Eureka, accumulate points of \[Inspiration\]. When entering battle, accumulates 5 points of \[Inspiration\].

\[Baby Tooth Collector\]: Actively casting incantations no longer grants \[Baby Tooth\]; instead, Tooth Fairy gains 1 \[Baby Tooth\] for every 4 Eureka consumed by allies. At the start of the round, Tooth Fairy now consumes up to 5 \[Baby Tooth\]; for each Baby Tooth consumed, grants DMG Dealt +4% to the first 3 attack instances of \[Impromptu Incantation\] for the round and inflicts 1 stack of \[Decayed Tooth\] on all enemies.

\[Baby Tooth Collector III\]: Whenever a \[Baby Tooth\] is consumed, Tooth Fairy now restores (Missing HP x5%) HP for all allies and additionally grants 2 points of \[Inspiration\] to Impromptu Incantation for the round.

**Epiphany 1, level 2**: **Empty Gums** New Effects: No longer inflicts \[Confusion\] on the target. Grants \[Continuous Action I\] for 1 round. After attacking, Tooth Fairy consumes 2 Eureka to grant attack instance +1 to Impromptu Incantation for the round.

**Epiphany 1, level 3**: **Lullaby** New Effects: Consumes 2 Eureka to grant DMG Dealt +20% to Impromptu Incantation for the round.

**Epiphany 1, level 4**: **Song for the Bad Tooth** New Effects: After attacking, grants 8 points of \[Inspiration\] to Impromptu Incantation for the round and inflicts \[Neuralgia\] on the target for 1 round.

## Statuses

- **Confusion**: Critical Resist -25% (stackable, each stack timed independently).
- **Control**: Statuses that limit characters' actions: Daze, Petrify, Nightmare, Freeze, Disarm, Silence, Seal.
- **Baby Tooth**: At 5 stacks, is consumed at the start of the round and triggers special effect.
- **Inspiration**: For every 1 Eureka consumed, accumulate 1 point of \[Inspiration\].

  At the start of each round, randomly distribute Inspiration points onto basic incantations (each incantation may receive up to 5 points of Inspiration, and at the end of the round, the points of Inspiration on unused incantations are cleared).

  When actively casting an incantation with \[Inspiration\] points on it, add an \[Impromptu Incantation\] to the end of the spell queue, and all Inspiration points on these casted incantations will be granted to the \[Impromptu Incantation\].
- **Impromptu Incantation**: 1-target attack. Deals 200% Mental DMG to a random enemy and an additional (the total points of Inspiration granted to Impromptu Incantation x15%) Mental DMG. If Impromptu Incantation has at least 3/6/12/20 points of Inspiration, it gains attack instances +1/2/3/5 (Impromptu Incantation's DMG calculation is based on the average stats of all allies).
- **Decayed Tooth**: Critical Resist Rate -10%, Critical DEF -10% (stackable up to 5 times, each stack timed independently).
- **Continuous Action I**: AP +1.
- **Neuralgia**: After being attacked by Impromptu Incantation, takes (the corresponding attack instance's total DMG x30%) \[Static Genesis DMG\]. Only 1 instance of \[Neuralgia\] can exist at a time.
- **Static Genesis DMG**: This type of Genesis DMG is not affected by relevant stat bonuses.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Tooth Fairy | 牙仙 | 牙仙 | トゥースフェアリー | 투스 페어리 |

## Mechanics in detail

- In version 1.2, the Critical Resist Rate and Critical DEF reduction of Baby Tooth Collector does not trigger the damage bonus of [Blasphemer of Night](/psychubes/blasphemer-of-night/).[^1]
- In version 1.7, Baby Tooth is a Pos Status.[^2]

[^1]: [春风满马's comment under 【重返未来1999】干货满满！牙仙0塑造全面评测丨共鸣 技能 组合搭配 操作教学 (Bilibili, 2023-07-27)](https://www.bilibili.com/video/BV1ch4y157hN/#reply177779264400)
[^2]: [【重返未来1999】不绑可燃点能玩？伊索尔德0塑造全面评测丨机制详解 技能解析 循环建议  副本表现 (Bilibili, 春风满马, 2024-02-22)](https://www.bilibili.com/video/BV15v421C7AR/)
