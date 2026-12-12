---
title: "Kiperina"
description: "Kiperina is a 6-star Star support who shields the team and turns spent Eureka into Impromptu Incantations."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Impromptu Incantation, the extra attack Kiperina's kit adds, deals damage from the average stats of the whole team, not from her own."
lastVerified: 2026-11-22
aliases:
  - "庫珀花環"
  - "库珀花环"
  - "カイパリーナ"
  - "키페리나"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Kiperina.png"
    url: https://reverse1999.fandom.com/wiki/File:Kiperina.png
  - title: "Image file, uploaded 2025-04-11"
    url: https://static.wikia.nocookie.net/reverse1999/images/b/b8/Kiperina.png/revision/latest?cb=20250411015838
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
  - title: "Reverse: 1999 Wiki (Fandom), Kiperina, revision 85007"
    url: https://reverse1999.fandom.com/wiki/Kiperina?oldid=85007
  - title: "【重返未来1999】盾拐兼备还能解控！启示队最终拼图！库珀花环0塑角色测评｜技能解析 体系分析 配队组合 心相共鸣 (Bilibili, 春风满马, 2025-04-24)"
    url: https://www.bilibili.com/video/BV1BLLYzLEML/
  - title: "库珀花环机制测试(洞悉三是否发动与回合开始时控制顺序相关) (NGA, 欧米嘉·风焰, 2025-04-30)"
    url: https://bbs.nga.cn/read.php?tid=43960517
---

![Kiperina, full-length art](/art/characters/kiperina.webp)

| Field | Value |
| --- | --- |
| Rarity | 6 stars |
| Afflatus | Star |
| Damage | Mental |
| Tags | Shield, Inspiration, Support, Eureka |
| Birthday | April 19 |
| Resonance Patterns | [U-shaped set](/systems/resonance/): Hyper, Overindulgence, Quiescence, Prudentiality, Equanimity |
| Psychubes recommended in game | [Aurora After Winter](/psychubes/aurora-after-winter/), [Long Night Talk](/psychubes/long-night-talk/) |
| Mainland release | 2025-04-24 |
| Global release | 2025-07-24 |
| Garments | [The Universe in the Rook's Shell](/garments/store/), [A Utopia in Painted Glass](/garments/store/), [牧于晚星](/garments/pass/) |
| Profile | [Cover, items, stories, garments and voice lines](/arcanists/kiperina/profile/) |

## Stats

| Insight | Level | HP | ATK | Reality DEF | Mental DEF | Critical Technique |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,360 | 256 | 123 | 123 | 319 |
| 0 | 30 | 2,064 | 389 | 187 | 187 | 319 |
| 1 | 40 | 3,461 | 652 | 313 | 313 | 361 |
| 2 | 50 | 5,161 | 972 | 467 | 467 | 403 |
| 3 | 60 | 6,072 | 1,143 | 549 | 549 | 445 |

Each Insight stage adds 13.4% of the level 1 value, rounded down; the rows include it. Psychubes and Resonance add to these base values.

## Incantations

### Colors From Space

**Rank 1**: Mass attack. Deals 150% Mental DMG to 2 enemies; after the attack, consumes 2 Eureka to grant attack instance +1 to \[Impromptu Incantation\] for the round.

**Rank 2**: Mass attack. Deals 225% Mental DMG to 2 enemies; after the attack, consumes 2 Eureka to grant attack instance +1 to \[Impromptu Incantation\] for the round.

**Rank 3**: Mass attack. Deals 375% Mental DMG to 2 enemies; after the attack, consumes 2 Eureka to grant attack instance +1 to \[Impromptu Incantation\] for the round.

### For Everyone

**Rank 1**: Mass buff. Grants a Shield with (Kiperina's ATK x150%) HP to all allies for 2 rounds; when actively cast, the Shield gains an additional 30% Shield Multiplier; and if a target is already holding a Shield, the value of this Shield is stacked on top of that target's existing Shield, up to a maximum Shield value of (Kiperina's ATK x650%) HP; for an ally holding this Shield, every 600 Shield HP value held grants Critical Rate +1.5% and DMG Bonus +1.2% to that ally.

**Rank 2**: Mass buff. Grants a Shield with (Kiperina's ATK x225%) HP to all allies for 2 rounds; when actively cast, the Shield gains an additional 45% Shield Multiplier; and if a target is already holding a Shield, the value of this Shield is stacked on top of that target's existing Shield, up to a maximum Shield value of (Kiperina's ATK x650%) HP; for an ally holding this Shield, every 600 Shield HP value held grants Critical Rate +1.5% and DMG Bonus +1.2% to that ally.

**Rank 3**: Mass buff. Grants a Shield with (Kiperina's ATK x375%) HP to all allies for 2 rounds; when actively cast, the Shield gains an additional 75% Shield Multiplier; and if a target is already holding a Shield, the value of this Shield is stacked on top of that target's existing Shield, up to a maximum Shield value of (Kiperina's ATK x650%) HP; for an ally holding this Shield, every 600 Shield HP value held grants Critical Rate +1.5% and DMG Bonus +1.2% to that ally.

## Ultimate: Reach for the Stars

Mass Debuff. Inflicts \[Cosmic Radiation\] on all enemies for 3 rounds. Dispels \[Stats Down\], \[Neg Status\], and \[Control\] statuses from all allies. Grants an additional 6 points of \[Inspiration\] to \[Impromptu Incantation\] for the round.

## Inheritance

**Insight 1 · Child of Dawn**: Whenever an ally consumes Eureka, accumulate points of \[Inspiration\]. Whenever allies score 2 combined critical hits with their incantations and or \[Impromptu Incantation\], Kiperina gains Eureka +1. At the end of the round, for each point of Eureka consumed by Kiperina and for each point of her excess Eureka, she gains 1 stack of \[Auroral Corona\].

**Insight 2 · Child of Dawn II**: ATK +5% when entering battle.

**Insight 3 · Child of Dawn III**: When entering battle, gain Eureka +4 for self. At the start of the round, dispel 1 type of \[Control\] status from all allies and consume as many points of Eureka as possible, and for every 2 points of Eureka consumed, cast a rank 1 \[For Everyone\].

| Insight | Max level | Materials |
| --- | --- | --- |
| 1 | 40 | Sharpodonty 18,000; Page of Starlit Ascent ×6; Trembling Tooth ×5; Solidus ×4 |
| 2 | 50 | Sharpodonty 40,000; Scroll of Starlit Ascent ×10; Spell of Fortune ×6; Red Lacquer Slab ×5 |
| 3 | 60 | Sharpodonty 200,000; Tome of Starlit Ascent ×16; Silver Bullet ×6; Mistilteinn ×3 |

## Portrait

**Portrait 1**: **Child of Dawn**: When \[Auroral Corona\] is at 1+ stacks, the DMG Bonus granted to all allies is increased to +15%. When \[Auroral Corona\] is at 20 stacks, \[Impromptu Incantation\]'s excess Critical Rate is now converted into Critical DMG at a 75% rate.

**Portrait 2**: **For Everyone**: For every 600 Shield HP from this effect held on an ally, the Critical Rate gained is increased to +2%, and the DMG Bonus gained is increased to +1.5%.

**Portrait 3**: **For Everyone**: At incantation rank 1/2/3, the \[Shield\] granted to all allies is increased to (Kiperina's ATK x180%/270%/450%) HP.

**Portrait 4**: **For Everyone**: When actively cast, the additional Shield Multiplier is increased to 70%/105%/175%.

**Portrait 5**: **Child of Dawn**: When \[Auroral Corona\] is at 1+ stacks, the DMG Bonus granted to all allies is increased to +20%. When \[Auroral Corona\] is at 20 stacks, \[Impromptu Incantation\]'s excess Critical Rate is now converted into Critical DMG at a 100% rate.

## Statuses

- **Impromptu Incantation**: 1-target attack. Deals 200% Mental DMG to a random enemy and an additional (the total points of Inspiration granted to Impromptu Incantation x15%) Mental DMG. If Impromptu Incantation has at least 3/6/12/20 points of Inspiration, it gains attack instances +1/2/3/5 (Impromptu Incantation's DMG calculation is based on the average stats of all allies).
- **Cosmic Radiation**: DMG Taken Reduction -30% and Critical Resist Rate -30% for 3 rounds.
- **Control**: Statuses that limit characters' actions: Daze, Petrify, Nightmare, Freeze, Disarm, Silence, Seal.
- **Inspiration**: For every 1 Eureka consumed, accumulate 1 point of \[Inspiration\].

  At the start of each round, randomly distribute Inspiration points onto basic incantations (each incantation may receive up to 5 points of Inspiration, and at the end of the round, the points of Inspiration on unused incantations are cleared).

  When actively casting an incantation with \[Inspiration\] points on it, add an \[Impromptu Incantation\] to the end of the spell queue, and all Inspiration points on these casted incantations will be granted to the \[Impromptu Incantation\].
- **Auroral Corona**: At the start of the round, Kiperina grants all of the following buffs based on the stacks of Auroral Corona she has; Auroral Corona can stack up to 20 times.

  At 1+ stacks: Grants DMG Bonus +10% to all allies;

  At 8+ stacks: Grants 1 additional point of Inspiration onto each basic incantation in the Spelldock;

  At 20 stacks: Converts \[Impromptu Incantation\]'s excess Critical Rate into Critical DMG at a 50% rate for this round.
- **For Everyone**: Mass buff. Grants a Shield with (Kiperina's ATK x150%) HP to all allies for 2 rounds; when actively cast, the Shield gains an additional 30% Shield Multiplier; and if a target is already holding a Shield, the value of this Shield is stacked on top of that target's existing Shield, up to a maximum Shield value of (Kiperina's ATK x650%) HP; for an ally holding this Shield, every 600 Shield HP value held grants Critical Rate +1.5% and DMG Bonus +1.2% to that ally.
- **Shield**: Blocks certain DMG for a certain duration.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Kiperina | 库珀花环 | 庫珀花環 | カイパリーナ | 키페리나 |

## Mechanics in detail

- In version 2.7, the 10% DMG Bonus that Auroral Corona at 1 or more stacks gives all allies is a Stats Up buff, and a buff with the same name overrides it.[^1]
- In version 2.7, the 1 Inspiration that Auroral Corona at 8 or more stacks gives each basic incantation is added after the round-start random distribution of Inspiration, so one basic incantation can hold more than the 5-point cap.[^1]
- In version 2.7, the critical hit count of Insight 1 carries over between rounds, and the Eureka it gives arrives after the damage resolves: with 1 Eureka and 1 critical hit counted, a critical Colors From Space does not spend 2 Eureka at once.[^2]
- In version 2.7, Insight 1 counts critical hits from every named incantation and Ultimate of an action or extra action, even the half incantation of [Jiu Niangzi](/arcanists/jiu-niangzi/) with Euphoria: a mass attack counts once if any target is hit critically, critical heals count, the heals of [Vila](/arcanists/vila/) and [Yenisei](/arcanists/yenisei/) count as several single-target incantations, and the Mental DMG and Genesis DMG of [37](/arcanists/37/) and [Ezra](/arcanists/ezra/) count once each.[^2]
- In version 2.7, Insight 1 counts only the direct-damage critical hit of [Hissabeth](/arcanists/hissabeth/)'s Hiss!, not its Genesis DMG, counts an Impromptu Incantation split by [Voyager](/arcanists/voyager/) once if any target is hit critically, and does not count critical Added Damage from [Flutterpage](/arcanists/flutterpage/); Poison normally neither counts as an incantation nor crits when it resolves, but when [Tuesday](/arcanists/tuesday/)'s Horror Story Night ends and resolves every Poison early, those critical hits do count.[^2]
- In version 2.7, Auroral Corona for Eureka spent is given at the end of the allies' round, so Eureka that Kiperina spends in the enemy's turn, for example through the counterattack of [Ms. NewBabel](/arcanists/ms-newbabel/) holding [Barcarola](/arcanists/barcarola/)'s Quartet, gives no stacks; neither does Eureka spent in a round that is skipped because a channel attack at the start of the round defeats every enemy of the wave, as that round has no end phase.[^2]
- In version 2.7, the 1 Inspiration from Auroral Corona at 8 or more stacks goes only to basic incantation cards in hand: Ultimate cards, special cards and cards that join the queue without entering the hand, such as those of [Argus](/arcanists/argus/), get none, and it does not raise the DMG Bonus of [Barcarola](/arcanists/barcarola/)'s Insight 3.[^2]
- In version 2.7, after a channel or a counterattack defeats every enemy of a wave, moving cards in the next wave casts an Impromptu Incantation: three moves cast one with 4 Inspiration.[^2]
- In version 2.7, the For Everyone cast by Insight 3 is an extra action, so it gives [37](/arcanists/37/) Eureka; it is affected by [Mercuria](/arcanists/mercuria/)'s Rank Up, and each such cast gives [Mercuria](/arcanists/mercuria/) 3 stacks of Cosmic Energy.[^2]
- In version 2.7, whether Insight 3 still casts when a Control is applied at the start of the round depends on whether that Control is applied before or after Insight 3 resolves.[^2]
- In version 2.7, in round 1 Insight 3 turns the 4 Eureka from entering battle into 2 casts of For Everyone before cards are dealt and Inspiration is distributed, so the 4 Eureka also count as 4 Inspiration on entering battle; it even comes before many battle-start effects, such as the binding of [Anjo Nala](/arcanists/anjo-nala/), which is chosen only after both casts.[^2]
- In version 2.7, the cap of 650% of Kiperina's ATK for For Everyone covers the first shield and the added amounts together, and ATK buffs gained during battle raise it: after an active rank 3 cast gives a shield of 450% of ATK, another rank 3 cast adds only 200%.[^2]
- In version 2.7, when several allies grant special shields, the first shield applied stays and later ones only add value within their own limits: on a shield from [J](/arcanists/j/), a rank 1 cast of [Ms. NewBabel](/arcanists/ms-newbabel/) can raise it only to double its original value, while Kiperina adds up to her own cap of 650% of her ATK, and the target keeps J's shield, so it can counterattack but gets none of Kiperina's bonuses.[^2]

[^1]: [【重返未来1999】盾拐兼备还能解控！启示队最终拼图！库珀花环0塑角色测评｜技能解析 体系分析 配队组合 心相共鸣 (Bilibili, 春风满马, 2025-04-24)](https://www.bilibili.com/video/BV1BLLYzLEML/)
[^2]: [库珀花环机制测试(洞悉三是否发动与回合开始时控制顺序相关) (NGA, 欧米嘉·风焰, 2025-04-30)](https://bbs.nga.cn/read.php?tid=43960517)
