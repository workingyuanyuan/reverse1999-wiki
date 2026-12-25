---
title: "Semmelweis"
description: "Semmelweis is a 6-star Mineral arcanist who spends HP to deal Reality DMG and buff the team; she has Euphoria."
appliesTo: "Reverse: 1999, global client 112.0.1112 (version 4.0) and mainland China client 113.0.1455 (version 4.2)"
caveat: "Her Ultimate takes 20% of current HP from every ally, not only from her; her Blood Domain then turns the missing HP into DMG Bonus."
lastVerified: 2026-11-22
aliases:
  - "塞梅爾維斯"
  - "塞梅尔维斯"
  - "センメルワイス"
  - "제멜바이스"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Semmelweis.png"
    url: https://reverse1999.fandom.com/wiki/File:Semmelweis.png
  - title: "Image file, uploaded 2024-06-03"
    url: https://static.wikia.nocookie.net/reverse1999/images/0/0d/Semmelweis.png/revision/latest?cb=20240603154457
sources:
  - title: "re1999-data-global, global client 112.0.1112: character, skill and Euphoria tables"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/f62368e408c79bc76cfcb35af3209aa4caed9380/data/json
  - title: "re1999-data-global, global client 112.0.1112: English text"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/configs/language/language_en.json
  - title: "re1999-data, mainland client 113.0.1455: character.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/4ebd80c77aa9a039c66af13dfede16aba3404620/data/json/character.json
  - title: "re1999-data, mainland client 113.0.1455: character_level.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/4ebd80c77aa9a039c66af13dfede16aba3404620/data/json/character_level.json
  - title: "re1999-data, mainland client 113.0.1455: character_rank.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/4ebd80c77aa9a039c66af13dfede16aba3404620/data/json/character_rank.json
  - title: "re1999-data, mainland client 113.0.1455: SkillConfig.lua (stats by level and Insight)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/4ebd80c77aa9a039c66af13dfede16aba3404620/data/lua/modules/logic/character/config/SkillConfig.lua
  - title: "re1999-data, mainland client 113.0.1455: HeroMo.lua (base stats on the stats screen)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/4ebd80c77aa9a039c66af13dfede16aba3404620/data/lua/modules/logic/character/model/HeroMo.lua
  - title: "Reverse: 1999 Wiki (Fandom), Semmelweis, revision 89245"
    url: https://reverse1999.fandom.com/wiki/Semmelweis?oldid=89245
  - title: "【重返未来1999】烧血术阵吸血鬼？——塞梅尔维斯角色评测丨 操作细节解析 机制解读 出牌思路 配队＆心相＆共鸣 (Bilibili, 春风满马, 2024-05-17)"
    url: https://www.bilibili.com/video/BV15b421B7Nc/
---

![Semmelweis, full-length art](/art/characters/semmelweis.webp)

| Field | Value |
| --- | --- |
| Rarity | 6 stars |
| Afflatus | Mineral |
| Damage | Reality |
| Tags | DPS, HP Sacrifice, Support, Array |
| Birthday | August 19 |
| Resonance Patterns | [Z-shaped set](/systems/resonance/): Elucidation, Genuinity, Mercy, Equanimity, Equibalance |
| Psychubes recommended in game | [The Third Commitment](/psychubes/the-third-commitment/), [In the Shadow](/psychubes/in-the-shadow/), [From the Depths](/psychubes/from-the-depths/) |
| Mainland release | 2024-05-16 |
| Global release | 2024-09-19 |
| Garments | [A Knock on the Door](/garments/store/), [The Wax and Wane of the Heart](/garments/pass/), [塞梅尔维斯的往日](/garments/events/) |
| Profile | [Cover, items, stories, garments and voice lines](/arcanists/semmelweis/profile/) |

## Stats

| Insight | Level | HP | ATK | Reality DEF | Mental DEF | Critical Technique |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,360 | 254 | 128 | 128 | 273 |
| 0 | 30 | 2,064 | 385 | 194 | 194 | 273 |
| 1 | 40 | 3,461 | 646 | 326 | 326 | 309 |
| 2 | 50 | 5,161 | 963 | 486 | 486 | 345 |
| 3 | 60 | 6,072 | 1,133 | 572 | 572 | 381 |

Each Insight stage adds 13.4% of the level 1 value, rounded down; the rows include it. Psychubes and Resonance add to these base values.

## Incantations

### Signature Floppy

**Rank 1**: 1-target attack. Loses (Current HP x10%) HP and deals 220% Reality DMG.

**Rank 2**: 1-target attack. Loses (Current HP x10%) HP and deals 330% Reality DMG.

**Rank 3**: 1-target attack. Loses (Current HP x10%) HP and deals 550% Reality DMG.

### Effective Means

**Rank 1**: 1-target buff. Grants the \[Fresh Blood\] status to an ally for 2 rounds, then grants DMG Dealt +15% to all allies and an additional DMG Dealt +10% to the ally in the \[Fresh Blood\] status for 2 rounds.

**Rank 2**: 1-target buff. Grants the \[Fresh Blood\] status to an ally for 2 rounds, then grants DMG Dealt +20% to all allies and an additional DMG Dealt +10% to the ally in the \[Fresh Blood\] status for 2 rounds.

**Rank 3**: 1-target buff. Grants the \[Fresh Blood\] status to an ally for 2 rounds, then grants DMG Dealt +30% to all allies and an additional DMG Dealt +10% to the ally in the \[Fresh Blood\] status for 2 rounds.

## Ultimate: And So It Rises Again

Mass buff. All allies lose (Current HP x20%) HP. Creates a special array \[Blood Domain\] for 3 rounds. Enters the \[Feral Instinct\] status for 3 rounds.

## Inheritance

**Insight 1 · Blood Thirst**: When entering battle, lose own (Current HP x20%) HP and grant Moxie +3 to self.

**Insight 2 · Blood Thirst II**: DMG Dealt +8% when entering battle.

**Insight 3 · Blood Thirst III**: Right after casting an Ultimate, lose an additional own (Current HP x10%) HP and gain Moxie +1.

When in the \[Feral Instinct\] status, for each HP loss effect suffered by any ally when an ally takes an action, this \[Truth Revealed\] deals an additional Reality DMG +30%, stacking up to 20 times.

| Insight | Max level | Materials |
| --- | --- | --- |
| 1 | 40 | Sharpodonty 18,000; Page of Mineral Wealth ×6; Trembling Tooth ×5; Rough Silver Ingot ×5 |
| 2 | 50 | Sharpodonty 40,000; Scroll of Mineral Wealth ×10; Cicada Wings ×6; Bifurcated Skeleton ×6 |
| 3 | 60 | Sharpodonty 200,000; Tome of Mineral Wealth ×16; Murmur of Insanity ×6; Fruit of Good and Evil ×3 |

## Portrait

**Portrait 1**: **And So It Rises Again**: \[Blood Domain\]'s deployed effect is now: Whenever an ally attacks, for every 10% of their Missing HP, gain an additional DMG Bonus +7.5% (up to 60%).

**Portrait 2**: **Blood Thirst**: When in the \[Feral Instinct\] status, for each HP loss effect suffered by any ally when an ally takes an action, this \[Truth Revealed\] now deals an additional Reality DMG +45%.

**Portrait 3**: **And So It Rises Again**: When in the \[Feral Instinct\] status, \[Truth Revealed\]'s Reality DMG dealt to all enemies is increased to 120%.

**Portrait 4**: **Signature Floppy**: Reality DMG is increased to 260/390/630%.

**Portrait 5**: **Blood Thirst**: When in the \[Feral Instinct\] status, for each HP loss effect suffered by any ally when an ally takes an action, this \[Truth Revealed\] now deals an additional Reality DMG +60%.

## Euphoria

**Epiphany 1, level 1**: Whenever an ally loses HP, accumulates points of \[Bloodtithe\].

When entering battle, gain Max HP +50% and grant (Semmelweis's Max HP x10%) Max HP to other allies.

**Epiphany 1, level 2**: **Effective Means** Enhancement: DMG dealt by allies under the \[Fresh Blood\] status is additionally increased by 10% and the duration of the granted statuses is increased to 3 rounds.

\[Fresh Blood\]'s effect changed to: When taking an action, lose 10% of current HP. Critical Rate +20%. Critical DMG +20%.

**Epiphany 1, level 3**: For every 8 \[Bloodtithe\] points gained by the team, gain Moxie +1 for self.

\[Truth Revealed\] deals (30% of own Max HP instead of ATK) Reality DMG plus 100% Reality DMG and grants \[Bloodtithe\] points +2.

**Epiphany 1, level 4**: \[Blood Domain\] Additional Effects: All allies' Healing Taken +10%. For every 10% missing Max HP on allies, they gain an additional Healing Taken +4% (up to 32%).

When under \[Blood Domain\], if max \[Bloodtithe\] reaches 50/70, after an ally takes an action, they lose 5% of current HP and gain Extra Action DMG Dealt +15%/30%. If the ally has \[Fresh Blood\], they gain an additional Extra Action DMG Dealt +10%/20%.

## Statuses

- **Fresh Blood**: Right before actively casting an incantation, lose (Current HP x5%) HP to grant Critical Rate +15% to this action. Only 1 \[Fresh Blood\] can exist on the allied side at a time.
- **Blood Domain**: \[Array\] effect: Allied characters gain DMG Taken Reduction +20%. Whenever an ally attacks, for every 10% of their Missing HP, gain an additional DMG Bonus +5% (up to 40%).
- **Feral Instinct**: At the end of the round, casts \[Truth Revealed\] if still under the Feral Instinct status.
- **Truth Revealed**: Mass attack. Deals 80% Reality DMG to all enemies.
- **Bloodtithe**: Whenever allies lose 3000 HP combined, accumulate 1 point of Bloodtithe; HP lost from being attacked accumulates Bloodtithe at only 30% efficiency. Mutually exclusive with \[Lingering Glow\] and \[Pursuit Scope\].
- **Array**: Battlefield effect. Continuously affects characters on the field (only one type of array can exist at a time, whether on the allied or enemy side).
- **Lingering Glow**: Accumulates \[Lingering Glow\] whenever an enemy is inflicted with \[Burn\] or \[Halo\]. The fewer enemies there are, the more \[Lingering Glow\] is accumulated. Mutually exclusive with \[Bloodtithe\] and \[Pursuit Scope\].
- **Pursuit Scope**: Before casting incantations, if there are at least \[Pursuit Point\] x6, the Pursuit Scope can be activated to enter a \[Full Pursuit\]. Mutually exclusive with \[Lingering Glow\] and \[Bloodtithe\].
- **Burn**: Healing Taken -15% (unstackable). At the end of the round, takes (the holder's ATK x4%) Genesis DMG (stackable up to 30 times, multiple stacks of Burn is regarded as 1 \[Neg Status\], removes 50% of the stacks when triggered).
- **Halo**: Healing Taken -25% (unstackable). At the end of the round, takes (the inflicter's ATK x4%) Genesis DMG (stackable up to 30 times, multiple stacks of Halo are regarded as 1 \[Neg Status\], removes 50% of the stacks when triggered).
- **Pursuit Point**: Up to 15 points can be stored at a time.
- **Full Pursuit**: During this phase, \[Pursuit\] characters can consume \[Pursuit Point\] of their Afflatus to cast their \[Pursuit Incantation\] (up to \[Pursuit Point\] x10 per Full Pursuit).

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Semmelweis | 塞梅尔维斯 | 塞梅爾維斯 | センメルワイス | 제멜바이스 |

## Mechanics in detail

- In version 1.9, with four allies on the field, Semmelweis's Ultimate counts as five HP losses for her Insight 3: one for each of the four allies, herself included, and one for the extra loss of Insight 3; at 30% per loss, the Truth Revealed cast at the end of that round deals at least 230% Reality DMG.[^1]
- In version 1.9, during Feral Instinct, HP that an ally loses to an enemy's Riposte set off by the ally's attack adds no stack to Truth Revealed, while HP lost to an enemy's Counter set off by the ally's attack adds a stack.[^1]
- In version 1.9, HP lost to Poison during the allies' round adds no stack to Truth Revealed, while HP lost to Bleed when an ally acts adds a stack.[^1]
- In version 1.9, an ally with Fresh Blood who plays a card loses HP and adds a stack to Truth Revealed; an extra action by that ally costs no HP and adds no stack.[^1]
- In version 1.9, Fresh Blood is classified as a Special status and cannot be dispelled.[^1]
- In version 1.9, when another ally who also holds Fresh Blood loses HP by setting off a skill effect, that one action adds two stacks to Truth Revealed.[^1]
- In version 1.9, every HP loss from Semmelweis's skills bypasses Shields and takes HP directly; damage that a Shield absorbs during an ally's action, such as from an enemy's Counter or from Bleed, still adds a stack to Truth Revealed.[^1]
- In version 1.9, the Truth Revealed that Semmelweis casts at the end of the round counts as an extra attack, so it charges the Eureka of [37](/arcanists/37/), and it always resolves before the automatic end-of-round healing of [Vila](/arcanists/vila/).[^1]
- In version 1.9, the DMG Taken Reduction of Blood Domain stacks with Sturdiness and with damage-reduction buffs.[^1]

[^1]: [【重返未来1999】烧血术阵吸血鬼？——塞梅尔维斯角色评测丨 操作细节解析 机制解读 出牌思路 配队＆心相＆共鸣 (Bilibili, 春风满马, 2024-05-17)](https://www.bilibili.com/video/BV15b421B7Nc/)
