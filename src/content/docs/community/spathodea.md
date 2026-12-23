---
title: "Spathodea guide"
description: "The strength and play of Spathodea were evaluated by 春风满马 in version 1.5."
aliases:
  - "可燃點攻略"
  - "カエンボク攻略"
  - "스파토데아 공략"
  - "可燃点攻略"
appliesTo: "Version 1.5, CN server; 1 guide by 春风满马 (Bilibili, published 2023-11-30; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未来1999】放弃燃烧？可燃点0塑造全面评测丨机制详解 技能解析 循环建议 (Bilibili, 春风满马, 2023-11-30)"
    url: https://www.bilibili.com/video/BV1pb4y1M7Mp/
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

|  | [春风满马](https://www.bilibili.com/video/BV1pb4y1M7Mp/) |
| --- | --- |
| Reason | Modest multipliers do not make her unfit as a main damage dealer: for one, an extra card slot can matter more than a higher multiplier on a single card. |
| Reason | Building 15 Burn is very hard: possible, but complicated and costly, and short of Portrait 5 the gain is not worth it. |
| Reason | Handling these short damage windows well is her strength, one few arcanists share. |
| Tip | Among Beast main damage dealers, Spathodea comes third, after Centurion and Melania; she is quicker than both to exploit an opening, and her burst is very high. |
| Reason | Melania gets steady Moxie by stealing it, while hers depends on whether Preparation cards happen to auto-merge, which is largely luck. |
| Reason | Melania needs Portrait to ready her Ultimate quickly, while with luck she can cast three Ultimates in seven or eight rounds. |
| Reason | Four weak points: her Moxie relies on auto-merging, her group damage is thin, a low base Crit Rate makes Burn land unreliably, and at low Portrait 15 Burn is not worth its price. |
| Reason | For her at Portrait 0, the weakest spot is her Crit base: getting Crit Rate to 100% is a struggle. |

## Incantations and Insight

|  | [春风满马](https://www.bilibili.com/video/BV1pb4y1M7Mp/) |
| --- | --- |
| Reason | Burn's healing reduction is only middling, and its damage at full stacks has a fair multiplier but is unsteady. |
| Reason | Reaching 30 Burn stacks with her takes a lot of effort, though the multiplier is generous and the damage grows with the enemy's ATK. |
| Reason | Burn halves in the following round, so its damage swings and is less steady than Poison. |
| Reason | The real problem is stacking: the halving rounds down, so filling Burn means piling up Ignition Point and hoping for luck. |
| Tip | Burn comes from three places: 4 stacks when her attack crits, 3/6/9 stacks through Ignition Point's buff, and Ulu. |
| Reason | Little Boxer's multiplier is only upper-middle next to arcanists such as Centurion and Lilya; its real gain is the Critical DMG it gets under Preignition. |
| Reason | In testing, the Burn that Preignition adds to Little Boxer lands after the hit, as with Eternity, not before it as the description says; this shapes her cycle. |
| Tip | For Little Boxer's full damage she only needs Preignition, and Ignition Point is its only source. |
| Reason | However many stacks of Preignition and Exhilaration she has, one hit uses them all up. |
| Reason | With 15 or more Burn on the target, her Ultimate gains another 40% Critical DMG, 80% in all; this is the only way 15 Burn benefits her directly. |

## Portrait

| Item | Gain ([春风满马](https://www.bilibili.com/video/BV1pb4y1M7Mp/)) | Conditions |
| --- | --- | --- |
| Portrait 2 | cycle 3 without holding cards (21121) becomes very stable and gets the 15-Burn bonus from the first wave | Portrait 2 and above |

|  | 春风满马 |
| --- | --- |
| Tip | 15-Burn play is worth exploring for high-Portrait players, for whom it pays off. |
| Tip | At Portrait 5, 21121 is an option, but the Little Boxer before the Ultimate must crit for the Ultimate to have a fair Crit Rate, and without Ignition Point's boost it breaks easily; the card-holding style is steadier. |
| Tip | At Portrait 5, the expected cycle is 21112 into the Ultimate, though it is not settled; bolder players can try 21111. |

## Psychubes

| Item | Gain ([春风满马](https://www.bilibili.com/video/BV1pb4y1M7Mp/)) | Conditions |
| --- | --- | --- |
| Long Night Talk | 4,966 under the chart label 0增; 5,480 under 5增 | expected value at Portrait 0 without holding cards |
| Luxurious Leisure | 4,818 under the chart label 0增; 4,982 under 5增 | expected value at Portrait 0 without holding cards, with 3 Ultimates in 12 rounds |
| Luxurious Leisure | 4,982 under the chart label 0增; 5,276 under 5增 | expected value at Portrait 0 without holding cards, with 5 Ultimates in 12 rounds |
| Thunderous Applause | 4,597 under the chart label 0增; 4,978 under 5增 | expected value at Portrait 0 without holding cards |
| Brave New World | 4,711 under the chart label 0增; 4,845 under 5增 | expected value at Portrait 0 without holding cards |
| Blasphemer of Night | 4,777 under the chart label 0增; 5,235 under 5增 | expected value at Portrait 0 without holding cards |

|  | 春风满马 |
| --- | --- |
| Reason | Burn counts as a Neg Status, so it can also trigger Blasphemer of Night. |
| Tip | At Portrait 0 without holding cards, take Luxurious Leisure if she casts five or more Ultimates in 12 rounds, and Long Night Talk if fewer. |
| Reason | The gap between the two is small. |
| Reason | Thunderous Applause is hardly worth considering, and Blasphemer of Night does not do well either. |
| Tip | As a rule, take Long Night Talk first, with Luxurious Leisure as the alternative. |

## Resonance

|  | [春风满马](https://www.bilibili.com/video/BV1pb4y1M7Mp/) |
| --- | --- |
| Tip | At Portrait 0, stick to a cycle without holding cards and use a Crit Resonance layout at both level 9 and level 10; do not lower her Crit. |

## Teams

|  | [春风满马](https://www.bilibili.com/video/BV1pb4y1M7Mp/) |
| --- | --- |
| Reason | Dropping 15 Burn at Portrait 0 frees a slot for a stronger buffer: Shamane, Pickles or 6. |
| Reason | Shamane's double DEF reduction, Pickles's large DMG bonus, or 6's DMG bonus and debuffs all beat 15 Burn at Portrait 0. |
| Reason | These Burn-free teams are built for Portrait 0, and high-Portrait players should not copy them. |
| Tip | High-Portrait players who want Burn can try a four-member team: add 6 alongside Ulu, then Tooth Fairy or Medicine Pocket. |

### Shamane team

|  | 春风满马 |
| --- | --- |
| Members | [Spathodea](/arcanists/spathodea/) + [Shamane](/arcanists/shamane/) or [Bkornblume](/arcanists/bkornblume/) |
| Note | Spathodea deals the damage, Shamane cuts DEF and adds group damage, and the healer slot takes any healer. |
| Reason | Shamane's DEF reduction suits her and covers her weak group damage, and the team handled well overall. |
| Tip | For more single-target burst, swap Shamane for Bkornblume. |
| Tip | Better not to bring Medicine Pocket as the healer here: Medicine Pocket and Shamane clash somewhat. |

### Tennant team

|  | 春风满马 |
| --- | --- |
| Members | [Spathodea](/arcanists/spathodea/) + [Tennant](/arcanists/tennant/) + [Medicine Pocket](/arcanists/medicine-pocket/) |
| Note | Spathodea deals the damage, Tennant cuts Reality DEF and shields, and Medicine Pocket heals and pairs with Tennant for a double reduction. |
| Reason | It puts the old Beast team back to work, so players who already raised Tennant can try it. |
| Reason | The shield keeps her fragile frame standing, and Medicine Pocket's Ultimate makes the whole team more resilient. |
| Reason | Its flaw is weak group damage, leaning too much on her single-target damage. |

### Pickles team

|  | 春风满马 |
| --- | --- |
| Members | [Spathodea](/arcanists/spathodea/) + [Pickles](/arcanists/pickles/) or [6](/arcanists/6/) + [Medicine Pocket](/arcanists/medicine-pocket/) |
| Note | Spathodea deals the damage, Pickles raises her damage, and Medicine Pocket heals and cuts DEF. |
| Reason | Pickles gives a bigger, more direct DMG bonus than Ulu, and with Medicine Pocket's DEF cuts slotted in at any time, both damage and utility are maxed; the old flaw of weak group damage remains. |
| Tip | 6 can take Pickles's place and keep raising her damage, and does better where the team needs steady Purify. |

### Ulu team

|  | 春风满马 |
| --- | --- |
| Members | [Spathodea](/arcanists/spathodea/) + [Ulu](/arcanists/ulu/) + [Medicine Pocket](/arcanists/medicine-pocket/) |
| Note | Spathodea deals the damage, Ulu helps apply Burn and raises damage, and Medicine Pocket heals. |
| Reason | The pairing works at high and low Portrait alike: with high Portrait both Ulu's Burn and her DMG bonus count, with low Portrait the DMG bonus. |
| Reason | Ulu's 15-Burn condition counts all Burn on the field together, so her double DMG bonus triggers, and with her damage reduction she is usable. |
| Reason | Its drawback: Ulu is fragile. |
| Reason | Beyond that Ulu offers little: she is hard put to handle complex fights such as ones that need Remove Buffs, and with one or few enemies left her DMG bonus rarely doubles. |
| Reason | With one Ignition Point, one Little Boxer and one Ulu skill each round, Burn stacks fairly easily, by the third round at best, but it rests on luck and is unsteady. |
| Reason | Paired with Ulu at Portrait 0, her crits are unreliable and the card order is too, so 15 Burn is hard to keep up with either 21112 or 21212, and a cycle that draws only one Ignition Point falls apart; at low Portrait, give up 15 Burn. |

### Tooth Fairy team

|  | 春风满马 |
| --- | --- |
| Members | [Spathodea](/arcanists/spathodea/) + [Pickles](/arcanists/pickles/) or [6](/arcanists/6/) + [Shamane](/arcanists/shamane/) or [Bkornblume](/arcanists/bkornblume/) + [Tooth Fairy](/arcanists/tooth-fairy/) |
| Note | Spathodea deals the damage, Pickles raises her damage, Shamane cuts DEF and covers groups, and Tooth Fairy heals while adding Crit. |
| Tip | Shamane can become Bkornblume, but keep him if the team also needs group damage. |
| Reason | Tooth Fairy adds Crit Rate and Critical DMG, and can apply Confusion when Spathodea falls short on Crit. |
| Reason | With DMG bonus, Remove Buffs, Purify, DEF cuts, single-target kills and group attacks all covered, the team is very comfortable to play. |

## Card play

|  | [春风满马](https://www.bilibili.com/video/BV1pb4y1M7Mp/) |
| --- | --- |
| Reason | Refreshing the hand with the Timekeeper throws away cards that could still have auto-merged, with their higher multipliers and Moxie; auto battle never refreshes, which is one reason manual play can trail it. |
| Reason | Refreshing still pays off well; its cost to auto-merging and its benefits do not rule each other out. |
| Tip | The Preparation card vanishes in the next round if left alone: merge it or play it, and once merged it stays as a normal card. |
| Reason | It takes an extra slot at the far left without using your own slots, so it auto-merges often, giving her a better chance than other arcanists at rank-2 or even rank-3 cards. |
| Tip | When you need just one rank-1 attack card and hold two, one far left and one far right, play the right one first: new cards arrive from the left, and the far right rarely auto-merges. |
| Tip | To get the most from her, stack buffs and push Crit Rate as close to full as you can; play Little Boxer as a high-rank card while she holds Preignition, and have 15 Burn on the target for the Ultimate. |
| Reason | 15 Burn needs her own help even with Ulu, and it must be laid in advance, since Little Boxer applies its Burn after the hit. |
| Tip | Cycle 1 without holding cards (21112): Ignition Point, three Little Boxers, Ignition Point, Ultimate; if a middle Little Boxer fails to crit, slip in an Ignition Point, otherwise keep using Little Boxer. |
| Tip | Cycle 2 without holding cards (21212) alternates Ignition Point and Little Boxer before the Ultimate: steadier than cycle 1 but with less damage, and suited to Portrait 0. |
| Tip | Cycle 3 without holding cards (21121): Ignition Point, Little Boxer, Little Boxer, Ignition Point, Little Boxer, Ultimate. |
| Tip | Card-holding cycle: three Ignition Points, then a high-rank Little Boxer cast together with the Ultimate; it wastes 1 Moxie but reliably gets the Ultimate's 15-Burn bonus. |
| Reason | It also spills Crit Rate: a rank-1 Ignition Point gives 30% and three give 90%, so with a full-Crit build at least about 30% goes to waste. |
| Reason | Lowering her own Crit Rate to make up for it does not work, because Little Boxer uses up the Exhilaration and the Ultimate is then short of Crit. |
| Tip | At Portrait 0, not holding cards is the preferred style: giving up the 15-Burn bonus wastes no Moxie, and Little Boxer still benefits from Ignition Point. |
| Reason | Even at max level her Resonance gives only about 25–30% Crit Rate, around 35–40% on her stats, so at Portrait 0 casting an Ignition Point first is the steadier choice. |
| Reason | Against enemies that are invincible or high-DEF most of the time, with only one or two rounds open to damage, stacking buffs on her beforehand and bursting in those rounds works, even if Moxie is wasted. |
| Tip | In ordinary play at Portrait 0, drop 15 Burn and bring harder-hitting supports for smooth damage; at low Portrait, keep the card-holding cycle for enemies that allow damage only in short windows. |
| Tip | Whichever way you play, try to keep the Preparation cards; they are worth a lot. |
| Reason | Her fighting works like a boxing combo: a crit sets up the next blow, while a non-crit means resetting before going again. |
| Tip | At low Portrait, forget Burn and just run the 21112 or 21212 cycle (2 for Ignition Point, 1 for Little Boxer). |
| Tip | At Portrait 0, run 21212 into the Ultimate; 21112 leans on Portrait 2 and luck. |
