---
title: "Lorelei guide"
description: "The strength and play of Lorelei were evaluated by 春风满马 in version 1.9."
aliases:
  - "羅蕾萊攻略"
  - "ローレライ攻略"
  - "로렐라이 공략"
  - "罗蕾莱攻略"
appliesTo: "Version 1.9, CN server; 1 guide by 春风满马 (Bilibili, published 2024-06-01; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未来1999】手牌检索？挂机辅助！——罗蕾莱0塑造全面评测丨强度简评 技能解析 出牌思路 配队＆心相＆共鸣 (Bilibili, 春风满马, 2024-06-01)"
    url: https://www.bilibili.com/video/BV1Uw4m1i7Pf/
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

|  | [春风满马](https://www.bilibili.com/video/BV1Uw4m1i7Pf/) |
| --- | --- |
| Reason | In Limbo and Mane's Bulletin she does only modestly; in the roguelike mode she does fairly well. |
| Reason | She is a counter card for particular modes, with some gap between her floor and her ceiling. |
| Reason | Her ATK, Reality and Mental DEF and HP are all near the bottom, perhaps the price of her very high Critical Technique. |
| Reason | Like Lucy she has low ATK and high crit, but she lacks the self ATK boost that makes that style work for Lucy. |
| Reason | On stats alone her damage is doubtful and her survivability is poor. |
| Reason | Her weak base ATK all but caps the damage of the Ultimate she relies on, so in regular modes plain support may be the better use of a Portrait 0 Lorelei than damage. |
| Reason | At Portrait 0 she is a classic hands-off buffer; her damage chain of Insight 2, Insight 3 and the Ultimate cannot be counted on. |
| Tip | A new player can lean on her through the early stretch, and she does a decent job there. |
| Tip | Veterans who already have a mature team need not raise her if they only play Limbo, Mane's Bulletin and other permanent modes. |
| Reason | In the roguelike mode most Catalysts and some Artefacts deal extra cards, which raises her Ultimate damage and makes Insight 1 give a chosen effect more steadily or more often. |
| Reason | Under the roguelike Clamor rules a 5-star costs half the points of a 6-star, so the same cap fits more 5-stars and freer combinations. |
| Reason | Her strength fits her 5-star rarity, and among 5-star arcanists she counts as excellent. |
| Reason | She covers hands-off buffing, DMG Bonus, Critical DMG and damage reduction at once, which puts her among the better 5-star arcanists, though strong 6-star supports are plentiful. |

## Incantations and Insight

|  | [春风满马](https://www.bilibili.com/video/BV1Uw4m1i7Pf/) |
| --- | --- |
| Tip | Her kit splits into support (Insight 1 and both incantations) and damage (Insight 2, Insight 3 and the Ultimate). |
| Reason | Insight 1 is the core of her support: it gives buffs without costing an action. |
| Reason | Of the three Insight 1 effects, DMG Bonus for the team is in most cases the best and the cut to enemy DMG Bonus the worst, since battles are about killing enemies fast within the round limit. |
| Reason | The Critical Rate effect sits in the middle: crit is an expected value that pays only when it lands, less steady than DMG Bonus. |
| Reason | One effect on its own is average, worth about half a rank-1 buff or debuff card. |
| Reason | Its strength lies in stacking: when two or all three of attack, buff and debuff incantations tie for the most in the Spelldock, Insight 1 triggers each of their effects. |
| Reason | All three at once is worth about 1.5 rank-1 cards but takes luck; getting two is not hard. |
| Reason | Insight 1 raising your DMG Bonus and cutting the enemy's together is worth about one rank-1 buff card, and it fires at round start without using an action. |
| Reason | Compared with Insight 1, both of her incantations give up too much of their multiplier for survival. |
| Reason | On the Shore has a below-standard multiplier, traded for the Weakness that lowers enemy damage. |
| Reason | For offence alone On the Shore trails the first incantation of Avgust: same multiplier, but that one gives allies 2 rounds of DMG Bonus instead of a one-off cut to the enemy. |
| Reason | With her low HP and DEF, the Weakness from On the Shore shores up her own survival and the team's. |
| Reason | The Call of the Sea is a variant of Hide and Seek of Twins Sleep, and slightly better. |
| Reason | Its 2 rounds of DMG Taken Reduction usually beat a one-off Weakness and protect her and her allies better. |
| Reason | Its 25% Critical DMG is a little below the 30% Critical DEF cut of Hide and Seek at full Portrait, but as a buff on allies it does not overwrite the Critical DEF debuffs of Tooth Fairy or Isolde and stacks with them. |
| Reason | Her damage side centres on the Ultimate, which Insight 2 and Insight 3 both serve. |
| Reason | The Critical Rate from Insight 2 is mostly there to make Insight 3 trigger more often, and the Moxie from Insight 3 brings the next Ultimate sooner. |
| Reason | Her Ultimate has a low base multiplier but a very good bonus system, which pays off well beside an arcanist such as Windsong who adds extra attack cards. |
| Reason | What Insight 1 gives depends on steering the hand types, and in the end on luck. |
| Reason | Overall On the Shore loses a little value and The Call of the Sea is middling, though both give some protection. |

## Portrait

|  | [春风满马](https://www.bilibili.com/video/BV1Uw4m1i7Pf/) |
| --- | --- |
| Reason | Once her Portrait level catches up, her damage side should come good. |

## Psychubes

|  | [春风满马](https://www.bilibili.com/video/BV1Uw4m1i7Pf/) |
| --- | --- |
| Tip | As a support at Portrait 0, give her a general-purpose Psychube first: His Bounden Duty, Her Second Life or a fully Amplified Silent Gaze. |
| Reason | Their passives keep her or the whole team alive, and the ATK they carry, as a high base value or a stat line, offsets her mediocre ATK. |
| Tip | If you insist on her dealing damage, look for Psychubes with Ultimate Might, such as Brave New World, which most sub damage dealers and supports can use. |
| Tip | Against enemies without an Afflatus advantage, Balance, Please is an option for its passive damage boost. |
| Tip | Her Bright Future also works on her if you already have one levelled and fully Amplified, but she is no reason to raise one from scratch. |

## Resonance

|  | [春风满马](https://www.bilibili.com/video/BV1Uw4m1i7Pf/) |
| --- | --- |
| Tip | Resonance goes one of two ways, each laid out for levels 9 and 10: mainly ATK with survival stats for support, or mainly ATK with crit for damage. |
| Tip | Neither layout is strictly better; use the one your team needs. |

## Teams

|  | [春风满马](https://www.bilibili.com/video/BV1Uw4m1i7Pf/) |
| --- | --- |
| Tip | In the roguelike mode, set her as the Aider of an arcanist with good stats but an ordinary Ultimate, such as A Knight, and at full Moxie have that arcanist cast her Ultimate. |
| Reason | That way the Ultimate gets the other arcanist's stats and her bonus system at once. |
| Tip | At Portrait 0 she is a support giving Critical Rate, Critical DMG and DMG Bonus, so a three-arcanist team adds a main damage dealer and a healer. |
| Tip | A four-arcanist team can simply be any three-arcanist team plus a second main damage dealer: it gives up stacking buffs at the start but is easy to build and keeps DMG Bonus steady. |

### Windsong and Vila team

|  | 春风满马 |
| --- | --- |
| Members | [Windsong](/arcanists/windsong/) + [Lorelei](/arcanists/lorelei/) + [Vila](/arcanists/vila/) |
| Note | Windsong deals the damage, Lorelei buffs, and Vila heals and adds buff cards and crit buffs. |
| Reason | Windsong gains many attack cards per round, which makes her the best partner: her Precast Incantations reliably trigger the DMG Bonus of Insight 1 and raise the multiplier of Lorelei's Ultimate. |
| Reason | Windsong has high crit and turns overflow Critical Rate into Critical DMG, so she makes full use of Lorelei's buffs. |
| Reason | Beating Heart and the Ultimate of Vila are buff cards, which raises the chance that Insight 1 gives Critical Rate; with a lucky opening all three bonuses can apply. |
| Reason | Vila also buffs Critical Rate and Critical DMG, which together with Lorelei lifts what Windsong gets from crits. |

### Windsong and Tooth Fairy team

|  | 春风满马 |
| --- | --- |
| Members | [Windsong](/arcanists/windsong/) + [Lorelei](/arcanists/lorelei/) + [Tooth Fairy](/arcanists/tooth-fairy/) |
| Note | A variant of the Vila team with Tooth Fairy as the healer. |
| Reason | Swapping Vila for Tooth Fairy gives Windsong less damage support but stacks her Measure faster. |
| Tip | Watch the number of debuff cards in hand more closely. |

### Spathodea and Tooth Fairy team

|  | 春风满马 |
| --- | --- |
| Members | [Spathodea](/arcanists/spathodea/) + [Lorelei](/arcanists/lorelei/) + [Tooth Fairy](/arcanists/tooth-fairy/) |
| Note | Spathodea deals single-target damage and adds an attack and a buff card, Lorelei buffs, and Tooth Fairy heals. |
| Tip | Without Windsong, this is the team to build instead. |
| Reason | Spathodea cannot produce several attack cards a round like Windsong, but she does add one, and her single-target damage holds up. |
| Reason | One incantation of Spathodea is a buff card, so this team has a good chance of the Critical Rate effect of Insight 1. |

### High-crit main damage dealer team

|  | 春风满马 |
| --- | --- |
| Members | [Kaalaa Baunaa](/arcanists/kaalaa-baunaa/) or [Melania](/arcanists/melania/) or [A Knight](/arcanists/a-knight/) or [Centurion](/arcanists/centurion/) + [Lorelei](/arcanists/lorelei/) + [Vila](/arcanists/vila/) or [Tooth Fairy](/arcanists/tooth-fairy/) |
| Note | Any high-crit main damage dealer fills the first slot, Lorelei buffs, and Vila or Tooth Fairy heals. |
| Tip | This one asks even less: the main damage dealer needs no Precast Incantations, only high crit. |
| Tip | With Kaalaa Baunaa or Melania as the main damage dealer, Vila is the best healer; without her, Tooth Fairy also works. |

### Windsong four-arcanist team

|  | 春风满马 |
| --- | --- |
| Members | [Windsong](/arcanists/windsong/) + [Lorelei](/arcanists/lorelei/) + [Vila](/arcanists/vila/) + [Semmelweis](/arcanists/semmelweis/) or [Kakania](/arcanists/kakania/) |
| Note | A team for raising the ceiling: Windsong deals the damage and the other three back her; Kakania is the first pick for the fourth slot, with Semmelweis as the swap. |
| Reason | A fourth support whose incantations are an attack card and a buff card makes sure Insight 1 gives both DMG Bonus and Critical Rate from the start. |
| Tip | Prefer a fourth support whose buffs overlap little with Lorelei's. |
| Reason | The buff card of Kakania gives Windsong ATK, and with the damage buffs of Vila and Lorelei three arcanists carry one. |
| Reason | Semmelweis can take that slot and boosts team damage no less than Kakania. |
| Tip | The DMG Bonus buff from Effective Means of Semmelweis and the one from Lorelei's Insight 1 overwrite each other. |

## Card play

|  | [春风满马](https://www.bilibili.com/video/BV1Uw4m1i7Pf/) |
| --- | --- |
| Tip | Everyone has attack incantations, and Spathodea, Marcus or Windsong can add more through Precast Incantations; her own two incantations supply the scarcer buff and debuff cards. |
| Tip | Steer the hand types deliberately in battle and Insight 1 pays off reliably. |
| Tip | Normally, play off some copies of On the Shore so that debuff cards are never the single largest type in the Spelldock. |
| Tip | Against heavy enemy damage, keep a few copies of On the Shore or refresh for it with Unfinished Tune, so Insight 1 lowers enemy damage. |
| Tip | One cast of The Call of the Sea every 2 rounds, starting on round 1, is enough. |
| Tip | Cast her Ultimate whenever it is ready: the incantation types change its bonus too little to be worth planning around. |
| Tip | With Windsong on the team, cast Lorelei's Ultimate before Windsong's in the same round where possible. |
