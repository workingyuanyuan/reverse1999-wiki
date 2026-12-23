---
title: "Marcus guide"
description: "The strength and play of Marcus were evaluated by 春风满马 in version 1.7."
aliases:
  - "馬庫斯攻略"
  - "マーカス攻略"
  - "마커스 공략"
  - "马库斯攻略"
appliesTo: "Version 1.7, CN server; 1 guide by 春风满马 (Bilibili, published 2024-03-21; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未来1999】无6不抽？马库斯0塑造全面评测丨机制详解 技能解析 循环建议 (Bilibili, 春风满马, 2024-03-21)"
    url: https://www.bilibili.com/video/BV1nF4m1F7pd/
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

|  | [春风满马](https://www.bilibili.com/video/BV1nF4m1F7pd/) |
| --- | --- |
| Reason | Her Insight kit is built around a self-sustaining loop. |
| Reason | Apart from ATK her stats are unremarkable, and she has no DMG Bonus of her own, which can be seen as the balance for the high multipliers of Reading Class. |
| Reason | Her strengths and weaknesses are both very clear, and her kit centres on Annotate and Perusal. |
| Reason | Annotate is not weak: against a boss that acts often, Eureka keeps coming. |
| Reason | But its gain rests entirely on the Annotated enemy, and killing that enemy can cut off that round's Eureka. |
| Reason | Perusal is strong: it doubles her Moxie gain and speeds up her skill cycle. |
| Reason | But it locks her teams: any Plant, Spirit or Intellect teammates work in theory, yet a playable team is far from a comfortable one. |

## Incantations and Insight

|  | [春风满马](https://www.bilibili.com/video/BV1nF4m1F7pd/) |
| --- | --- |
| Reason | From Insight 3, she seldom runs short of rank 2 or higher incantations in a battle as long as the Annotated enemy acts at least once a round. |
| Reason | She gains Eureka quickly and easily, so Perusal triggers fairly often. |
| Reason | Counting 1 Eureka as worth about 50% multiplier, her Ultimate roughly matches the standard against two targets and falls slightly short against three. |
| Reason | That value comes late: Eureka pays off only when her Insight ranks up incantations, so the multiplier her Ultimate gives up in effect goes to Reading Class. |
| Reason | Leaving Weakness out of the standard model, From the Lantern is about standard at ranks 1 and 2, slightly below since only one enemy can be Annotated, and further behind at rank 3; counting Weakness in, it comes out above standard. |
| Reason | Reading Class is a plain standard 200% at rank 1, but 30% above standard at rank 2 and 50% above at rank 3. |
| Reason | 1 Eureka is worth more than the 50% estimate: about 66.7% to over 100% multiplier, varying with which incantation it ranks up, to which rank, and other factors. |

## Psychubes

| Item | Gain ([春风满马](https://www.bilibili.com/video/BV1nF4m1F7pd/)) | Conditions |
| --- | --- | --- |
| Blasphemer of Night | 7,677 against one target, 10,423 against two, 11,836 against three | marked 全覆盖 (满) (full coverage, full), which the narration calls full Amplification; DPM (damage per action) in a calculation that leaves out rank 3 incantations |
| Blasphemer of Night | 6,934 against one target, 9,414 against two, 10,691 against three | marked 全覆盖 (full coverage), which the narration calls Amplification 1; DPM (damage per action) in a calculation that leaves out rank 3 incantations |
| Blasphemer of Night | 6,934 against one target, 9,414 against two, 10,691 against three | marked 半覆盖 (满) (half coverage, full); DPM (damage per action) in a calculation that leaves out rank 3 incantations |
| Blasphemer of Night | 6,562 against one target, 8,910 against two, 10,118 against three | marked 半覆盖 (half coverage); DPM (damage per action) in a calculation that leaves out rank 3 incantations |
| Another Story | 7,463 against one target, 10,216 against two, 11,746 against three | marked (满) (full), which the narration calls full Amplification; DPM (damage per action) in a calculation that leaves out rank 3 incantations |
| Another Story | 6,633 against one target, 9,112 against two, 10,533 against three | no mark on the chart, which the narration calls Amplification 1; DPM (damage per action) in a calculation that leaves out rank 3 incantations |
| Yearning Desire | 6,726 against one target, 9,144 against two, 10,404 against three | marked 全覆盖 (满) (full coverage, full), which the narration calls full Amplification; DPM (damage per action) in a calculation that leaves out rank 3 incantations |
| Hopscotch | 6,901 against one target, 9,501 against two, 11,017 against three | marked 4层 (满) (4 stacks, full); DPM (damage per action) in a calculation that leaves out rank 3 incantations |
| Hopscotch | 6,570 against one target, 8,986 against two, 10,319 against three | marked 4层 (4 stacks); DPM (damage per action) in a calculation that leaves out rank 3 incantations |
| Hopscotch | 6,570 against one target, 8,986 against two, 10,319 against three | marked 2层 (满) (2 stacks, full); DPM (damage per action) in a calculation that leaves out rank 3 incantations |
| Hopscotch | 6,405 against one target, 8,729 against two, 9,970 against three | marked 2层 (2 stacks); DPM (damage per action) in a calculation that leaves out rank 3 incantations |
| His Bounden Duty | 6,471 against one target, 8,858 against two, 10,185 against three | DPM (damage per action) in a calculation that leaves out rank 3 incantations |

| Item | Gain ([春风满马](https://www.bilibili.com/video/BV1nF4m1F7pd/)) | Conditions |
| --- | --- | --- |
| Brave New World | 6,499 against one target, 8,956 against two, 10,311 against three | marked (满) (full); DPM (damage per action) in a calculation that leaves out rank 3 incantations |
| Brave New World | 6,237 against one target, 8,602 against two, 9,958 against three | DPM (damage per action) in a calculation that leaves out rank 3 incantations |
| Balance, Please | 6,022 against one target, 8,313 against two, 9,679 against three | DPM (damage per action) in a calculation that leaves out rank 3 incantations |
| Another Story | 8,262 against one target, 11,310 against two, 13,004 against three | marked 暖机完毕 (满) (warm-up complete, full); DPM (damage per action) in a calculation that leaves out rank 3 incantations |

|  | 春风满马 |
| --- | --- |
| Tip | With the ATK and DMG Bonus layout, bring a damage Psychube that raises DMG Bonus, Incantation Might or Ultimate Might. |
| Reason | At full Amplification her exclusive Another Story trails only full-coverage Blasphemer of Night, against one, two or three targets. |
| Reason | At Amplification 1 it is not far behind full-coverage Blasphemer of Night at Amplification 1, nor full-coverage Yearning Desire at full Amplification. |
| Reason | The DPM leaves out rank 3 incantations and estimates the warm-up of Another Story conservatively, so it should do better in real fights. |
| Tip | Her exclusive Another Story is the first choice. |
| Tip | After it come Blasphemer of Night and Yearning Desire at full Amplification. |
| Tip | Without any of those three, consider Hopscotch, His Bounden Duty and Brave New World. |

## Resonance

|  | [春风满马](https://www.bilibili.com/video/BV1nF4m1F7pd/) |
| --- | --- |
| Reason | With her good ATK, low Critical Technique and T-shaped main set, it is the layout recommended after every option was calculated. |
| Tip | Stack ATK and DMG Bonus in her Resonance; layouts are given for levels 9 and 10. |
| Tip | Use the Critical layout, given for level 10, only in the crit team. |

## Teams

|  | [春风满马](https://www.bilibili.com/video/BV1nF4m1F7pd/) |
| --- | --- |
| Tip | From Insight 3, Perusal narrows her teammates: the team needs two other Plant, Spirit or Intellect arcanists. |
| Tip | In a team of three she is the main damage dealer, the survival slot goes to 6 with That Inquisitive Dear, Sotheby, or Druvis III with Her Second Life, and the last slot to a Plant, Spirit or Intellect sub damage dealer. |
| Tip | Without the arcanists above, use lesser substitutes such as La Source as the healer or Twins Sleep as the sub damage dealer, or build your own team. |
| Tip | In theory any build that meets the Perusal condition can work, and with little survival pressure you can even drop the survival slot. |

### Marcus + 6 + Sotheby

|  | 春风满马 |
| --- | --- |
| Members | [Marcus](/arcanists/marcus/) + [6](/arcanists/6/) + [Sotheby](/arcanists/sotheby/) |
| Note | 6 ranks up her incantations, and Sotheby keeps the team alive and inflicts Poison. |
| Reason | 6 ranks up her incantations directly and steadily, which helps trigger Perusal. |
| Reason | Poison from Sotheby tops up the enemy's count of Neg Statuses, so Blasphemer of Night still adds its DMG boost when there would be fewer than two. |

### Marcus + An-an Lee + Sotheby

|  | 春风满马 |
| --- | --- |
| Members | [Marcus](/arcanists/marcus/) + [An-an Lee](/arcanists/an-an-lee/) + [Sotheby](/arcanists/sotheby/) |
| Note | An-an Lee passes her high-rank cards and adds DMG Bonus, and Sotheby keeps the team alive and inflicts Poison. |
| Reason | Without 6, Perusal triggers less steadily: An-an Lee can pass her high-rank cards by swapping cards only at certain moments. |
| Reason | An-an Lee brings the DMG Bonus she lacks. |

### Marcus + An-an Lee + Druvis III

|  | 春风满马 |
| --- | --- |
| Members | [Marcus](/arcanists/marcus/) + [An-an Lee](/arcanists/an-an-lee/) + [Druvis III](/arcanists/druvis-iii/) |
| Note | An-an Lee adds DMG Bonus and swaps cards, and Druvis III keeps the team alive. |
| Tip | This variant of the previous team is for when you lack Sotheby or do not bring Blasphemer of Night. |
| Reason | Druvis III sustains the team with Circle of Life and Her Second Life, and can Petrify minor enemies that hit hard. |
| Tip | Do not Petrify the enemy she has Annotated. |

| Arcanist | Psychube (春风满马) |
| --- | --- |
| Druvis III | Her Second Life |

### Marcus + Isolde + 6

|  | 春风满马 |
| --- | --- |
| Members | [Marcus](/arcanists/marcus/) + [Isolde](/arcanists/isolde/) + [6](/arcanists/6/) |
| Note | Isolde adds DMG Bonus and Burn, and 6 ranks up her incantations and supports survival. |
| Reason | She cannot use the Reality DEF reduction from Isolde, but needs the DMG Bonus from Power Burst and Rousing Morale, and Burn is another Neg Status to start Blasphemer of Night. |
| Reason | This pairing is unusual but works: the debuff cards of 6 trigger the passive of That Inquisitive Dear, and its small heals plus his survival buffs give the team some safety. |

| Arcanist | Psychube (春风满马) |
| --- | --- |
| 6 | That Inquisitive Dear |

### Marcus + any support + 6 + Sotheby

|  | 春风满马 |
| --- | --- |
| Members | [Marcus](/arcanists/marcus/) + [Pickles](/arcanists/pickles/) or [Shamane](/arcanists/shamane/) or [Sonetto](/arcanists/sonetto/) + [6](/arcanists/6/) + [Sotheby](/arcanists/sotheby/) |
| Note | The free slot takes a mainstream sub damage dealer such as Pickles, Shamane or Sonetto; 6 ranks up her incantations and Sotheby keeps the team alive. |
| Reason | 6 and Sotheby are taken so that one slot stays free. |
| Tip | If the free slot holds An-an Lee or another Plant, Spirit or Intellect arcanist, Sotheby can be swapped for another healer. |

### Rank-up team

|  | 春风满马 |
| --- | --- |
| Members | [Marcus](/arcanists/marcus/) + [A Knight](/arcanists/a-knight/) or [Isolde](/arcanists/isolde/) or [Twins Sleep](/arcanists/twins-sleep/) + [An-an Lee](/arcanists/an-an-lee/) + [Yenisei](/arcanists/yenisei/) |
| Note | The card labels the free slot any Spirit arcanist, while its side text and the narration say any Plant, Spirit or Intellect arcanist; An-an Lee and Yenisei both raise the rank of her cards. |
| Tip | Without 6, it is a fairly recommended team to try. |
| Reason | Adding Yenisei answers the unsteady card passing of An-an Lee: a second rank-up arcanist doubles the chance of card swaps. |
| Tip | Anyone fits the free slot as long as the Afflatus matches; A Knight, Isolde and Twins Sleep are worth considering. |

### Crit team

|  | 春风满马 |
| --- | --- |
| Members | [Marcus](/arcanists/marcus/) + [Isolde](/arcanists/isolde/) + [Tooth Fairy](/arcanists/tooth-fairy/) + [A Knight](/arcanists/a-knight/) or [6](/arcanists/6/) |
| Note | Marcus and A Knight share the damage; Isolde gives Reality DEF reduction, Critical DMG and DMG Bonus, and Tooth Fairy gives Critical Rate and Critical DMG. |
| Reason | Her Critical Technique is low and she has no crit self-buffs, so this team rests on her and A Knight as two damage dealers rather than on her alone. |
| Reason | A Knight uses all these buffs fully; she cannot use the Reality DEF reduction, badly needs the DMG Bonus, and can gain from the crit buffs. |
| Tip | A Knight can be replaced with 6 or another Plant, Spirit or Intellect arcanist, but a crit team with her as the only main damage dealer is then only an idea worth trying. |
| Reason | Her pool of teammates is too narrow and she lacks a fitting support for Mental damage, which is a real drawback. |

## Card play

|  | [春风满马](https://www.bilibili.com/video/BV1nF4m1F7pd/) |
| --- | --- |
| Reason | Thanks to the extra Moxie from Perusal, her cycle is one rank 1 incantation, two of rank 2 or higher and an Ultimate, instead of five incantations and an Ultimate. |
| Tip | With three of her cards at the start, play one rank 2 and one rank 1 in the first round and keep the other rank 1 to rank up; play the ranked-up card in the second round, cast her Ultimate in the third, and repeat. |
| Tip | At Portrait 0, play a rank 2 card when you have one instead of holding it for rank 3. |
| Reason | Holding cards does not pay off in Moxie, and the counter-intuitive play is tiring. |
| Tip | If you get two rank 1 cards by swapping cards or similar on the round you cast her Ultimate, the next round has the Eureka to rank both to 2; with the Precast card you can play three cards for full Moxie and cast her Ultimate every two rounds. |
| Tip | Try to play no more than one rank 1 incantation per cycle; if needed, hold it a round as with Regulus and play it once it ranks up. |
