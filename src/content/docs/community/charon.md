---
title: "Charon guide"
description: "The strength and play of Charon were evaluated by 春风满马 in version 3.0."
aliases:
  - "卡戎攻略"
  - "カローン攻略"
  - "카론 공략"
appliesTo: "Version 3.0, CN server; 1 guide by 春风满马 (Bilibili and YouTube, published 2025-07-17; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未來1999】超級快充上線！電能專輔降臨！卡戎0塑造全面評測丨機制詳解 體系分析 配隊思路 心相選擇 共鳴擺放 (YouTube, 春风满马, 2025-07-18)"
    url: https://www.youtube.com/watch?v=NhZJ3YVnBA0
  - title: "【重返未来1999】超级快充上线！电能专辅降临！卡戎0塑造全面评测丨机制详解 体系分析 配队思路 心相选择 共鸣摆放 (Bilibili, 春风满马, 2025-07-17)"
    url: https://www.bilibili.com/video/BV15AgcziEnV/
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

|  | [春风满马](https://www.youtube.com/watch?v=NhZJ3YVnBA0) |
| --- | --- |
| Tip | Charon supports Dynamo teams: with him the Pulsing Field reaches Lv.3 far more easily and stays there for more of the fight. |
| Reason | He also does solid damage with no input from the player. |
| Reason | His kit covers Critical Rate, Critical DMG and damage buffs, turns excess Critical Rate into Critical DMG, frees Ultimates from AP cost, and executes for up to 99,999. |
| Reason | He gets going fast from the first round and refills his own Moxie quickly, so a few card plays keep his buffs at full strength. |
| Reason | As a general buffer he struggles to find a place: a ceiling of 50% Critical Rate, 40% Critical DMG and 30% more damage is unremarkable beside veterans such as Mercuria. |
| Reason | Over half his Shock Wave comes from Dynamo overflowing at Lv.3, which he cannot reach alone, so outside Dynamo teams he runs short of it and weakens sharply. |
| Reason | He is a dedicated support for Dynamo teams whose job is to raise their ceiling. |
| Reason | He clearly strengthens Dynamo teams, but does not seem to transform them or make them the strongest team. |

## Incantations and Insight

|  | [春风满马](https://www.youtube.com/watch?v=NhZJ3YVnBA0) |
| --- | --- |
| Reason | Amplified Surge at Insight 1 is a highlight: Lv.1 skips Lv.2 to reach Lv.3, the Dynamo needed drops from 120 to 90, and warm-up can be a whole round shorter. |
| Reason | With Lv.3 arriving sooner, the Amplified Surge of Lucy with Euphoria and of Ulrich takes effect sooner too. |
| Reason | Under a Lv.3 field he gains 50% Penetration Rate for more damage, and he and the ally just in front of him each get one Ultimate that costs no AP. |
| Reason | Insight 3 starts him with 20 Dynamo; add the charging of Ulrich and Lucy with Euphoria and the team reaches Lv.3 comfortably in round 3. |
| Tip | Have 100 or more Shock Wave stored when the follow-up attack of his Ultimate hits: it converts to the full 20 Dynamo, his top charging rate. |
| Tip | Recasting his Ultimate mid-channel resets the end-of-round Shock Wave cost to 0. |
| Reason | At a full 10 Consternation, Day of Remorse is a strong AoE: a 650% multiplier, with Ultimate Might counted at 1.6 times. |
| Reason | Peaceful Soul from his Advice from the Dead is a well-valued Critical buff: 30% Critical Rate rising to 50% with Consternation, and 80% of overflowing Critical Rate turned into Critical DMG at 4 stacks or more. |
| Reason | Fear of Death, from his From the Void and Insight 3, cuts enemy Critical DEF by 20% and up to 40%, and adds a 30% damage debuff at 4 Consternation stacks; together with Peaceful Soul it covers the Critical multipliers of Dynamo teams well. |

## Psychubes

|  | [春风满马](https://www.youtube.com/watch?v=NhZJ3YVnBA0) |
| --- | --- |
| Reason | Pick his Psychube for support value: his own damage is a minor part of the team's. |
| Tip | First choice: his exclusive Buds Yet to Bloom. |
| Reason | It too buffs the team: once stacked in 3 rounds, it gives the team 24% Critical DMG and him 16% Critical Rate and 16% more damage, which also lifts his automatic damage. |
| Tip | Other options are high-ATK Psychubes such as Transcendent Love or Long Night Talk: more ATK means a higher execute line. |
| Reason | The Third Commitment does not suit him: it needs the wearer to deploy the array, and with several Dynamo arcanists in the team the Pulsing Field counts as the frontmost one's, so he would have to stand first, while Simplified Ritual needs him right behind an ally. |

## Resonance

|  | [春风满马](https://www.youtube.com/watch?v=NhZJ3YVnBA0) |
| --- | --- |
| Reason | His execute line scales with ATK, which makes ATK his most important stat. |
| Tip | Build the Resonance for maximum ATK. |
| Tip | As a support he gets little from a Resonance Pattern; if you want one anyway, Hyper pushes the execute line of Fear of Death higher. |

## Teams

### Dynamo team

|  | [春风满马](https://www.youtube.com/watch?v=NhZJ3YVnBA0) |
| --- | --- |
| Members | [Kiperina](/arcanists/kiperina/) or [Ezra](/arcanists/ezra/) + [Ulrich](/arcanists/ulrich/) + [Charon](/arcanists/charon/) + [Lucy](/arcanists/lucy/) |
| Note | Kiperina or Dynamo Ezra keeps the team alive, Ulrich and Charon charge the Pulsing Field, Charon adds the Critical buffs, and Lucy with Euphoria charges too and deals the damage. |
| Reason | Without Charon the field levels by round run 1, 2, 2, 3, 3; with him Lv.3 coverage rises from 40% to 50%. |
| Reason | Skipping Lv.2 keeps the first two rounds at Lv.1, longer than before; Dynamo Ezra loses most, since he ripens mushrooms and stacks shields only from Lv.2, so early on he cannot protect the team. |
| Tip | In short, high-pressure fights put Kiperina in the survival slot: her automatic shields every round cover the team from start to finish. |
| Reason | Charon, Ulrich and Lucy with Euphoria already fill the 90 Dynamo for Lv.3 within two rounds, so the charging of Ezra gains no round in most cases, unless Harbinger of the New Era is with the team in Depths of Myth. |
| Tip | For long stages, or in Depths of Myth where Harbinger of the New Era helps charge, take Dynamo Ezra instead: with his steady 10 Dynamo per card, the two fill 90 in a single round as early as the first or second upgrade, the fastest cycle. |
| Tip | Every 3 rounds is the most economical rhythm for the Ultimate of Charon: the channel never lapses, the AP spent is minimal, and he still gets 20 or more Dynamo a round. |
| Tip | Against crowds of minor enemies, stretching it to every 4 rounds still leaves enough Shock Wave. |
| Tip | Bring the Tuning Unfinished Tune with this team. |
| Tip | Cast the Ultimate of Charon the round before the field reaches Lv.3, and play his Advice from the Dead the round before that. |
| Tip | The round before the field reaches Lv.3, refresh two cards of Lucy with the 司辰技能 and move them to merge into her Electric Surge. |
| Tip | Once the field is at Lv.3, cast the Ultimates of Lucy and Ulrich, then play as many cards of Lucy as possible for damage. |
| Tip | Each time a Lv.3 field ends, start the same cycle again from the beginning. |

## Card play

|  | [春风满马](https://www.youtube.com/watch?v=NhZJ3YVnBA0) |
| --- | --- |
| Tip | On bosses with several shared HP bars, such as in Mane's Bulletin at 100,000 a bar, bring the current bar to between 10,000 and 20,000 to land the 99,999 execute, which Genesis DMG bonuses and reductions do not touch. |
