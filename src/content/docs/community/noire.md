---
title: "Noire guide"
description: "The strength and play of Noire were evaluated by 春风满马 in version 2.5."
aliases:
  - "菲林士多攻略"
  - "ノワール攻略"
  - "누아르 공략"
appliesTo: "Version 2.5, CN server; 1 guide by 春风满马 (Bilibili, published 2025-02-06; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未来1999】仪式主C的崛起？还是昙花一现？0塑造菲林士多评测｜技能解析 强度分析 配队组合 心相共鸣 (Bilibili, 春风满马, 2025-02-06)"
    url: https://www.bilibili.com/video/BV1nBNEetExA/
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

|  | [春风满马](https://www.bilibili.com/video/BV1nBNEetExA/) |
| --- | --- |
| Tip | Noire is a main damage dealer who relies on her Ultimate: she gathers the enemies' Neg Status onto one target and can cast high-multiplier Ultimates in a row. |
| Reason | On paper she is strong, but real fights fall short of the ideal. |
| Reason | Her Ultimate is worked out per enemy, and Experimental Montage gathers the Neg Status onto one, so usually only one enemy takes the full 950% with 30% Penetration Rate. |
| Reason | Spotlight alone applies statuses slowly: only her own attacks trigger it and only one Spotlight exists at a time, so it usually covers one enemy. |
| Reason | Which status Spotlight adds is fully random, not one of each, and two Rigidity stacks turn into Petrify, so it cannot be counted on for four kinds. |
| Reason | Spotlight triggers Insight 3 only when it moves to a new target, so against a lone boss she cannot farm Moxie with Experimental Montage. |
| Reason | She has huge single-turn burst, but these problems may often keep her below her ceiling. |
| Reason | Her multipliers are excellent: within two turns she easily deals about 2000% to the main target, which stands out among all main damage dealers. |
| Reason | Her damage mechanics are weaker: relying on her Ultimate, she cannot fully use the buffs of incantation buffers such as Vila, suffers from Moxie loss and Disconcert, and needs a lot of setup, so her results swing. |
| Reason | Her biggest problem is her stats: low Critical Technique, a T-shaped Resonance short on crit, and every Insight and skill effect spent on multipliers with no self-buff leave each of her damage factors at the bottom among main damage dealers, so she leans heavily on buffers. |
| Reason | Like Marcus she has low stats, but her multiplier ceiling is far higher, and the team can make up for her low stats and the conditions she needs. |
| Reason | Very fast Moxie turnover, chained Ultimates and high multipliers, which earlier Ultimate damage dealers always lacked, make her strong and give her a high ceiling later on. |
| Reason | Ultimate teams have long gone without new members, so she has few fitting Ultimate teammates and borrows those of incantation damage dealers, who fit her less well and whose own damage dealers she rarely displaces. |
| Reason | Measured against how often she really casts and against other main damage dealers, her seemingly high multiplier is rather average: the theoretical ceiling is hard to reach, and in practice it is a mass attack whose high multiplier and penetration land on the main target. |
| Reason | Her weak crit not only makes critical hits rare but also cuts the damage buff that Flutterpage gives her through Adieu, Mother Earth. |

## Incantations and Insight

|  | [春风满马](https://www.bilibili.com/video/BV1nBNEetExA/) |
| --- | --- |
| Reason | Her Ultimate, Climactic Moment, is the core of her kit. |
| Reason | With a target's Neg Status maxed out, it hits all enemies at 950% with 30% Penetration Rate, the highest multiplier among mass Ultimates. |
| Reason | More important than the multiplier is that Genius Idea lets her recast her Ultimate. |
| Reason | In the ideal case (5 kinds and 10 stacks of Neg Status on every enemy, 10 Genius Idea on her), one Ultimate totals 2850% with 30% Penetration Rate. |
| Tip | Before her Ultimate she needs Neg Status on the enemies, Genius Idea and Moxie, and Spotlight provides all three. |
| Reason | Insight 3, with the Spotlight that Insight 1 applies every turn, gives her 1 Moxie and 2 Genius Idea each turn for free. |
| Reason | Spotlight adds its three statuses only when she attacks in person, and Stunt Take is what spreads them onto enemies efficiently. |

## Psychubes

|  | [春风满马](https://www.bilibili.com/video/BV1nBNEetExA/) |
| --- | --- |
| Tip | Rehearsal of Dreams, her exclusive Psychube, is the first choice. |
| Reason | At Amplification 1 she easily maxes it for 30% Ultimate Might and 12% DMG Bonus; at full Amplification it gives 42% Ultimate Might and 24% DMG Bonus. |
| Reason | It has the highest Might factor of any Psychube and suits her best of the Ultimate Psychubes; with resources to spare, just take it. |
| Reason | Other Ultimate Psychubes suit her less well. |
| Tip | Among second choices the common Brave New World does better: its passive is a one-time Incantation Might boost for incantations, which she does not rely on, but she gets all of it. |
| Reason | The substitutes Balance, Please and Another Story give her only the first half of their passives, with a trigger that is not easy for her; use them only until she has her exclusive or Brave New World. |
| Tip | The second choice The Carat of a Heart fits her fairly well: its Critical Rate stat is what she lacks most. |
| Reason | She needs the Ultimate Might it gives once triggered, 8%/12% (the card at Amplification Lv. 05 shows 16% at 3 Moxie and 24% at 4), and the condition is easy: 3–4 Moxie in a turn, 1 each from the Spotlight of Insight 1 and from moving it with Insight 3, plus 1–2 incantations. |
| Tip | Without any of these, the all-purpose substitute His Bounden Duty is an option. |

## Resonance

|  | [春风满马](https://www.bilibili.com/video/BV1nBNEetExA/) |
| --- | --- |
| Tip | Build her Resonance for crit and DMG Bonus. |
| Reason | Her own Critical Rate and Critical DMG are low while most teammates buff both, so more crit is needed for those buffs to pay off. |
| Reason | She has no effect that raises her own damage, so the Resonance has to supply it. |
| Tip | For the Resonance Pattern, choose Elucidation, for Ultimate Might and Penetration Rate. |

## Teams

|  | [春风满马](https://www.bilibili.com/video/BV1nBNEetExA/) |
| --- | --- |
| Tip | For the full five-kind multiplier on her Ultimate, teammates need to add at least one more kind of Neg Status. |
| Reason | Lopera covers her missing crit with high Critical Rate and Critical DMG buffs, gives Ritual Bullets for more Ultimate damage, and uses no card plays of her own, ideal beside the card-hungry Noire. |
| Reason | Flutterpage is a good damage buffer: every recast of Noire is an extra action that gets her damage buff, and the recasts build her Gust toward Adieu, Mother Earth. |
| Reason | At turn start the Ultimate of Flutterpage uses up her cards in hand, freeing room so the Ultimate card of Noire can be dealt. |
| Reason | The first cast of the Ultimate of Noire is not an extra action, so it misses the extra-action damage buff of Flutterpage. |
| Tip | Have Anjo Nala bind Noire (Bound): her first Ultimate cast also becomes an extra action and gets the full buff of Flutterpage, and she gains an extra Moxie storage bar. |
| Reason | The Titillated that Anjo Nala inflicts adds a Neg Status for Noire, and in turn Noire adds more kinds of Neg Status, raising the Ultimate multiplier of Anjo Nala. |
| Tip | Besides Anjo Nala, Argus, Fatutu and Vila also work well with her. |

### Team ①: paired chained Ultimates

|  | 春风满马 |
| --- | --- |
| Members | [Flutterpage](/arcanists/flutterpage/) + [Lopera](/arcanists/lopera/) + [Anjo Nala](/arcanists/anjo-nala/) + [Noire](/arcanists/noire/) |
| Note | Anjo Nala binds Noire and both chain their Ultimates, Flutterpage buffs their damage and Lopera covers crit. |
| Tip | Have Anjo Nala bind Noire at battle start and play for Ultimates: helping each other, the two chain their Ultimates together every two turns. |
| Reason | Both chained Ultimates are extra actions and get Adieu, Mother Earth, and with Lopera covering crit, this team deals the most damage in Mane's Bulletin, where survival pressure is low. |

### Team ②: three supports, one carry

|  | 春风满马 |
| --- | --- |
| Members | [Argus](/arcanists/argus/) or [Vila](/arcanists/vila/) or [Flutterpage](/arcanists/flutterpage/) + [Lopera](/arcanists/lopera/) + [Noire](/arcanists/noire/) + [Fatutu](/arcanists/fatutu/) or [Vila](/arcanists/vila/) or [Flutterpage](/arcanists/flutterpage/) |
| Note | Noire is the only main damage dealer, Lopera is fixed, and the other two slots take two of Argus, Vila, Fatutu and Flutterpage. |
| Reason | Three supports back her as the lone damage dealer, letting her take as many card plays as possible to keep casting Ultimates often. |
| Tip | Choose by stage: Argus for more single-target damage, Fatutu for survival, and Vila with Flutterpage to push the damage ceiling. |

### Team ③: poison team

|  | 春风满马 |
| --- | --- |
| Members | [Noire](/arcanists/noire/) + [Willow](/arcanists/willow/) + [Tuesday](/arcanists/tuesday/) + [Sotheby](/arcanists/sotheby/) |
| Note | Noire joins a poison team of Willow, Tuesday and Sotheby, suited to Depths of Myth. |
| Reason | In ordinary content she fits poison teams poorly: she cannot boost Poison damage and her own Ultimate has no damage buff behind it. |
| Reason | In Depths of Myth it works far better: a 背后灵 made for her is triggered again and again by her frequent Ultimates, extending Neg Status and letting poison damage pile up over time. |

## Card play

|  | [春风满马](https://www.bilibili.com/video/BV1nBNEetExA/) |
| --- | --- |
| Tip | Cast her Ultimate at 10 Genius Idea: the second cast is then certain, and at Portrait 0 a third follows with a 30% chance. |
| Tip | Against several enemies, use Experimental Montage to move Spotlight to another enemy, triggering Insight 3 to build Moxie fast and reach her Ultimate sooner. |
| Tip | Her play runs in three steps: Spotlight puts Neg Status on the enemies, her incantations move Spotlight back and forth to build Genius Idea and Moxie, then she casts her chained Ultimate. |
| Reason | At Portrait 0 the third cast has at most a 30% chance, and a three-cast turn spends all her Genius Idea, so she may not get back to 10 before the next round. |
| Reason | Her real damage rate sits well below the theory: Genius Idea often overflows while building, and casting with only 8 or 9 stacks loses a lot of damage whenever the recast fails to trigger. |
| Reason | Moxie gained at turn start is easily wasted: a fifth point gained then does not deal the Ultimate card right away because the hand is full, and if she fills Moxie at turn end instead, the next turn's starting point goes to waste. |
