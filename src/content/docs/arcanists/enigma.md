---
title: "Enigma"
description: "Enigma is a 6-star Intellect Dynamo support who deals Reality DMG and guards the team with Bastion."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Enigma's Bastion, which guards the whole team, cannot coexist with a Shield."
lastVerified: 2026-11-22
aliases:
  - "啞謎"
  - "哑谜"
  - "エニグマ"
  - "이니그마"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Enigma.png"
    url: https://reverse1999.fandom.com/wiki/File:Enigma.png
  - title: "Image file, uploaded 2026-05-20"
    url: https://static.wikia.nocookie.net/reverse1999/images/8/8b/Enigma.png/revision/latest?cb=20260520183607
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
  - title: "Reverse: 1999 Wiki (Fandom), Enigma, revision 92535"
    url: https://reverse1999.fandom.com/wiki/Enigma?oldid=92535
  - title: "【重返未来1999】新形态泛用盾辅！ 哑谜0塑造评测丨机制解析  配队建议 心相选择 共鸣摆放 (Bilibili, 春风满马, 2026-04-09)"
    url: https://www.bilibili.com/video/BV1BiDpB9EEJ/
  - title: "哑谜机制测试 (NGA, 欧米嘉·风焰, 2026-04-10)"
    url: https://bbs.nga.cn/read.php?tid=46546281
  - title: "欧米嘉·风焰's reply in 哑谜机制测试 (NGA, 2026-04-14)"
    url: https://bbs.nga.cn/read.php?pid=864601392
---

![Enigma, full-length art](/art/characters/enigma.webp)

| Field | Value |
| --- | --- |
| Rarity | 6 stars |
| Afflatus | Intellect |
| Damage | Reality |
| Tags | Shield, Dynamo, Support, Array |
| Birthday | October 16 |
| Resonance Patterns | [U-shaped set](/systems/resonance/): Hyper, Overindulgence, Quiescence, Prudentiality, Equanimity |
| Psychubes recommended in game | [The Riddle's Limit](/psychubes/the-riddles-limit/) |
| Mainland release | 2026-04-09 |
| Global release | 2026-07-02 |
| Garments | [To Fathom the Depths](/garments/store/) |
| Profile | [Cover, items, stories, garments and voice lines](/arcanists/enigma/profile/) |

## Stats

| Insight | Level | HP | ATK | Reality DEF | Mental DEF | Critical Technique |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,404 | 271 | 131 | 131 | 300 |
| 0 | 30 | 2,132 | 411 | 198 | 198 | 300 |
| 1 | 40 | 3,574 | 689 | 332 | 332 | 340 |
| 2 | 50 | 5,329 | 1,028 | 495 | 495 | 380 |
| 3 | 60 | 6,270 | 1,209 | 582 | 582 | 420 |

Each Insight stage adds 13.4% of the level 1 value, rounded down; the rows include it. Psychubes and Resonance add to these base values.

## Incantations

### Infinite Translation

**Rank 1**: 1-target attack. Deals 200% Reality DMG. Grants 3 stacks of \[Ciphertext\] to all allies and gains 10 stacks of \[Dynamo\].

**Rank 2**: 1-target attack. Deals 300% Reality DMG. Grants 4 stacks of \[Ciphertext\] to all allies and gains 10 stacks of \[Dynamo\].

**Rank 3**: 1-target attack. Deals 500% Reality DMG. Grants 5 stacks of \[Ciphertext\] to all allies and gains 10 stacks of \[Dynamo\].

### Meshing Minds

**Rank 1**: Self buff. Gains a \[Bastion\] with (own ATK x280%) HP. If this unit is already holding a \[Bastion\], the value of this \[Bastion\] is stacked on top of the existing \[Bastion\], up to a maximum \[Bastion\] value of (Enigma's ATK x1250%) HP. While holding this \[Bastion\], prevents the first 4 \[Control\] effects inflicted on all allies each round. Gains 10 stacks of \[Dynamo\].

**Rank 2**: Self buff. Gains a \[Bastion\] with (own ATK x420%) HP. If this unit is already holding a \[Bastion\], the value of this \[Bastion\] is stacked on top of the existing \[Bastion\], up to a maximum \[Bastion\] value of (Enigma's ATK x1250%) HP. While holding this \[Bastion\], prevents the first 4 \[Control\] effects inflicted on all allies each round. Gains 10 stacks of \[Dynamo\].

**Rank 3**: Self buff. Gains a \[Bastion\] with (own ATK x700%) HP. If this unit is already holding a \[Bastion\], the value of this \[Bastion\] is stacked on top of the existing \[Bastion\], up to a maximum \[Bastion\] value of (Enigma's ATK x1250%) HP. While holding this \[Bastion\], prevents the first 4 \[Control\] effects inflicted on all allies each round. Gains 10 stacks of \[Dynamo\].

## Ultimate: The Riddle and the Answer

Self buff. Gains \[Cipher Machine\] for 2 rounds. Dispels all \[Stats Down\], \[Neg Status\], and \[Control\] effects from all allies. Gains 5 stacks of \[Loop Chain\].

## Inheritance

**Insight 0 · Precognition**: Gains \[Amplified Surge\].

At the start of the round, if not under a \[Pulsing Field\] of any level, deploys \[Pulsing Field Lv.1\].

When entering battle, grants 10 stacks of \[Ciphertext\] to all allies, gains 10 stacks of \[Dynamo\], and gains a \[Bastion\] with (own ATK x280%) HP. If this unit is already holding a \[Bastion\], the value of this \[Bastion\] is stacked on top of the existing \[Bastion\], up to a maximum \[Bastion\] value of (Enigma's ATK x1250%) HP. While holding this \[Bastion\], prevents the first 4 \[Control\] effects inflicted on all allies each round.

At the end of the round, transfers up to 10 stacks of \[Dynamo\] into the \[Pulsing Field\].

Ultimate does not take up the allied Incantation Draw Limit.

**Insight 1 · The 26th Input**: Whenever an ally actively takes an action, whenever an ally is attacked, and at the end of the round, gains 1 stack of \[Loop Chain\].

When there are 1/2/3 or more \[Dynamo\] characters on the team, all allies' \[Ciphertext\] stack limits increase by 1/2/5.

**Insight 2 · The 26th Input II**: ATK +5% when entering battle.

**Insight 3 · The 26th Input III**: When entering battle, gains Moxie +3. All allies' \[Dynamo\] stack limits increase by 20.

At the start of the round, if this unit is holding a \[Bastion\], grants DMG Taken Reduction +30% to all allies for 2 rounds.

| Insight | Max level | Materials |
| --- | --- | --- |
| 1 | 40 | Sharpodonty 18,000; Page of Mineral Wealth ×3; Page of Starlit Ascent ×3; Spell of Banishing ×6; Perpetual Cog ×5 |
| 2 | 50 | Sharpodonty 40,000; Scroll of Mineral Wealth ×5; Scroll of Starlit Ascent ×5; Cicada Wings ×6; Bifurcated Skeleton ×6 |
| 3 | 60 | Sharpodonty 200,000; Tome of Mineral Wealth ×8; Tome of Starlit Ascent ×8; Watch Core ×6; Walking Terror ×3 |

## Portrait

**Portrait 1**: \[Bastion\] now prevents the first 6 \[Control\] effects inflicted on all allies each round.**Precognition**: When entering battle, Enigma now increases all allies' \[Dynamo\] stack limits by 40.**The Riddle and the Answer**: \[Cipher Machine\] now lasts 3 rounds; \[Ciphertext\] count limit increased to 40.

**Portrait 2**: **The Riddle and the Answer**: \[Cipher Machine\] now grants Critical DMG +30% to all allies; for each stack of \[Ciphertext\] removed, allies now gain DMG Bonus +2.4%.

**Portrait 3**: **Infinite Translation** now deals 240%/360%/600% Reality DMG at rank 1/2/3.\[Closed-Loop Principle\] now deals 240% Reality DMG.**The Riddle and the Answer**: \[Cipher Machine\] now grants DMG Bonus +2.8% to all allies for each stack of \[Ciphertext\] removed.

**Portrait 4**: **Precognition**: \[Bastion\] HP gained when entering battle increased to Enigma's ATK x340%. \[Bastion\] HP gained via **Meshing Minds** increased to Enigma's ATK x340%/510%/850%; \[Bastion\] HP gained when casting \[Closed-Loop Principle\] increased to Enigma's ATK x340%.

**Portrait 5**: **Precognition**: When the team attacks under \[Pulsing Field Lv.3\], each stack of \[Dynamo\] held now grants Incantation Might +0.6% (for Reality DMG characters, Reality DMG +8% additionally; for Mental DMG characters, Incantation Might +0.6% additionally).

## Statuses

- **Ciphertext**: When transferring \[Dynamo\] into the \[Pulsing Field\], \[Pulsing Field\] gains additional stacks of \[Dynamo\] equal to the number of \[Ciphertext\] stacks held (stackable up to 5 times at base, removed after trigger).
- **Dynamo**: A product of technology used for meticulous machinery (up to 30 stacks, undispellable).
- **Bastion**: Blocks DMG for all allies. When 1/2/3/4 allies take DMG at the same time, each point of \[Bastion\] HP blocks 1/1.2/1.5/1.8 points of DMG. All allies cannot lose HP due to enemy DMG until \[Bastion\] HP is fully depleted, after which this effect is removed. \[Bastion\] is mutually exclusive with Shield.
- **Control**: Statuses that limit characters' actions: Daze, Petrify, Nightmare, Freeze, Disarm, Silence, Seal.
- **Cipher Machine**: Grants Critical DMG +20% to all allies. For each stack of \[Ciphertext\] removed among all allies so far, additionally grants DMG Bonus +2% to all allies (counts up to 30 stacks; \[Ciphertext\] removal counter resets after trigger).
- **Loop Chain**: When this reaches 5 stacks, casts \[Closed-Loop Principle\] once and removes 5 stacks of \[Loop Chain\] (stackable up to 9 times).
- **Amplified Surge**: After activating \[Pulsing Field Lv.3\], gains Moxie +1.

  When under \[Pulsing Field Lv.3\], all allies gain 3 stacks of \[Ciphertext\] at the start of the round. When an ally attacks, the attack gains Incantation Might +(number of \[Dynamo\] stacks held x0.4%). When a Reality DMG ally attacks, the attack deals an additional (number of \[Dynamo\] stacks held x6%) Reality DMG. When a Mental DMG ally attacks, the attack gains an additional Incantation Might +(number of \[Dynamo\] stacks held x0.4%).
- **Pulsing Field**: At the start of the round, Pulsing Field upgrades based on the \[Dynamo\] transferred into it. At 50+, upgrades into \[Pulsing Field Lv.2\]. At 120+, upgrades into \[Pulsing Field Lv.3\]. When Pulsing Field disappears, all \[Dynamo\] transferred into it are also cleared.
- **Pulsing Field Lv.1**: All allies gain DMG Bonus +15% for 3 rounds.
- **Closed-Loop Principle**: Mass attack. Deals 200% Reality DMG to all enemies. Grants 5 stacks of \[Ciphertext\] to all allies and gains a \[Bastion\] with (own ATK x280%) HP. If this unit is already holding a \[Bastion\], the value of this \[Bastion\] is stacked on top of the existing \[Bastion\], up to a maximum \[Bastion\] value of (Enigma's ATK x1250%) HP. While holding this \[Bastion\], prevents the first 6 \[Control\] effects inflicted on all allies each round. After attacking, gains Moxie +1 and 5 stacks of \[Dynamo\].
- **Pulsing Field Lv.3**: All allies gain Ultimate Might +35%, Incantation Might +25%, and DMG Bonus +15% for 2 rounds.
- **Pulsing Field Lv.2**: All allies gain Incantation Might +25% and DMG Bonus +15% for 3 rounds.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Enigma | 哑谜 | 啞謎 | エニグマ | 이니그마 |

## Mechanics in detail

- In version 3.6, when the team takes a mass attack, Bastion is drawn on by the allies one after another, in an order that depends on where they stand, and allies standing further forward tend to draw on it first; once it runs out, the allies still to come take the damage to their HP.[^1]
- In version 3.6, in the round the field becomes Pulsing Field Lv.3 it changes level before the round-start effects, so the team already gets the 3 Ciphertext of Amplified Surge that round.[^2]
- In version 3.6, [Lucy](/arcanists/lucy/)'s Overcharged Ammunition adds its 10 Dynamo before that attack's damage is calculated, so with Overcharged Ammunition and at least 40 Dynamo before she acts she gets the full 50-Dynamo bonus of Enigma's Amplified Surge.[^2]
- In version 3.6, [Corvus](/arcanists/corvus/)'s end-of-round Sew It All Up attacks before it transfers its Dynamo, so with 50 Dynamo before the attack it gets the full bonus of Enigma's Amplified Surge.[^2]
- In version 3.6, casting the Ultimate while holding 4 Loop Chain wastes 1 stack, and an enemy attack that hits several allies at once gives only 1 Loop Chain.[^2]
- In version 3.6, Closed-Loop Principle is an extra action and neither a follow-up attack nor a Counter: it gets no follow-up DMG bonus from [All Honor is but Dust](/psychubes/all-honor-is-but-dust/), and [Ms. NewBabel](/arcanists/ms-newbabel/) does not change its damage.[^2]
- In version 3.6, Infinite Translation still gives its Dynamo and Ciphertext when the attack is dodged.[^2]
- In version 3.6, Bastion is a category of its own, as Shield is, so effects that work on Shield do not work on it; the Bastion Enigma has on entering battle is added directly as a status, not through an extra action, and its cap is set from her ATK when she gains it, so raising her ATK in battle does not raise the cap while the Bastion lasts.[^2]
- In version 3.6, when an attack that carries Control breaks the Bastion, the damage resolves first, breaking the Bastion and ending its immunity to Control, and the Control is applied after.[^2]
- In version 3.6, when the team is attacked, each ally's actual damage taken is worked out first and the absorption rate set by the number of allies hit, then a share such as [Fatutu](/arcanists/fatutu/)'s Shared Shells, Shared Fate splits the damage once more, and only then is the Bastion drawn on ally by ally.[^2]
- In version 3.6, Cipher Machine is a Pos Status, not a Force Field; when Enigma casts the Ultimate it takes the count of Ciphertext removed since her last Ultimate and then resets that count.[^2]
- In version 3.6, Amplified Surge is a hidden status that each Dynamo arcanist holds for themselves, so under Pulsing Field Lv.3 every Dynamo arcanist in the team triggers their own, not only the one in the first position.[^3]

[^1]: [【重返未来1999】新形态泛用盾辅！ 哑谜0塑造评测丨机制解析  配队建议 心相选择 共鸣摆放 (Bilibili, 春风满马, 2026-04-09)](https://www.bilibili.com/video/BV1BiDpB9EEJ/)
[^2]: [哑谜机制测试 (NGA, 欧米嘉·风焰, 2026-04-10)](https://bbs.nga.cn/read.php?tid=46546281)
[^3]: [欧米嘉·风焰's reply in 哑谜机制测试 (NGA, 2026-04-14)](https://bbs.nga.cn/read.php?pid=864601392)
