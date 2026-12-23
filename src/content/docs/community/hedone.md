---
title: "Hedone guide"
description: "The strength and play of Hedone were evaluated by 春风满马 in version 3.9."
aliases:
  - "赫多涅攻略"
  - "ヘドネ攻略"
  - "헤도네 공략"
appliesTo: "Version 3.9, CN server; 1 guide by 春风满马 (Bilibili and YouTube, published 2026-08-13; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未來1999】無愧領袖之名！術具隊已然登頂！赫多涅0塑造評測 | 技能講解 心相共鳴 配隊推薦 實戰手法 (YouTube, 春风满马, 2026-08-14)"
    url: https://www.youtube.com/watch?v=c-VXLiZrp0c
  - title: "【重返未来1999】无愧领袖之名！术具队已然登顶！赫多涅0塑造评测 | 技能讲解 心相共鸣 配队推荐 实战手法 (Bilibili, 春风满马, 2026-08-13)"
    url: https://www.bilibili.com/video/BV1Tign6vEXN/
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

|  | [春风满马](https://www.youtube.com/watch?v=c-VXLiZrp0c) |
| --- | --- |
| Tip | Hedone is a support built only for Conduit teams, and her skills fit together well. |
| Reason | Her Energy cycle beats that of Rhiannon, and she fixes the problem of low-value Energy cards stuck in the hand of Conduit teams. |
| Reason | Her main gain for Conduit teams is a higher ceiling on the Energy they can gather, most of it from Flame Undying. |
| Reason | The Twins have enough Critical stats and ATK and lack only DMG Bonus, which is what she brings. |
| Reason | She covers the weak points of The Twins and of Conduit teams, and frees the large incantation damage of The Twins. |
| Reason | With the hand mechanics of The Twins and hers, Conduit teams, once closed to outsiders, can bring in help from outside the Conduit roster when needed. |

## Incantations and Insight

|  | [春风满马](https://www.youtube.com/watch?v=c-VXLiZrp0c) |
| --- | --- |
| Reason | Flame Undying takes in leftover 1-point Energy cards at the end of the round and uses neither a hand slot nor AP, so it adds Energy on top of what the team had. |
| Reason | The 2 Mineral Energy that Forged in Glory makes under Blazing Glory are key: they raise the Mineral Energy The Twins spend in the round, and with it the multiplier of their Mineral incantation. |
| Reason | With those 2 Energy, the team supplies only 10 for the 12-Energy Ultimate of The Twins, so they need two 2-point cards of their own instead of four. |
| Reason | To bring the DMG Bonus of Blazing Glory to its 65% cap she needs 55% more Conduit Might, which the 40% from Insight 3 of Coppélia and the 16% of The Silent Anthem just cover. |
| Reason | At Full Draw costs 2 Energy and its Seared adds only 8% to Conduit hits, but her Ultimate switches to it and Conduit Calibration II cuts its cost, so it comes free. |
| Reason | She casts her Ultimate every 3 rounds with ease: the 75 Harmonization from Insight 3 starts her off, then one free At Full Draw and two Forged in Glory give 60 per 3 rounds, and the Energy the team spends gives the other 40. |

## Psychubes

|  | [春风满马](https://www.youtube.com/watch?v=c-VXLiZrp0c) |
| --- | --- |
| Tip | Her exclusive Arrow of Verdict is one of several good choices. |
| Reason | Its main gain is 24% Critical DMG for the team, and it fills easily: the wearer needs only a Force Field, and the team enough attacks. |
| Reason | So it also suits other supports with a Force Field, such as Flutterpage, Cheng Heguang and Mercuria. |
| Tip | Faded Epitaphs is another choice: the Conduit team is nearly all Mineral, so its 16% DMG team buff applies in full. |
| Reason | For The Twins, whose DMG Bonus stays well short of their Critical stats even with her, 16% DMG is worth as much as the 24% Critical DMG of her exclusive, or more. |
| Reason | Her own damage loss does not matter: much of it is the Genesis DMG of her Ultimate, which depends on what the team's damage records, not on her stats. |
| Tip | The Silent Anthem, the exclusive of Coppélia, is a third strong choice for its 16% Conduit Might; give it to her when Coppélia is not in the team. |

## Resonance

|  | [春风满马](https://www.youtube.com/watch?v=c-VXLiZrp0c) |
| --- | --- |
| Tip | Build her Resonance either on damage stats, to get the most from her direct damage, or purely on survival. |
| Reason | Her direct damage is small next to the Genesis DMG of her Ultimate, which hardly depends on her stats, so survival Resonance suits high-pressure content. |
| Tip | The Resonance Pattern can be left off when materials are short; otherwise choose Genuinity for a damage build and Equanimity for a survival build. |

## Teams

### new-generation Conduit team

|  | [春风满马](https://www.youtube.com/watch?v=c-VXLiZrp0c) |
| --- | --- |
| Members | [Hedone](/arcanists/hedone/) + [Coppélia](/arcanists/coppelia/) or [Rhiannon](/arcanists/rhiannon/) + [The Twins](/arcanists/the-twins/) + [Everecho](/arcanists/everecho/) |
| Note | The Twins deal the damage, Hedone feeds them Energy and DMG Bonus, Coppélia and Everecho add buffs and Energy cards, and Rhiannon, in place of Coppélia, brings buffs, card-draw conditions and an extra turn. |
| Reason | Spending 40 Energy in 3 rounds sounds like a lot, but with her Energy The Twins manage it and more, so her Harmonization overflows. |
| Reason | With her, The Twins reach their 12-Energy Ultimate more easily and can finally let their Mineral attacks loose. |
| Reason | A round of Mineral attacks by The Twins goes from a total multiplier of about 9,400% to 20,000% with her. |
| Tip | Coppélia is somewhat better when The Twins have no Afflatus advantage, and Rhiannon is somewhat better when they do. |
| Reason | Without Coppélia she gets only about half of the DMG Bonus of Blazing Glory, but the DMG Bonus buffs of Rhiannon make up for it, on top of her other buffs, card-draw conditions and extra turn. |
| Reason | So even without Afflatus advantage, Coppélia does not pull clearly ahead of Rhiannon. |
| Tip | Since Coppélia comes close to Rhiannon, keep Rhiannon free for other teams and choose by what each stage needs. |
| Tip | Where Everecho goes down too easily under heavy pressure, replace her with a shield support such as J with Euphoria. |
| Reason | That swap works because the AP +1 and Incantation Draw Limit +2 of The Twins ease the team's card-draw pressure, and Hedone now adds a better Energy supply on top. |
| Tip | Swapping out Coppélia as well is not really recommended: to play comfortably, keep at least 3 Conduit arcanists, since with 2 the team has fewer Energy cards and draws them less often. |
| Reason | On auto, the team reaches 70% or more of its manual performance. |
| Reason | Auto handles her well: it uses Flame Undying when her Ultimate can make a new one, and otherwise casts Forged in Glory rather than At Full Draw. |
| Reason | The one flaw of auto: when enemies are weak only to Star, it switches to the Star incantations of The Twins whatever the hand holds. |
| Tip | Cast the Ultimate of The Twins with exactly 12 Energy and no more, to waste none. |
| Tip | Save Flame Undying and high-value Energy cards for the Mineral incantations of The Twins, and look for a round to spend them in one burst. |
| Tip | Ignore the Star incantations of The Twins; play only their Mineral incantations and Ultimate. |
| Tip | Cast the Ultimates of Coppélia and The Twins in different rounds for the most damage; with her this pays off even more, since the Energy Coppélia uses comes back through a stronger damage cycle. |
| Tip | Whether the Mineral incantation of The Twins goes before or after the Ultimate of Coppélia depends on the Energy supplied that round: after it, their first attack costs 2 instead of 3, but Energy goes to Coppélia first. |
| Reason | Energy should reach The Twins first because they deal more damage per Energy, though getting this order right takes heavy calculation in the moment. |
| Tip | When a round has more Energy than the suggested supply, try to reach enough for one more attack. |
| Tip | For The Twins in this team without Coppélia, the best Resonance Pattern becomes Genuinity, which raises Incantation Might, in place of Elucidation. |
| Reason | Their damage does not lean heavily enough toward incantations over the Ultimate, so players who already unlocked Elucidation can keep it rather than spend more. |
| Tip | Play the incantations of Everecho first in each round; they need no special timing. |
| Tip | Use up Star Energy in the rounds when The Twins cast their Ultimate, as far as possible. |

## Card play

|  | [春风满马](https://www.youtube.com/watch?v=c-VXLiZrp0c) |
| --- | --- |
| Tip | Count Flame Undying as a 4-Energy resource: there is almost always a 1-point card left for it to smelt, so it rarely reaches 5. |
| Tip | Do not hold back small Energy cards to keep big ones from being smelted: smelting comes after the end-of-round refill, which brings new 1-point cards. |
| Reason | The hand slots that smelting frees are filled at the start of the next round, so it costs almost nothing in card flow. |
| Tip | When racing to land damage within a round in real fights and another arcanist casts an Ultimate in the same round as her, put hers after it: Absolute Prowess counts the three rounds before plus the damage dealt earlier in the current round. |
