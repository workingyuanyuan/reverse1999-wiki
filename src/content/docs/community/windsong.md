---
title: "Windsong guide"
description: "The strength and play of Windsong were evaluated by 春风满马 in version 1.8."
aliases:
  - "北方哨歌攻略"
  - "スヴィスティ攻略"
  - "윈드송 공략"
appliesTo: "Version 1.8, CN server; 1 guide by 春风满马 (Bilibili, published 2024-04-25; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未来1999】超强点杀！北方哨歌0塑造全面评测丨机制详解 技能解析 出牌思路 心相＆共鸣 (Bilibili, 春风满马, 2024-04-25)"
    url: https://www.bilibili.com/video/BV1qm411y73g/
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

|  | [春风满马](https://www.bilibili.com/video/BV1qm411y73g/) |
| --- | --- |
| Tip | Windsong is a new top-tier main damage dealer for the Star Afflatus. |
| Reason | Her kit carries the high Critical Rate and Critical DMG typical of Star designs, which holds up her floor as long as later Star arcanists keep building on crit. |
| Reason | Her ceiling comes from turning excess Critical Rate into Critical DMG: stacking crit past the cap no longer goes to waste, which eases the usual crit dilemma between too little to crit and too much to use. |
| Reason | Her high base ATK and well-designed mechanics also count in her favour. |
| Reason | On the DPM chart of Star main damage dealers she keeps a certain edge over Lilya, Regulus, 37 and Charlie even with an ill-suited Psychube and a conservative rotation, though she leads only in the single-target column. |
| Reason | Her lead is mostly a single-target one: against two or three targets the gap narrows, and AoE damage dealers can even pass her. |
| Reason | With Rehabilitation as her main damage source she is a single-target damage dealer: she can fill the Star single-target role, but can hardly dominate AoE damage dealers. |
| Reason | Star had long waited for a super carry like her, and she also fills the long-empty place of a Mental single-target incantation damage dealer. |
| Reason | Any content where Star damage dealers are used is open to her, and she is usually the first or second pick. |
| Reason | Skipping tiers in Mane's Bulletin is hard for her, since the incantations her Ultimate flings out resolve one by one. |

## Incantations and Insight

|  | [春风满马](https://www.bilibili.com/video/BV1qm411y73g/) |
| --- | --- |
| Reason | Eureka either upgrades her incantations or, on Ultimate turns, turns into Measure stacks quickly. |
| Reason | Measure can add up to 45% Critical Rate and Critical DMG, above the roughly 20–24% DMG Bonus cap of very good Insight 1 damage buffs; with ATK and DEF hard to stack and her multiplier raised only by Rehabilitation, Measure has a very large effect on her damage. |
| Reason | When Rehabilitation spends Eureka it converts excess Critical Rate into Critical DMG, so Critical Rate on her is hardly ever wasted. |
| Tip | Few arcanists inflict Confusion, so in practice her Measure comes from crits by incantations on her side, her own included. |
| Reason | Piles of precast incantations rarely go to waste: as fixed rank-1 cards, mostly Rehabilitation, they merge on their own, and her Ultimate casts the rest. |
| Reason | During her Ultimate each converted Rehabilitation resolves on its own and a crit adds Measure for the next card, so the damage easily climbs card after card. |

## Portrait

| Item | Gain ([春风满马](https://www.bilibili.com/video/BV1qm411y73g/)) | Conditions |
| --- | --- | --- |
| Portrait 1 | about 18.07% over Portrait 0; the best value of all her Portraits | — |
| Portrait 2 | a smaller gain than Portrait 1 or 5, but far cheaper than Portrait 5; stopping at Portrait 2 is fine | — |
| Portrait 3 | faster Measure stacking and higher Critical Rate and Critical DMG; modest on paper but it feels good in battle, an acceptable place to stop | — |
| Portrait 4 | mainly a step that makes going on to Portrait 5 worthwhile | — |
| Portrait 5 | about 11.49% over Portrait 4, a real boost to Rehabilitation like Portrait 1; not very good value | — |

|  | 春风满马 |
| --- | --- |
| Tip | Portrait 0 is enough: she has all her mechanics, buffs and self-sustaining cycle, and higher Portraits change only her damage, not how she plays. |
| Tip | If you raise her Portrait anyway, go in the order 1, 2, 5, 3, 4. |

## Psychubes

| Item | Gain ([春风满马](https://www.bilibili.com/video/BV1qm411y73g/)) | Conditions |
| --- | --- | --- |
| Blasphemer of Night | full coverage, marked (满) (full): 9,421 / 10,670; full coverage: 8,479 / 9,603; half coverage, marked (满) (full): 8,479 / 9,603; half coverage: 8,008 / 9,069 | DPM against 1 target / against 2–3 targets |
| Outside the City | marked (满) (full), Priming Up complete: 9,243 / 10,386; marked (满) (full): 8,090 / 9,106; Priming Up complete: 7,965 / 8,956; no mark: 7,451 / 8,391 | DPM against 1 target / against 2–3 targets |
| For Rehabilitation | marked (满) (full), Priming Up complete: 9,022 / 10,179; marked (满) (full): 8,120 / 9,161; Priming Up complete: 8,120 / 9,161; no mark: 7,669 / 8,652 | DPM against 1 target / against 2–3 targets |
| Long Night Talk | no mark: 8,314 / 9,416 | DPM against 1 target / against 2–3 targets |
| Yearning Desire | full coverage, marked (满) (full), spoken as 满塑: 8,100 / 9,174 | DPM against 1 target / against 2–3 targets |
| Hopscotch | no mark: 7,605 / 8,613 | DPM against 1 target / against 2–3 targets |
| His Bounden Duty | no mark: 7,513 / 8,509 | DPM against 1 target / against 2–3 targets |

|  | 春风满马 |
| --- | --- |
| Reason | Her own Critical stats are high but she lacks DMG Bonus and Might, so Psychubes with Incantation Might stats and a DMG Bonus passive suit her best. |
| Tip | Examples are Blasphemer of Night and Yearning Desire with allies helping to trigger them, and Long Night Talk, which she triggers herself with her Ultimate. |
| Reason | Even without its second passive, Long Night Talk outscores a 满塑 (full) Yearning Desire at full coverage, which perhaps shows that she, dealing all her damage with incantations, leans more on Incantation Might. |
| Reason | Hopscotch still beats His Bounden Duty even when its passive does nothing, which points the same way. |
| Tip | The first choice is Blasphemer of Night, when its trigger conditions can be met. |
| Tip | Without it, or when it is hard to trigger, borrow Long Night Talk, the exclusive Psychube of Spathodea. |
| Tip | A built 满塑造 (full) Yearning Desire, if you have one, also works, as the third choice. |
| Tip | Set her own exclusive For Rehabilitation aside: it falls short of the top three in figures and versatility, so build Hopscotch, which any incantation damage dealer can use; on the chart, though, it reaches 9,022 / 10,179 when marked (满) (full) with Priming Up complete, above Long Night Talk. |

## Resonance

|  | [春风满马](https://www.bilibili.com/video/BV1qm411y73g/) |
| --- | --- |
| Reason | Resonance modules carry no Incantation Might, and DMG Bonus is her second most important damage boost. |
| Tip | In her Resonance, raise DMG Bonus as far as possible and fill the remaining space with Critical Rate and Critical DMG modules. |

## Teams

|  | [春风满马](https://www.bilibili.com/video/BV1qm411y73g/) |
| --- | --- |
| Reason | Her Ultimate empties her hand in one go, which pairs with damage buffs that last a set number of rounds for huge damage, speeds up card cycling for the whole team and triggers frequent extra actions. |
| Reason | Like every damage dealer that acts many times, she pairs poorly with buffs counted in stacks, and she lacks a DMG Bonus multiplier. |
| Reason | As a main damage dealer who relies on crits and does not fear excess crit, she wants allies whose Critical buffs are as strong as possible. |
| Tip | For her healer, look first to Tooth Fairy or Vila, the two strongest Critical buffers, both of them healers; with neither, Medicine Pocket can stand in for her DMG Bonus. |
| Reason | For the sub damage dealer or support slot she is far less picky. |
| Tip | Good partners are 37, whose kit meshes with hers, and Ezra or Voyager, who speed up Measure stacking and fill the action axis. |
| Tip | Standard sub damage dealers that add the DMG Bonus she lacks, such as Necrologist, Pickles and Shamane, also fit. |
| Tip | No need to copy these teams exactly: swap in a weaker arcanist of the same type, or use whoever you have. |
| Reason | Her choice of other teammates is quite flexible; the one firm need is Tooth Fairy or Vila on the team. |

### Windsong + 37 + Tooth Fairy

|  | 春风满马 |
| --- | --- |
| Members | [37](/arcanists/37/) + [Windsong](/arcanists/windsong/) + [Tooth Fairy](/arcanists/tooth-fairy/) |
| Note | Windsong and 37 deal the damage and 37 stacks Measure for her; both need crits, which Tooth Fairy provides. |
| Reason | In testing, one crit-capable Genesis DMG hit of 37 gives Windsong 2 Measure stacks, perhaps because of a code bug, so the two lift each other. |
| Reason | Every Rehabilitation that Windsong flings out on her Ultimate turn counts as an extra action, so one Ultimate gives 37 about 3–5 Eureka. |
| Reason | Jiu Niangzi feeds 37 Eureka faster, but Windsong kills single targets better: single-target DPM 11,237 against 10,576, without conservative estimates and with Blasphemer of Night at full coverage. |

### Windsong + 37 + Vila

|  | 春风满马 |
| --- | --- |
| Members | [37](/arcanists/37/) + [Windsong](/arcanists/windsong/) + [Vila](/arcanists/vila/) |
| Note | A variant of the team with Tooth Fairy: Vila takes the healer and buffer slot. |
| Reason | Swapping in Vila trades some Measure stacking for stronger damage buffs: she gives more crit than Tooth Fairy, and Song of Passion adds a multiplier to the incantations of Windsong. |
| Tip | The buff of Vila goes to one ally at a time, so give 37 Critical Rate through Portrait, Resonance or Psychube, or her hits may fail to crit and add no Measure. |

### Windsong + any DMG Bonus sub damage dealer + Vila or Tooth Fairy

|  | 春风满马 |
| --- | --- |
| Members | [Necrologist](/arcanists/necrologist/) or [Pickles](/arcanists/pickles/) or [Shamane](/arcanists/shamane/) or [Ezra](/arcanists/ezra/) or [Avgust](/arcanists/avgust/) or [Sonetto](/arcanists/sonetto/) + [Windsong](/arcanists/windsong/) + [Vila](/arcanists/vila/) or [Tooth Fairy](/arcanists/tooth-fairy/) |
| Note | Any sub damage dealer that adds DMG Bonus takes the first slot, Windsong carries the damage, and Vila or Tooth Fairy heals and buffs. |
| Reason | Of the three line-ups, this one asks the least of your roster. |
| Tip | Necrologist, Pickles, Shamane and Ezra suit the open slot, and so do damage dealers such as Avgust and Sonetto. |
| Reason | Here Windsong takes on more of the damage, instead of sharing it with 37 while they buff each other as in the first two teams. |

### Four-person team

|  | 春风满马 |
| --- | --- |
| Members | [Necrologist](/arcanists/necrologist/) or [Pickles](/arcanists/pickles/) or [Shamane](/arcanists/shamane/) or [Ezra](/arcanists/ezra/) or [Avgust](/arcanists/avgust/) or [Sonetto](/arcanists/sonetto/) + [Windsong](/arcanists/windsong/) + [Vila](/arcanists/vila/) + [37](/arcanists/37/) |
| Note | The third team with 37 added as a fourth member, a damage dealer for the actions Windsong leaves unused. |
| Tip | In four-person teams, add another buffer for a three-support, one-carry line-up, or add a damage dealer, since she does not use up all the team's card plays each turn. |

## Card play

|  | [春风满马](https://www.bilibili.com/video/BV1qm411y73g/) |
| --- | --- |
| Tip | On turns without her Ultimate, play Practicability before Rehabilitation whenever you hold it. |
| Reason | Practicability grants Preparation - Windsong, which next turn gives a precast Rehabilitation and adds a precast Practicability only if none is in hand, so emptying Practicability from the hand yields more precast cards. |
| Reason | Rehabilitation gains 1 Eureka but spends 2 for its extra effects, so it cannot sustain itself; Practicability comes often and the Ultimate rarely, so Practicability supplies the rest. |
| Tip | Rotations built on merging or holding cards are tiring; an easy loop works better. |
| Tip | Run her in 3-turn loops: spend two turns playing her precast cards and keeping what a reshuffle brings, then cast her Ultimate on the third to clear her cards from the hand. |
| Tip | A reshuffle just before the Ultimate gives it more cards to cast. |
| Reason | The strength of this loop is its stability. |
| Tip | For a higher ceiling but less stability, reshuffle on turn 4 after the precast cards and play Practicability, so that on turn 5 the precast Practicability lets two adjacent precast Rehabilitation merge and supply the last Moxie. |
