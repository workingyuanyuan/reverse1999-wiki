---
title: "Loggerhead"
description: "Loggerhead is a 5-star Plant healer who deals Mental DMG and spreads Neg Status effects through counters."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Loggerhead heals only allies in Memory Replay, by 1.2% of their own Max HP for each Clear Headed stack she holds at the end of the round."
lastVerified: 2026-11-22
aliases:
  - "空腦袋"
  - "空脑袋"
  - "ロガーヘッド"
  - "로거헤드"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Loggerhead.png"
    url: https://reverse1999.fandom.com/wiki/File:Loggerhead.png
  - title: "Image file, uploaded 2025-01-16"
    url: https://static.wikia.nocookie.net/reverse1999/images/4/43/Loggerhead.png/revision/latest?cb=20250116101942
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
  - title: "Reverse: 1999 Wiki (Fandom), Loggerhead, revision 85013"
    url: https://reverse1999.fandom.com/wiki/Loggerhead?oldid=85013
  - title: "【重返未来1999】高上限的多功能奶妈！空脑袋角色评测｜技能解析  配队组合 角色塑造 心相共鸣 (Bilibili, 春风满马, 2025-01-17)"
    url: https://www.bilibili.com/video/BV1mswnePEKB/
---

![Loggerhead, full-length art](/art/characters/loggerhead.webp)

| Field | Value |
| --- | --- |
| Rarity | 5 stars |
| Afflatus | Plant |
| Damage | Mental |
| Tags | Heal |
| Birthday | June 1 |
| Resonance Patterns | [T-shaped set](/systems/resonance/): Elucidation, Genuinity, Hyper, Inspire, Delirament |
| Psychubes recommended in game | [Your Friendly Exorcist](/psychubes/your-friendly-exorcist/) |
| Mainland release | 2025-01-16 |
| Global release | 2025-04-24 |
| Profile | [Cover, items, stories, garments and voice lines](/arcanists/loggerhead/profile/) |

## Stats

| Insight | Level | HP | ATK | Reality DEF | Mental DEF | Critical Technique |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,381 | 230 | 115 | 115 | 254 |
| 0 | 30 | 2,097 | 349 | 175 | 175 | 254 |
| 1 | 40 | 3,515 | 584 | 292 | 292 | 288 |
| 2 | 50 | 5,242 | 871 | 436 | 436 | 322 |
| 3 | 60 | 6,167 | 1,024 | 512 | 512 | 356 |

Each Insight stage adds 13.4% of the level 1 value, rounded down; the rows include it. Psychubes and Resonance add to these base values.

## Incantations

### A Must-See!

**Rank 1**: 1-target attack. Deals 200% Mental DMG to the target; inflicts 2 random effects from \[Collection of Neg Status\] on the target hit.

**Rank 2**: 1-target attack. Deals 230% Mental DMG to the target; inflicts 2 random effects from \[Collection of Neg Status\] on the target hit.

**Rank 3**: 1-target attack. Deals 400% Mental DMG to the target; inflicts 2 random effects from \[Collection of Neg Status\] on the target hit.

### A Mind-Blower!

**Rank 1**: 1-target counter. Grants \[Memory Replay\] to the target and to 1 unit behind the target for 2 rounds.

**Rank 2**: 1-target counter. Grants \[Memory Replay\] to the target and to 2 units behind the target for 2 rounds.

**Rank 3**: 1-target counter. Grants \[Memory Replay\] to the target and to 3 units behind the target for 2 rounds.

## Ultimate: Cinema Binge

Mass attack. Deals 400% Mental DMG to all enemies. After attacking, inflicts 2 random effects from \[Collection of Neg Status\] on the targets.

## Inheritance

**Insight 1 · "Keeper of Memories"**: Whenever \[Memory Replay\] is triggered on an ally, Loggerhead gains 1 stack of \["Clear Headed"\] for 2 rounds. At the end of the round, for every stack of \["Clear Headed"\] on self, recovers (the ally's Max HP x1.2%) HP for all allies carrying \[Memory Replay\].

**Insight 2 · "Keeper of Memories" II**: DMG Heal +10% when entering battle.

**Insight 3 · "Keeper of Memories" III**: Whenever an ally actively casts an incantation, for every 1 \[Neg Status\] inflicted on an enemy through that action, Loggerhead gains 1 stack of \["Clear Headed"\] for 2 rounds.

| Insight | Max level | Materials |
| --- | --- | --- |
| 1 | 40 | Sharpodonty 12,000; Page of Plantal Vimen ×6; Silver Ore ×4; Milled Magnesia ×4 |
| 2 | 50 | Sharpodonty 30,000; Scroll of Plantal Vimen ×8; Esoteric Bones ×4; Golden Beetle ×2 |
| 3 | 60 | Sharpodonty 120,000; Tome of Plantal Vimen ×12; Murmur of Insanity ×5; Serpent Scepter ×2 |

## Portrait

**Portrait 1**: **Cinema Binge**: Mental DMG increased to 450%.

**Portrait 2**: **A Must-See!**: At incantation rank 1/2/3, deals 220%/260%/450% Mental DMG.

**Portrait 3**: **"Keeper of Memories"**: The HP recovered for allies in the \[Memory Replay\] status is increased to 1.7% of their Max HP.

**Portrait 4**: **A Must-See!**: At incantation rank 1/2/3, the number of \[Collection of Neg Status\] effects inflicted on the target hit is increased to 3/3/3.

**Portrait 5**: **A Mind-Blower!**: The DMG Taken Reduction granted by \[Memory Replay\] is increased to 25%.

## Statuses

- **Collection of Neg Status**: There are 3 effects: 1 stack of \[Rigidity\], 1 instance of \[Poison\], and 5 stacks of \[Burn\]. Prioritizes effects not yet applied.
- **Memory Replay**: DMG Taken Reduction +15%; after being attacked, inflicts 1 effect from \[Collection of Neg Status\] on the attacker for 2 rounds.
- **"Clear Headed"**: Healing Done +3% for 2 rounds (stacks up to 20 times, each stack is timed independently).
- **Rigidity**: When there are 2 stacks, turns into Petrify status or extends the duration of existing Petrify status for 1 round.
- **Poison**: At the end of the round, takes (the user's ATK x30%) Genesis DMG (stackable).
- **Burn**: Healing Taken -15% (unstackable). At the end of the round, takes (the holder's ATK x4%) Genesis DMG (stackable up to 30 times, multiple stacks of Burn is regarded as 1 \[Neg Status\], removes 50% of the stacks when triggered).

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Loggerhead | 空脑袋 | 空腦袋 | ロガーヘッド | 로거헤드 |

## Mechanics in detail

- In version 2.5, Burn inflicted by [Lopera](/arcanists/lopera/) gives Loggerhead one stack of "Clear Headed" for every Burn stack she adds.[^1]
- In version 2.5, an ally carrying the Preignition of [Isolde](/arcanists/isolde/) who uses a Mass attack gives Loggerhead several stacks of "Clear Headed" at once: hitting 3 enemies gives 3.[^1]
- In version 2.5, the Extra Action of [Isolde](/arcanists/isolde/) is not an active incantation cast, yet it gives Loggerhead stacks of "Clear Headed", and so does the Extra Action of [Lopera](/arcanists/lopera/); the Extra Actions of arcanists other than these two give none, even when they inflict Neg Statuses on enemies.[^1]
- In version 2.5, the extra Poison that the passive effects of [Tuesday](/arcanists/tuesday/) and [Willow](/arcanists/willow/) put on enemies gives Loggerhead no stacks of "Clear Headed", and neither does [Willow](/arcanists/willow/) turning an enemy's Poison into Hag's Bane with an incantation she plays.[^1]
- In version 2.5, The Horror's Delight of [Tuesday](/arcanists/tuesday/) gives Loggerhead 3 stacks of "Clear Headed" as it bounces among three targets; [Sotheby](/arcanists/sotheby/) with Euphoria gives 2 to 3 stacks with each rank 1 incantation she plays; the Flaming Bullets of [Lopera](/arcanists/lopera/) give 3 stacks each round without taking up an action; and against three enemies [Isolde](/arcanists/isolde/) gives 3 stacks each round on her own.[^1]

[^1]: [【重返未来1999】高上限的多功能奶妈！空脑袋角色评测｜技能解析  配队组合 角色塑造 心相共鸣 (Bilibili, 春风满马, 2025-01-17)](https://www.bilibili.com/video/BV1mswnePEKB/)
