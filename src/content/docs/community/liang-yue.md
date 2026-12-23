---
title: "Liang Yue guide"
description: "The strength and play of Liang Yue were evaluated by 春风满马 in version 2.5."
aliases:
  - "梁月攻略"
  - "양월 공략"
appliesTo: "Version 2.5, CN server; 1 guide by 春风满马 (Bilibili, published 2025-01-16; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未来1999】追击+升阶+异常！功能最多的一集！0塑造梁月角色评测｜强梁机制 技能解析 角色定位 配队组合 心相共鸣 (Bilibili, 春风满马, 2025-01-16)"
    url: https://www.bilibili.com/video/BV1HAwVeKEAG/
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

|  | [春风满马](https://www.bilibili.com/video/BV1HAwVeKEAG/) |
| --- | --- |
| Tip | Liang Yue brings a wide set of functions, from Immunity and damage reduction to longer statuses and incantation rank-ups, and deals damage herself through extra actions. |
| Reason | All her support comes from her Ultimate, yet she has no Moxie generation and must build it one card at a time. |
| Reason | As a support in existing teams she fails: no main damage dealer can spare enough actions for her to charge the Ultimate, and without it she does almost nothing. |
| Reason | As main damage dealer she has a good ceiling but is extremely hard to play. |
| Reason | The effort pays: with a perfect card order she can deal fully 50% more than auto battle. |
| Reason | The last arcanist this demanding of manual play was Windsong. |

## Incantations and Insight

|  | [春风满马](https://www.bilibili.com/video/BV1HAwVeKEAG/) |
| --- | --- |
| Reason | Bane of All Evil · Justice buffs itself very strongly and deals the highest damage in ordinary teams. |
| Reason | With only her own Poison and Burn on the target, Bane of All Evil · Peace gains only a middling damage bonus. |
| Reason | Poison and Burn from teammates count too: a Poison team stacks 20 to 30 Poison, giving the Peace form a 200% to 300% DMG Bonus and the highest ceiling in special teams. |
| Reason | Bane of All Evil · Balance hits weaker, but the Swift Resolve it grants is strong: at two stacks, 4 talons in total trigger a Bane. |
| Reason | One Ultimate usually yields two Banes of All Evil, three with Anjo Nala and Flutterpage, about 800% to 1200% AoE in total: strong on damage alone. |
| Reason | Guardian's Resolve stacks to 30 for 24% damage reduction, a very good figure. |
| Tip | Guardian's Resolve lasts only two rounds per application; reaching 30 stacks takes Banish Evil extending it for the whole team. |
| Reason | At rank 3, Banish Evil hits for 500% with 80% Penetration Rate, far above the norm, and during Arise, Qiangliang! the red zone (the three rightmost cards) ranks it up easily. |
| Reason | Cast by hand, Banish Evil is not an extra action and misses buffs such as Flutterpage's Adieu, Mother Earth, so its damage falls behind even a healer with extra actions such as Fatutu. |
| Tip | So Banish Evil mostly serves to build Moxie. |
| Reason | Bless Life's Guardian's Blessing fires Banish Evil as an extra action, which does benefit from extra-action damage buffs. |

## Psychubes

|  | [春风满马](https://www.bilibili.com/video/BV1HAwVeKEAG/) |
| --- | --- |
| Tip | Her first and most recommended choice is her signature Psychube Ready on Call. |
| Reason | Its stacks come easily: an extra action stacks Critical Rate if she has cast Banish Evil that round and Critical DMG if she has cast Bless Life that round, and Bless Life triggers extra actions readily, while Arise, Qiangliang! often brings a Bane every round. |
| Reason | The stacks are permanent and fill up about 3 to 4 rounds into a battle. |
| Reason | Full stacks give 40% Critical Rate and 48% Critical DMG in total, added straight to her stats, so Adieu, Mother Earth converts them too. |
| Tip | Outside the City is a good second choice; if you have one built already, use it. |
| Reason | It stacks just as easily and at full stacks gives 28% Critical Rate and 50% Critical DMG, only slightly behind the signature Psychube. |
| Tip | Without Flutterpage in the team, a general Incantation Might Psychube such as Blasphemer of Night fills in a damage multiplier. |
| Tip | New players short of resources for a 6-star Psychube can consider the 5-star Yearning Desire. |

## Resonance

|  | [春风满马](https://www.bilibili.com/video/BV1HAwVeKEAG/) |
| --- | --- |
| Tip | The recommended Resonance layouts are one at level 13 and one at level 10. |
| Tip | For the Resonance Pattern, Genuinity raises Incantation Might. |

## Teams

|  | [春风满马](https://www.bilibili.com/video/BV1HAwVeKEAG/) |
| --- | --- |
| Reason | Flutterpage is her best teammate: her main damage comes from extra actions, which Adieu, Mother Earth boosts. |
| Reason | Flutterpage also supplies her most precious resource, actions, so she gathers more talons and Banes during her Ultimate and plays from the overlap zone more often. |
| Tip | Flutterpage's Continuous Action is a Pos Status, so playing its card from the green zone adds a round and doubles her action supply. |
| Reason | On the round she casts the Ultimate the zones do not appear yet, so the 3-round Arise, Qiangliang! gives only 2 rounds of rank-ups and extensions. |
| Tip | Bind Anjo Nala to her: Anjo Nala's Ultimate makes her cast her own Ultimate before cards are played, so the zones apply that round and Arise, Qiangliang! truly lasts 3 rounds. |
| Reason | She does not suit the Poison team of Tuesday and Willow: she extends Poison and Hag's Bane and the Peace Bane hits decently, but it falls far short of the team's poison damage. |
| Reason | Those two use up every action, so after her first Ultimate she can hardly charge another. |

### Anjo Nala and Flutterpage team

|  | 春风满马 |
| --- | --- |
| Members | [Liang Yue](/arcanists/liang-yue/) + [Anjo Nala](/arcanists/anjo-nala/) + [Flutterpage](/arcanists/flutterpage/) + [Lopera](/arcanists/lopera/) or [Fatutu](/arcanists/fatutu/) |
| Note | Liang Yue deals the damage, Anjo Nala has her Ultimate cast before cards are played, Flutterpage adds actions and Adieu, Mother Earth, and Lopera adds Incantation Might and crit stats, replaced by Fatutu when survival is hard. |
| Reason | The kits of Liang Yue, Anjo Nala and Flutterpage interlock closely, and together they jump in strength. |
| Tip | Take Lopera as the fourth: she adds the Incantation Might the team lacks, plus more Critical Rate and Critical DMG for Flutterpage to turn into damage through Adieu, Mother Earth. |
| Tip | Under heavy survival pressure, put Fatutu in the healer slot; with Liang Yue's damage reduction the team withstands heavy attacks. |
| Reason | A weak point: the members are Beast and Star, which sit opposite each other, so when one side has the Afflatus advantage the other is at a disadvantage, which matters a lot in the hard stages of Depths of Myth. |

### Follow-up team

|  | 春风满马 |
| --- | --- |
| Members | [Liang Yue](/arcanists/liang-yue/) + [37](/arcanists/37/) + [Flutterpage](/arcanists/flutterpage/) + [Fatutu](/arcanists/fatutu/) |
| Note | Liang Yue is the main damage dealer with extra attacks, 37 charges from them, Flutterpage buffs extra actions for the whole team, and Fatutu heals and adds follow-up attacks. |
| Reason | As main damage dealer she also fits a follow-up team: 2 to 3 extra attacks every round charge 37 and often trigger Fatutu's follow-up attacks. |
| Reason | The whole team takes Flutterpage's extra-action buff, which makes it easy to play. |

## Card play

|  | [春风满马](https://www.bilibili.com/video/BV1HAwVeKEAG/) |
| --- | --- |
| Tip | During Arise, Qiangliang!, play Banish Evil from the green zone (the three leftmost cards): one action gives both a Justice Talon and a Peace Talon. |
| Tip | Cards that cost no action, such as Vila's Song of Inspiration, also take a green-zone slot and still give a Peace Talon when played there: a talon for free. |
| Reason | Swift Resolve is hard to keep: a Justice or Peace Bane uses it all up, only a Balance Bane every time preserves it, and it resets when Arise, Qiangliang! ends. |
| Tip | At Portrait 0, avoid triggering Bane of All Evil · Balance. |
| Tip | Casting the Ultimate again before Arise, Qiangliang! ends keeps unspent talons and Swift Resolve, but it means building 5 Moxie from zero within two rounds, so do not force it. |
| Reason | Bless Life gains most from the overlap zone, and working it there before casting is the key to playing her: both the rank-up and the extra round pay off heavily, since its Guardian's Blessing loses a round only when it fires, yet still takes the green zone's extra round. |
| Tip | To make Bane of All Evil hit hard, order your cards so that every action adds a talon, and of the kind you need. |
| Tip | At the same time, work Bless Life into the overlap zone; doing both plans at once makes a perfect card order very hard. |
| Tip | Sometimes you must play a card you do not want yet, only because its position moves the hand the right way. |
