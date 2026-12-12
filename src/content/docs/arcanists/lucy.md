---
title: "Lucy"
description: "Lucy is a 6-star Intellect arcanist who deals Reality DMG, runs on Dynamo stacks and reinforces her own cards."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Lucy's cards are reinforced one at a time, each by an Advancement earned for every 20 Dynamo the team gains; her Ultimate is reinforced only after all three of her incantations are."
lastVerified: 2026-11-22
aliases:
  - "露西"
  - "ルーシー"
  - "루시"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Lucy.png"
    url: https://reverse1999.fandom.com/wiki/File:Lucy.png
  - title: "Image file, uploaded 2024-05-24"
    url: https://static.wikia.nocookie.net/reverse1999/images/0/05/Lucy.png/revision/latest?cb=20240524031404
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
  - title: "Reverse: 1999 Wiki (Fandom), Lucy, revision 90493"
    url: https://reverse1999.fandom.com/wiki/Lucy?oldid=90493
  - title: "【重返未来1999】加入光荣的进化吧——露西0塑造全面评测丨机制详解 技能解析 出牌思路 心相＆共鸣 (Bilibili, 春风满马, 2024-05-16)"
    url: https://www.bilibili.com/video/BV1vx4y1p7FD/
---

![Lucy, full-length art](/art/characters/lucy.webp)

| Field | Value |
| --- | --- |
| Rarity | 6 stars |
| Afflatus | Intellect |
| Damage | Reality |
| Tags | DPS, Dynamo |
| Birthday | December 30 |
| Resonance Patterns | [Cross-shaped set](/systems/resonance/): Elucidation, Genuinity, Stupefaction, Aspirational, Hyperphrenia |
| Psychubes recommended in game | [Steps Forward](/psychubes/steps-forward/), [Blasphemer of Night](/psychubes/blasphemer-of-night/) |
| Mainland release | 2024-05-16 |
| Global release | 2024-09-19 |
| Garments | [The Queen's Game](/garments/store/) |
| Profile | [Cover, items, stories, garments and voice lines](/arcanists/lucy/profile/) |

## Stats

| Insight | Level | HP | ATK | Reality DEF | Mental DEF | Critical Technique |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,493 | 234 | 113 | 113 | 630 |
| 0 | 30 | 2,266 | 355 | 172 | 172 | 630 |
| 1 | 40 | 3,800 | 595 | 288 | 288 | 714 |
| 2 | 50 | 5,666 | 888 | 430 | 430 | 798 |
| 3 | 60 | 6,666 | 1,044 | 505 | 505 | 882 |

Each Insight stage adds 13.4% of the level 1 value, rounded down; the rows include it. Psychubes and Resonance add to these base values.

## Incantations

### Power of Speed

**Rank 1**: 1-target attack. Deals 200% Reality DMG. Consume 10 stacks of \[Dynamo\] to deal Reality DMG +60% for this attack.

**Rank 2**: 1-target attack. Deals 300% Reality DMG. Consume 10 stacks of \[Dynamo\] to deal Reality DMG +90% for this attack.

**Rank 3**: 1-target attack. Deals 500% Reality DMG. Consume 10 stacks of \[Dynamo\] to deal Reality DMG +150% for this attack.

### Electric Surge

**Rank 1**: Mass attack. Deals 150% Reality DMG to 2 enemies. Consume 10 stacks of \[Dynamo\] to either attack 1 additional target, or deal Reality DMG +40% if less than 3 enemies are present.

**Rank 2**: Mass attack. Deals 225% Reality DMG to 2 enemies. Consume 10 stacks of \[Dynamo\] to either attack 1 additional target, or deal Reality DMG +60% if less than 3 enemies are present.

**Rank 3**: Mass attack. Deals 375% Reality DMG to 2 enemies. Consume 10 stacks of \[Dynamo\] to either attack 1 additional target, or deal Reality DMG +100% if less than 3 enemies are present.

## Ultimate: A Step Forward

Self buff. Enters \[Pragmatist\] for 2 rounds. Gains 1 stack of \[Data Iteration\]. Loads 2 \[Charged Ammunition\].

## Inheritance

**Insight 1 · The First Push**: For every Moxie gained by self, gain 2 stacks of \[Dynamo\] for self. For every Moxie or Eureka gained by another ally, gain 1 stack of \[Dynamo\] for self. Whenever a total of 20 stacks of \[Dynamo\] is gained among all allies, gain \[Advancement\] for self.

**Insight 2 · The First Push II**: Critical Rate +10% when entering battle.

**Insight 3 · The First Push III**: Right after casting an Ultimate, gain \[Leadership\] for 2 rounds and cast \[Conservation of Energy\], which is considered a rank 2 incantation.

Whenever an enemy is defeated, gain 10 stacks of \[Dynamo\], 1 stack of \[Data Iteration\], and cast \[Conservation of Energy\], which is considered a rank 2 incantation (triggers up to 2 times per round).

| Insight | Max level | Materials |
| --- | --- | --- |
| 1 | 40 | Sharpodonty 18,000; Page of Mineral Wealth ×3; Page of Starlit Ascent ×3; Silver Ore ×6; Esoteric Bones ×5 |
| 2 | 50 | Sharpodonty 40,000; Scroll of Mineral Wealth ×5; Scroll of Starlit Ascent ×5; Solidus ×3; Salted Mandrake ×6 |
| 3 | 60 | Sharpodonty 200,000; Tome of Mineral Wealth ×8; Tome of Starlit Ascent ×8; Glowing Mothwing ×6; Golden Fleece ×3 |

## Portrait

**Portrait 1**: **The First Push**: \[Conservation of Energy\]'s Reality DMG is increased to 150%; now deals additional damage when the target's current HP is below 75%, and the additional DMG is increased to 100%.

**Portrait 2**: **A Step Forward**: \[Pragmatist\] and \[Leadership\]'s durations are increased to 3 rounds, and the Stronger Afflatus Damage Multiplier increase is now 20%.

**Portrait 3**: **The First Push**: \[Data Iteration\]'s ATK bonus is increased to 6%; and whenever an enemy is defeated, the stacks of \[Data Iteration\] gained is increased to 2.

**Portrait 4**: **The First Push**: \[Conservation of Energy\]'s Reality DMG is increased to 200%; the maximum number of times \[Conservation of Energy\] can trigger when an enemy is defeated is increased to 4 times per round.

**Portrait 5**: **The First Push**: \[Data Iteration\]'s ATK bonus is increased to 8%, and maximum stacks is increased to 6; and whenever an ally gains 1 Moxie or Eureka, the stacks of \[Dynamo\] gained is increased to 2.

## Euphoria

**Epiphany 1, level 1**: At the start of the round, if not under a \[Pulsing Field\] of any level, deploy \[Pulsing Field Lv.1\]. After casting a reinforced incantation, transfer up to 10 stacks of \[Dynamo\] into the \[Pulsing Field\].

**Epiphany 1, level 2**: When entering battle, gain 20 stacks of \[Dynamo\]. After reinforcing an incantation, gain 1 stack of \[Data Iteration\].

**Epiphany 1, level 3**: Gain \[Amplified Surge\].

**Epiphany 1, level 4**: Reinforced incantations no longer consume \[Dynamo\]. No longer gains \[Dynamo\] when an enemy is defeated. When under a \[Pulsing Field\], reinforced incantations additionally deal (\[Conservation of Energy\]'s Reality DMG x50/70/120%) Reality DMG based on the array's level. When under \[Pulsing Field Lv.3\], for every stack of \[Dynamo\] owned, reinforced incantations additionally deal 8% Reality DMG. Reinforced incantations benefit from Ultimate Might at a 100% rate, and for every stack of \[Data Iteration\] owned, this rate increases by 10%.

## Statuses

- **Dynamo**: A product of technology used for meticulous machinery (up to 30 stacks, undispellable).
- **Pragmatist**: All attacks are considered to be of a stronger Afflatus. Stronger Afflatus Damage Multiplier +10% (undispellable).
- **Data Iteration**: ATK +4% (stackable up to 5 times, undispellable).
- **Charged Ammunition**: Right before attacking, gain 5 stacks of \[Dynamo\] (-1 stack after trigger).
- **Advancement**: At the start of the next round, choose to reinforce one of three incantations. If all three incantations are reinforced, then reinforce the Ultimate instead (undispellable).
- **Leadership**: \[Force Field\] effect: Grants Stronger Afflatus Damage Multiplier +10% to other allies (undispellable).
- **Conservation of Energy**: Mass attack. Deals 100% Reality DMG to all enemies. Consume 10 stacks of \[Dynamo\] to grant Penetration Rate +50% to this attack. If reinforced, this attack deals an 50% additional Reality DMG to targets below 50% HP, ignores Dodge and does not trigger Reflect or Riposte.
- **Pulsing Field**: At the start of the round, Pulsing Field upgrades based on the \[Dynamo\] transferred into it. At 50+, upgrades into \[Pulsing Field Lv.2\]. At 120+, upgrades into \[Pulsing Field Lv.3\]. When Pulsing Field disappears, all \[Dynamo\] transferred into it are also cleared.
- **Pulsing Field Lv.1**: All allies gain DMG Bonus +15% for 3 rounds.
- **Amplified Surge**: Reaching \[Pulsing Field Lv.3\]: Lucy gains 2 stacks of \[Overcharged Ammunition\].

  Under \[Pulsing Field Lv.3\]: Lucy gains 1 stack of \[Overcharged Ammunition\] after landing a critical hit.
- **Pulsing Field Lv.3**: All allies gain Ultimate Might +35%, Incantation Might +25%, and DMG Bonus +15% for 2 rounds.
- **Force Field**: The holder is granting effects to the relevant characters. Disappears when defeated.
- **Pulsing Field Lv.2**: All allies gain Incantation Might +25% and DMG Bonus +15% for 3 rounds.
- **Overcharged Ammunition**: Right before attacking, gain 10 stacks of \[Dynamo\] (-1 stack after trigger).

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Lucy | 露西 | 露西 | ルーシー | 루시 |

## Mechanics in detail

- In version 1.9, Moxie or Eureka that a teammate gains past the cap does not trigger Insight 1, and neither does Moxie Lucy gains past her own cap, so that part gives no Dynamo.[^1]
- In version 1.9, Insight 3 triggers not only when an ally's attack defeats an enemy but also when an enemy leaves the field through passive damage on the team's side, such as reflected damage from [Balloon Party](/arcanists/balloon-party/), Poison, Burn or Ricochet, or through a mechanic of its own.[^1]
- In version 1.9, each time Lucy acts she gains her Moxie before Dynamo is consumed, and that Moxie gives her 2 Dynamo through Insight 1, so Power of Speed and Electric Surge already get their Dynamo effect when cast at 8 Dynamo.[^1]
- In version 1.9, Lucy gains Advancement at most once per round and makes only one reinforcement at the start of the next round, so 40, 60 or even 80 Dynamo gained in one round still gives a single Advancement.[^1]

[^1]: [【重返未来1999】加入光荣的进化吧——露西0塑造全面评测丨机制详解 技能解析 出牌思路 心相＆共鸣 (Bilibili, 春风满马, 2024-05-16)](https://www.bilibili.com/video/BV1vx4y1p7FD/)
