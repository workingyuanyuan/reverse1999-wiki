---
title: "Combat basics"
description: "Reverse: 1999 combat: incantation cards each round, three damage types, a 5-Moxie Ultimate for most arcanists."
appliesTo: "Reverse: 1999, global client 111.0.1080 (version 3.9) and mainland China client 113.0.1455 (version 4.2)"
caveat: "Afflatus advantage works in two separate groups: the cycle Beast, Plant, Star, Mineral, and the pair Spirit and Intellect, each with the advantage over the other; an attack with the advantage deals 30% more damage."
lastVerified: 2026-12-16
aliases:
  - "戰鬥基礎"
  - "战斗基础"
  - "バトルの基本"
  - "전투 기본"
  - "Afflatus advantage"
  - "靈感克制"
  - "灵感克制"
  - "Moxie"
  - "激情"
  - "Genesis DMG"
  - "本源創傷"
  - "本源创伤"
sources:
  - title: "re1999-data-global, global client 111.0.1080: loading_text.json (Field Manual tips)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/e489b59dc9a0cb3446de577d133656726b322fc9/data/json/loading_text.json
  - title: "re1999-data-global, global client 111.0.1080: English text (Afflatus relations, keys language_10030417 to language_10030420)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/e489b59dc9a0cb3446de577d133656726b322fc9/data/configs/language/language_en.json
  - title: "re1999-data, mainland client 113.0.1455: character.json (Ultimate cost), character_attribute.json (stats), loading_text.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/4ebd80c77aa9a039c66af13dfede16aba3404620/data/json
  - title: "re1999-data, mainland client 113.0.1455: fight_effect.json (Afflatus advantage, in thousandths)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/4ebd80c77aa9a039c66af13dfede16aba3404620/data/json/fight_effect.json
  - title: "re1999-data-global, global client 111.0.1080: fight_effect.json (Afflatus advantage, in thousandths)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/e489b59dc9a0cb3446de577d133656726b322fc9/data/json/fight_effect.json
  - title: "re1999-data, mainland client 113.0.1455: FightConfig.lua (how fight_effect.json is read)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/4ebd80c77aa9a039c66af13dfede16aba3404620/data/lua/modules/logic/fight/config/FightConfig.lua
  - title: "Reverse: 1999 Wiki (Fandom), Damage, revision 53347"
    url: https://reverse1999.fandom.com/wiki/Damage?oldid=53347
  - title: "Reverse: 1999 Wiki (Fandom), Moxie, revision 31417"
    url: https://reverse1999.fandom.com/wiki/Moxie?oldid=31417
  - title: "春风满马's comment under 【重返未来1999】拒绝刮痧！未锈铠低塑造全面评测丨循环教学 定位 技能 组合搭配 实战环境 (Bilibili, 2023-06-12)"
    url: https://www.bilibili.com/video/BV1Yh4y1R7aN/#reply179336141872
  - title: "【重返未来1999】干货满满！牙仙0塑造全面评测丨共鸣 技能 组合搭配 操作教学 (Bilibili, 春风满马, 2023-07-27)"
    url: https://www.bilibili.com/video/BV1ch4y157hN/
  - title: "春风满马's comment under 【重返未来1999】干货满满！牙仙0塑造全面评测丨共鸣 技能 组合搭配 操作教学 (Bilibili, 2023-07-27)"
    url: https://www.bilibili.com/video/BV1ch4y157hN/#reply177781580944
  - title: "【重返未来1999】新手别碰？星锑0塑造全面评测丨共鸣 技能 组合搭配 培养建议 (Bilibili, 春风满马, 2023-08-07)"
    url: https://www.bilibili.com/video/BV1Dp4y137pw/
  - title: "【重返未来1999】塔姐救星？37 0塑造全面评测丨新心相评测 技能解析 组合搭配 共鸣 (Bilibili, 春风满马, 2023-10-19)"
    url: https://www.bilibili.com/video/BV168411r7a4/
  - title: "【重返未来1999】放弃燃烧？可燃点0塑造全面评测丨机制详解 技能解析 循环建议 (Bilibili, 春风满马, 2023-11-30)"
    url: https://www.bilibili.com/video/BV1pb4y1M7Mp/
  - title: "【重返未来1999】灵光专用？爱兹拉0塑造全面评测丨机制详解 技能解析 循环建议 (Bilibili, 春风满马, 2023-12-22)"
    url: https://www.bilibili.com/video/BV1qb4y1V7Uh/
  - title: "【重返未来1999】强度限定！曲娘0塑造全面评测丨机制详解 技能解析 循环建议 (Bilibili, 春风满马, 2024-01-11)"
    url: https://www.bilibili.com/video/BV1FQ4y1L7d6/
  - title: "【重返未来1999】站位辅助首次实装！新时代五星辅助阿夫西维角色评测 (Bilibili, 春风满马, 2024-04-12)"
    url: https://www.bilibili.com/video/BV1dD421n7ro/
  - title: "欧米嘉·风焰's reply in 维拉机制测试 (NGA, 2024-04-11)"
    url: https://bbs.nga.cn/read.php?pid=752872469
  - title: "【重返未来1999】苏芙比救星！毒爆队伍核心到来——蓝手帕0塑造全面评测丨机制详解 技能解析 出牌思路 心相＆共鸣 (Bilibili, 春风满马, 2024-08-08)"
    url: https://www.bilibili.com/video/BV1BE421w7Z4/
  - title: "欧米嘉·风焰's reply in 梁月机制测试 (NGA, 2025-03-10)"
    url: https://bbs.nga.cn/read.php?pid=812985435
  - title: "【重返未来1999】仪式体系新成员！五星辅助天花板！ 命名日角色测评｜技能解析 配队组合  心相共鸣 (Bilibili, 春风满马, 2025-04-12)"
    url: https://www.bilibili.com/video/BV1dwdoYPEJ2/
  - title: "【重返未来1999】全新术具体系怎么玩？ 珐琅眼0塑造评测丨术具机制解析 配队建议 心相选择 共鸣摆放 (Bilibili, 春风满马, 2026-04-30)"
    url: https://www.bilibili.com/video/BV1yA9hBFEXp/
  - title: "次时代体系队的基石——术具队能量盒机制 (NGA, 欧米嘉·风焰, 2026-05-04)"
    url: https://bbs.nga.cn/read.php?tid=46704868
  - title: "欧米嘉·风焰's reply in 次时代体系队的基石——术具队能量盒机制 (NGA, 2026-05-13)"
    url: https://bbs.nga.cn/read.php?pid=867932254
  - title: "风焰的手提箱：三周年版伤害/治疗/护盾/壁障计算公式 (NGA, 欧米嘉·风焰, 2026-05-26)"
    url: https://bbs.nga.cn/read.php?tid=46855976
  - title: "掌控命运：三人/四人术具队能量盒循环初探 (NGA, 欧米嘉·风焰, 2026-06-16)"
    url: https://bbs.nga.cn/read.php?tid=46992716
  - title: "春风满马's comment under 【重返未来1999】优雅而致命的术具大C！双生舞伶0塑造评测 | 技能讲解 心相共鸣 配队推荐 实战手法 (Bilibili, 2026-07-23)"
    url: https://www.bilibili.com/video/BV13xgD69E6p/#reply310492337776
  - title: "【重返未来1999】仪式奶完美落地！纳西索斯0塑造评测 | 技能讲解 配队实战 心相共鸣 玩法要点 (Bilibili, 春风满马, 2026-09-03)"
    url: https://www.bilibili.com/video/BV1srtX6AE1b/
  - title: "【重返未来1999】贯星长矛 「洞」穿一切 ！洞知体系玩法解析 狩勋红弩箭0塑造评测 | 技能讲解 配队实战 心相共鸣 玩法要点 (Bilibili, 春风满马, 2026-09-24)"
    url: https://www.bilibili.com/video/BV1Eeac6DEeu/
---
## Rounds

Each round the team gets a hand of incantation cards and a number of actions (AP) to spend on them; the enemies act on their own AP. Damage depends on the Afflatus of attacker and target, the damage type and the stats below.

## Afflatus advantage

| Group | Has the advantage over |
| --- | --- |
| Beast | Plant |
| Plant | Star |
| Star | Mineral |
| Mineral | Beast |
| Spirit | Intellect |
| Intellect | Spirit |

The game calls the first group Natural Relations and the second Spirit & Intellect Relation. An attack on an enemy whose Afflatus is weaker deals 30% more damage, in both groups. The bonus is separate from DMG Bonus.

## Damage types

| Type | What reduces it |
| --- | --- |
| Reality DMG | the target's Reality DEF |
| Mental DMG | the target's Mental DEF |
| Genesis DMG | nothing: fixed damage that ignores all DEF and damage reduction, and gains from almost no DMG Bonus |

Each arcanist deals Reality or Mental DMG; Genesis DMG comes from statuses such as Burn and Poison and from some skills. The damage type also matters for Control: a Reality DMG attack ends Petrify, and a Mental DMG attack ends Freeze (see [Statuses](/systems/statuses/)).

## Incantations and AP

- The hand holds up to 7 incantations with 4 characters on the field (support included); the limit depends on how many are alive and deployed.
- Casting an incantation or moving one in the hand spends an action. Moving a card onto an identical one raises its rank, up to rank 3; a higher rank is stronger.
- With fewer allies left, the team has fewer actions each round but gets higher-rank incantations more easily. Defeating an enemy likewise cuts the actions the enemies take.
- A card cast this round can be taken back by tapping the action area before the round plays out.

## Moxie and the Ultimate

An arcanist gains Moxie, the resource the Ultimate spends, by casting and moving incantations, and through some skills.

- 133 of the 141 released arcanists need 5 Moxie for the Ultimate.
- Alexios, Ezio Auditore, Kassandra, Coppelia, Everecho, The Twins, Hedone and Evelyn fill another resource instead.
- Disconcert stops an arcanist gaining Moxie; some enemies and arcanists remove Moxie.

## Stats

| Stat | What it does |
| --- | --- |
| HP | the character leaves the battle at 0 |
| ATK | the base of the damage an attack deals |
| Reality DEF | lowers Reality DMG taken |
| Mental DEF | lowers Mental DMG taken |
| Critical Technique | adds Critical Rate and Critical DMG |
| Critical Rate | chance of a critical hit; also of a critical heal |
| Critical Resist Rate | lowers the chance of being hit critically |
| Critical DMG | damage of a critical hit; also the healing of a critical heal, with diminishing returns |
| Critical DEF | lowers the damage of critical hits taken |
| DMG Bonus | raises damage dealt |
| DMG Taken Reduction | lowers damage taken |
| Penetration Rate | ignores part of the target's Reality DEF and Mental DEF |
| Incantation Might | raises the damage of incantations |
| Ultimate Might | raises the damage of the Ultimate |
| Healing Done | raises healing given |
| DMG Heal | at the start of a round, heals part of the damage taken in the last round |
| Leech Rate | turns part of the damage dealt into the attacker's HP |
| Genesis DMG Bonus | raises Genesis DMG dealt |

## Terms in five languages

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Afflatus | 灵感 | 靈感 | 本源 | 영감 |
| Incantation | 咒语 | 咒語 | スペル | 주문 |
| Ultimate | 至终的仪式 | 至終的儀式 | アルティメット | 최종 술식 |
| Moxie | 激情 | 激情 | モキシー | 열정 |
| AP | 行动点 | 行動點 | 行動回数 | 행동 횟수 |
| Reality DMG | 现实创伤 | 現實創傷 | リアルダメージ | 현실 피해 |
| Mental DMG | 精神创伤 | 精神創傷 | メンタルダメージ | 정신 피해 |
| Genesis DMG | 本源创伤 | 本源創傷 | ジェネシスダメージ | 고정 피해 |

## Mechanics in detail

- In version 1.0, a critical hit shows its damage number in red only when the hit also has Afflatus advantage, so [A Knight](/arcanists/a-knight/), a Spirit arcanist, shows red critical hits only against Intellect enemies.[^1]
- In version 1.2, a critical heal gets only 0.3 of the Critical DMG above 100%: healing = ATK × multiplier × [1 + (Critical DMG − 1) × 0.3].[^2]
- In version 1.2, Critical Resist Rate is set against the attacker's Critical Rate: 30% Critical Rate against 30% Critical Resist Rate cancel each other out.[^3]
- In version 1.2, every enemy measured had some Critical DEF.[^4]
- In version 1.4, Genesis DMG cannot be a critical hit; [37](/arcanists/37/)'s Insight 3 makes an exception for the Genesis DMG of her own incantations.[^5]
- In version 1.5, after a reshuffle by 司辰技能, no incantations in the hand merge automatically.[^6]
- In version 1.5, Auto Combat never uses 司辰技能 to reshuffle the hand.[^6]
- In version 1.5, newly dealt incantations enter the hand from the left.[^6]
- In version 1.5, standard theoretical damage is modelled as (total ATK - total DEF x (1 - Penetration Rate) x (1 - DEF reduction)) x the Critical Rate and Critical DMG multiplier x (1 + DMG Bonus + Damage Up - the enemy's damage reduction) x (1 + Incantation Might or Ultimate Might) x skill multiplier x Afflatus advantage: bonuses of one kind add together inside their bracket, and the brackets multiply.[^7]
- In version 1.6, statuses are updated after the last enemy has acted and before the next round begins: a status with 2 rounds left drops to 1 round, one with 1 round left is removed, and buffs from passives are applied; [An-an Lee](/arcanists/an-an-lee/), for example, switches from Break Time to Exorcism Time at that point, before round 2 begins.[^8]
- In version 1.8, when several effects resolve at the same stage, the effect of the arcanist further left in the team resolves earlier.[^9]
- In version 1.8, an enemy that picks its target by a condition takes the target furthest left among those that meet it equally; this usually shows only when all allies are at full HP and the enemy's first attack picks its target by a condition, and then the enemy goes for the leftmost arcanist.[^9]
- In version 1.8, Critical Rate is not rounded: 99.5% stays 99.5% rather than becoming 100%, since the game calculates with decimals.[^10]
- In version 2.1, Critical DMG has a floor of 110%, so while [Tuesday](/arcanists/tuesday/)'s Fear's Cradle is in effect, Poison damage that crits is at least 10% higher.[^11]
- In version 2.6, at the start of a round the stage's effects, such as a Daze that the stage inflicts, resolve before buff durations drop by 1 round, so an Immunity with 1 round left still blocks that Daze.[^12]
- In version 2.7, the damage that DMG Heal heals from includes damage over time such as Burn, Poison and Pollution, besides the damage enemies deal with their attacks.[^13]
- In version 3.7, Conduit Might adds to Incantation Might and Ultimate Might in one multiplier rather than forming a separate one: a Conduit's incantation takes Conduit Might plus Incantation Might, and a Conduit's Ultimate takes Conduit Might plus Ultimate Might.[^14]
- In version 3.7, playing an Energy card gives a Conduit arcanist no Harmonization: apart from the passive gain each round, Harmonization comes when the Conduit actually casts its incantation.[^15]
- In version 3.7, a Conduit incantation resolves in this order: the energy is consumed and Energy Accumulation rises, then the effect resolves, then Conduit Activation rises by 1, so the round's first Conduit incantation that consumes energy already counts it in its damage; when [Coppélia](/arcanists/coppelia/)'s Conduit Calibration I lowers the cost, Energy Accumulation still counts the original cost.[^15]
- In version 3.7, each Conduit arcanist puts 5 Energy cards into the Energy Box, three worth 1 Energy, one worth 2 and one worth 2 with an effect of its own for that arcanist, and when the arcanist leaves battle, their Energy cards in the box and in the hand are removed.[^15]
- In version 3.7, the Energy cards of a starting hand are drawn from the Energy Box and leave fewer cards in it, whereas ordinary starting incantations are created without drawing from the Spellbox.[^15]
- In version 3.7, the Energy Box resets only when it is empty and an Energy card is about to be drawn, and it takes back only the Energy cards then in the discard pile, not those in the hand, so with every Energy card in the hand no more can be drawn; the ordinary Spellbox instead refills with every arcanist's incantations when it runs empty, whatever is still in the hand.[^15]
- In version 3.7, Tuning Incantation 1 that discards one Energy card and generates one puts the chosen card into the discard pile first and then draws from the Energy Box, resetting the box first if it is empty, and used on the Precast Energy card Chaotic Energy II it destroys that card and draws one from the box.[^15]
- In version 3.7, in a team that mixes Conduit and other arcanists, each draw first decides between the Spellbox and the Energy Box by the share of Conduit arcanists in the team, Ultimate cards aside, and the starting hand follows the same share: with one Conduit arcanist in four it always holds 2 Energy cards and 6 incantations, the Energy cards on the left.[^15]
- In version 3.7, Energy cards are unaffected by reshuffle effects but can be Rewritten: [Lorentz Butterfly](/arcanists/lorentz-butterfly/)'s rewrite cannot target them, and an Energy card that [Ramona](/arcanists/ramona/) rewrites does nothing when played.[^15]
- In version 3.7, playing an Energy card is not an active action, so it triggers neither [Tooth Fairy](/arcanists/tooth-fairy/) without Euphoria nor [Flutterpage](/arcanists/flutterpage/), while the Conduit incantation or Ultimate it powers counts as casting an incantation and as an active action and gives Baby Tooth and Gust as usual.[^15]
- In version 3.7, Conduit arcanists never take Extra Actions, [Regulus](/arcanists/regulus/)'s Ultimate followed by three Conduit incantations counts as 4 active actions, and [Anjo Nala](/arcanists/anjo-nala/), [Recoleta](/arcanists/recoleta/) and [Brimley](/arcanists/brimley/) cannot make a Conduit arcanist cast its Ultimate or incantations.[^16]
- In version 3.7, the ATK-versus-DEF part of damage is ATK − DEF × the DEF modifier × (1 − the attacker's Penetration Rate), where the DEF modifier starts at 1 and the Penetration factor ignores the target's own Penetration Rate, each with a floor of 0, and the whole part has a floor of 10% of the attacker's ATK.[^17]
- In version 3.7, percentage ATK buffs gained in battle add together in one term and flat ATK buffs are added after them without raising one another, so [Barcarola](/arcanists/barcarola/)'s Quartet on [Rhiannon](/arcanists/rhiannon/) does not raise the ATK that her Adar Llwch Gwin gives others; when a skill uses another stat in place of ATK, such as [Nautika](/arcanists/nautika/)'s Max HP, neither kind of ATK buff applies.[^17]
- In version 3.7, the DMG term is 1 + DMG Bonus − DMG Taken Reduction with a floor of 0.3, and every skill wording of damage up or down, damage taken up or down, DMG Bonus up or down and DMG Taken Reduction up or down resolves to one of those two stats, so pushing an enemy's DMG Taken Reduction below 0 acts as extra DMG Bonus.[^17]
- In version 3.7, the Might term has a floor of 0, and a hit with no Ultimate animation takes Incantation Might even as part of an Ultimate, such as the attack at the end of [Willow](/arcanists/willow/)'s Ultimate, while [Rhiannon](/arcanists/rhiannon/)'s Feast Call takes Incantation Might despite an Ultimate-grade animation and [Ulrich](/arcanists/ulrich/)'s Surge Spike takes both Incantation Might and Ultimate Might.[^17]
- In version 3.7, the critical term is 1.3 + extra Critical DMG − Critical DEF, where Critical Technique adds Critical Technique ÷ 2000 to the extra Critical DMG and an enemy's Critical DEF pushed below 0 acts as extra Critical DMG.[^17]
- In version 3.7, the Afflatus advantage multiplier is 1.3, and effects that raise the Stronger Afflatus Damage Multiplier and the special mechanics of [Lucy](/arcanists/lucy/) and [Rhiannon](/arcanists/rhiannon/) take it higher, all added together, whereas damage up on advantage attacks is DMG Bonus; bosses with a weak point never have the advantage over arcanists, and the Afflatus they show is the one that has the advantage over them.[^17]
- In version 3.7, [Lucy](/arcanists/lucy/)'s Ultimate buff changes the Afflatus relation itself, whereas [Rhiannon](/arcanists/rhiannon/)'s Feast Call only applies the advantage multiplier, so against an enemy that her Beast Afflatus does not counter it gets no damage bonus that a stage grants to advantage attacks.[^17]
- In version 3.7, the final term is (1 + Final DMG Bonus) × (1 − Final DMG Reduction) × the Impromptu Incantation factor × the assassination factor, with a floor of 0.1%: the Impromptu Incantation factor is 0.3 on secondary targets when [Voyager](/arcanists/voyager/) with Euphoria or [Paper Heron](/arcanists/paper-heron/) splits it, and the assassination factor, which only the Assassin's Creed collaboration arcanists have, depends on the absolute gap in Critical Technique between the two sides, so it works even when the arcanist's is lower.[^17]
- In version 3.7, Added Damage uses the same formula as ordinary damage but with the stats of the arcanist who provides it, and it is a separate instance, so an enemy whose damage taken is fixed at 1 takes 1 from the hit and 1 from its Added Damage.[^17]
- In version 3.7, Genesis DMG is ATK × multiplier, rounded down, then × Poison DMG Bonus × Might × critical term × Genesis DMG Up, rounded down again: Poison DMG Bonus counts only for Poison, the Might term only under [Hissabeth](/arcanists/hissabeth/)'s special mechanic, the critical term only under the special mechanics of [37](/arcanists/37/), [Ezra](/arcanists/ezra/), [Tuesday](/arcanists/tuesday/) and [Hissabeth](/arcanists/hissabeth/), and Genesis DMG Up, to which Genesis DMG reductions also add, has a floor of 0.[^17]
- In version 3.7, when several arcanists in a team can give a special Shield, the one applied first stays, and a later Shield can at most add to its value, by as much as the later caster's own effect allows.[^17]
- In version 3.7, [Enigma](/arcanists/enigma/) is the only arcanist with Bastion, and Bastion does not count as a special Shield.[^17]
- In version 3.7, a Might coefficient above 1 also multiplies negative extra Might: when [Recoleta](/arcanists/recoleta/)'s Ultimate counts Ultimate Might at a 200% coefficient, an extra Ultimate Might of −20% brings the Might term down to 0.6.[^17]
- In version 3.7, Healing Taken works as (1 + the sum of Healing Taken increases) × (1 − the sum of Healing Taken decreases), and the decreases can reach 100%, at which point the target receives no healing at all.[^17]
- In version 3.8, when the Energy Box runs out partway through a draw, the last cards of the old box are drawn first, then the discard pile becomes the new box and the rest of the draw comes from it, so the Energy cards still in the hand at that moment stay out of the new box.[^18]
- In version S02, an incantation cast through a Conduit gains Incantation Might if it is an incantation or Ultimate Might if it is an Ultimate, and Conduit Might adds to that Might in the same multiplier instead of forming a separate one.[^19]
- In version S02, the Energy Box resets from the discard pile at whichever moment it is empty and a card must be drawn: when the swap of an Energy card triggers the reset before the round's cards are played, the new box holds fewer cards than in the usual cycle, and when the box is already empty before the cards are played, the reset at the next draw takes in the cards just played and the new box holds more.[^18]
- In version 3.9, cards are dealt twice a round, in the standard deal after the team's actions end and in a refill at the start of the next round, after the round-start effects resolve, which needs a free slot in the hand; so an arcanist whose Moxie fills after the standard deal, such as [Moldir](/arcanists/moldir/) with Euphoria regaining Moxie by counterattacking during the enemy's actions or [Noire](/arcanists/noire/) with Euphoria regaining it at the start of the round, gets the Ultimate card only at the refill and, with a full hand, misses it there, unless Ultimates do not take up the Incantation Limit, as under [Narcissus](/arcanists/narcissus/)'s Insight 3.[^20]
- In version 4.0, a Pursuit attack is not an Extra Action, gains nothing from Incantation Might or Ultimate Might, and does not count as an incantation or Ultimate attack.[^21]
- In version 4.0, Pursuit DMG Bonus is a separate multiplier that multiplies with the ordinary DMG Bonus, whereas Riposte DMG Bonus and Extra Action DMG Bonus add to the ordinary DMG Bonus.[^21]

[^1]: [春风满马's comment under 【重返未来1999】拒绝刮痧！未锈铠低塑造全面评测丨循环教学 定位 技能 组合搭配 实战环境 (Bilibili, 2023-06-12)](https://www.bilibili.com/video/BV1Yh4y1R7aN/#reply179336141872)
[^2]: [【重返未来1999】干货满满！牙仙0塑造全面评测丨共鸣 技能 组合搭配 操作教学 (Bilibili, 春风满马, 2023-07-27)](https://www.bilibili.com/video/BV1ch4y157hN/)
[^3]: [春风满马's comment under 【重返未来1999】干货满满！牙仙0塑造全面评测丨共鸣 技能 组合搭配 操作教学 (Bilibili, 2023-07-27)](https://www.bilibili.com/video/BV1ch4y157hN/#reply177781580944)
[^4]: [【重返未来1999】新手别碰？星锑0塑造全面评测丨共鸣 技能 组合搭配 培养建议 (Bilibili, 春风满马, 2023-08-07)](https://www.bilibili.com/video/BV1Dp4y137pw/)
[^5]: [【重返未来1999】塔姐救星？37 0塑造全面评测丨新心相评测 技能解析 组合搭配 共鸣 (Bilibili, 春风满马, 2023-10-19)](https://www.bilibili.com/video/BV168411r7a4/)
[^6]: [【重返未来1999】放弃燃烧？可燃点0塑造全面评测丨机制详解 技能解析 循环建议 (Bilibili, 春风满马, 2023-11-30)](https://www.bilibili.com/video/BV1pb4y1M7Mp/)
[^7]: [【重返未来1999】灵光专用？爱兹拉0塑造全面评测丨机制详解 技能解析 循环建议 (Bilibili, 春风满马, 2023-12-22)](https://www.bilibili.com/video/BV1qb4y1V7Uh/)
[^8]: [【重返未来1999】强度限定！曲娘0塑造全面评测丨机制详解 技能解析 循环建议 (Bilibili, 春风满马, 2024-01-11)](https://www.bilibili.com/video/BV1FQ4y1L7d6/)
[^9]: [【重返未来1999】站位辅助首次实装！新时代五星辅助阿夫西维角色评测 (Bilibili, 春风满马, 2024-04-12)](https://www.bilibili.com/video/BV1dD421n7ro/)
[^10]: [欧米嘉·风焰's reply in 维拉机制测试 (NGA, 2024-04-11)](https://bbs.nga.cn/read.php?pid=752872469)
[^11]: [【重返未来1999】苏芙比救星！毒爆队伍核心到来——蓝手帕0塑造全面评测丨机制详解 技能解析 出牌思路 心相＆共鸣 (Bilibili, 春风满马, 2024-08-08)](https://www.bilibili.com/video/BV1BE421w7Z4/)
[^12]: [欧米嘉·风焰's reply in 梁月机制测试 (NGA, 2025-03-10)](https://bbs.nga.cn/read.php?pid=812985435)
[^13]: [【重返未来1999】仪式体系新成员！五星辅助天花板！ 命名日角色测评｜技能解析 配队组合  心相共鸣 (Bilibili, 春风满马, 2025-04-12)](https://www.bilibili.com/video/BV1dwdoYPEJ2/)
[^14]: [【重返未来1999】全新术具体系怎么玩？ 珐琅眼0塑造评测丨术具机制解析 配队建议 心相选择 共鸣摆放 (Bilibili, 春风满马, 2026-04-30)](https://www.bilibili.com/video/BV1yA9hBFEXp/)
[^15]: [次时代体系队的基石——术具队能量盒机制 (NGA, 欧米嘉·风焰, 2026-05-04)](https://bbs.nga.cn/read.php?tid=46704868)
[^16]: [欧米嘉·风焰's reply in 次时代体系队的基石——术具队能量盒机制 (NGA, 2026-05-13)](https://bbs.nga.cn/read.php?pid=867932254)
[^17]: [风焰的手提箱：三周年版伤害/治疗/护盾/壁障计算公式 (NGA, 欧米嘉·风焰, 2026-05-26)](https://bbs.nga.cn/read.php?tid=46855976)
[^18]: [掌控命运：三人/四人术具队能量盒循环初探 (NGA, 欧米嘉·风焰, 2026-06-16)](https://bbs.nga.cn/read.php?tid=46992716)
[^19]: [春风满马's comment under 【重返未来1999】优雅而致命的术具大C！双生舞伶0塑造评测 | 技能讲解 心相共鸣 配队推荐 实战手法 (Bilibili, 2026-07-23)](https://www.bilibili.com/video/BV13xgD69E6p/#reply310492337776)
[^20]: [【重返未来1999】仪式奶完美落地！纳西索斯0塑造评测 | 技能讲解 配队实战 心相共鸣 玩法要点 (Bilibili, 春风满马, 2026-09-03)](https://www.bilibili.com/video/BV1srtX6AE1b/)
[^21]: [【重返未来1999】贯星长矛 「洞」穿一切 ！洞知体系玩法解析 狩勋红弩箭0塑造评测 | 技能讲解 配队实战 心相共鸣 玩法要点 (Bilibili, 春风满马, 2026-09-24)](https://www.bilibili.com/video/BV1Eeac6DEeu/)
