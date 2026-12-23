---
title: "Flutterpage guide"
description: "The strength and play of Flutterpage were evaluated by 春风满马 in version 2.3."
aliases:
  - "紙信圈兒攻略"
  - "パタパタペーパー攻略"
  - "플러터 페이지 공략"
  - "纸信圈儿攻略"
appliesTo: "Version 2.3, CN server; 1 guide by 春风满马 (Bilibili, published 2024-11-21; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未来1999】追击大核，乘风起飞！纸信圈儿0塑造全面评测丨机制解析 出牌思路 体系讲解 配队用法 心相＆共鸣 (Bilibili, 春风满马, 2024-11-21)"
    url: https://www.bilibili.com/video/BV1gkUUYJEuY/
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

|  | [春风满马](https://www.bilibili.com/video/BV1gkUUYJEuY/) |
| --- | --- |
| Tip | Flutterpage deals Reality DMG and is three things at once: a new damage-boosting core for extra-action teams, a support that cycles on her own and suits auto play, and a rare buffer who supplies AP. |
| Reason | With her, extra-action teams finally come together, though drawing her full benefit takes effort. |
| Reason | Her added damage counts as part of the action that triggers it yet lands as a separate hit, which helps against enemies that take only 1 damage per hit; with 37 also on the field, one attack card deals 3 to them. |
| Reason | Extra-action arcanists whose Critical Rate and Critical DMG are already high, such as 37, Jiu Niangzi and Anjo Nala, see those crit stats turned into a DMG increase under Adieu, Mother Earth that can pass 100%; the limit is that it applies to extra actions only. |
| Reason | Her strength and her limit are one thing: nearly all her buffing goes to extra attacks, so with generous numbers and a smoothly working kit she excels in any extra-action team, yet main damage dealers who rely on other attacks gain nothing from her. |
| Reason | She still has some general use: when a team needs help breaking down “木桩”, she is the right pick. |

## Incantations and Insight

|  | [春风满马](https://www.bilibili.com/video/BV1gkUUYJEuY/) |
| --- | --- |
| Tip | Give damage buffs to her: all added damage is calculated from her stats, so a buff on her lifts every ally's added damage, while buffs on teammates leave it unchanged. |
| Reason | Paper Parade adds only a little per hit; its strength is reach, since any ally's attack triggers it, and the small amounts pile up into sizeable damage. |
| Reason | There is seldom reason to spend an action on Knock, Knock alone; it is an ordinary skill that trades one card for 3 Gust. |
| Reason | The highlight of Cotton Kite is Continuous Action I: the extra AP the team gets next round is not limited to her and any teammate may spend it. |
| Reason | Cotton Kite costs the AP it returns, so it buys the main damage dealer no extra card play; its value is that it comes free, with damage, Moxie, faster card cycling and Gust on top. |
| Reason | Regards from the Sky deals little damage and cannot carry a team, but it is cast as her extra action, so it gets the doubled added damage and the extra-action boost, adds Gust, and uses none of the team's AP. |
| Reason | Because the draw comes after the conversion, her emptied hand is refilled in the same round, so her cards turn over very fast. |
| Reason | The 3 Moxie at the end of her channel depends on the Force Field she holds then: with Adieu, Mother Earth she goes straight into her next Ultimate. |
| Reason | Insight 3 gives her 2 Moxie at the start of battle, so her Ultimate comes early. |

## Psychubes

|  | [春风满马](https://www.bilibili.com/video/BV1gkUUYJEuY/) |
| --- | --- |
| Reason | Her damage lies mostly in the added damage, while her own extra damage part is unstable and has low multipliers. |
| Tip | So pick Psychubes with easy triggers that cover all her damage, preferably with Incantation Might, DMG Bonus, Critical Rate or Critical DMG. |
| Tip | First choice: her signature Psychube, On the Hand of Time. |
| Tip | When teammates supply Neg Status, Blasphemer of Night or a fully amplified Yearning Desire also works. |
| Tip | Her Psychube chart ranks On the Hand of Time first, Blasphemer of Night and Yearning Desire as second choices, and For Rehabilitation and Brave New World as substitutes. |
| Tip | Below those, the narration names For Rehabilitation at high Amplification and His Bounden Duty at Amplification 1. |
| Reason | Over a four-round cycle (three channel rounds and one round of active incantations), On the Hand of Time does best of all damage Psychubes and gives her at least 60% Critical DMG. |
| Reason | The hard part of Blasphemer of Night is triggering it and keeping it up; as long as its coverage stays high, its DMG increase is excellent. |
| Tip | The simplest way to keep Blasphemer of Night's coverage is to field Anjo Nala: both her incantation and her Ultimate apply Neg Status (Titillated is one), which is usually enough. |
| Tip | In the roguelike mode the bar for triggering Blasphemer of Night drops further: use Artefacts that put debuffs such as Burn or Poison on enemies. |
| Reason | For Rehabilitation warms up very slowly: its stacks need single-target incantations in the round she casts her Ultimate, when she can add at most one Cotton Kite; overall it does fairly well, the more so at high Amplification. |
| Tip | For Rehabilitation is not especially recommended; it serves as a stopgap while you lack On the Hand of Time or cannot build it yet. |
| Tip | If you own none of those, His Bounden Duty or a fully amplified Yearning Desire can be considered. |

## Resonance

|  | [春风满马](https://www.bilibili.com/video/BV1gkUUYJEuY/) |
| --- | --- |
| Reason | On the Hand of Time brings a lot of Critical DMG and her own crit stats are fairly good, so her Resonance should make use of them. |
| Tip | Use HP or DEF modules only to fill gaps; the core of her Resonance should be Critical modules. |
| Reason | Part of her job is dealing damage through the added damage, which a Resonance Pattern raises directly, so unlike earlier sub damage dealers she is worth considering one for. |
| Tip | Two Resonance Patterns to choose from by taste and the fight: Genuinity leans to damage, Hyperphrenia raises everything. |

## Teams

|  | [春风满马](https://www.bilibili.com/video/BV1gkUUYJEuY/) |
| --- | --- |
| Tip | Arcanists who can add those 1 to 2 extra actions a round: buffers Lopera and Argus; damage dealers Anjo Nala, Lucy, J, 37 and Lilya with Euphoria; and Ms. NewBabel with Euphoria for survival. |
| Reason | How much of her boost an arcanist can use follows the share of their damage from extra actions (Portrait 0, no other buffer): Lilya with Euphoria 17%, Argus 31%, 37 39.5%, Jiu Niangzi 37.5% to 41.3%, J 73.8% to 77.4% (enemies acting three times a round), Anjo Nala 88.9% to 89.7%. |
| Reason | The shares are only a reference and shift with the team; by the table, Anjo Nala, J, 37 and Jiu Niangzi make the fullest use of her boost. |
| Tip | To raise his extra-action share, J needs Ms. NewBabel with Euphoria to keep his shield up. |
| Tip | Jiu Niangzi has two ways to add Liquor and so raise her extra-action share: her own second incantation, or teammates who apply many buffs. |
| Reason | The table understates 37: with more extra-action arcanists out she now fits one or two big extra attacks into most rounds with ease and can play fewer cards herself, so her real share is much higher. |
| Reason | J, Anjo Nala and Jiu Niangzi are among the few who reach four extra attacks a round, which spends, 2 at a time for doubled added damage, all 8 Eureka (her cap with Insight 3) that she refills each round while channeling; so besides the share, the number of extra actions a round matters. |
| Tip | Build her team from her, an extra-action damage dealer, a DMG Bonus buffer and a healer or survival arcanist; since she takes very few card plays, pick teammates who gain more from every card they get. |
| Tip | Other arcanists whose damage comes chiefly from extra actions, such as Semmelweis and Isolde, are also candidates for her team. |
| Tip | In high-pressure fights a survival arcanist such as Kakania or Vila can replace the DMG buffer of the teams above, because she only raises damage and does nothing for the team's survival. |

### J team

|  | 春风满马 |
| --- | --- |
| Members | [Flutterpage](/arcanists/flutterpage/) + [J](/arcanists/j/) + [Ms. NewBabel](/arcanists/ms-newbabel/) + [Mercuria](/arcanists/mercuria/) or [37](/arcanists/37/) |
| Note | Every riposte of J is an extra attack that takes her full boost, Ms. NewBabel with Euphoria adds Gust through her automatic shields, and Mercuria or 37 is the fourth member. |
| Reason | In this team, 25 Gust in three rounds comes very easily. |
| Tip | As a team of four, add a support or sub damage dealer; Mercuria fits well, since the five actions a round from Flutterpage and the rank-1 cards Ms. NewBabel plays when re-shielding get her to 16 Cosmic Energy easily. |
| Tip | 37 also works as fourth member, taking the full boost and easily landing two big extra attacks a round. |

### Anjo Nala team

|  | 春风满马 |
| --- | --- |
| Members | [Flutterpage](/arcanists/flutterpage/) + [Anjo Nala](/arcanists/anjo-nala/) + [Lopera](/arcanists/lopera/) + [Lilya](/arcanists/lilya/) or [Mercuria](/arcanists/mercuria/) or [Jiu Niangzi](/arcanists/jiu-niangzi/) or [37](/arcanists/37/) |
| Note | Anjo Nala deals most of her damage through extra actions; Lopera is the survival member for long fights; the bound ally is Lilya with Euphoria, Jiu Niangzi or 37 against groups, or Mercuria against single targets. |
| Reason | Even the chained Ultimates of Anjo Nala and her bound ally count as extra actions, which makes her one of those who gain most from Flutterpage. |
| Tip | Flutterpage is likely not the best bound ally: Anjo Nala needs one who plays many cards, and Flutterpage's hand is often emptied automatically. |
| Tip | Whether to bring a healer depends on fight length: a short three-member fight can skip one, but a long four-member fight should have a survival arcanist, such as Lopera. |
| Reason | Lopera adds the Critical Rate and Critical DMG the team lacks and takes few card plays, leaving them to Anjo Nala and her bound ally; with Anjo Nala's control easing the pressure, Lopera's modest automatic single-target healing is just enough. |

### Jiu Niangzi team

|  | 春风满马 |
| --- | --- |
| Members | [Jiu Niangzi](/arcanists/jiu-niangzi/) + [Flutterpage](/arcanists/flutterpage/) + [Argus](/arcanists/argus/) or [Mercuria](/arcanists/mercuria/) |
| Note | Jiu Niangzi deals the damage with up to three extra actions a round, and Argus or Mercuria adds a further DMG increase. |
| Reason | Flutterpage answers Jiu Niangzi's need for Liquor with three kinds of buff from one arcanist: Gust and Continuous Action are Pos Status, and her Ultimate is a Channel. |
| Reason | Against single bosses, Jiu Niangzi and Flutterpage with one DMG-increase buffer perform outstandingly. |

### Lucy team

|  | 春风满马 |
| --- | --- |
| Members | [Flutterpage](/arcanists/flutterpage/) + [Lucy](/arcanists/lucy/) + [Mercuria](/arcanists/mercuria/) + [Lopera](/arcanists/lopera/) or [Vila](/arcanists/vila/) |
| Note | A team for groups: the endless follow-ups of Lucy take much of Flutterpage's boost, and Lopera or Vila takes the last slot. |
| Reason | When Flutterpage's Ultimate refills her Eureka, it also charges Lucy, so Lucy evolves her skills quickly. |

### Windsong team

|  | 春风满马 |
| --- | --- |
| Members | [Windsong](/arcanists/windsong/) + [Flutterpage](/arcanists/flutterpage/) + [Vila](/arcanists/vila/) + [Mercuria](/arcanists/mercuria/) or [Lopera](/arcanists/lopera/) or [Kakania](/arcanists/kakania/) |
| Note | Every skill Windsong casts on her own after her Ultimate counts as an extra action, and her high Critical Rate and Critical DMG from Measure turn into a large boost under Adieu, Mother Earth. |
| Tip | The key is for Windsong to hold Adieu, Mother Earth in the round she casts her Ultimate: fairly easy on a three-round cycle, very hard when she hoards cards, which needs thorough preparation before she starts hoarding. |
| Reason | Stacking 25 Gust is hard work, but the boost repays it; the team suits players who chase high scores. |

## Card play

|  | [春风满马](https://www.bilibili.com/video/BV1gkUUYJEuY/) |
| --- | --- |
| Tip | From Wave of Sheets on, her Gust count sets the size of the boost, so stacking Gust high is the first task of her team. |
| Tip | Gust from the last three rounds all counts, so 8 actions in each of three straight rounds are enough to reach 25 Gust and Adieu, Mother Earth. |
| Tip | Keep her channeling her Ultimate for as much of the fight as you can: she then runs on her own, dealing damage and stacking Gust at almost no AP cost and leaving card slots to teammates. |
| Tip | Using her well comes down to a threshold: about 8 to 9 Gust a round, 25 over three rounds, so that she stands in Adieu, Mother Earth every round. |
| Tip | In a team of four that plays its usual four cards a round (4 Gust), plus the extra card from one Cotton Kite and the Regards from the Sky at round end and, on average, at round start, she makes about 7 Gust a round herself during her Ultimate; teammates then need only 1 to 2 extra actions a round to keep Adieu, Mother Earth throughout. |
| Tip | Her team suits the Tuning First Melody: after the redraw there is always a Cotton Kite to play and always a card of hers for her Ultimate to convert for free. |
| Tip | As a general plan to adjust to the actual fight: over a full Ultimate cycle, play Cotton Kite every round and keep Knock, Knock in hand through the three channel rounds. |
| Tip | In the same general plan, adjusted to the fight: in the round after the channel ends, play Knock, Knock together with Cotton Kite to reach 5 Moxie, then start the next Ultimate the following round. |
| Tip | Cotton Kite is still worth playing during her channel: only the Moxie is lost, and the extra AP next round remains. |
