---
title: "Cornerstone guide"
description: "The strength and play of Cornerstone were evaluated by 春风满马 in version 3.8."
aliases:
  - "奠基石攻略"
  - "コーナーストーン攻略"
  - "코너스톤 공략"
appliesTo: "Version 3.8, CN server; 1 guide by 春风满马 (Bilibili, published 2026-07-02; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未来1999】直击反击痛点！土木学姐的终极秘诀！奠基石0塑造评测 | 技能讲解 心相共鸣 配队推荐 实战手法 (Bilibili, 春风满马, 2026-07-02)"
    url: https://www.bilibili.com/video/BV1C6Tr6rEvt/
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

|  | [春风满马](https://www.bilibili.com/video/BV1C6Tr6rEvt/) |
| --- | --- |
| Tip | Cornerstone is a main damage dealer whose damage comes from ripostes. |
| Tip | She does two jobs: damage reduction for the whole team, and damage through ripostes. |
| Reason | Most of what she does comes from Precognition and her Insight passives, so she suits auto battle well. |
| Reason | Earlier riposte arcanists riposte more often the more they are hit; she instead hits harder the more the enemies attack. |
| Reason | She is strong enough to bring J with Euphoria back into riposte teams and to put riposte teams back on top. |
| Reason | She fixes the old weakness of riposte arcanists, whose damage depended entirely on what the enemies do. |

## Incantations and Insight

|  | [春风满马](https://www.bilibili.com/video/BV1C6Tr6rEvt/) |
| --- | --- |
| Reason | The added damage from Trial and Error counts as hers, not the triggering ally's, so it uses her stats, which as the main damage dealer are usually the best in the team, so that damage is of good quality. |
| Tip | Even with its doubled multiplier, Concrete Functionality is rarely her main damage; use it because it counts as a riposte and an extra action, to stack Progressive Iteration and trigger extra-action effects. |
| Reason | Delivery Feedback empowered by 5 stacks of Design Revision deals more than three times the damage of an unempowered one. |
| Reason | Design Revision from her Insight 1 passive needs Progressive Iteration, which comes mostly from ripostes, and ripostes alone do not trigger steadily enough. |

## Psychubes

|  | [春风满马](https://www.bilibili.com/video/BV1C6Tr6rEvt/) |
| --- | --- |
| Tip | Her exclusive Psychube, Where Light and Shadows Rest, is the first choice. |
| Reason | At Lv. 60 and Amplification 5 it gives 380 ATK, 16% Critical Rate and 16% Riposte DMG Bonus, plus up to 36% Critical DMG that builds as the team ripostes. |
| Reason | Because ripostes count as extra actions, she can also use strong extra-action Psychubes. |
| Tip | Outside the City is the first choice for long fights, On the Hand of Time the pick for short fights, and The Final Roll, The Unbearable Lightness and Knock on the Door second choices. |
| Reason | On the Hand of Time gives her a great deal of Critical DMG, though she gets nothing from its Channel Penetration Rate. |
| Reason | Only her first incantation adds stacks to Outside the City, but its figures are very good alongside Flutterpage. |
| Tip | The Final Roll, the signature Psychube of Recoleta, is also a good choice. |
| Tip | If you have none of these, The Unbearable Lightness or Knock on the Door can stand in. |

## Resonance

|  | [春风满马](https://www.bilibili.com/video/BV1C6Tr6rEvt/) |
| --- | --- |
| Reason | Her Eligibility Assessment and Trial and Error scale with her ATK on entering battle, and she carries much of the team's damage. |
| Tip | So she suits the ATK–Crit Resonance layout, with a high ATK bonus that still covers her other damage multipliers. |
| Tip | Both her Resonance 10 and Resonance 12–15 layouts put ATK and Critical first. |
| Tip | As her Ultimate is cast often, her Incantation damage becomes a small share, so consider the Resonance Pattern Elucidation for its Ultimate Might. |

## Teams

### Riposte team

|  | [春风满马](https://www.bilibili.com/video/BV1C6Tr6rEvt/) |
| --- | --- |
| Members | [Cornerstone](/arcanists/cornerstone/) + [J](/arcanists/j/) + [Flutterpage](/arcanists/flutterpage/) + [Lopera](/arcanists/lopera/) or [Rhiannon](/arcanists/rhiannon/) |
| Note | J with Euphoria keeps the team alive, ripostes many times and adds plenty of DMG Bonus; Flutterpage fits because ripostes count as extra actions; the last slot takes Rhiannon, or else a general support such as Lopera. |
| Reason | Those ripostes trigger her added damage and stack her Progressive Iteration toward Design Revision, so she gets more empowered Ultimates. |
| Reason | With damage reduction from both her and J with Euphoria, enemies barely hurt this team. |
| Reason | Ripostes, active ones included, count as extra actions, which is what Flutterpage works with. |
| Tip | This team does well on auto battle. |
| Reason | Riposte team effects ask for no card order: most trigger on their own, passively, or when the team is hit. |
| Reason | The line-up Cornerstone, J with Euphoria, Flutterpage and Rhiannon has optimized auto-battle logic like other mainstream teams: it refreshes cards with Tuning and plays them with suitable priorities. |
| Tip | Playing by hand, either First Melody or the disc-shaped Tuning works. |
| Tip | The aim is to let her cast her Ultimate as often as possible while the others keep their roles and buffs going with as few card plays as they can. |
| Tip | Give her most of the card plays: cast Concrete Functionality and Figure-Ground Relationship and merge cards to keep her Ultimates coming. |
| Tip | J with Euphoria casts his Ultimate once every 3 rounds to apply his buffs; keep an eye on shield values. |
| Tip | Flutterpage casts Cotton Kite whenever she can to keep Continuous Action going, and builds up her Ultimate along the way to cycle cards. |
| Tip | With Rhiannon, once the Ultimate is cast, just play out every card that carries AP Free. |
| Tip | With Lopera, once her Ultimate cycle has started, play one Double Backups in each Ultimate cycle to keep her usual 3-round loop. |
| Tip | Other general supports work the same way: each keeps its buffs up in its own way. |
| Tip | Pick supports that take few actions, and give every card play beyond the necessary ones to Cornerstone. |

## Card play

|  | [春风满马](https://www.bilibili.com/video/BV1C6Tr6rEvt/) |
| --- | --- |
| Tip | To gather Design Revision, cast her Ultimate often, even when it is not empowered. |
| Reason | Both of her ripostes refund 1 Moxie, at least 1 per round; Insight 3 adds 2 starting Moxie and stores up to 4 overflow, and her Ultimate needs only 4 Moxie. |
| Tip | With this Moxie she easily casts 2 Ultimates every 3 rounds, and with a little card merging, one every round. |
| Reason | Not every Ultimate gets the empowerment, but some always do; in suitable stages, 2 empowered Ultimates in 3 rounds is no problem. |
