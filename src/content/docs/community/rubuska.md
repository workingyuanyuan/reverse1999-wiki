---
title: "Rubuska guide"
description: "The strength and play of Rubuska were evaluated by 暴雨科算日记, 春风满马, 雪霁霁_, 麒麟Kt and 问就是操作解决 in version 4.2."
aliases:
  - "野樹莓攻略"
  - "ルブシカ攻略"
  - "루부스카 공략"
  - "野树莓攻略"
appliesTo: "Version 4.2, CN server; 5 guides by 暴雨科算日记, 春风满马, 雪霁霁_, 麒麟Kt, 问就是操作解决 (Bilibili and YouTube, published 2026-12-10 to 2026-12-15; read 2026-12-21, 2026-12-22, 2026-12-25, 2026-12-26, 2026-12-29)"
lastVerified: 2026-12-29
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【野树莓狂想测评】薪血加强！1塑还推荐抽吗？ 塑造分析/配队/心相/共鸣 (Bilibili, 暴雨科算日记, 2026-12-15)"
    url: https://www.bilibili.com/video/BV1KzUTz6EoP/
  - title: "【重返未來1999】這是狂想？明明是重做！野樹莓&伽菈波那「狂想」增幅解析！角色簡評 增幅效果 開啓建議 心相共鳴 (YouTube, 春风满马, 2026-12-13)"
    url: https://www.youtube.com/watch?v=afrg5-vvA-U
  - title: "【重返未来1999】这是狂想？明明是重做！野树莓&伽菈波那「狂想」增幅解析！角色简评 增幅效果 开启建议 心相共鸣 (Bilibili, 春风满马, 2026-12-11)"
    url: https://www.bilibili.com/video/BV1EuC4zPEkp/
  - title: "【1999】狂想改命成功！野树莓最新测评（雪霁献唱版） (Bilibili, 雪霁霁_, 2026-12-10)"
    url: https://www.bilibili.com/video/BV1GHCLzxEPx/
  - title: "【1999角色解析】爱丝琳+狂想野树莓薪血队测评 I 配队/出牌轴/共鸣心相/技能详解/实战解析 (Bilibili, 麒麟Kt, 2026-12-10)"
    url: https://www.bilibili.com/video/BV1CwC6zLEQD/
  - title: "【重返未来1999】野树莓狂想增幅篇 (Bilibili, 问就是操作解决, 2026-12-10)"
    url: https://www.bilibili.com/video/BV1vfCLzcEEq/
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

|  | [暴雨科算日记](https://www.bilibili.com/video/BV1KzUTz6EoP/) |
| --- | --- |
| Reason | By the creator's table, with Euphoria she gives one target 60% DMG Bonus. At Portrait 0 and Resonance 10 the target also gets about 4,800 Max HP and 22% each of Incantation Might, Ultimate Might and Critical DMG; at Portrait 5 and Resonance 15, about 8,300 Max HP and 83% each. |
| Tip | Outside Bloodtithe teams the creator would bring her only where survival pressure is not too high: she lacks the 30% damage reduction of others, and outside her own side's turn can rely only on the raised Max HP and three heals when allies are hit. |

|  | [春风满马](https://www.youtube.com/watch?v=afrg5-vvA-U) |
| --- | --- |
| Reason | Her Euphoria raises her buffs and how often her Ultimate is up, and adds what she lacked: removing and blocking Control, Moxie storage for the team, and Ultimates of Bloodtithe allies that no longer fill the hand. |
| Tip | If you play a Bloodtithe team, unlocking her Euphoria is strongly recommended. |
| Reason | With her Euphoria, for a single target her buffs come to 60% DMG Bonus, about 5,100 HP, about 27% Incantation and Ultimate Might, and about 27% Critical DMG. |
| Tip | In version 4.2, with her Euphoria, she is the best survival pick for a Bloodtithe team and dependable outside it, since her protection, Moxie and buffs hardly rely on Bloodtithe allies and her Moxie storage, like that of Perchta, has no condition. |

|  | [雪霁霁_](https://www.bilibili.com/video/BV1GHCLzxEPx/) |
| --- | --- |
| Reason | Her Euphoria raises her a great deal, but only to the level a new Bloodtithe healer should have, because she was so weak before, lacking both mechanics and numbers. |
| Tip | By the creator's estimate, the damage increase she brings to a Bloodtithe team once she has her Euphoria totals about 40% to 50%, considerably more than before. |

|  | [麒麟Kt](https://www.bilibili.com/video/BV1CwC6zLEQD/) |
| --- | --- |
| Reason | From Euphoria level 3, while she is on the field the team shares 4 control immunities a round and each ally can store up to 3 extra Moxie. With the Ultimates of Bloodtithe arcanists outside the hand limit as well, she lacks only Perchta's 30% damage reduction, which the creator finds reasonable, since being hit also feeds Bloodtithe. |

## Incantations and Insight

|  | [春风满马](https://www.youtube.com/watch?v=afrg5-vvA-U) |
| --- | --- |
| Reason | With her Euphoria, her Epiphany 3 makes the team immune to Control up to 4 times each round, with no condition beyond her being on the field. |
| Reason | With her Euphoria, her second incantation also removes Control, so a Bloodtithe team no longer has to bring Fatutu from outside when a stage calls for it. |
| Reason | With her Euphoria, the passive that stored 3 overflow Moxie for herself alone stores 3 Moxie for every ally. |
| Reason | Her Epiphany 3 keeps the Ultimates of all Bloodtithe allies out of the Incantation Limit, which ends the old trouble of Ultimates clogging the hand. |
| Reason | With her Euphoria, her first incantation burns HP across the whole team instead of herself alone, so the once awkward card yields 4 Bloodtithe and ranks among the more efficient cards of a Bloodtithe team. |
| Reason | With her Euphoria, her Shadow Cloak gives Ultimate Might for every 200 points instead of 300 and adds as much Incantation Might, lifting her Ultimate Might at Portrait 0 from about 15% to about 25% with the same Incantation Might on top. |
| Reason | With her Euphoria, when her Ultimate grants Shadow Feast, it adds 12% DMG Bonus for every 4,000 Max HP she has, up to 60%, so 20,000 Max HP reaches the full bonus, easy even without Bloodtithe allies raising her HP. |

|  | [雪霁霁_](https://www.bilibili.com/video/BV1GHCLzxEPx/) |
| --- | --- |
| Reason | The key change is that Bloodtithe arcanists' Ultimates no longer count toward the hand limit: before, a full hand kept buff cards and Nautika's counter card from being played. |
| Reason | With her Euphoria, Moxie storage works for the whole team, which makes her more versatile and lets fast-cycling teammates such as Sentinel and Semmelweis cast their Ultimates freely. |

|  | [麒麟Kt](https://www.bilibili.com/video/BV1CwC6zLEQD/) |
| --- | --- |
| Reason | The 60% DMG Bonus of her Ultimate goes to its one target, not to the whole team. |

## Portrait

| Item | Gain ([暴雨科算日记](https://www.bilibili.com/video/BV1KzUTz6EoP/)) | Conditions |
| --- | --- | --- |
| Portrait 1 | 14.1% | Bloodtithe team damage per round, over the previous Portrait |
| Portrait 2 | 9.1% | Bloodtithe team damage per round, over the previous Portrait |
| Portrait 3 | 0.2% | Bloodtithe team damage per round, over the previous Portrait |
| Portrait 4 | 0.9% | Bloodtithe team damage per round, over the previous Portrait |
| Portrait 5 | 35.5% | Bloodtithe team damage per round, over the previous Portrait |

|  | 暴雨科算日记 |
| --- | --- |
| Tip | On the creator's scale for Portraits, 1 falls under "not really recommended" and 5 under "fairly recommended"; 5 doubles the buffs of Shadow Cloak. |
| Reason | Euphoria makes Portrait 1 less important: 2 rounds of Shadow Feast at Portrait 0 already cover Nautika's burst, unless high pressure leaves Nautika with Bloodtithe that cannot all be spent. |
| Reason | The 3 rounds of Portrait 1 do help in some cases: on Auto Combat, which cannot line the rotation up, or with arcanists who deal damage as the round starts, such as Anjo Nala's Ultimate and Beryl's follow-up attacks. |

|  | [雪霁霁_](https://www.bilibili.com/video/BV1GHCLzxEPx/) |
| --- | --- |
| Tip | Her Euphoria grants part of what Portrait 1 gives, and Portrait 1 still raises damage normally; with both, the effect lasts 3 rounds. |

## Psychubes

|  | [暴雨科算日记](https://www.bilibili.com/video/BV1KzUTz6EoP/) |
| --- | --- |
| Tip | In Bloodtithe and Ultimate teams, The Wandering Improviser: Nautika and Ultimate damage dealers want its Ultimate Might, up to 24% at full Amplification. Elsewhere The Dream-Eater's Dream; at full Portrait Embrace the Past is worth a look too. |
| Reason | What counts is HP: the more she has, the stronger her buffs. |

|  | [问就是操作解决](https://www.bilibili.com/video/BV1vfCLzcEEq/) |
| --- | --- |
| Tip | Asked which Psychube to give her, the creator answers: her own, The Wandering Improviser. |

## Resonance

|  | [暴雨科算日记](https://www.bilibili.com/video/BV1KzUTz6EoP/) |
| --- | --- |
| Tip | The creator uses Overindulgence as the Resonance Pattern. |

|  | [雪霁霁_](https://www.bilibili.com/video/BV1GHCLzxEPx/) |
| --- | --- |
| Tip | The creator strongly advises raising her Resonance and setting its Pattern to Overindulgence: all her mechanics depend on Max HP, her Euphoria adds a damage bonus that grows with her Max HP, and Resonance can only raise her own HP. |

|  | [麒麟Kt](https://www.bilibili.com/video/BV1CwC6zLEQD/) |
| --- | --- |
| Tip | In the Bloodtithe team she is second in line for Resonance, right after Nautika. |
| Tip | The Resonance Pattern the creator lists for her is Overindulgence. |

## Euphoria

|  | [暴雨科算日记](https://www.bilibili.com/video/BV1KzUTz6EoP/) |
| --- | --- |
| Tip | For a Bloodtithe team the creator calls her Euphoria a must. Players short of a general survival arcanist can consider it too. |
| Reason | Her Euphoria raises the Bloodtithe team's total damage by 44.8% in the creator's calculation. |
| Reason | With it, the team of Nautika and Semmelweis (both with Euphoria), Aisling and Rubuska is 1st in the creator's 10-round manual single-target ranking and 14th on Auto Combat. The manual list assumes an easy rotation, Portrait 0, Resonance 10 with a Pattern, fully amplified Psychubes and Afflatus advantage for the main damage dealer. |
| Reason | The creator stresses the extra round on her Ultimate's effect, which lengthens Nautika's damage window. Moxie storage for all allies also eases the team's cycle, and Bloodtithe Ultimates no longer count toward the hand limit. |

|  | [麒麟Kt](https://www.bilibili.com/video/BV1CwC6zLEQD/) |
| --- | --- |
| Reason | Her Euphoria is worth about 2,465 HP (1,040 base HP and 18%), more than raising her Resonance from 10 to 15 (2,289); her own Max HP on entering battle also raises the cap of Shadow Cloak. |
| Reason | From Euphoria level 1, every 200 Shadow Cloak gives 1% Critical DMG, Incantation Might and Ultimate Might; at full Portrait every 100 does. |
| Reason | At Euphoria level 4 the buff of her Ultimate lasts one round longer, 2 rounds at Portrait 0, and gives its target up to 60% DMG Bonus, reached in full if she has 20,000 Max HP when she casts it. |

|  | [问就是操作解决](https://www.bilibili.com/video/BV1vfCLzcEEq/) |
| --- | --- |
| Tip | The creator tells Bloodtithe players to unlock her Euphoria outright. Others can consider it for how well she keeps a team alive, as a general survival pick. |
| Reason | By the creator's rough figure, given for reference only, her Euphoria is an overall gain of about 40% to 50%. |

## Teams

|  | [暴雨科算日记](https://www.bilibili.com/video/BV1KzUTz6EoP/) |
| --- | --- |
| Tip | When choosing teammates, the creator looks first for arcanists who gain from both Ultimate Might and Incantation Might. |
| Tip | With Recoleta or Igor as main damage dealer, or with Liang Yue, she can stand in with Euphoria for a missing Narcissus. |

### Bloodtithe team

|  | 暴雨科算日记 |
| --- | --- |
| Members | [Nautika](/arcanists/nautika/) + Aisling + [Rubuska](/arcanists/rubuska/) + [Semmelweis](/arcanists/semmelweis/) or [Sentinel](/arcanists/sentinel/) or [Rhiannon](/arcanists/rhiannon/) |
| Note | Semmelweis with Euphoria, or Sentinel or Rhiannon at high Portraits. |

### Ultimate team

|  | 暴雨科算日记 |
| --- | --- |
| Members | [Ms. Stranger](/arcanists/ms-stranger/) + [Rhiannon](/arcanists/rhiannon/) + [Recoleta](/arcanists/recoleta/) or [Moldir](/arcanists/moldir/) + [Rubuska](/arcanists/rubuska/) |
| Note | Recoleta at Portrait 1 with Euphoria is the better pick; Moldir and Rubuska with Euphoria. |

### Shift team

|  | 暴雨科算日记 |
| --- | --- |
| Members | Evelyn + [Centurion](/arcanists/centurion/) + [Shamane](/arcanists/shamane/) + [Rubuska](/arcanists/rubuska/) |
| Note | Centurion, Shamane and Rubuska with Euphoria. |

### Bloodtithe team

|  | [麒麟Kt](https://www.bilibili.com/video/BV1CwC6zLEQD/) |
| --- | --- |
| Members | [Nautika](/arcanists/nautika/) + Aisling + [Rubuska](/arcanists/rubuska/) + [Semmelweis](/arcanists/semmelweis/) or [Rhiannon](/arcanists/rhiannon/) |
| Note | Nautika, Aisling and Rubuska are the fixed three; Rhiannon only with high Portraits and Afflatus advantage. |

| Arcanist | Psychube (麒麟Kt) | Note |
| --- | --- | --- |
| Rubuska | The Wandering Improviser | Her own Psychube. |

## Card play

|  | [春风满马](https://www.youtube.com/watch?v=afrg5-vvA-U) |
| --- | --- |
| Tip | Her Euphoria lengthens her Ultimate buff from 1 round to 2; at Portrait 1 it lasts 3, and the AP saved can go into more Bloodtithe. |

|  | [雪霁霁_](https://www.bilibili.com/video/BV1GHCLzxEPx/) |
| --- | --- |
| Tip | With her Euphoria, her first incantation burns the whole team's HP, as Nautika's does; hers takes 10% of current HP. When the team is short on its Ultimate cycle, playing it gives the most. |

|  | [麒麟Kt](https://www.bilibili.com/video/BV1CwC6zLEQD/) |
| --- | --- |
| Tip | From Euphoria level 2 her attack card burns 10% of the whole team's current HP, so it is usable but no priority: Nautika's Martyr of the Abyss at rank 1 and Semmelweis's Ultimate burn 20% of it, the former up to 20% of Nautika's own Max HP per ally. |
