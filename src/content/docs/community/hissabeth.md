---
title: "Hissabeth guide"
description: "The strength and play of Hissabeth were evaluated by 春风满马 in version 2.7."
aliases:
  - "冷週六攻略"
  - "サーベス攻略"
  - "히사베스 공략"
  - "冷周六攻略"
appliesTo: "Version 2.7, CN server; 1 guide by 春风满马 (Bilibili, published 2025-04-10; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未来1999】“一牌不出”也能每回合开大？！冷周六0塑角色测评｜技能解析 配队组合 出牌手法 心相共鸣 (Bilibili, 春风满马, 2025-04-10)"
    url: https://www.bilibili.com/video/BV1wtd3YSEWh/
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

|  | [春风满马](https://www.bilibili.com/video/BV1wtd3YSEWh/) |
| --- | --- |
| Tip | Hissabeth is a Plant Mental DMG dealer who can play cards without spending AP. |
| Reason | She deals steady, high Genesis DMG, casts her Ultimate every round once warmed up, and keeps applying Rigidity on the side. |
| Reason | So she covers both damage and control without using the team's card plays, which makes her an ideal damage-focused sub damage dealer; she is also another Ultimate-based damage dealer, of a rare kind that deals solid damage on very few card plays. |
| Reason | Once warmed up she spends one AP a round, on her Ultimate, for a 500% AoE Ultimate, 500% from Hiss! and 610% Genesis DMG from Serpentine Scales. |
| Reason | She also opens a new style built around Special-type cards, and bending AP in a turn-based game gives it much potential. |

## Incantations and Insight

|  | [春风满马](https://www.bilibili.com/video/BV1wtd3YSEWh/) |
| --- | --- |
| Reason | Hiss! takes no hand slot, costs no AP and stays in hand at round end, so holding it or playing it at once puts no strain on you. |
| Reason | Hiss! counts as an Ultimate, so it gains Ultimate Might and triggers effects that check for Ultimates, such as the Moxie Recoleta gains after an ally's Ultimate and the bonus of Brave New World. |
| Tip | Once warmed up she never needs to play her two incantations; use them only while warming up at the start of a battle. |

## Psychubes

|  | [春风满马](https://www.bilibili.com/video/BV1wtd3YSEWh/) |
| --- | --- |
| Tip | First choice is her signature Never-Ending Q&A; second choices are Luxurious Leisure and Brave New World. |
| Reason | Once she is warmed up, Never-Ending Q&A gives many damage multipliers and generous buff values. |
| Reason | It is very narrow: using it fully needs an arcanist with both single-target and AoE Ultimates, and she is about the only one. |
| Tip | If resources are short and you do not want to level such a narrow Psychube, use an already levelled Luxurious Leisure as a stopgap. |
| Reason | Hiss! fills the DMG Bonus stacks of Luxurious Leisure quickly, and its passive adds 16% Ultimate Might, which is enough. |
| Reason | With Brave New World she loops her Ultimate without incantations and stacks 120% Incantation Might a round, then spends it on an incantation for a huge hit, an unorthodox play. |
| Reason | Brave New World pays off only on long stages where she can stack it again and again; on short stages it is of little use. |

## Resonance

|  | [春风满马](https://www.bilibili.com/video/BV1wtd3YSEWh/) |
| --- | --- |
| Reason | Her Critical Technique is high, her main Resonance module is the Cross-shaped set, and Never-Ending Q&A also gives Critical DMG. |
| Tip | So use a layout that stacks mainly Critical Rate and Critical DMG. |
| Tip | If the team has Melania and Medicine Pocket plus a crit buffer such as Lopera or Vila, switch to an ATK-focused layout so crit overflow is not wasted. |
| Tip | For tuning, pick Elucidation, which raises Ultimate Might. |

## Teams

|  | [春风满马](https://www.bilibili.com/video/BV1wtd3YSEWh/) |
| --- | --- |
| Reason | Her Ultimate, Hiss! and Serpentine Scales all gain from Critical Rate, Critical DMG and Ultimate Might, so her best partner is Melania with Euphoria. |
| Reason | Melania with Euphoria gives 72% Ultimate Might and 36% Critical Rate and Critical DMG, lifting her damage a full level. |
| Reason | Lopera fits her less well: Ritual Bullet gives some help but none to Serpentine Scales, and the Reality DMG of Lopera breaks the Petrify that Hissabeth applies. |
| Reason | Since she steadily plays two rank-3 Hiss! each round without AP, she also suits supports for high-rank teams such as Argus and Vila. |
| Reason | With Name Day her Ultimate costs no AP either: most of her attacks count as Ultimates, so her Ultimate and two Hiss! a round feed him 3 Moxie, and without playing cards himself he casts his Ultimate every two rounds, giving the team high Ultimate Might and giving her Enname. |
| Tip | As neither she nor the supports use many card plays, add a main damage dealer who uses the same supports and slot her into that team; Recoleta and Noire meet this. |
| Reason | Taking her into a Recoleta team costs a support slot and rarely pays: the 3 Moxie a round her three Ultimate-type cards give Recoleta is somewhat surplus, since Recoleta with three supports already casts a 10-Moxie Ultimate with double Ultimate Might every round, and their Afflatus sit diagonally, so one of them always deals much less. |
| Tip | Pair Recoleta and her as two damage dealers in an Ultimate team only when you lack the other members. |
| Reason | A two-damage-dealer team with Noire makes very good sense: they share the Plant Afflatus, and the Ultimate support Melania suits both perfectly. |
| Reason | It gives Noire a two-damage-dealer option for more hard stages. |

### Two damage dealers with Noire

|  | 春风满马 |
| --- | --- |
| Members | [Noire](/arcanists/noire/) + [Hissabeth](/arcanists/hissabeth/) + [Melania](/arcanists/melania/) + [Medicine Pocket](/arcanists/medicine-pocket/) or [Sotheby](/arcanists/sotheby/) or [Druvis III](/arcanists/druvis-iii/) |
| Note | Noire and Hissabeth deal the damage, Melania with Euphoria supports both, and a healer with Euphoria takes the fourth slot. |
| Reason | Melania with Euphoria is the best support for both damage dealers and cannot be left out. |
| Tip | For the survival slot, pick any Plant or Beast healer. |

### Hissabeth as sole damage dealer

|  | 春风满马 |
| --- | --- |
| Members | [Melania](/arcanists/melania/) + [Hissabeth](/arcanists/hissabeth/) + [Kakania](/arcanists/kakania/) or [Name Day](/arcanists/name-day/) or [Argus](/arcanists/argus/) + [Vila](/arcanists/vila/) |
| Note | Hissabeth is the only damage dealer, supported by Melania with Euphoria, Vila and the third member. |
| Reason | She leaves plenty of AP to her teammates, so supports that use card plays, such as Vila and Argus, fit. |
| Reason | The drawback of Name Day is survival: a frail 5-star of Mineral, the Afflatus opposed to her Plant, he may not last under heavy pressure. |
| Tip | If all her Hiss! in the round of her first Ultimate give only 4 Moxie, play an incantation of Melania first so Passion Drain makes up the Moxie for her next Ultimate. |
| Tip | Leave the rest of that round's card slots to the supports, whose buff cards played at the start of a round raise her damage. |
| Tip | From the fourth round on, play her Ultimate and two rank-3 Hiss! every round, and leave the other slots to the buffers and Melania. |
| Tip | The one thing to get right is to turn all Snake's Den into Hiss! by her first Ultimate; after that each round's cards stay fixed, damage is highest, and she keeps her Moxie loop on the fewest card slots. |

### Experimental Liang Yue team

|  | 春风满马 |
| --- | --- |
| Members | [Liang Yue](/arcanists/liang-yue/) + [Flutterpage](/arcanists/flutterpage/) + [Lopera](/arcanists/lopera/) + [Hissabeth](/arcanists/hissabeth/) |
| Note | Hissabeth joins a Liang Yue team to help her trigger Bane of All Evil more often. |
| Tip | This line-up is a playful experiment to look at, not one to copy. |
| Reason | Hiss! costs no AP yet takes the colour of the red and green zones of Liang Yue, so without rank-ups or extra rounds it still stacks layers for Liang Yue and triggers Bane of All Evil more often. |
| Reason | What she adds to Liang Yue is not necessarily more than a support would add. |

## Card play

|  | [春风满马](https://www.bilibili.com/video/BV1wtd3YSEWh/) |
| --- | --- |
| Tip | Her team need not warm up step by step; often, playing whatever comes to hand deals the most damage. |
