---
title: "Shamane guide"
description: "The strength and play of Shamane were evaluated by 春风满马 in version 1.3."
aliases:
  - "鬃毛沙礫攻略"
  - "シャーマィン攻略"
  - "갈기 모래 공략"
  - "鬃毛沙砾攻略"
appliesTo: "Version 1.3, CN server; 1 guide by 春风满马 (Bilibili, published 2023-09-07; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未来1999】兽系柏林？鬃毛沙砾0塑造全面评测丨新心相评测 技能解析 组合搭配 共鸣 (Bilibili, 春风满马, 2023-09-07)"
    url: https://www.bilibili.com/video/BV1Wh4y1P7vH/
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

|  | [春风满马](https://www.bilibili.com/video/BV1Wh4y1P7vH/) |
| --- | --- |
| Tip | Shamane is a support who also deals damage: a sub damage dealer. |
| Reason | The closest model is Bkornblume: DEF reduction and high damage in one arcanist. |
| Reason | Unlike Bkornblume, who also cuts Moxie, seals Ultimates and can carry Luxurious Leisure, he has no counters of that kind. |
| Tip | His job is to make a hard-hitting team hit even harder. |
| Reason | At low Portrait, support is his best-value route. |
| Reason | He is a very good Beast support. |

## Incantations and Insight

|  | [春风满马](https://www.bilibili.com/video/BV1Wh4y1P7vH/) |
| --- | --- |
| Tip | For his Insight 1 bonus, common kinds of Stats Down are DMG Taken Up (Baby Blue, Bkornblume), DEF reduction, and Critical DEF Down (Twins Sleep, Tooth Fairy). |
| Tip | To get the most damage from him, the enemy should carry three kinds of Stats Down. |
| Reason | His second incantation, Spirit Medium, covers part of this on its own. |
| Reason | That is why Tooth Fairy suits him: her passive puts two kinds of Stats Down on enemies without using a turn. |
| Tip | For Insight 3, all you need to remember is that he gains a stack of Nature's Blessing on even rounds. |
| Reason | Rank 2 of Apprentice's Dance trades some multiplier for a stack of Nature's Blessing; it is meant to reward better-quality first incantations, not to make him act more often. |
| Reason | In simulations with Portrait 0 Melania or Centurion, keeping Spirit Medium up all fight, he casts a rank-2 Apprentice's Dance rarely, almost never. |
| Reason | Even when it comes up, it mostly fills a gap while Melania's cards have not been dealt. |
| Reason | For a pure support, Apprentice's Dance is only slightly better than nothing. |
| Reason | Real fights go a little better than the simulation, but a rank-2 copy still depends on a lucky natural merge or the odd manual one. |
| Reason | While the main damage dealer still needs cards, nobody wants to spend precious Moxie on a support. |
| Reason | As one of two sub damage dealers he gets to use it a little more, but only a little. |
| Reason | With Leilani he uses it even less. |
| Reason | Overall Apprentice's Dance is a bonus on top in most cases; only when he really gets turns to act does it pay off with his Insight damage bonus. |
| Reason | Spirit Medium is a more all-purpose mass debuff than Bkornblume's: hers gives full value only to Reality damage, while his serves every damage type. |
| Reason | Applying it himself can clog his hand, because at low ranks it lasts only two rounds and keeping it up becomes a problem. |
| Reason | At Portrait 0 and Resonance level 10, with the Psychube of his test build, he has about 60% Critical Rate, 80% with the 20% that Edict of Atman adds. |
| Reason | Normally he never reaches the conversion of excess Critical Rate into Critical DMG: Tooth Fairy's passive lifts him to only about 95%, and Confusion is needed on top to trigger it. |
| Reason | Few rounds in a real fight allow that much setup just for his overflow; those effects do more on Melania with Luxurious Leisure. |
| Tip | At low Portrait, do not fixate on reaching excess Critical Rate: it can be done, but it costs too much effort. |
| Tip | As a support, the gap between Insight 2 and Insight 3 is small, so Insight 2 is fine when Insight 3 is out of reach. |
| Tip | As a damage dealer he should reach Insight 3, for its efficiency and stats. |

## Portrait

| Item | Gain ([春风满马](https://www.bilibili.com/video/BV1Wh4y1P7vH/)) | Conditions |
| --- | --- | --- |
| Portrait 1 | not very cost-effective; stay at Portrait 0 if Portrait 2 is out of reach | — |
| Portrait 2 | take it if your resources reach it | — |

|  | 春风满马 |
| --- | --- |
| Reason | From Portrait 2 up he no longer needs that setup, which saves some work. |
| Tip | Do not chase Portrait 2 blindly; decide by your own situation. |
| Tip | From Portrait 2 he can be built as a full damage dealer. |

## Psychubes

|  | [春风满马](https://www.bilibili.com/video/BV1Wh4y1P7vH/) |
| --- | --- |
| Tip | When he is one of two sub damage dealers, The Carat of a Heart is the recommended Psychube. |
| Tip | General-purpose Psychubes such as Brave New World, Hopscotch or His Bounden Duty also work, and they suit his support role as well. |
| Reason | The Carat of a Heart has only 340 ATK, low like other Critical Psychubes such as Thunderous Applause; its standout stat is HP. |
| Tip | Otherwise it triggers from a lucky automatic merge or from Moxie given by teammates such as Leilani. |
| Reason | On Centurion it looks like a fit, but she often holds her Ultimate, and the effect counts Moxie gained in the round, not Moxie held. |
| Tip | Centurion can carry it where she throws her Ultimate at groups freely, but she stops once few enemies remain, so Hopscotch is better value for her. |
| Reason | Only he can just about make full use of The Carat of a Heart; other arcanists either have better choices or do not need it. |
| Tip | It is not versatile, so do not raise its Amplification without thinking. |
| Tip | When he plays support, give him another general-purpose Psychube instead and save the resources. |
| Tip | When he deals damage alongside Leilani, The Carat of a Heart is a must. |
| Reason | As a support he casts few Ultimates, so The Carat of a Heart hardly matters: only its permanent Critical Rate counts. |
| Reason | Short on resources, a Portrait 0 support loses little with general-purpose Psychubes such as His Bounden Duty or Hopscotch. |
| Tip | Give The Carat of a Heart to him when he deals damage or has high Portrait: when his Ultimates come often enough, its effect is excellent. |
| Tip | For support play, Her Second Life also works. |
| Tip | The usual way to trigger The Carat of a Heart is to merge and play his cards within one round, so that he gains 3 Moxie that round. |
| Tip | At high Portrait, when he deals damage, he can carry Yearning Desire. |

## Resonance

|  | [春风满马](https://www.bilibili.com/video/BV1Wh4y1P7vH/) |
| --- | --- |
| Tip | At Portrait 0 with The Carat of a Heart, use an ATK Resonance at level 9. |
| Reason | Its expected damage differs very little from a Critical Resonance's. |
| Tip | With Tooth Fairy on the team, go straight to a Critical Resonance. |
| Tip | At Resonance level 10 the Critical Resonance gains more, so switch to it then. |
| Tip | From Portrait 2 up, always use a Critical Resonance. |

## Teams

|  | [春风满马](https://www.bilibili.com/video/BV1Wh4y1P7vH/) |
| --- | --- |
| Reason | In one casual test as the main damage dealer beside a pure support, Twins Sleep picked at random, Spirit Medium copies crowded his hand and he ran out of damage cards. |
| Reason | As a damage dealer, only Leilani really suits him; other partners have the wrong Afflatus or do not fit his kit. |
| Tip | In these teams Medicine Pocket can be swapped for Tooth Fairy at Insight 2, as long as the stage does not punish her too hard. |

### Melania team

|  | 春风满马 |
| --- | --- |
| Members | [Shamane](/arcanists/shamane/) + [Melania](/arcanists/melania/) or [Centurion](/arcanists/centurion/) or [Sweetheart](/arcanists/sweetheart/) + [Medicine Pocket](/arcanists/medicine-pocket/) or [Tooth Fairy](/arcanists/tooth-fairy/) or [Balloon Party](/arcanists/balloon-party/) |
| Note | Melania deals the damage, Shamane supports with his debuffs, and Medicine Pocket heals. |
| Reason | He does not take the main damage dealer's turns; he hardly gets a claim on its cards. |
| Tip | Keep his debuffs up, step in with his Ultimate when it is ready, and otherwise leave him idle. |
| Reason | Medicine Pocket is a reluctant pick: her first incantation clashes with his debuff and wastes a card. |
| Reason | Tooth Fairy fits his kit best, but in Limbo a Beast team often fights Plant enemies, which beat her Star Afflatus. |
| Tip | Unless Tooth Fairy can stay alive without taking up many cards, or is very well built, a healer without an Afflatus disadvantage is the better choice. |
| Tip | Without Medicine Pocket, try Balloon Party; leave Sotheby out, as this team is already short of actions. |
| Reason | Melania lacked a support that truly fit her; he brings a double DEF reduction and works very well with her or Centurion. |
| Reason | Dikke does not heal much. |

### Leilani team

|  | 春风满马 |
| --- | --- |
| Members | [Shamane](/arcanists/shamane/) + [Leilani](/arcanists/leilani/) + [Medicine Pocket](/arcanists/medicine-pocket/) |
| Note | Shamane and Leilani are two sub damage dealers, and Medicine Pocket heals. |
| Reason | Leilani could be swapped for another sub damage dealer, but hardly any good one fits him. |
| Reason | Here neither takes the other's turns, and Leilani also raises his damage. |
| Reason | This pairing of him and Leilani is very strong. |
| Reason | Its one weakness is that Leilani is fragile, so the team has to win by clearing enemies fast with raw damage. |

## Card play

|  | [春风满马](https://www.bilibili.com/video/BV1Wh4y1P7vH/) |
| --- | --- |
| Tip | When his Ultimate is ready but Spirit Medium has run out, cast Spirit Medium anyway. |
| Reason | It wastes a little Moxie, but buys his 24% damage bonus and the DEF reduction, and with luck it covers two Ultimates: well worth it. |
| Tip | As a support, keep Spirit Medium up at all times. |
| Tip | Cast his Ultimate whenever it happens to be ready; nothing more is needed. |
