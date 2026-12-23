---
title: "Bozzetto guide"
description: "The strength and play of Bozzetto were evaluated by 问就是操作解决 and 雪霁霁_ in version 4.2."
aliases:
  - "波澤蒂攻略"
  - "ポツェッティ攻略"
  - "보제토 공략"
  - "波泽蒂攻略"
appliesTo: "Version 4.2, CN server; 2 guides by 问就是操作解决, 雪霁霁_ (Bilibili, published 2026-12-10 to 2026-12-11; read 2026-12-22, 2026-12-23)"
lastVerified: 2026-12-23
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未来1999】波泽蒂角色测评解析 (Bilibili, 问就是操作解决, 2026-12-11)"
    url: https://www.bilibili.com/video/BV1wfCWzAEDp/
  - title: "【1999新五星】没诺蒂卡值得练吗？强度怎么样？波泽蒂机制讲解+配队解析 (Bilibili, 雪霁霁_, 2026-12-10)"
    url: https://www.bilibili.com/video/BV1sZCjzSEvr/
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

|  | [问就是操作解决](https://www.bilibili.com/video/BV1wfCWzAEDp/) |
| --- | --- |
| Tip | With her Portrait gains counted in, the creator puts her at about 90% of Nautika at Portrait 0. |
| Tip | In a reply the creator sets the condition: at full Portrait she reaches about 80% to 90% of Nautika at Portrait 0, a fairly standard 5-star damage dealer. |

|  | [雪霁霁_](https://www.bilibili.com/video/BV1sZCjzSEvr/) |
| --- | --- |
| Reason | She is a 5-star Bloodtithe main damage dealer and a lesser substitute for Nautika, not an equal one. |
| Tip | The creator does not recommend building a Bloodtithe team for her, but recommends raising her if you already have one. |
| Reason | As a Mineral arcanist, she does very well against groups in the Focused Flashback stages where Mineral has the Afflatus advantage, so a free arcanist like her is worth raising once her teammates are there. |
| Reason | She is a Bloodtithe damage dealer whose HP burning must come from her teammates; judged as a 5-star rather than by 6-star standards, her self-buffs and cycling make her a good design. |
| Tip | As a 5-star, she can serve for a transition period, and her team clears some stages without trouble. |

## Psychubes

|  | [问就是操作解决](https://www.bilibili.com/video/BV1wfCWzAEDp/) |
| --- | --- |
| Tip | Her Psychube can be Sentinel's Homecoming Lament or Nautika's Embrace the Past. |

|  | [雪霁霁_](https://www.bilibili.com/video/BV1sZCjzSEvr/) |
| --- | --- |
| Tip | As her Psychube, the creator simply takes Nautika's own, Embrace the Past. |

## Resonance

|  | [问就是操作解决](https://www.bilibili.com/video/BV1wfCWzAEDp/) |
| --- | --- |
| Tip | The creator recommends Stupefaction as the Resonance Pattern. |

|  | [雪霁霁_](https://www.bilibili.com/video/BV1sZCjzSEvr/) |
| --- | --- |
| Tip | Her Resonance goes for HP, with Stupefaction as the Resonance Pattern. |

## Teams

### Bloodtithe team

|  | [问就是操作解决](https://www.bilibili.com/video/BV1wfCWzAEDp/) |
| --- | --- |
| Members | Bozzetto + [Semmelweis](/arcanists/semmelweis/) + Aisling + [Rubuska](/arcanists/rubuska/) |

### Bloodtithe team

|  | [雪霁霁_](https://www.bilibili.com/video/BV1sZCjzSEvr/) |
| --- | --- |
| Members | Bozzetto + [Sentinel](/arcanists/sentinel/) or [Semmelweis](/arcanists/semmelweis/) + Aisling + [Rubuska](/arcanists/rubuska/) |
| Note | Without Nautika; Rubuska with Euphoria. |
| Reason | Her kit gives a lot of crit, so in mechanics she favours Sentinel; but a team that lacks both Nautika and Semmelweis builds Bloodtithe very slowly, since it has little team-wide HP burning. |
| Tip | Sentinel suits short fights: with only two Ultimates in the fight, each should hit as hard as possible. |
| Tip | In long fights, the creator takes Semmelweis for team-wide HP burning and damage reduction, so that Bozzetto casts her Ultimate steadily every 3 rounds; one aims for the ceiling, the other for stability. |
| Tip | The creator always places Sentinel to the right of Bozzetto, so that she puts her bullet on Bozzetto. |
| Tip | Casting her Ultimate every 3 rounds, the team is fairly steady in short fights, but depends somewhat on enemy attacks; in long fights it is less steady than with Semmelweis. |

| Arcanist | Psychube (雪霁霁_) |
| --- | --- |
| Bozzetto | Embrace the Past |

## Card play

|  | [问就是操作解决](https://www.bilibili.com/video/BV1wfCWzAEDp/) |
| --- | --- |
| Tip | Her card play is simple: her buff card as often as possible, as it stacks up to 3 times. |
| Tip | If Rubuska has Euphoria, her attack card is worth playing too. |
| Tip | When the Ultimate of Semmelweis is not ready, the creator considers a reshuffle, aiming for the cards that burn HP. |
| Tip | Rubuska's Ultimate can be cast right away, since her Euphoria makes its effect last longer. |

|  | [雪霁霁_](https://www.bilibili.com/video/BV1sZCjzSEvr/) |
| --- | --- |
| Tip | With Sentinel, card play is tighter than in the usual Bloodtithe team: the team must burn its own HP through the cards it plays, while with Semmelweis, whose Ultimate burns the whole team's HP, this matters less. |
| Tip | Because this team lacks team-wide HP burning, Rubuska's first incantation carries great weight: burning the whole team's HP is much better than burning only your own. |
| Tip | In the first rounds, the creator plays as many of Aisling's buff cards as possible to reach her cap. |
| Tip | Her own buff card stacks up to 3 times and lasts 3 rounds, renewed by each new stack; it gives a large gain plus an extra attack, so the creator plays it nearly every round it is in hand. |
| Tip | The remaining cards go to those that burn HP: once the bullet is on, Rubuska's attack card carries great weight, as burning the whole team's HP is the key in this team. |
