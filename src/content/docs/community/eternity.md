---
title: "Eternity guide"
description: "The strength and play of Eternity were evaluated by 春风满马 in version 1.2."
aliases:
  - "溫妮弗雷德攻略"
  - "エターニティ攻略"
  - "이터니티 공략"
  - "温妮弗雷德攻略"
appliesTo: "Version 1.2, CN server; 1 guide by 春风满马 (Bilibili, published 2023-09-02; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未来1999】开服废物？温妮0塑造全面评测丨共鸣 技能 组合搭配 操作教学 (Bilibili, 春风满马, 2023-09-02)"
    url: https://www.bilibili.com/video/BV1EG411o74j/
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

|  | [春风满马](https://www.bilibili.com/video/BV1EG411o74j/) |
| --- | --- |
| Tip | Eternity is a Mineral main damage dealer with very high sustain. |
| Reason | What her Insights lack in damage goes into survival: about 20% DMG Heal across the fight, a leeching Ultimate and immunity to Stats Down make her a very durable damage dealer. |
| Reason | Immunity to Stats Down is a hidden gain when no cleansing support is around, but it does not raise her damage directly and rarely shows in ordinary content. |
| Reason | Part of her damage is traded for survival, which is why it looks weak. |
| Reason | Thanks to Stats Down immunity and DMG Heal, Limbo conditions affect her less, which makes her more versatile. |
| Reason | Her base multipliers are not high and part of her Insight bonus goes to survival, so her peak damage is low, falling far short against single bosses. |
| Reason | Against buffed late-game enemies, with no Penetration or other damage mechanic, she struggles even more to break their defences. |
| Reason | Her AoE damage is in the upper tier among 6-star damage dealers. |
| Reason | Her survival and sustain are top-tier, so content conditions affect her less. |
| Reason | She saves resources: raising her alone gives the team a lot of strength, so new content does not leave you short of Dust one moment and Sharpodonty the next. |
| Reason | She is weak in single-target stages, but AoE stages, stages with heavy survival pressure and fights against unfavourable conditions are her strength. |
| Reason | Her versatility is beyond doubt. |
| Reason | Her cost efficiency is firmly at the top, as she also spares the rest of her team resources. |
| Reason | On damage she is not T0 and perhaps not even T1, but in cost efficiency, survival and versatility she is among the very best. |

## Incantations and Insight

|  | [春风满马](https://www.bilibili.com/video/BV1EG411o74j/) |
| --- | --- |
| Reason | Over 12 rounds, her Insight 1 is worth about 12.5% more damage across the fight; with fewer rounds it stacks less and gives less. |
| Reason | Over 12 rounds, her Insight 3 is worth about 20.8% more damage across the fight. |
| Reason | Insights 1 and 3 are one reason her damage is low: Insight 3 replaces Insight 1, so together they add only about 21%, less in short fights, and they need time to build up. |
| Reason | On damage alone she is at a disadvantage: other damage dealers' Insights, such as Charlie's Insight 3 and Jessica's Insight 1, raise damage more steadily. |
| Reason | Vigor Handbag has the usual single-target multiplier but costs 10% HP for one round of Nasty Wound, so it only shines against bosses that heal. |
| Reason | Vintage Handfan costs 10% HP for a multiplier about 7% above a normal AoE incantation: useful, but not by much. |
| Reason | Her Ultimate, Anecdotes in Exeter, has a modest 300% multiplier but is her core skill: its 50% Leech Rate also benefits from damage buffs and carries her sustain. |
| Reason | Against groups, one Ultimate can bring her from low HP back to full, which is what lets her fight on her own. |

## Psychubes

|  | [春风满马](https://www.bilibili.com/video/BV1EG411o74j/) |
| --- | --- |
| Tip | Hopscotch suits her well. |
| Reason | It grows stronger as the fight goes on, so she hits harder once warmed up, and against groups it boosts her further. |
| Tip | Brave New World also suits her. |
| Reason | It spreads its damage between single-target and AoE hits, covering her weak single-target damage. |
| Tip | Blasphemer of Night is not recommended. |
| Reason | Her Nasty Wound lasts only one round and lands after her damage, so much of the bonus is lost; even with Sotheby it may not be fully used. |
| Tip | His Bounden Duty and Her Second Life are not recommended either. |
| Reason | Both give up damage bonus for sustain, which she already has plenty of. |

## Resonance

|  | [春风满马](https://www.bilibili.com/video/BV1EG411o74j/) |
| --- | --- |
| Tip | Build her Resonance mainly on ATK and DMG Bonus, because her Critical Technique is very low. |
| Tip | The recommended layouts are an ATK-type Resonance at level 9 and one at level 10. |
| Tip | If a copied layout comes out a few points lower, check the Resonance level: the level itself adds stats. |

## Teams

|  | [春风满马](https://www.bilibili.com/video/BV1EG411o74j/) |
| --- | --- |
| Tip | Another option is Eternity with any two arcanists who can take hits, or with two supports. |
| Tip | In that team the two teammates just need to stay alive as long as possible and hand their moves to her, for example by moving her cards to ready her Ultimate. |
| Tip | Before the fight narrows to a single target, let her deal as much damage as she can. |
| Reason | At average investment, going straight into a one-on-one at the start is very likely to get her killed; once her DMG Bonus and DMG Heal have stacked, the risk drops a lot. |
| Reason | The two teammates are there to warm up her mechanics; once she is warmed up, their job is done. |
| Reason | Against groups the teammates need little investment, but against a single boss they need some, since she cannot leech enough HP there. |

### Low-cost Mineral team

|  | 春风满马 |
| --- | --- |
| Members | [Eternity](/arcanists/eternity/) + [Sonetto](/arcanists/sonetto/) or [X](/arcanists/x/) + [Balloon Party](/arcanists/balloon-party/) |
| Note | Eternity deals the damage, Sonetto raises damage and DEF and adds damage of her own, and Balloon Party heals. |
| Reason | Balloon Party's healing depends on HP already lost, not on her investment, so the team saves resources. |
| Reason | Its drawback is that Balloon Party brings a lot of attack cards. |
| Reason | Sonetto's high Penetration Rate lets her deal damage at low investment, and her buffs do not depend on investment either. |
| Reason | This team is not necessarily the strongest, but it is the cheapest to build. |
| Tip | Sonetto fills a support slot here and can be swapped for any support the content calls for, such as X. |

## Card play

|  | [春风满马](https://www.bilibili.com/video/BV1EG411o74j/) |
| --- | --- |
| Reason | Playing rank-1 cards one after another keeps draining her HP and raises the risk of her dying. |
| Tip | Merge her cards: it brings her Ultimate around more often and cuts how often her incantations cost HP. |
| Reason | Playing cards straight costs 10% HP five times before an Ultimate can leech it back, while merging once costs it only three times. |
| Reason | This is one reason some players find her fragile while others find her the toughest of all. |
| Tip | For frequent Ultimate heals, let the cards merge on their own: place higher-rank cards at the far right where you can, so the ones to their left combine automatically. |
| Tip | Where possible, sort Vigor Handbag and Vintage Handfan cards into separate groups, by moving cards or playing one of them. |
| Reason | A hand that alternates her two incantations (1-2-1-2) blocks automatic merges, so she gains no Moxie and can die. |
