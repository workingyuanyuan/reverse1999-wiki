---
title: "Lucy guide"
description: "The strength and play of Lucy were evaluated by 暴雨科算日记 in version 4.1."
aliases:
  - "露西攻略"
  - "ルーシー攻略"
  - "루시 공략"
appliesTo: "Version 4.1, CN server; 1 guide by 暴雨科算日记 (Bilibili, published 2026-11-13; read 2026-12-25)"
lastVerified: 2026-12-25
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【出牌手法】4.1版本 露西/组长电能队 最新养成与出牌手法 配队/共鸣/心相/调频/站位 (Bilibili, 暴雨科算日记, 2026-11-13)"
    url: https://www.bilibili.com/video/BV16tWi6AEB3/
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

|  | [暴雨科算日记](https://www.bilibili.com/video/BV16tWi6AEB3/) |
| --- | --- |
| Reason | Her Dynamo teams are strong both by hand and on Auto Combat, but by hand the high return comes with a high threshold. |
| Tip | For the team with Rhiannon and Ulrich, the creator says that Auto Combat is strong enough to rely on if the manual play is too much. |

## Incantations and Insight

|  | [暴雨科算日记](https://www.bilibili.com/video/BV16tWi6AEB3/) |
| --- | --- |
| Reason | Each reinforced cast of hers injects up to 10 Dynamo. Once all three incantations and then her Ultimate are reinforced, the Ultimate, the Conservation of Energy it triggers and two incantations make four such casts, or up to 40. |
| Tip | Reinforcement order: Electric Surge, then Power of Speed, then Conservation of Energy. |

## Portrait

|  | [暴雨科算日记](https://www.bilibili.com/video/BV16tWi6AEB3/) |
| --- | --- |
| Reason | Casting all three Ultimates in one round for 125 Dynamo suits Lucy at Portrait 2 with Enigma at Portrait 1; with Lucy at Portrait 0 or 1 and Enigma at Portrait 0, the Ultimate buffs last only 2 rounds and would miss the last Lv.3 round. |

## Teams

|  | [暴雨科算日记](https://www.bilibili.com/video/BV16tWi6AEB3/) |
| --- | --- |
| Tip | Without Enigma the creator generally does not recommend these Dynamo teams. |

### Dynamo team with Rhiannon

|  | 暴雨科算日记 |
| --- | --- |
| Members | [Enigma](/arcanists/enigma/) + [Ulrich](/arcanists/ulrich/) + [Lucy](/arcanists/lucy/) + [Rhiannon](/arcanists/rhiannon/) |
| Note | Lucy and Ulrich with Euphoria, in either of the middle slots; Enigma in slot 1, Rhiannon in slot 4. |
| Reason | Rhiannon plays her attack card in round 1, when damage is still low, so that the ATK her Ultimate gives is at its cap from round 2. |
| Tip | At Portrait 0 Enigma casts an Ultimate every 2 rounds; at Portrait 1 every 3, only in the Lv.1 round, which leaves many card plays free. |
| Tip | Asked with Lucy at Portrait 3, the creator prefers Rhiannon at Portrait 0 to Charon at Portrait 1. |

| Arcanist | Psychube (暴雨科算日记) | Note |
| --- | --- | --- |
| Enigma | The Third Commitment or The Riddle's Limit | The Riddle's Limit in slot 4 when survival is under pressure. |
| Ulrich | On the Hand of Time or Buds Yet to Bloom | On the Hand of Time for damage, Buds Yet to Bloom for support. |
| Lucy | A Tingle of a Thought or Steps Forward | A Tingle of a Thought for long fights, Steps Forward for short ones. |
| Rhiannon | The Soft Rain of Yesterday | — |

### Dynamo team with Charon

|  | 暴雨科算日记 |
| --- | --- |
| Members | [Enigma](/arcanists/enigma/) + [Charon](/arcanists/charon/) + [Lucy](/arcanists/lucy/) + [Ulrich](/arcanists/ulrich/) |
| Note | In this order, slots 1 to 4; Lucy and Ulrich with Euphoria. |
| Tip | This team is easier to play: Charon takes the field from Lv.1 straight to Lv.3, so it needs only 90 Dynamo in the round, with Enigma and Lucy each casting an Ultimate every 2 rounds. |

| Arcanist | Psychube (暴雨科算日记) | Note |
| --- | --- | --- |
| Enigma | The Third Commitment or The Riddle's Limit | The Riddle's Limit in slot 4 when survival is under pressure. |
| Charon | Buds Yet to Bloom | Right behind Enigma. |
| Lucy | Long Night Talk | — |
| Ulrich | On the Hand of Time | — |

## Card play

|  | [暴雨科算日记](https://www.bilibili.com/video/BV16tWi6AEB3/) |
| --- | --- |
| Tip | The aim in a Pulsing Field Lv.1 round is 120 Dynamo with 4 AP: two for her, one for Ulrich and one left flexible. |
| Tip | With her casts reinforced and Ulrich at Euphoria level 4 holding 50 Dynamo, the guaranteed line reaches 125: the Ultimates of Enigma, Ulrich and Lucy and one incantation of hers, with two Channel cards of Ulrich kept in hand. |
| Tip | To carry Ciphertext over, she acts early in the second Lv.3 round, before Enigma's Closed-Loop Principle, and spends the 5 stacks with Electric Surge in the Lv.1 round, neither too early nor so late that they pass the cap of 10. |
| Tip | Without Enigma's Ultimate, the creator checks for a second Closed-Loop Principle: it comes if Enigma and Ulrich already show 5 Ciphertext each, or if Loop Chain plus the cards played in this Lv.1 round reaches 10. |
| Tip | If it will not come in that round without Enigma's Ultimate, one Channel card of Ulrich is played before his Ultimate, with two more still in hand; together with the 5 Ciphertext she carried over, the round just reaches 120. |
| Tip | For the Dynamo teams of Lucy and Ulrich the creator recommends the Tuning Unfinished Tune. |
| Tip | Opening: the reinforced Electric Surge in round 1, a merge by moving cards in round 2 to reach 5 Moxie, and her Ultimate in round 3. |
| Tip | Between two of her Ultimates come four incantations; too many of her cards in Lv.1 rounds are a waste, as they do little damage there. |
