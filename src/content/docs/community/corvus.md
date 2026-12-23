---
title: "Corvus guide"
description: "The strength and play of Corvus were evaluated by 春风满马 in version 3.1."
aliases:
  - "告死鳥攻略"
  - "コルヴス攻略"
  - "코르부스 공략"
  - "告死鸟攻略"
appliesTo: "Version 3.1, CN server; 1 guide by 春风满马 (Bilibili and YouTube, published 2025-10-09; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未來1999】超長線暖機換來的超高輸出上限？告死鳥0塑造評測丨機制詳解 優勢分析 配隊思路 心相選擇 共鳴擺放 (YouTube, 春风满马, 2025-10-10)"
    url: https://www.youtube.com/watch?v=LwSjXNtBB_A
  - title: "【重返未来1999】超长线暖机换来的超高输出上限？告死鸟0塑造评测丨机制详解 优势分析 配队思路 心相选择 共鸣摆放 (Bilibili, 春风满马, 2025-10-09)"
    url: https://www.bilibili.com/video/BV1szx6zuEJi/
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

|  | [春风满马](https://www.youtube.com/watch?v=LwSjXNtBB_A) |
| --- | --- |
| Tip | Corvus is a main damage dealer for Dynamo teams. |
| Reason | She has two strengths: she speeds up field charging into a steady 133 rhythm, and her single-target damage climbs as the fight goes on. |
| Reason | Her strengths complement rather than overlap those of Lucy with Euphoria, who is better against groups and warms up fast. |
| Reason | She is a single-target main damage dealer who needs a very long warm-up to reach a very high ceiling. |
| Reason | Against groups, Lucy with Euphoria comes out ahead of Corvus in most cases. |
| Reason | Against a single target, Lucy with Euphoria still deals more in the first Lv.3 (turns 3 to 4) through her Stronger effect after the Ultimate, but Corvus overtakes her from the second Lv.3 (turns 7 to 8) and pulls further ahead. |
| Reason | A full Dynamo team rarely lasts into a third Lv.3, so in a typical 10-turn fight Corvus stands in for Lucy with Euphoria against single targets. |
| Reason | Fully warmed up, she outdamages every other team. |

## Incantations and Insight

|  | [春风满马](https://www.youtube.com/watch?v=LwSjXNtBB_A) |
| --- | --- |
| Reason | Her Follow-up Attack Sew It All Up hits harder the higher the Pulsing Field level. |
| Tip | Keep Breaking Point on her target: without it, Sew It All Up loses a large share of its damage. |
| Reason | In real fights she gathers about 50 Electric Arc in 3 turns and nearly the full stack in 4. |
| Reason | Even if every field cycle yields the full 60 Electric Arc, filling 240 Flickering Arc takes four cycles, at least 15 turns. |
| Tip | Use Arc-Threaded Shot and her Ultimate mainly to stack Electric Arc for the follow-up: they do not get the full Might multipliers, so their own damage falls short. |

## Psychubes

|  | [春风满马](https://www.youtube.com/watch?v=LwSjXNtBB_A) |
| --- | --- |
| Tip | On the Hand of Time is her first choice. |
| Reason | Every effect of it applies to her, and its Critical DMG is a stat she needs. |
| Reason | Her exclusive Bitter March of the Living gives low stats and Ultimate Might, a multiplier already heavily diluted on her, even counting the extra Ultimate Might scaling of her follow-up. |
| Reason | Tested and calculated, she deals more damage with On the Hand of Time than with Bitter March of the Living. |
| Tip | Even without a levelled copy, exchange for On the Hand of Time in the shop rather than her exclusive, since it suits many arcanists. |
| Tip | Stray Off the Path, which gives Critical DMG and Incantation Might, is also worth considering. |
| Tip | Without those two, take A Tingle of a Thought or Outside the City, which gain bonuses from Channel or extra 1-target attacks, as a stopgap. |
| Tip | A levelled Psychube that gives Ultimate Might, such as Never-Ending Q&A, Rehearsal of Dreams, Balance, Please or Brave New World, also serves as a stopgap. |

## Resonance

|  | [春风满马](https://www.youtube.com/watch?v=LwSjXNtBB_A) |
| --- | --- |
| Reason | Her own buffs, her base stats and the buffs the other Dynamo arcanists give her set the order of her Resonance stats. |
| Tip | Build Resonance on ATK and DMG Bonus first, then on Critical Rate and Critical DMG. |
| Tip | For the Resonance Pattern, choose Elucidation, which adds the Ultimate Might she needs. |

## Teams

|  | [春风满马](https://www.youtube.com/watch?v=LwSjXNtBB_A) |
| --- | --- |
| Tip | Without Ulrich, use Melania with Euphoria or Flutterpage in his place. |
| Reason | Without Charon, charging the field to Lv.3 takes some effort. |

### 133 cycle team

|  | 春风满马 |
| --- | --- |
| Members | [Ezra](/arcanists/ezra/) + [Ulrich](/arcanists/ulrich/) + [Charon](/arcanists/charon/) + [Corvus](/arcanists/corvus/) |
| Note | Dynamo Ezra holds the survival slot, and all four members charge the field. |
| Reason | Corvus adds 20 automatic charge per turn, but the 133 cycle needs all four members to charge, which makes Dynamo Ezra the survival slot. |
| Reason | With the faster cycle, more turns deal damage and more Lv.3 effects land, and the shield gaps of Ezra shrink compared with the 1133 cycle. |
| Tip | Hold the Ultimate of Ulrich until Pulsing Field Lv.1: with his end-of-turn charge it pours in 35 Dynamo, and the Simplified Ritual from Charon makes it cost no AP. |
| Tip | After the previous Lv.3 ends, Corvus holds about 20 Dynamo and pours it in at the end of the turn without AP; watch the turns left on her Stitching. |
| Tip | Keep the Ultimate of Charon running without a break, for 20 Dynamo without AP. |
| Tip | Have Ezra play two cards for 20 more Dynamo, which brings the field to about 95 and straight to Lv.3. |
| Tip | Spend the remaining 2 AP on Moxie for Corvus, so that she casts two Ultimates in the two turns of Lv.3. |
| Reason | The 133 cycle costs something: Ulrich cannot cast his Ultimate during Lv.3, the buffs of Ezra cover poorly, and Corvus has less time to build Moxie. |
| Reason | This team builds Electric Arc and the DEF reduction slowly, so she tends to have under 50 Electric Arc when Lv.3 ends. |

### 1133 cycle team

|  | 春风满马 |
| --- | --- |
| Members | [Corvus](/arcanists/corvus/) + [Charon](/arcanists/charon/) + [Ulrich](/arcanists/ulrich/) + [Fatutu](/arcanists/fatutu/) or [Kiperina](/arcanists/kiperina/) or [Vila](/arcanists/vila/) |
| Note | Fatutu or Kiperina holds the survival slot in place of Ezra, with Vila with Euphoria as another option. |
| Reason | Fatutu and Kiperina give steady, high buffs and deal Mental damage often, so Corvus easily gathers 60 Electric Arc. |
| Reason | The 1133 cycle loosens the field cycle and lets Ulrich cast his Ultimate during Lv.3, so this team does no worse in real fights than the 133 team. |
| Reason | Without Fatutu or Kiperina, Vila with Euphoria fits the survival slot well, as she gives Corvus some Critical Rate and Critical DMG. |

## Card play

|  | [春风满马](https://www.youtube.com/watch?v=LwSjXNtBB_A) |
| --- | --- |
| Tip | Hit the enemy under Welding often with Mental attacks, so that she gains Electric Arc quickly. |
| Reason | Her Ultimate does not take up the Incantation Limit, and Lv.3 gives her extra Moxie, so she can cast two Ultimates in a row during the two Lv.3 turns. |
| Tip | First cast Rosy Cracks to mark an enemy with Welding. |
| Tip | Then stack Electric Arc and Breaking Point with both incantations while the field fills with Dynamo. |
| Tip | At Pulsing Field Lv.3, spend the extra Moxie on her Ultimate and let it and the end-of-turn follow-ups deal the burst. |
