---
title: "Ms. Stranger guide"
description: "The strength and play of Ms. Stranger were evaluated by 春风满马 in version 3.7."
aliases:
  - "無名者攻略"
  - "ストレンジャー攻略"
  - "미스 스트레인저 공략"
  - "无名者攻略"
appliesTo: "Version 3.7, CN server; 1 guide by 春风满马 (Bilibili, published 2026-05-21; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未来1999】蓄“忆”轰拳！无名者0塑造评测丨机制解析 配队建议 心相选择 共鸣摆放 (Bilibili, 春风满马, 2026-05-21)"
    url: https://www.bilibili.com/video/BV1yzL46sEcP/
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

|  | [春风满马](https://www.bilibili.com/video/BV1yzL46sEcP/) |
| --- | --- |
| Reason | A Moth to a Flame has no explicit break-acceleration effect, but with all her buffs stacked its sheer damage breaks Afflatus Guard in Mineral-advantage fights. |
| Reason | With everything combined, each cycle she casts an active A Moth to a Flame at 3960% on the main target and 2200% on the others, with 60% DMG Bonus, 47% Critical Rate, 54% Critical DMG, 72% Might and 20% Penetration Rate from herself. |
| Reason | The extra A Moth to a Flame from Silent Flutter hits at 2200% and 1320%, with 60% DMG Bonus, 31% Critical Rate, 54% Critical DMG and 48% Might from herself. |
| Reason | Her special cards carry a great deal of weight. |
| Reason | Counting teammates' buffs, the extra card from Silent Flutter does about 45% of the damage of the active one. |
| Reason | Her special card asks for some planning in play, but with a little of it she lives up to expectations. |
| Reason | In break fights against enemies with Afflatus Guard, she gets her full Last Piece of Herself, unlocks the special card sooner and speeds up her damage cycle. |

## Incantations and Insight

|  | [春风满马](https://www.bilibili.com/video/BV1yzL46sEcP/) |
| --- | --- |
| Tip | Her special card A Moth to a Flame is the core of her kit and the source of what is new about her. |
| Reason | She gains 1 stack of Last Piece of Herself whenever an enemy's Afflatus Guard drops to 0, so the stacks each card gets depend on the stage's enemies. |
| Reason | In a stage with Afflatus Guard enemies weak to Mineral and enough minor enemies, her passive alone gives about 3 to 4 stacks per special card. |
| Reason | With Cocoon Breaker from the right side as the only source, a special card can mostly count on just 2 stacks. |
| Reason | Her Ultimate comes easily: each unlock of A Moth to a Flame gives her 3 Moxie, so almost every special card can have the Ultimate's buffs. |

## Psychubes

|  | [春风满马](https://www.bilibili.com/video/BV1yzL46sEcP/) |
| --- | --- |
| Tip | Her exclusive Psychube Until I Am Me is the first choice. |
| Reason | It gives her 16% Critical Rate, 24% Critical DMG and 24% Might that applies to her special card. |
| Reason | Its main strength is that the whole bonus is active at once with no warm-up. |
| Tip | Long Night Talk and Hopscotch are second choices that also give good bonuses. |
| Reason | Long Night Talk is hard for her to fill, since it needs 5 buff incantations and her only buff is her Ultimate. |
| Reason | Hopscotch reaches its 32% Ultimate Might only when there are enough minor enemies for her to defeat. |

## Resonance

|  | [春风满马](https://www.bilibili.com/video/BV1yzL46sEcP/) |
| --- | --- |
| Tip | Build her Resonance mainly for ATK, Critical Rate and Critical DMG. |
| Tip | For the Resonance Pattern, choose Elucidation, which adds Ultimate Might. |

## Teams

|  | [春风满马](https://www.bilibili.com/video/BV1yzL46sEcP/) |
| --- | --- |
| Tip | She has two homes: as the single damage dealer of the Dynamo Battleship, or as one of two damage dealers beside Recoleta with Euphoria. |
| Reason | She pairs poorly with Flutterpage and Cheng Heguang: both help clear cards but give her almost no buffs. |
| Reason | Of Cheng Heguang's buffs, she only benefits from Metallic Trace, the one not tied to Extra Actions. |
| Reason | Flutterpage's buffs go almost entirely to Extra Actions, and she has none, so she gains nothing from them. |

### Dynamo Battleship

|  | 春风满马 |
| --- | --- |
| Members | [Ms. Stranger](/arcanists/ms-stranger/) + [Rhiannon](/arcanists/rhiannon/) + [Enigma](/arcanists/enigma/) + [Charon](/arcanists/charon/) or [Ulrich](/arcanists/ulrich/) |
| Note | Ms. Stranger is the only damage dealer, Rhiannon and Charon clear cards for her, and every member buffs. |
| Reason | Rhiannon and Charon use up the cards that stand between her and an unlocked special card. |
| Reason | Everyone in the team buffs her, and the buffs are strong and cover almost every angle. |
| Reason | Its one small flaw is that the fourth enhancement of the special card never fills: the team has no healing card, and its only Channel card is Charon's Ultimate. |
| Reason | With Ulrich in place of Charon every enhancement fills, but clearing cards gets harder. |
| Tip | Take Charon rather than Ulrich. |

### Recoleta with Euphoria and Ms. Stranger double damage dealers

|  | 春风满马 |
| --- | --- |
| Members | [Ms. Stranger](/arcanists/ms-stranger/) + [Recoleta](/arcanists/recoleta/) + [Rhiannon](/arcanists/rhiannon/) |
| Note | Ms. Stranger and Recoleta with Euphoria share the damage, Rhiannon joins them, and the fourth slot takes a survival arcanist. |
| Reason | Recoleta with Euphoria supplies Flood of Fiction and Moxie, so she casts more Ultimates and gets the extra special card from Silent Flutter often. |
| Reason | Because her special card counts as an Ultimate, her frequent Ultimates and special cards also turn over the Moxie of Recoleta with Euphoria quickly. |
| Reason | The pair clears cards rather slowly, but the damage and frequency of the extra special card make up for it. |

## Card play

|  | [春风满马](https://www.bilibili.com/video/BV1yzL46sEcP/) |
| --- | --- |
| Tip | To unlock A Moth to a Flame, use up every card to its right in any way: cast it, discard it, feed it to Tuning or move it. |
| Tip | Cast Cocoon Breaker from the right of A Moth to a Flame to gain 2 stacks of Last Piece of Herself; from the left it only doubles its damage. |
| Tip | Play by the hand you are dealt, but the aim is always to clear cards to unlock the special card while stacking enough enhancements on it. |
| Tip | Before casting the special card, make sure the buffs from her Ultimate and Phototactic Instinct are on. |
| Tip | For Tuning, use the card-refreshing style, First Melody. |
| Reason | It can refresh small cards that are easy to clear, such as Rhiannon's, into the places right of the special card, which speeds up clearing. |
| Tip | Hold an unlocked special card for a while when the team's buffs are not ready, and cast it once most of them are on. |
| Tip | On the turn of the special card you often have spare card plays: when Last Piece of Herself runs short, move Cocoon Breaker to the right of the special card and cast it. |
| Tip | To unlock the special card often, accept playing some low-value cards purely to clear them. |
| Reason | That is what gets one special card every 2 turns, or every 3 turns at worst. |
