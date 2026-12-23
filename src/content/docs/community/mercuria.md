---
title: "Mercuria guide"
description: "The strength and play of Mercuria were evaluated by 春风满马 in version 2.0."
aliases:
  - "環狀水星攻略"
  - "マーキュリア攻略"
  - "머큐리아 공략"
  - "环状水星攻略"
appliesTo: "Version 2.0, CN server; 1 guide by 春风满马 (Bilibili, published 2024-07-18; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未来1999】「新力场」下的泛用辅助？——环状水星0塑造全面评测丨机制详解 技能解析 角色定位 心相＆共鸣 (Bilibili, 春风满马, 2024-07-18)"
    url: https://www.bilibili.com/video/BV1Fr421M7Fo/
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

|  | [春风满马](https://www.bilibili.com/video/BV1Fr421M7Fo/) |
| --- | --- |
| Tip | Mercuria is a Spirit support who gives DMG Bonus, Critical Rate, Critical DMG, Incantation Might and more, and through Rank Up lets allies' incantations count as a rank higher. |
| Reason | Besides her strong support, she deals respectable damage of her own. |
| Reason | She is in effect a follow-up support for Marcus, but she does not need Marcus to work. |
| Reason | Her stacks are not hard to build, so she can join many teams on her own: her 9-stack Critical DMG buff comes easily, and with Rank Up and Self-Focusing kept up, her Incantation Might buff part of the time. |
| Reason | Any arcanist who plays high-rank cards often or steadily benefits from her, not Marcus alone; she is the core of high-rank teams because her kit raises what the whole high-rank playstyle earns and how many teams can use it. |
| Reason | She is the Isolde of high-rank teams: as Burn teams were complete only once Isolde arrived, high-rank teams took their final shape with her. |
| Tip | She enters a team as its sub damage dealer. |
| Reason | Her lift to high-rank teams works through her teammates' mechanics, so it is more indirect than the direct lift Isolde gives Burn teams. |
| Reason | Rank Up still has much untapped potential, above all in modes whose buffs reward high-rank incantations. |

## Incantations and Insight

|  | [春风满马](https://www.bilibili.com/video/BV1Fr421M7Fo/) |
| --- | --- |
| Reason | Her Insight 1 is her main source of Cosmic Energy and asks very little: any incantation with a rank cast by any ally, herself included, counts, healing and buff cards too, so a team of three easily gets 6 stacks a round. |
| Reason | A rank-1 Self-Focusing alone brings 6 stacks, 4 from the card and 2 from her Insight 1, a remarkably fast way to stack. |
| Reason | Rank Up pays off with arcanists and stages that reward high-rank incantations: with it, the multiplier of Vila's Song of Passion gains more and the Moxie of Marcus's Perusal triggers more often. |
| Reason | Rank Up also strengthens her own Insight 1, Insight 3 and first incantation; under it, allies' incantations bring her more Cosmic Energy. |
| Reason | The extra Moxie of her Insight 3 needs two rank-3 incantations in a round, which with true rank 3 alone practically requires Marcus; Rank Up lowers that bar, so Moxie, her Ultimate and Rank Up keep feeding one another. |
| Reason | Of her first incantation, Rank Up boosts the extra multiplier it gains per rank 2 or 3 incantation in the AP Area: allies' incantations then count from rank 2, so that bonus applies far more often. |
| Reason | The buff that comes easily is the 9-stack Critical DMG one; with Rank Up active and Self-Focusing kept up throughout, the 16-stack Incantation Might buff is secured for part of the time. |

## Psychubes

| Item | Gain ([春风满马](https://www.bilibili.com/video/BV1Fr421M7Fo/)) | Conditions |
| --- | --- | --- |
| Starlight Wellspring | 111.59% against one enemy, 111.28% against two, 111.11% against three | warmed up, marked (满) (full); DPM as a percentage of the bar for Starlight Wellspring with no 满 (full) mark, which the chart labels 100%* |
| Starlight Wellspring | 104.46% against one enemy, 104.34% against two, 104.27% against three | warmed up; DPM as a percentage of the bar for Starlight Wellspring with no 满 (full) mark, which the chart labels 100%* |
| Starlight Wellspring | 103.57% against one enemy, 103.47% against two, 103.42% against three | marked (满) (full); DPM as a percentage of the bar for Starlight Wellspring with no 满 (full) mark, which the chart labels 100%* |
| Balance, Please | 90.01% against one enemy, 90.12% against two, 90.18% against three | marked (满) (full); DPM as a percentage of the bar for Starlight Wellspring with no 满 (full) mark, which the chart labels 100%* |
| Another Story | 83.08% against one enemy, 83.19% against two, 83.24% against three | marked (满) (full); DPM as a percentage of the bar for Starlight Wellspring with no 满 (full) mark, which the chart labels 100%* |
| Balance, Please | 81.70% against one enemy, 75.29% against two, 81.86% against three | DPM as a percentage of the bar for Starlight Wellspring with no 满 (full) mark, which the chart labels 100%* |
| Brave New World | 78.85% against one enemy, 77.08% against two, 76.13% against three | marked (满) (full); DPM as a percentage of the bar for Starlight Wellspring with no 满 (full) mark, which the chart labels 100%* |
| His Bounden Duty | 78.24% against one enemy, 76.14% against two, 75.03% against three | DPM as a percentage of the bar for Starlight Wellspring with no 满 (full) mark, which the chart labels 100%* |
| Silent Gaze | 77.36% against one enemy, 75.29% against two, 74.19% against three | marked (满) (full); DPM as a percentage of the bar for Starlight Wellspring with no 满 (full) mark, which the chart labels 100%* |
| Another Story | 76.85% against one enemy, 76.95% against two, 77.00% against three | DPM as a percentage of the bar for Starlight Wellspring with no 满 (full) mark, which the chart labels 100%* |
| Brave New World | 75.79% against one enemy, 74.95% against two, 74.51% against three | DPM as a percentage of the bar for Starlight Wellspring with no 满 (full) mark, which the chart labels 100%* |
| Her Second Life | 73.24% against one enemy, 71.28% against two, 70.24% against three | DPM as a percentage of the bar for Starlight Wellspring with no 满 (full) mark, which the chart labels 100%* |

|  | 春风满马 |
| --- | --- |
| Tip | Simply take her exclusive Starlight Wellspring. |
| Reason | Its base stats and substat are good, and its passive alone adds Critical Rate, Incantation Might and Ultimate Might; how versatile it is matters little, but it matters a great deal to her. |
| Tip | If you lack the resources to build her exclusive yet and have a well-built, highly amplified Balance, Please, use that for now. |
| Reason | Balance, Please deals clearly less than her exclusive but is more versatile, fitting several Spirit and Intellect 6-star arcanists, so it is good value. |
| Tip | Next come Psychubes with Ultimate Might as a stat, Another Story and Brave New World. |
| Reason | On her, Another Story loses its Incantation Might effect, but Rank Up lets it stack its DMG Bonus quickly, which is a sound approach too. |
| Tip | With Brave New World, try to spend its post-Ultimate buff on her high-multiplier first incantation for good damage. |
| Tip | With none of these, general Psychubes such as His Bounden Duty, Her Second Life or a fully amplified Silent Gaze serve as a last choice. |

## Resonance

|  | [春风满马](https://www.bilibili.com/video/BV1Fr421M7Fo/) |
| --- | --- |
| Tip | Her Resonance layouts for levels 9 and 10 push Critical Rate and Critical DMG as high as possible. |
| Reason | Her Critical Technique is high, and her own buffs include Critical Rate and Critical DMG. |
| Tip | Unlocking a Resonance Pattern for her is low priority. |
| Tip | If you do, consider Hyperphrenia, an all-round boost, or Elucidation, a damage-focused one; Hyperphrenia is the recommended pick. |
| Reason | Her DEF is decent, but her job goes beyond damage: Cosmic Energy is a Force Field that vanishes when she leaves the field, so if she falls the team loses its DMG Bonus, and a sturdier body is safer. |
| Tip | A first alternative layout is worth it only when the buffs of Vila go to her and she takes on part of the damage. |
| Tip | A second alternative layout serves when Tooth Fairy in the team gives Critical Rate and Critical DMG, to keep crits from overflowing. |
| Tip | Both alternative layouts are rarely needed; in most cases keep the Critical Rate and Critical DMG layout. |

## Teams

|  | [春风满马](https://www.bilibili.com/video/BV1Fr421M7Fo/) |
| --- | --- |
| Reason | Ranked follow-ups that fire on their own also add Cosmic Energy, such as the incantations Windsong and Kaalaa Baunaa cast after their Ultimates, the Conservation of Energy of Lucy and the Bottoms Up of Jiu Niangzi. |
| Reason | She supplies the Critical Rate that Marcus always lacked, which Vila alone could not make reliable. |
| Reason | She raises the payoff of the rank-up effects that Marcus and Vila provide, while the high-rank incantations of Marcus speed up her Cosmic Energy stacking. |
| Reason | The Rank Up from her Ultimate all but removes the warm-up of Another Story, the exclusive Psychube of Marcus, whose one weak spot was short fights. |
| Reason | What Marcus mainly adds for her is keeping up the extra 1 Moxie per round once her Ultimate has given Rank Up. |
| Tip | Choose teammates whose kits reward ranking up or who cast high-rank cards fairly steadily, since her kit rewards high-rank cards. |
| Tip | Arcanists with frequent follow-ups are also worth taking: her stacks drop at round start before her Insight 3 checks them, so a thin previous round can break the buffs. |
| Tip | Arcanists with high Critical Technique who need Incantation Might, such as Kaalaa Baunaa, Centurion and A Knight, are also good partners for her: she is not limited to the teams with the closest synergy. |

### Marcus team of three

|  | 春风满马 |
| --- | --- |
| Members | [Marcus](/arcanists/marcus/) + [Mercuria](/arcanists/mercuria/) + [Vila](/arcanists/vila/) |
| Note | Marcus deals the damage, Mercuria gives buffs and Rank Up, and Vila adds Critical buffs, multipliers, Eureka and Moxie. |
| Reason | The Afflatus of Vila and Mercuria meets the condition for Marcus to gain Perusal. |
| Reason | Marcus ranks up her own cards and Rank Up lifts them further, so Perusal's Moxie and the Song of Passion multiplier trigger more, which in turn speeds Cosmic Energy and Moxie for Mercuria. |
| Reason | Mercuria gives Marcus the DMG Bonus, Critical DMG and Incantation Might she needs, and Self-Focusing together with the Song of Generosity or Song of Passion of Vila makes up the naturally low Critical Rate of Marcus. |
| Tip | Use the Eureka and Moxie from the Song of Inspiration of Vila to get high-rank incantations for Marcus and stop her Moxie overflowing, or give them to Vila herself or to Mercuria when needed to keep Ultimates coming. |

### Lucy team of three

|  | 春风满马 |
| --- | --- |
| Members | [Lucy](/arcanists/lucy/) + [Mercuria](/arcanists/mercuria/) + [Kakania](/arcanists/kakania/) |
| Note | Lucy deals the damage, Mercuria gives buffs, and Kakania raises the ATK of Lucy. |
| Reason | Lucy also suits her as main damage dealer: Conservation of Energy is a rank-2 follow-up that also fires on kills, so fights snowball, and against many enemies Cosmic Energy builds quickly. |
| Reason | Of the buffs of Mercuria, DMG Bonus, Critical DMG and Incantation Might are just what Lucy wants. |
| Tip | In this team of three, leave Vila out of the healer slot, even though her very high multipliers are tempting. |
| Reason | Three slow starters make short fights drag, and crits would overflow: Lucy already has high Critical Technique and Critical Rate from her exclusive Psychube, and Mercuria adds more. |
| Reason | Kakania raises ATK directly, which makes up the low base ATK of Lucy. |

### Jiu Niangzi team of three

|  | 春风满马 |
| --- | --- |
| Members | [Jiu Niangzi](/arcanists/jiu-niangzi/) + [Mercuria](/arcanists/mercuria/) + [Vila](/arcanists/vila/) or [Tooth Fairy](/arcanists/tooth-fairy/) |
| Note | Jiu Niangzi deals the damage, Mercuria gives buffs and Rank Up, and Vila or Tooth Fairy heals. |
| Reason | Rank Up counts twice for Jiu Niangzi: on her second incantation and on the automatic follow-up it triggers through Tipsy, so one such card brings at least 6 stacks. |
| Reason | Jiu Niangzi suits short fights with three better than Lucy, and as a Natural Afflatus arcanist she gives Mercuria 1 more Moxie at the start, for an earlier Ultimate and a shorter fight. |
| Reason | Jiu Niangzi profits from every one of the four damage buffs of Mercuria, and three of them also speed up her Liquor. |
| Tip | Vila is the better healer here; without her, take Tooth Fairy or another healer. |

### Windsong team of three

|  | 春风满马 |
| --- | --- |
| Members | [Windsong](/arcanists/windsong/) + [Mercuria](/arcanists/mercuria/) + [Vila](/arcanists/vila/) |
| Note | Windsong deals the damage, while Mercuria and Vila together give her Critical buffs, multipliers, DMG Bonus and Incantation Might. |
| Reason | Each support gets the starting Moxie her Insight asks for: Mercuria counts Natural Afflatus allies, which Windsong and Vila are, and Vila wants Mental DMG dealers, which Windsong and Mercuria are. |
| Reason | Vila and Mercuria together give Windsong high Critical Rate and Critical DMG, and Song of Passion adds extra multiplier to her incantations. |
| Reason | Mercuria gives the DMG Bonus and Incantation Might that Windsong likes most, and the Ultimate of Windsong releases a burst of incantations that piles up Cosmic Energy at once. |

### Marcus team of four

|  | 春风满马 |
| --- | --- |
| Members | [Marcus](/arcanists/marcus/) + [Mercuria](/arcanists/mercuria/) + [Vila](/arcanists/vila/) + [Kakania](/arcanists/kakania/) or [Lucy](/arcanists/lucy/) |
| Note | The team of three with Kakania as a further support for Marcus, or Lucy as a second damage dealer. |
| Reason | With Kakania it becomes a luxury line-up of three supports around one damage dealer, giving Marcus ATK, Critical Rate, Critical DMG, DMG Bonus, Incantation Might and extra multipliers. |
| Reason | Survival takes care of itself here, since Kakania with Vila is among the strongest defensive pairings. |
| Tip | Putting Lucy in the slot of Kakania gives a harder-hitting team with two damage dealers, in which Lucy sweeps groups of enemies and Marcus handles rank-ups and last hits. |
| Reason | With Lucy, Cosmic Energy builds faster and the frequent Eureka and Moxie gains of Marcus recharge Lucy; the one cost is that Mercuria misses part of her starting Moxie. |

### Lucy team of four

|  | 春风满马 |
| --- | --- |
| Members | [Lucy](/arcanists/lucy/) + [Mercuria](/arcanists/mercuria/) + [Vila](/arcanists/vila/) + [Kakania](/arcanists/kakania/) |
| Note | A variant of the team in which three supports carry one damage dealer, with Lucy as that damage dealer in place of Marcus. |
| Reason | With Lucy as the damage dealer, the team hits harder, at some possible cost to how fast Cosmic Energy builds. |
| Reason | Under Rank Up every follow-up of Lucy counts as rank 3 and receives the extra 200% multiplier of Song of Passion. |

### Jiu Niangzi team of four

|  | 春风满马 |
| --- | --- |
| Members | [Jiu Niangzi](/arcanists/jiu-niangzi/) + [Mercuria](/arcanists/mercuria/) + [Vila](/arcanists/vila/) + [6](/arcanists/6/) |
| Note | The Jiu Niangzi team of three with 6, whose rank-ups and buffs feed Mercuria and Jiu Niangzi. |
| Reason | The rank-ups from 6 help Mercuria stack Cosmic Energy, and the buffs of 6 help Jiu Niangzi build Liquor. |
| Tip | Take 6 rather than An-an Lee here, so that Vila gets all the starting Moxie of her Insight, even though Mercuria then starts with 1 Moxie less. |
| Reason | The Rank Up from the Ultimate of Mercuria can wait; opening Song of Passion comes first. |

### Windsong team of four

|  | 春风满马 |
| --- | --- |
| Members | [Windsong](/arcanists/windsong/) + [Mercuria](/arcanists/mercuria/) + [Vila](/arcanists/vila/) + [An-an Lee](/arcanists/an-an-lee/) or [Kakania](/arcanists/kakania/) or [6](/arcanists/6/) |
| Note | The Windsong team of three with a fourth member who ranks up cards or buffs: An-an Lee, Kakania or 6. |
| Reason | The self rank-up of An-an Lee, whether she uses the cards or passes them to allies by reshuffling, helps Mercuria stack Cosmic Energy. |
| Reason | As a Natural Afflatus arcanist, An-an Lee lets Mercuria take the full 3 starting Moxie. |
| Reason | The DMG Bonus that An-an Lee gives is a welcome extra, as it adds to that of Mercuria instead of replacing it. |
| Tip | The fourth slot is not fixed: Kakania, 6 or another sub damage dealer or support also works. |

## Card play

|  | [春风满马](https://www.bilibili.com/video/BV1Fr421M7Fo/) |
| --- | --- |
| Reason | Cosmic Energy from each incantation applies at once and raises the DMG Bonus of the cards played after it. |
| Tip | With her in the team, play support and healing cards first and damage cards last. |
| Tip | Do not cast Self-Focusing in back-to-back turns: the new cast replaces its Critical Rate buff and part of the value is lost. |
| Tip | The 9-stack Critical DMG buff of her Insight 3 is easy to keep at high uptime, even with only three arcanists: a Self-Focusing every 2 rounds does it. |
