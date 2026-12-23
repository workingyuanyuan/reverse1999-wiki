---
title: "Tuesday guide"
description: "The strength and play of Tuesday were evaluated by 春风满马 in version 2.1."
aliases:
  - "藍手帕攻略"
  - "チューズデー攻略"
  - "튜즈데이 공략"
  - "蓝手帕攻略"
appliesTo: "Version 2.1, CN server; 1 guide by 春风满马 (Bilibili, published 2024-08-08; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未来1999】苏芙比救星！毒爆队伍核心到来——蓝手帕0塑造全面评测丨机制详解 技能解析 出牌思路 心相＆共鸣 (Bilibili, 春风满马, 2024-08-08)"
    url: https://www.bilibili.com/video/BV1BE421w7Z4/
  - title: "re1999-data-global, global client 112.0.1112: key_binding.json (default keys)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/json/key_binding.json
  - title: "re1999-data-global, global client 112.0.1112: fight_technique.json (Battle Technique tutorial)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/json/fight_technique.json
  - title: "re1999-data-global, global client 112.0.1112: FightViewHandCard.lua (hand, keys and round start)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/view/FightViewHandCard.lua
  - title: "re1999-data-global, global client 112.0.1112: FightOperationDataMgr.lua (end of the actions, enemy lock)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/model/data/FightOperationDataMgr.lua
---

## Default keys

| Action | Mouse or touch | Keyboard (PC) |
| --- | --- | --- |
| Cast an incantation or the Ultimate | Click the card | 1 to 9, counted from the left end of the hand |
| Move a card, merge two cards | Drag the card | None |
| Lock an enemy as the target | Click the enemy | Q: to the left. E: to the right |
| Take back all of the round's actions | Click the action area | R |

- Two cards of the same incantation and rank merge into one of the next rank once they stand next to each other.
- Casting a card and moving one spend 1 AP each, and the round starts by itself when the last AP is spent ([Controls](/systems/controls/)).

## Role and rating

|  | [春风满马](https://www.bilibili.com/video/BV1BE421w7Z4/) |
| --- | --- |
| Tip | Tuesday is a sub damage dealer who raises Poison damage and Genesis DMG. |
| Reason | She is the undisputed core of a team that deals its damage through Poison. |
| Reason | She also raises the Genesis DMG of her allies, and Room Service holds their overflowing Moxie so the team can time its cards more freely. |
| Reason | She makes Poison hit harder and deal its damage sooner. |
| Reason | She fixes the low damage and slow output of Poison in four ways: a new damage multiplier, faster stacking, an extra moment when Poison resolves, and a real gain from resolving Poison early. |
| Reason | Among archetype cores she is closer to 37 than to Isolde or Mercuria: her damage boosts serve Poison almost entirely, so she is less versatile than those two. |
| Reason | She links with the mechanics of earlier arcanists, but does not feel quite right to use. |
| Reason | She is certainly the core of her archetype, but she needs teammates built for that archetype to shine. |

## Incantations and Insight

|  | [春风满马](https://www.bilibili.com/video/BV1BE421w7Z4/) |
| --- | --- |
| Reason | Insight 1 gives her Fear's Cradle, which lets the team's Poison score critical hits, so Poison gains from allies' Critical Rate and Critical DMG buffs. |
| Tip | In Mother's Arms is there mainly to work with Insight 1 and raise the Poison damage of her and her allies. |
| Tip | In Mother's Arms also boosts 37 and Ezra, whose main damage is Genesis DMG that can crit, and Kakania, whose Genesis DMG cannot crit but triggers often. |
| Tip | Only debuffs applied by an action trigger Fear's Cradle: check whether the arcanist plays an attack animation when the debuff lands. |
| Reason | Debuffs applied automatically without an animation, such as the one from Insight 1 of Tooth Fairy, do not trigger it. |
| Reason | Fear's Cradle still lifts the team's Poison stacking a great deal, since any ally who applies debuffs by action has a chance to add Poison. |
| Reason | She stacks Poison very hard on her own through The Horror's Delight, rather than leaning on allies. |
| Reason | The Horror's Delight shines against two or more enemies: against one it applies only 2 Poison, while with several targets it bounces between them, each bounce adding a Poison and a roll for Fear's Cradle. |
| Reason | Horror Story Night, the array her Ultimate deploys, is the core of her kit, and the +2 Moxie on entry from Insight 3 lets her deploy it early. |
| Reason | Because Poison keeps its duration when it resolves inside the array, resolving it early, as the Ultimate of Sotheby does, becomes pure extra damage instead of drawing on later rounds. |
| Reason | Room Service from Insight 3 is the most novel part of her kit: it gives every ally what amounts to a second Moxie bar for Moxie that would overflow. |
| Tip | Room Service helps when an ally has full Moxie and an Ultimate in hand but should play an incantation first, such as Tuesday or Sotheby adding Poison before their Ultimates. |
| Reason | Shamane, 6 and Centurion have the same need. |

## Psychubes

|  | [春风满马](https://www.bilibili.com/video/BV1BE421w7Z4/) |
| --- | --- |
| Tip | Apart from her exclusive Psychube And the Maid Says, there is hardly any other suitable Psychube. |
| Reason | Its Critical Rate stat covers her weak Critical Rate, and its effect raises the Poison damage of her and her allies while the array is up. |
| Tip | Without the resources for her exclusive Psychube, consider Her Second Life: its 10% ATK raises Poison damage, and its healing adds some survival. |
| Tip | With Sotheby in the team, Sotheby should switch to the 5-star Her Mournful Face: at full amplification it gives 8% ATK, and a Plant wearer's own Poison deals 40% more damage, both raising Poison damage. |

## Resonance

|  | [春风满马](https://www.bilibili.com/video/BV1BE421w7Z4/) |
| --- | --- |
| Reason | DMG Bonus does little for her. |
| Tip | Build her Resonance on ATK first, then Critical Rate and Critical DMG. |
| Tip | Unlocking a Resonance Pattern for her is a low priority; if you do, consider Hyper. |
| Reason | A pure ATK pattern is not usually advised for a sub damage dealer or support, but Hyper gives at least about 10% more ATK than Placidity at the same level, like an extra max-level Psychube stat. |
| Reason | Hyper lowers her defensive stats, which matters somewhat, but not much, because her Reality DEF and Mental DEF are good. |

## Teams

|  | [春风满马](https://www.bilibili.com/video/BV1BE421w7Z4/) |
| --- | --- |
| Reason | She adds little to the older Poison team built on Jessica, which uses Poison to set up direct damage; instead she founds a new team that deals its damage with Poison itself. |
| Reason | She is best paired with Sotheby, because her kit mostly amplifies Poison damage and is hard to justify outside a Poison damage team. |
| Reason | The Ultimate of Sotheby cast inside the array deals a lot of damage and supplies the burst damage that Tuesday lacks. |
| Reason | What makes Sotheby essential is that only her Ultimate resolves Poison early, so a Poison damage team with Tuesday has to bring her. |
| Reason | The Ultimate of Sotheby comes round rather slowly, and her own Poison stacking is only average. |
| Tip | In three-person teams, if you own Sotheby, build a Poison damage team with her. |
| Tip | For the third slot, pick an arcanist who applies many debuffs and deals some damage, such as J, Isolde or 6. |
| Tip | Without Sotheby, pair her with a main damage dealer who deals damage through incantations. |
| Reason | Four-person teams follow the same ideas as three-person ones but are much more flexible, and some new line-ups appear. |

### Sotheby and J team

|  | 春风满马 |
| --- | --- |
| Members | [Tuesday](/arcanists/tuesday/) + [Sotheby](/arcanists/sotheby/) + [J](/arcanists/j/) or [Isolde](/arcanists/isolde/) |
| Note | Tuesday and Sotheby deal Poison damage; J adds direct damage, and his frequent ripostes set off Fear's Cradle again and again to add Poison. |
| Reason | The Cure of Sotheby and the Shield of J keep the team alive in most three-person stages. |
| Tip | J struggles against a single enemy; there, swap him for Isolde. |

### Sotheby and Kakania team

|  | 春风满马 |
| --- | --- |
| Members | [Tuesday](/arcanists/tuesday/) + [Sotheby](/arcanists/sotheby/) + [Kakania](/arcanists/kakania/) or [6](/arcanists/6/) |
| Note | Tuesday and Sotheby deal Poison damage; Kakania raises their ATK and adds survival. |
| Reason | This team survives better than the one with J. |
| Reason | The ATK buff of Kakania raises the Poison damage of both Poison arcanists. |
| Reason | Kakania herself deals mostly Genesis DMG, so she gains from the Genesis debuff of In Mother's Arms. |
| Reason | The drawback is that the Cure of Sotheby does not set off the Genesis AoE of Insight 3 of Kakania. |
| Tip | If the team has more survival than it needs, swap Kakania for 6. |

### team without Sotheby

|  | 春风满马 |
| --- | --- |
| Members | [Tuesday](/arcanists/tuesday/) + [Jessica](/arcanists/jessica/) or [Centurion](/arcanists/centurion/) + [Tooth Fairy](/arcanists/tooth-fairy/) |
| Note | Tuesday applies Poison heavily, Jessica or Centurion is the main damage dealer, and Tooth Fairy keeps the team alive. |
| Reason | This team is for players who lack Sotheby but want to play Tuesday: it gives up on Poison damage and relies on her strong Poison application. |
| Tip | Any main damage dealer who deals damage through incantations works, but Jessica and Centurion are the recommended picks. |
| Reason | In this team, the rank-1 single-target card of Jessica easily reaches a 260% multiplier, and she sometimes adds Poison too. |
| Reason | Centurion uses Room Service to keep the damage bonus she gets at full Moxie, without a gap after casting her Ultimate. |
| Reason | Tooth Fairy keeps the team alive and, with Tuesday, lets the team profit from Critical Rate and Critical DMG. |

### four-person survival team

|  | 春风满马 |
| --- | --- |
| Members | [Tuesday](/arcanists/tuesday/) + [Sotheby](/arcanists/sotheby/) + [6](/arcanists/6/) + [Kakania](/arcanists/kakania/) or [Tooth Fairy](/arcanists/tooth-fairy/) |
| Note | Tuesday and Sotheby deal Poison damage; 6 and Kakania work with few cards and add single-target Ultimates and survival. |
| Reason | The team has survival to spare, perhaps more than needed, yet it does well in real fights. |
| Reason | 6 and Kakania do some work without many cards, so card plays can go mostly to Tuesday and Sotheby. |
| Reason | The single-target Ultimates of 6 and Kakania make up for the Poison team's weak single-target damage. |

### four-person AoE team

|  | 春风满马 |
| --- | --- |
| Members | [Tuesday](/arcanists/tuesday/) + [Sotheby](/arcanists/sotheby/) + [J](/arcanists/j/) or [Isolde](/arcanists/isolde/) + [Kakania](/arcanists/kakania/) or [Tooth Fairy](/arcanists/tooth-fairy/) or [Lorelei](/arcanists/lorelei/) |
| Note | Tuesday and Sotheby deal Poison damage, and J or Isolde adds damage and debuffs. |
| Reason | Compared with the survival team, this one deals more AoE damage and applies debuffs faster. |
| Tip | Since the team holds many debuff cards, Lorelei can fill in as damage reducer and Critical DMG buffer when you have neither Kakania nor Tooth Fairy. |

### Genesis DMG team

|  | 春风满马 |
| --- | --- |
| Members | [Tuesday](/arcanists/tuesday/) + [J](/arcanists/j/) + [37](/arcanists/37/) + [Kakania](/arcanists/kakania/) or [Tooth Fairy](/arcanists/tooth-fairy/) |
| Note | J ripostes often to trigger 37, the fourth slot keeps the team alive, and Tuesday amplifies Genesis DMG. |
| Tip | In medium or short four-person stages such as Limbo, swap Kakania or Tooth Fairy for Sotheby to speed up the damage at the cost of survival. |

### Kakania healing team

|  | 春风满马 |
| --- | --- |
| Members | [Tuesday](/arcanists/tuesday/) + [Kakania](/arcanists/kakania/) + [Tooth Fairy](/arcanists/tooth-fairy/) + [Vila](/arcanists/vila/) |
| Note | Tooth Fairy and Vila heal often to set off Insight 3 of Kakania, and Tuesday amplifies Genesis DMG and wears enemies down with Poison. |
| Reason | Tuesday is the fitting fourth member for the three-person line-up of Kakania, Tooth Fairy and Vila. |
| Tip | If you have Dawn Is Coming and That Inquisitive Dear levelled, give them to Vila and Tooth Fairy, so that all their incantations set off Insight 3 of Kakania. |

## Card play

|  | [春风满马](https://www.bilibili.com/video/BV1BE421w7Z4/) |
| --- | --- |
| Tip | She needs no fixed rotation: Room Service tolerates a loose card order, so adapt to the fight. |
| Tip | Keep In Mother's Arms up on the enemies as much as you can. |
| Tip | Play In Mother's Arms before The Horror's Delight where you can. |
| Tip | Stack as much Poison as you can before her Ultimate, since its extra Genesis DMG grows with the Poison on each target. |
| Tip | With an incantation and her Ultimate both in hand, always play the incantation first; Room Service catches the overflowing Moxie. |
| Tip | With Sotheby in the team, save the Ultimate of Sotheby for the last round of the array, when the enemies usually carry the most Poison. |
| Reason | Room Service makes mistakes cheaper, so the whole team's cycle is easier and less taxing to run. |
| Tip | Both of her incantations are debuff cards with similar colours and pictures, so check before you play one. |
