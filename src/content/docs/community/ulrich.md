---
title: "Ulrich guide"
description: "The strength and play of Ulrich were evaluated by 春风满马 in version 2.8."
aliases:
  - "烏爾里希攻略"
  - "ウルリッヒ攻略"
  - "울리히 공략"
  - "乌尔里希攻略"
appliesTo: "Version 2.8, CN server; 1 guide by 春风满马 (Bilibili, published 2025-05-19; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未来1999】输出惊人的体系大拐！乌尔里希0塑造全面评测丨机制详解 技能解析 出牌思路 心相＆共鸣 (Bilibili, 春风满马, 2025-05-19)"
    url: https://www.bilibili.com/video/BV1yNE9zWEF4/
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

|  | [春风满马](https://www.bilibili.com/video/BV1yNE9zWEF4/) |
| --- | --- |
| Reason | Even outside the Dynamo system, Ulrich is a sub damage dealer for many teams, bringing both damage and buffs. |
| Tip | He is a sub damage dealer who combines strong buffs with high damage: in a Dynamo team he raises the team's damage, deals damage himself and supplies Dynamo. |
| Reason | His team buffs to damage and Ultimate Might, rising from 30% to 70%, plus the top-level field's 15% DMG Bonus and 60% Might, give a Dynamo team just the damage support it needs. |
| Reason | His only direct damage is Surge Spike and his Ultimate, and that is enough: Surge Spike is a steady AoE every round with no trigger condition. |
| Reason | He casts his Ultimate often because he gains extra Moxie each time the field reaches Lv.3, and Decryption Keys raise both multipliers further. |
| Reason | With only three members the Dynamo system is already strong: in single-target or multi-elite fights that hinder the follow-up attacks of Lucy, it compares with the Ultimate team with Recoleta. |
| Reason | In Lucidscape stages with many waves of small enemies, the Dynamo team stands in one tier with an Inspiration team at the same Portrait level. |
| Reason | Outside the Dynamo system, on his own, he is fair. |
| Reason | Even at a low field level with no teammate topping him up, he still gives part of his buffs, since his kit lacks little Dynamo or charging. |
| Reason | On his own his strength drops markedly, since the field rarely reaches Lv.3 and he casts his Ultimate less often, but his other mechanics are little affected. |
| Tip | While your roster is thin, he can stand in for a general buffer as a weaker substitute. |

## Incantations and Insight

|  | [春风满马](https://www.bilibili.com/video/BV1yNE9zWEF4/) |
| --- | --- |
| Reason | His Insight 1 passive, Amplified Surge, gives him 3 Moxie and 5 Decryption Keys in each analysis when the Pulsing Field reaches Lv.3, and lifts his Ultimate's multiplier with 10 Decryption Keys to 2600%. |
| Reason | His Insight 3 passive gives him, at round end, 5 Dynamo and one Decryption Key in each analysis for every Dynamo injection the team made that round. |
| Reason | The 20 Dynamo he gains on entering battle speeds up the field's start, and the Dynamo he gains and injects at every round end makes him less dependent on Dynamo teammates, giving him a slight base for joining other teams on his own. |
| Reason | The DMG Taken Reduction cut from Scanning Mode is useful in any team on its own. |

## Psychubes

|  | [春风满马](https://www.bilibili.com/video/BV1yNE9zWEF4/) |
| --- | --- |
| Tip | On the Hand of Time is the first choice and suits him very well. |
| Reason | His incantations and Ultimate all put him in a channelled analysis, so he keeps its Penetration Rate almost all the time, and his steady extra action each round triggers its passive to stack Critical DMG. |
| Tip | With a fully amplified Balance, Please, he can also wear it in fights without Afflatus advantage. |
| Reason | Its 24% DMG bonus and 18% Ultimate Might need no warm-up and are both good buffs. |
| Tip | Until you have either of them built, a Psychube with Critical DMG or Ultimate Might serves as a stand-in. |
| Tip | Once you have his exclusive Psychube A Tingle of a Thought, switch to it. |

## Resonance

|  | [春风满马](https://www.bilibili.com/video/BV1yNE9zWEF4/) |
| --- | --- |
| Reason | He carries part of the damage, gives many DMG multipliers himself and has high Critical Technique. |
| Tip | So stack Critical Rate and Critical DMG first in his Resonance. |
| Reason | All his damage benefits from Ultimate Might, but he already gives plenty of it, more so with Melania with Euphoria in the team. |
| Tip | If you do use a Resonance Pattern, choose Aspirational to add to the Critical DMG multiplier, which pays off more. |

## Teams

|  | [春风满马](https://www.bilibili.com/video/BV1yNE9zWEF4/) |
| --- | --- |
| Tip | Brown Noise buffs Ultimate Might, so on his own he fits best in a team whose main damage comes from Ultimates. |

### Dynamo team

|  | 春风满马 |
| --- | --- |
| Members | [Ezra](/arcanists/ezra/) + [Lucy](/arcanists/lucy/) + [Ulrich](/arcanists/ulrich/) + [Melania](/arcanists/melania/) |
| Note | Dynamo Ezra shields the team, Lucy with Euphoria and Ulrich are the two damage dealers, and Melania with Euphoria adds Ultimate Might and Passion Drain. |
| Tip | His Ultimate is in hand when the field reaches Lv.3; cast it in each of the first two rounds at Lv.3, for the most damage under the strongest buffs. |
| Tip | In the round the field reaches Lv.3, play the second incantation of Melania with Euphoria last, so that his Surge Spike gets Passion Drain and he can cast his Ultimate again the next round. |
| Reason | The rotation is simple and fairly fixed. |
| Tip | If Dynamo Ezra carries The Third Commitment, put him in the leftmost slot, or the field does not count as one he opened. |
| Reason | Lucy with Euphoria holds the advantage against every Afflatus, which serves her well again in Depths of Myth, where Afflatus advantage counts. |
| Reason | He shares the damage load while adding some damage buffs. |
| Reason | Dynamo Ezra keeps the team alive with large shields and uses the card plays that Ulrich leaves to speed up Dynamo injection. |
| Reason | Melania with Euphoria, the fourth member, brings high Ultimate Might and Passion Drain, which suits a team that bursts in set rounds. |

### Extra-action team with Flutterpage

|  | 春风满马 |
| --- | --- |
| Members | [Lucy](/arcanists/lucy/) + [Ulrich](/arcanists/ulrich/) + [Flutterpage](/arcanists/flutterpage/) + [Medicine Pocket](/arcanists/medicine-pocket/) or [Fatutu](/arcanists/fatutu/) or [Ms. NewBabel](/arcanists/ms-newbabel/) |
| Note | Lucy with Euphoria, Ulrich and Flutterpage lean on extra actions for damage, and the fourth slot is a survival arcanist with extra actions: Medicine Pocket with Euphoria, Fatutu or Ms. NewBabel with Euphoria. |
| Tip | Try this team if you lack Dynamo Ezra or have not built him yet. |
| Tip | Aim to have Flutterpage in Adieu, Mother Earth as round 3 begins, which mostly needs follow-up attacks from Lucy in the first two rounds. |
| Reason | So this team depends on the stage. |
| Tip | For the survival slot, prefer arcanists with extra actions, such as Medicine Pocket with Euphoria, Fatutu or Ms. NewBabel with Euphoria, to gain more Gust. |

### Ultimate damage-dealer team

|  | 春风满马 |
| --- | --- |
| Members | [Hissabeth](/arcanists/hissabeth/) or [Recoleta](/arcanists/recoleta/) or [Noire](/arcanists/noire/) + [Ulrich](/arcanists/ulrich/) + [Melania](/arcanists/melania/) or [Argus](/arcanists/argus/) or [Lopera](/arcanists/lopera/) + [Kakania](/arcanists/kakania/) |
| Note | An Ultimate main damage dealer is buffed by Ulrich and by a general or Ultimate buffer such as Melania with Euphoria, with a survival arcanist such as Kakania. |
| Tip | Use this team as a stopgap while your roster is incomplete and you have no other Dynamo arcanists. |
| Reason | Here he works as a buffer for damage and Ultimate Might, which is why the main damage dealer should be an Ultimate one. |
| Tip | The survival slot has no special requirement beyond keeping the team from being wiped out suddenly. |

## Card play

|  | [春风满马](https://www.bilibili.com/video/BV1yNE9zWEF4/) |
| --- | --- |
| Tip | If he has no analysis up when the field reaches Lv.3, cast his incantations while Lv.3 lasts; each analysis still gains 5 Decryption Keys. |
| Tip | So have the team inject Dynamo as many times as possible each round, which first needs him and his teammates to gain plenty of Dynamo. |
| Reason | Combining active ways to speed up the field with passive charging gives his card play a lot of freedom. |
| Tip | In round 1, play both incantations so that Structure Analysis and Frequency Analysis are both up, each for 3 rounds. |
| Tip | After that, renew the analyses every three rounds. |
| Tip | Otherwise, charge Dynamo into the Pulsing Field as fast as the situation allows, to reach Lv.3 and let him cast his Ultimate. |
