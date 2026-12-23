---
title: "Moldir guide"
description: "The strength and play of Moldir were evaluated by 春风满马 in version 2.8."
aliases:
  - "莫莉德爾攻略"
  - "モルダー攻略"
  - "몰디르 공략"
  - "莫莉德尔攻略"
appliesTo: "Version 2.8, CN server; 1 guide by 春风满马 (Bilibili, published 2025-06-05; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未来1999】仪式体系的更高可能性？莫莉德尔0塑造全面评测丨机制详解 技能解析 出牌思路 心相＆共鸣 (Bilibili, 春风满马, 2025-06-05)"
    url: https://www.bilibili.com/video/BV1evTHzWErW/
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

|  | [春风满马](https://www.bilibili.com/video/BV1evTHzWErW/) |
| --- | --- |
| Tip | Moldir is a dedicated support for Ultimate teams. |
| Reason | For few card plays she gives large Ultimate DMG and Ultimate Critical DMG buffs plus Critical Rate, and brings Ultimate teams extra AP and faster Moxie. |
| Reason | She performs very well beside Ultimate damage dealers such as Recoleta. |
| Reason | These limits cap her own damage, so she can hardly be a main damage dealer, but her utility is strong enough to make her an excellent buffer in Ultimate teams. |
| Reason | With 50 Readiness kept, an active Ultimate every round and a riposte Ultimate every two rounds, she gives the team 100% Ultimate DMG Bonus, 18% to 54% Ultimate Critical DMG and 30% Critical Rate, buff figures at the very top. |
| Reason | With Moldir the damage of the Recoleta Ultimate team moves up a tier and truly stands beside Bloodtithe, Inspiration and Dynamo. |
| Reason | Ultimate teams are at their best against a boss with adds, smooth to play and very fast to deal damage. |
| Reason | The biggest weakness of Ultimate teams is how badly Ultimate cards clog the hand slots. |

## Incantations and Insight

|  | [春风满马](https://www.bilibili.com/video/BV1evTHzWErW/) |
| --- | --- |
| Reason | How much she buffs depends above all on how many Readiness stacks she holds. |
| Reason | The faster the team casts Ultimates, the faster Readiness stacks and the bigger the Ultimate buff, a loop that feeds itself. |
| Tip | Do not worry about Readiness overflowing: at the 50-stack cap, new stacks replace those with the fewest rounds left. |
| Reason | The Past Shattered hits weakly but brings what Ultimate teams need most, Passion Drain to speed the team's Moxie and Continuous Action I to add the AP they lack. |
| Reason | One incantation card of Recoleta or Melania is often worth 2 to 3 Moxie, so The Past Shattered, with its large Moxie return, is precious in Ultimate teams. |
| Reason | Her Ultimate works two ways: cast actively it deals more damage, cast as a riposte it gives the team more buffs. |
| Reason | The riposte Ultimate set up by The Future Reclaimed is remarkably efficient: one rank-1 card and no Moxie for 400% AoE damage plus 54% Critical DMG for the team. |
| Reason | Ripostes are limited: each The Future Reclaimed ripostes once, and the Doctrine from a riposte Ultimate blocks Assertiveness next round, so that round she ripostes only with The Past Shattered and cannot riposte with her Ultimate two rounds running. |

## Psychubes

|  | [春风满马](https://www.bilibili.com/video/BV1evTHzWErW/) |
| --- | --- |
| Tip | Her first-choice Psychube is her exclusive Family Mentor. |
| Reason | It raises her Ultimate Might after a riposte and gives the team Critical DMG by the Moxie the team spends; at full Amplification that is up to 24% Ultimate Might for her and 24% Critical DMG for the team. |
| Tip | The team Critical DMG half of Family Mentor only asks for a Beast wearer, so Melania with Euphoria is also worth considering as its wearer, as a support Psychube. |
| Reason | Beyond her exclusive no Psychube suits her especially, so use whatever levelled one you already have. |
| Tip | For more damage, take an Ultimate Might Psychube such as Brave New World or Balance, Please (marked second choice on the chart). |
| Tip | For more support, take a utility buff Psychube such as Her Second Life (marked as a substitute on the chart). |

## Resonance

|  | [春风满马](https://www.bilibili.com/video/BV1evTHzWErW/) |
| --- | --- |
| Tip | Build her Resonance for damage, since she buffs by casting Ultimates often and her Ultimate itself hits decently. |
| Reason | Though she converts overflow Critical Rate into Critical DMG, she already has so much Critical DMG that more would be heavily diluted. |
| Tip | Stack Critical Rate as far as it goes first, then switch to ATK. |
| Tip | For the Resonance Pattern, Elucidation, which raises Ultimate Might, is a good pick. |

## Teams

|  | [春风满马](https://www.bilibili.com/video/BV1evTHzWErW/) |
| --- | --- |
| Reason | Moldir fits poorly into the Ultimate team of Noire. |
| Reason | On paper Moldir gives Noire the missing Ultimate DMG multiplier and a welcome 30% Crit that helps Noire reach full Critical Rate. |
| Reason | But Noire spends Moxie only once in a chain of Ultimates, which builds little Readiness for Moldir. |
| Reason | The first hit of the Ultimate chain of Noire spends all Ceremonious: Critical DMG, so the rest of the chain loses that buff. |
| Reason | Noire also Petrifies enemies, and petrified enemies cannot trigger the ripostes of Moldir, which makes the team awkward to play. |
| Reason | In the team of Noire, Moldir therefore shows less than half her strength. |
| Tip | If you need a Plant Ultimate damage dealer, Buddy Fairchild at full Portrait is a good choice. |

### Recoleta Ultimate team

|  | 春风满马 |
| --- | --- |
| Members | [Moldir](/arcanists/moldir/) + [Melania](/arcanists/melania/) + [Medicine Pocket](/arcanists/medicine-pocket/) or [Kakania](/arcanists/kakania/) or [Lopera](/arcanists/lopera/) + [Recoleta](/arcanists/recoleta/) |
| Note | Moldir buffs and drives Moxie, Melania with Euphoria adds Ultimate Might, the survival slot takes Medicine Pocket with Euphoria, Kakania from Portrait 3 or Lopera, and Recoleta deals the damage. |
| Reason | The team that keeps her at 50 Readiness throughout and casts an Ultimate every round is the Ultimate team led by Recoleta. |
| Reason | Recoleta doubles her Ultimate Might when casting at 10 Moxie; with the permanent 72% Ultimate Might that Melania with Euphoria gives the team, she starts above 200% Ultimate Might. |
| Reason | Her Might multiplier is thus badly diluted while DMG Bonus is scarce, which is just what the 100% DMG Bonus of Moldir fills. |
| Reason | Her rival for this slot is Pickles with Euphoria, who gives 80% DMG Bonus. |
| Reason | Moldir (50 Readiness throughout) gives 100% DMG Bonus, 30% Crit, 36% Critical DMG (average) and overflow Crit to Critical DMG; Pickles with Euphoria gives 80% DMG Bonus, 15% Crit, 30% Critical DMG, 20% Penetration and automatic dispel. |
| Reason | On the figures alone the two buff about equally, and against high DEF the extra 20% Penetration of Pickles with Euphoria may even be worth more. |
| Reason | The practical edge of Moldir is a much better Moxie cycle: Recoleta casts a 10-Moxie Ultimate every round while Moldir also casts one each round. |
| Reason | This gives Recoleta more Ensemble Narrative stacks and raises the team's damage against groups a great deal. |
| Reason | Recoleta and Pickles clash: playing more than one incantation wastes her Rousing Morale and loses damage, and Pickles at times steals Passion Drain. |
| Reason | The own damage of Moldir counts, and Melania under her buffs also hits well, which Pickles, a pure single-target buffer, cannot match. |
| Reason | Overall, in the Recoleta team Moldir beats Pickles with Euphoria and replaces him outright. |
| Reason | In a four-member team she can hardly sit beside Pickles: Recoleta is the main damage dealer, the slot of Melania cannot move, and a survival slot is still needed. |
| Tip | Fit the survival slot to the stage: Lopera when it is easy, Medicine Pocket with Euphoria when it is hard. |
| Tip | Kakania at a high Portrait (3 or more) also works, adding the ATK multiplier that Recoleta lacks. |
| Reason | With Moldir, the damage of Recoleta rises sharply; after a quick warm-up the team rivals Dynamo teams and can challenge the three big systems of Bloodtithe, Inspiration and Dynamo. |
| Reason | The team needs skilled play: a different card order changes the result enormously. |
| Tip | Bring the Tuning Unfinished Tune, which creates cards. |
| Tip | Line up Moldir, Melania with Euphoria, Medicine Pocket with Euphoria and Recoleta in that order, so that Medicine Pocket stands behind the first two and the Moxie handed out by the Ultimate of Recoleta goes to those two first. |
| Tip | In round 1 keep strictly to the card order on the chart, or there is no Flood of Fiction the next round. |
| Tip | The opening Ultimate of Melania and the second incantation of Recoleta must hit the same target. |
| Tip | The key step of round 2: once an AoE second incantation of Recoleta has been dealt, create two of her cards with Unfinished Tune and play three of her cards back to back, so that Flood of Fiction comes again next round; for the free incantation that ends the round, prefer one of Moldir. |
| Tip | After the Ultimate of Recoleta, 1 or 2 free plays remain: play to the hand, but fill the Moxie of Melania and Moldir, so that every later round brings three Ultimates. |
| Reason | With this card order Moldir keeps 50 Readiness the whole fight, every buff is maxed and the team hits extremely hard. |
| Tip | Never let the supply of Flood of Fiction lapse, since the cycle cannot be rebuilt once it does; this often outweighs whether Recoleta casts at a full 10 Moxie. |
| Tip | If the one-round cycle is too hard, switch to the looser three-round cycle. |
| Tip | In round 1 of the three-round cycle, the Ultimate and second incantation of Melania and the first incantation of Recoleta all hit the same target. |
| Tip | When the deal does not allow an exact copy of the order, have Recoleta cast her Ultimate at 10 Moxie whenever possible, for the doubled Ultimate Might. |
| Tip | When most of the hand is cards of Recoleta, speed up her cycle a little to an Ultimate every two rounds, for more Readiness. |
| Reason | One Ultimate of Recoleta can bring 15 Readiness: 10 from her and 5 from the special card. |
| Tip | When most of the hand is cards of Melania and Moldir, speed up their cycles instead, so that Recoleta gets more Monomythic Narrative, Ensemble Narrative and Ceremonious: Critical DMG. |
| Tip | Against several enemies, first spread Passion Drain evenly over them, then collect it all at once with an AoE Ultimate. |

### Beast all-star team

|  | 春风满马 |
| --- | --- |
| Members | [Lopera](/arcanists/lopera/) or [Medicine Pocket](/arcanists/medicine-pocket/) + [Anjo Nala](/arcanists/anjo-nala/) + [Melania](/arcanists/melania/) + [Moldir](/arcanists/moldir/) |
| Note | Lopera or Medicine Pocket with Euphoria keeps the team alive, Anjo Nala binds Melania with Euphoria and deals the main damage, and Moldir buffs. |
| Tip | This team is worth a try for players short of arcanists. |
| Reason | Bound to Melania, Anjo Nala manages one Ultimate per round with ease, so each Ultimate makes use of every status the previous one left. |
| Reason | The 8 Moxie that Anjo Nala burns each round piles up Readiness for Moldir quickly, which pays off in big Ultimate DMG and Critical DMG buffs. |
| Reason | The team starts fast and deals good damage, though the control of Anjo Nala goes largely unused here. |

## Card play

|  | [春风满马](https://www.bilibili.com/video/BV1evTHzWErW/) |
| --- | --- |
| Tip | All the team needs to do is build Moxie fast and cast Ultimates. |
