---
title: "Kakania"
description: "Kakania is a 6-star Plant arcanist who takes damage for her allies and turns it into Genesis DMG and healing."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Once her Empathy is full (20% of her Max HP), Kakania stops taking damage for allies; her Ultimate empties it."
lastVerified: 2026-11-22
aliases:
  - "卡卡尼亞"
  - "卡卡尼亚"
  - "カカニア"
  - "카카니아"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Kakania.png"
    url: https://reverse1999.fandom.com/wiki/File:Kakania.png
  - title: "Image file, uploaded 2024-06-03"
    url: https://static.wikia.nocookie.net/reverse1999/images/3/3f/Kakania.png/revision/latest?cb=20240603154318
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
  - title: "Reverse: 1999 Wiki (Fandom), Kakania, revision 85003"
    url: https://reverse1999.fandom.com/wiki/Kakania?oldid=85003
  - title: "【重返未来1999】最强攻击辅助！——卡卡尼亚0塑造全面评测丨机制详解 技能解析 出牌思路 心相＆共鸣 (Bilibili, 春风满马, 2024-06-06)"
    url: https://www.bilibili.com/video/BV1RD421u7c3/
  - title: "卡卡尼亚机制测试 (NGA, 欧米嘉·风焰, 2024-06-06)"
    url: https://bbs.nga.cn/read.php?tid=40438254
  - title: "欧米嘉·风焰's reply in 卡卡尼亚机制测试 (NGA, 2024-06-06)"
    url: https://bbs.nga.cn/read.php?pid=763457817
  - title: "【重返未来1999】 毒队「全新」升级！笃笃骨0塑造全面评测丨机制解析 出牌思路 角色定位 适配队友 心相＆共鸣 (Bilibili, 春风满马, 2024-10-31)"
    url: https://www.bilibili.com/video/BV1cGSEYHEYB/
  - title: "【重返未来1999】强力群奶！拒绝暴毙！图图石子0塑造全面评测 | 技能解析 出牌思路 配队组合 心相共鸣 (Bilibili, 春风满马, 2024-12-26)"
    url: https://www.bilibili.com/video/BV1PhCqY8EwV/
---

![Kakania, full-length art](/art/characters/kakania.webp)

| Field | Value |
| --- | --- |
| Rarity | 6 stars |
| Afflatus | Plant |
| Damage | Mental |
| Tags | Heal, Support |
| Birthday | December 7 |
| Resonance Patterns | [U-shaped set](/systems/resonance/): Hyper, Overindulgence, Quiescence, Prudentiality, Equanimity |
| Psychubes recommended in game | [The Fighter's Best Wishes](/psychubes/the-fighters-best-wishes/) |
| Mainland release | 2024-06-06 |
| Global release | 2024-10-10 |
| Garments | [Seminars on Serenity](/garments/store/), [Guardian of the Broken](/garments/pass/), [镜中上校](/garments/events/) |
| Profile | [Cover, items, stories, garments and voice lines](/arcanists/kakania/profile/) |

## Stats

| Insight | Level | HP | ATK | Reality DEF | Mental DEF | Critical Technique |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,922 | 227 | 129 | 129 | 218 |
| 0 | 30 | 2,917 | 344 | 196 | 196 | 218 |
| 1 | 40 | 4,890 | 576 | 329 | 329 | 247 |
| 2 | 50 | 7,292 | 859 | 490 | 490 | 276 |
| 3 | 60 | 8,579 | 1,011 | 577 | 577 | 305 |

Each Insight stage adds 13.4% of the level 1 value, rounded down; the rows include it. Psychubes and Resonance add to these base values.

## Incantations

### Subconscious

**Rank 1**: 1-target attack. Deals 180% Mental DMG plus (Current \[Empathy\] x180%) Genesis DMG.

**Rank 2**: 1-target attack. Deals 270% Mental DMG plus (Current \[Empathy\] x220%) Genesis DMG.

**Rank 3**: 1-target attack. Deals 450% Mental DMG plus (Current \[Empathy\] x260%) Genesis DMG.

### Association

**Rank 1**: 1-target buff. When cast on self, recovers (the user's Max HP x20%) HP. When cast on other allies, loses own (Max HP x10%) HP and grants \[Solace\] to the target for 2 rounds.

**Rank 2**: 1-target buff. When cast on self, recovers (the user's Max HP x30%) HP. When cast on other allies, loses own (Max HP x15%) HP and grants \[Solace\] to the target for 2 rounds.

**Rank 3**: 1-target buff. When cast on self, recovers (the user's Max HP x40%) HP. When cast on other allies, loses own (Max HP x20%) HP and grants \[Solace\] to the target for 2 rounds.

## Ultimate: Id, Ego, and Superego

1-target attack. Deals 400% Mental DMG plus (Current \[Empathy\] x1000%) Genesis DMG to the target, resets \[Empathy\] to zero, and then starts recording the damage the target takes for the round. At the end of the round, deals (recorded damage taken x30%) \[Static Genesis DMG\] to the target.

## Inheritance

**Insight 1 · Psychoanalysis**: When attacked, directs 50% of the damage taken by other allies to Kakania instead.

Whenever Kakania takes damage, 10% of that damage is stored as \[Empathy\], which can store up to 20% of Kakania's Max HP. Once \[Empathy\] is full, Kakania can no longer take damage on behalf of other allies.

**Insight 2 · Psychoanalysis II**: When entering battle, Max HP +5%.

**Insight 3 · Psychoanalysis III**: Whenever \[Empathy\] stores (Kakania's Max HP x3%) damage, recovers own (Max HP x10%) HP for all allies.

When being healed, deals (Current \[Empathy\] x100%) Genesis DMG to all enemies.

| Insight | Max level | Materials |
| --- | --- | --- |
| 1 | 40 | Sharpodonty 18,000; Page of Plantal Vimen ×6; Spell of Banishing ×6; Perpetual Cog ×5 |
| 2 | 50 | Sharpodonty 40,000; Scroll of Plantal Vimen ×10; Rough Silver Ingot ×4; Biting Box ×5 |
| 3 | 60 | Sharpodonty 200,000; Tome of Plantal Vimen ×16; Glowing Mothwing ×6; Rheingold ×3 |

## Portrait

**Portrait 1**: **Association**: \[Solace\]'s ATK bonus is increased to 400, and the additional ATK bonus based on \[Empathy\] value is increased to 13%.

**Portrait 2**: **Psychoanalysis**: The threshold for \[Empathy\] to trigger healing is decreased from 3% HP to 2% HP. When healed, the Genesis DMG dealt is increased to (current Empathy value x120%).

**Portrait 3**: **Psychoanalysis**: \[Empathy\]'s maximum value is increased to 30% of Max HP. The percentage of damage taken that's converted to \[Empathy\] is changed to 15%.

**Portrait 4**: **Subconscious**: At rank 1/2/3, the Genesis DMG dealt is increased to (current \[Empathy\] value x270/310/350%).

**Portrait 5**: **Id, Ego, and Superego**: The additional Genesis DMG dealt is increased to (current \[Empathy\] value x1300%); the \[Static Genesis DMG\] dealt at the end of the round is increased to (recorded value x45%).

## Statuses

- **Empathy**: Enhances Kakania's incantations. Records Kakania's damage taken.
- **Solace**: Grants the target ally 300 ATK plus (on-cast \[Empathy\] value x10%) ATK.
- **Static Genesis DMG**: This type of Genesis DMG is not affected by relevant stat bonuses.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Kakania | 卡卡尼亚 | 卡卡尼亞 | カカニア | 카카니아 |

## Mechanics in detail

- In version 1.9, if the target of Id, Ego, and Superego dies before the end of the round, the Static Genesis DMG based on the damage recorded on it is lost.[^1]
- In version 1.9, the Genesis DMG of Insight 3 is triggered only by HP that an Insight or a card restores directly, such as the automatic healing from the Insights of [Tooth Fairy](/arcanists/tooth-fairy/), [Vila](/arcanists/vila/) and Kakania herself and most healers' healing cards.[^1]
- In version 1.9, healing that comes through a buff does not trigger the Genesis DMG of Insight 3: the healing card of [Sotheby](/arcanists/sotheby/) restores HP indirectly through the Cure buff and does not trigger it.[^1]
- In version 1.9, the DMG Heal and Leech Rate of [Druvis III](/arcanists/druvis-iii/)'s Circle of Life do not trigger the Genesis DMG of Insight 3 either.[^1]
- In version 1.9, when the healing card of [Vila](/arcanists/vila/) or [Yenisei](/arcanists/yenisei/) heals Kakania in several hits, each hit triggers the Genesis DMG of Insight 3 on all enemies once.[^1]
- In version 1.9, the Genesis DMG that Insight 3 deals when Kakania is healed is not an Extra Action.[^1]
- In version 1.9, Empathy only counts damage taken and moves no damage into storage: when Kakania takes on half of an ally's damage, the total stays the same, 1163 for one arcanist alone and 582 plus 581 when shared.[^2]
- In version 1.9, the half of an ally's damage that Kakania takes on is not reduced by her own DEF or DMG Taken Reduction.[^3]
- In version 1.9, Empathy grows from damage Kakania takes for allies or directly, from damage a Shield absorbs and from the HP that Association costs her; it does not grow from attacks she dodges, nor from HP other allies spend on their own skills or from damage over time such as Poison, which do not count as being attacked and so are not shared with her.[^2]
- In version 1.9, effects that an enemy attack applies, such as Poison, are not applied to Kakania when she takes on part of its damage.[^2]
- In version 1.9, the healing of Insight 3 cannot crit and is raised by Healing Done, and the Genesis DMG of Insight 3 is raised by Genesis DMG increases, which add up across sources: 75% from a stage and 15% from her Psychube make 90%.[^2]
- In version 1.9, [6](/arcanists/6/)'s Vitalize and [Avgust](/arcanists/avgust/)'s Cure do not trigger the Genesis DMG of Insight 3.[^2]
- In version 1.9, when Empathy rises by 6% of Kakania's max HP at once, the healing of Insight 3 triggers twice in a row.[^2]
- In version 1.9, Kakania's Genesis DMG cannot crit, unlike that of [37](/arcanists/37/) and [Ezra](/arcanists/ezra/), and the Genesis DMG of Subconscious is raised by Genesis DMG increases.[^2]
- In version 1.9, Association's healing on Kakania can crit and is raised by Healing Done, and the HP it costs her when cast on an ally can defeat her: the game does not leave her at 1 HP.[^2]
- In version 1.9, Solace is a Pos Status whose value is set when it is cast, after the HP that Association costs has been added to Empathy, and it does not change afterwards, even when Kakania's Ultimate clears Empathy.[^2]
- In version 1.9, the percentage ATK bonuses gained after entering battle multiply the ATK on entering battle first, and the flat ATK of Solace is added after that: 1747 × 1.05 + 315 = 2149.[^2]
- In version 1.9, Id, Ego, and Superego does not record its own damage, and dealing the recorded damage is not an Extra Action, so [37](/arcanists/37/) gains no Eureka from it.[^2]
- In version 2.3, the damage recording that Id, Ego, and Superego starts lasts until the end of the enemy round, so it also records the damage the target takes when Poison and [Willow](/arcanists/willow/)'s Hag's Bane resolve.[^4]
- In version 2.4, when [Fatutu](/arcanists/fatutu/) and Kakania are both on the field, Shared Shells, Shared Fate overrides the damage that Kakania's Insight 1 takes on for other allies, so the two do not take damage for allies at the same time.[^5]
- In version 2.4, the healing from [Fatutu](/arcanists/fatutu/)'s Insight 1 when she retrieves Spirit Shell does not trigger the Genesis DMG of Kakania's Insight 3, although the description of Insight 3 says it is dealt when she is healed.[^5]

[^1]: [【重返未来1999】最强攻击辅助！——卡卡尼亚0塑造全面评测丨机制详解 技能解析 出牌思路 心相＆共鸣 (Bilibili, 春风满马, 2024-06-06)](https://www.bilibili.com/video/BV1RD421u7c3/)
[^2]: [卡卡尼亚机制测试 (NGA, 欧米嘉·风焰, 2024-06-06)](https://bbs.nga.cn/read.php?tid=40438254)
[^3]: [欧米嘉·风焰's reply in 卡卡尼亚机制测试 (NGA, 2024-06-06)](https://bbs.nga.cn/read.php?pid=763457817)
[^4]: [【重返未来1999】 毒队「全新」升级！笃笃骨0塑造全面评测丨机制解析 出牌思路 角色定位 适配队友 心相＆共鸣 (Bilibili, 春风满马, 2024-10-31)](https://www.bilibili.com/video/BV1cGSEYHEYB/)
[^5]: [【重返未来1999】强力群奶！拒绝暴毙！图图石子0塑造全面评测 | 技能解析 出牌思路 配队组合 心相共鸣 (Bilibili, 春风满马, 2024-12-26)](https://www.bilibili.com/video/BV1PhCqY8EwV/)
