---
title: "Coppélia guide"
description: "The strength and play of Coppélia were evaluated by 春风满马 in version 3.7."
aliases:
  - "琺瑯眼攻略"
  - "コッペリア攻略"
  - "코펠리아 공략"
  - "珐琅眼攻略"
appliesTo: "Version 3.7, CN server; 1 guide by 春风满马 (Bilibili, published 2026-04-30; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未来1999】全新术具体系怎么玩？ 珐琅眼0塑造评测丨术具机制解析 配队建议 心相选择 共鸣摆放 (Bilibili, 春风满马, 2026-04-30)"
    url: https://www.bilibili.com/video/BV1yA9hBFEXp/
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

|  | [春风满马](https://www.bilibili.com/video/BV1yA9hBFEXp/) |
| --- | --- |
| Tip | Coppélia is a support for Conduit teams. |
| Reason | Even so, her theoretical ceiling is high. |
| Reason | The Conduit mechanic feels fresh after a long time and opens up more strategic options. |
| Reason | Her mechanics are good, but Conduit teammates are scarce: the team's Energy cycle needs teammates still to come, ones that share Energy or Conduit buffs. |

## Incantations and Insight

|  | [春风满马](https://www.bilibili.com/video/BV1yA9hBFEXp/) |
| --- | --- |
| Reason | Her Ultimate round is her burst round: it switches into Tuning Technique with 4 extra levels of Energy Accumulation while Conduit Calibration I cuts the cost, so that incantation starts higher and casts more often. |

## Psychubes

|  | [春风满马](https://www.bilibili.com/video/BV1yA9hBFEXp/) |
| --- | --- |
| Tip | As main damage dealer, her first choice is her signature Psychube The Silent Anthem. |
| Reason | It supplies the Critical DMG and Conduit Might she needs. |
| Tip | Her second choice is Bitter March of the Living, though its DMG Bonus has to build up again after each of her Ultimates. |
| Tip | Failing those, use a Psychube that only adds Critical DMG, such as On the Hand of Time. |
| Tip | As a support she can also take Cracks in the Shell or Wayfarer of the Dao. |
| Reason | Cracks in the Shell gives her and her allies about 10% Critical DMG, while Wayfarer of the Dao gives the whole team up to 12% DMG Bonus. |

## Resonance

|  | [春风满马](https://www.bilibili.com/video/BV1yA9hBFEXp/) |
| --- | --- |
| Tip | Build her Resonance (levels 10 to 15) mainly for Critical DMG, as the buff from Symphonic Unity depends on her own Critical DMG. |
| Tip | As her strength is limited, unlocking a Resonance Pattern is up to you; if you do, choose Aspirational for more Critical DMG. |

## Teams

|  | [春风满马](https://www.bilibili.com/video/BV1yA9hBFEXp/) |
| --- | --- |
| Reason | The Conduit archetype is incomplete, and a pure Conduit team falls well short of mainstream teams. |
| Reason | The core problem is that its Conduit arcanists do not feed each other: Coppélia and Regulus share neither Energy nor Conduit buffs, which ties your card play, and Regulus brings no other buff, so damage runs short. |
| Reason | Adding Rhiannon does not fix this: All-Rounder lets her join as a Conduit member, but she brings no Energy cards to keep the Conduits running, so damage stays low. |
| Tip | Players who really like her or want to try the new Conduit playstyle can play her as main damage dealer or as support. |

### Coppélia as main damage dealer

|  | 春风满马 |
| --- | --- |
| Members | [Coppélia](/arcanists/coppelia/) + [Charon](/arcanists/charon/) + [Ulrich](/arcanists/ulrich/) + [Enigma](/arcanists/enigma/) |
| Note | Coppélia is the main damage dealer, Ulrich and Charon keep their buffs up, and the team's three Dynamo arcanists run the Pulsing Field cycle. |
| Reason | This team gives her a lot of Ultimate Might plus some Incantation Might. |
| Reason | With three Dynamo arcanists, the team easily holds the Pulsing Field in its level 1-3-3 cycle. |
| Tip | Her Ultimate comes every three rounds, right on a level 3 field: until then, hold her Energy cards and build Harmonization from her zero-cost buff and the round-start effects. |
| Tip | In the round her Ultimate is ready, play as many Energy cards as you can to burst. |
| Tip | Ulrich and Charon must keep their buffs running; consider casting the Ultimate of Ulrich at field level 1 to keep the 1-3-3 cycle. |
| Tip | Positions one to four: Ulrich, Charon, Coppélia, Enigma. |

| Arcanist | Psychube (春风满马) |
| --- | --- |
| Ulrich | The Third Commitment |

### Coppélia as support

|  | 春风满马 |
| --- | --- |
| Members | [Liang Yue](/arcanists/liang-yue/) or [Anjo Nala](/arcanists/anjo-nala/) + [Flutterpage](/arcanists/flutterpage/) + [Coppélia](/arcanists/coppelia/) + [Marsha](/arcanists/marsha/) |
| Note | Any extra-action main damage dealer, such as Liang Yue or Anjo Nala, takes the first slot; the team is built around the good amount of Critical Rate and Critical DMG that Coppélia adds through Symphonic Unity, on top of Adieu, Mother Earth from Flutterpage. |
| Reason | Liang Yue and Anjo Nala are recommended as strong extra-action main damage dealers closely tied to Flutterpage. |
| Reason | In practice the team feels mediocre: she does little beyond the crit buffs, and her Energy cards can clog your hand. |
| Tip | With Anjo Nala, bind Flutterpage, not Coppélia. |
| Reason | Binding Coppélia gives Anjo Nala nothing: Coppélia has no Moxie, so her Energy cards feed Anjo Nala no Moxie and set off no extra-action follow-up from Anjo Nala. |
| Reason | In testing, the Ultimate of Anjo Nala could not set off the Ultimate of Coppélia; binding Flutterpage frees up more AP instead. |

## Card play

|  | [春风满马](https://www.bilibili.com/video/BV1yA9hBFEXp/) |
| --- | --- |
| Tip | Chaotic Energy from Atonal Sequence counts as any Energy, so reorder the Conduits by hand (this costs no AP) and let whoever deals more damage that round spend it. |
| Tip | In a round when you pick Clarity in Clefs, do not play her Energy cards: it costs no Energy and shuts off for the round once cast, so the Energy goes to waste. |
