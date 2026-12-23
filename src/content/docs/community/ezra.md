---
title: "Ezra guide"
description: "The strength and play of Ezra were evaluated by 春风满马 in version 1.5."
aliases:
  - "愛茲拉攻略"
  - "エズラ攻略"
  - "에즈라 공략"
  - "爱兹拉攻略"
appliesTo: "Version 1.5, CN server; 1 guide by 春风满马 (Bilibili, published 2023-12-22; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未来1999】灵光专用？爱兹拉0塑造全面评测丨机制详解 技能解析 循环建议 (Bilibili, 春风满马, 2023-12-22)"
    url: https://www.bilibili.com/video/BV1qb4y1V7Uh/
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

|  | [春风满马](https://www.bilibili.com/video/BV1qb4y1V7Uh/) |
| --- | --- |
| Reason | With Critical stats added he sometimes lands 4,000 to 6,000 or more in Limbo, very high damage for a Portrait 0 support. |
| Reason | His Ultimate grants both Moxie and Eureka, a perfect match for Eureka arcanists. |
| Reason | The hard part is drawing enough of his cards; the planned loop is often thrown off. |
| Reason | He takes a lot of card plays, about half of them against the other damage dealer, but his damage makes that acceptable. |
| Reason | He is a support that rounds out Eureka teams, combining survival, Genesis DMG and buffs. |
| Reason | Compared with Ms. NewBabel, he takes fewer card plays and brings more damage and utility; enemies also often ignore Ms. NewBabel's Taunt. |
| Reason | He is a three-in-one support of survival, Genesis DMG and buffs: fair in three-arcanist teams, and stronger in four-arcanist teams with Eureka teammates and more card plays. |
| Reason | He greatly raises team survival and Eureka recovery, but at low Portrait his buffs cover poorly and run out fast when his cards are missing. |
| Reason | He and 6 each have strengths: 6 purifies, raises damage and bursts single targets, an offensive support; he gives damage buffs, Moxie and Shields, a defensive one. |
| Reason | 6's strength is fitting into all kinds of teams; to get his full value at Portrait 0, he needs Eureka arcanists or teams that lack those two multipliers. |
| Reason | In actual play, adding him makes the whole team more complicated to run. |
| Reason | Unlike a support such as Bkornblume, who applies one debuff and lets the main damage dealer go, he makes you plan the mushrooms, so he is less satisfying to play and his Moxie feels stingy; some of this may be unfamiliarity. |

## Incantations and Insight

|  | [春风满马](https://www.bilibili.com/video/BV1qb4y1V7Uh/) |
| --- | --- |
| Reason | 37's damage is mostly critical Genesis DMG, which gains little from lowered DMG Taken Reduction, so Ghost Fungus pays off more for her. |
| Reason | In testing, the Genesis DMG that Protection to the Body adds is not extra-hit damage, so it does not work with 37's Eureka. |
| Reason | Protection to the Body hits harder than expected: at Insight 3 Lv. 30 with Beyond Wonderland he has about 14,000 HP, so a rank-1 card deals at least about 2,100. |
| Reason | Stimulus to the Mind gives a fair Shield (about 2,100 from 14,000 HP) that healing reduction does not affect, but Shields do not stack. |
| Reason | He starts with only 2 Eureka, so speeding up a mushroom and gaining Moxie compete; once his Ultimate adds 4, he can do both. |
| Tip | Do not plant only the red Honey Fungus; grow whichever mushroom fills the multiplier the main damage dealer lacks. |
| Tip | A Critical-build A Knight should take the blue Ghost Fungus, since he carries his own DMG Bonus. |

## Portrait

| Item | Gain ([春风满马](https://www.bilibili.com/video/BV1qb4y1V7Uh/)) | Conditions |
| --- | --- | --- |
| Portrait 1 | 2 extra Eureka on entering battle speed up his start | — |

## Psychubes

|  | [春风满马](https://www.bilibili.com/video/BV1qb4y1V7Uh/) |
| --- | --- |
| Tip | The Psychubes are Beyond Wonderland, then Her Second Life. |
| Reason | Beyond Wonderland gives HP and Critical Rate, both of which suit him; its Healing Done only helps himself, not the team, which costs a little, but it is still the best fit. |
| Reason | At Portrait 0 he holds 4 Moxie by his second Ultimate cycle, so Her Second Life quickly brings a team-wide heal that eases the pressure a little. |
| Tip | Without Beyond Wonderland, give him Her Second Life, though its ATK stat is out of place on him, so treat it as a stopgap. |
| Tip | There is little need to Amplify Beyond Wonderland for him, as the Psychube suits too narrow a range. |

## Resonance

|  | [春风满马](https://www.bilibili.com/video/BV1qb4y1V7Uh/) |
| --- | --- |
| Tip | Build the Resonance around Critical Rate, Critical DMG and HP, such as a level 9 or level 10 Critical Resonance. |
| Reason | His damage and Shield both scale with HP; Critical stats raise his damage ceiling and add some output when he uses up card plays. |

## Teams

|  | [春风满马](https://www.bilibili.com/video/BV1qb4y1V7Uh/) |
| --- | --- |
| Reason | In three-arcanist teams at Portrait 0 he starts too slowly to suit arcanists who carry Luxurious Leisure well, and his buffs struggle to keep pace with their frequent Ultimates, unless they merge cards and spend few buff stacks. |
| Reason | He is more comfortable in four-arcanist teams: with many damage sources, his mushroom windows always line up with some of them. |
| Tip | He serves best arcanists with high Critical Technique who lack Critical DMG: every Star arcanist except Charlie fits. |
| Tip | Teams with nothing that lowers DMG Taken Reduction also suit him, such as those of Lilya or Spathodea, though for Lilya the 40% Critical DMG is not necessarily worth less than the 25%. |
| Reason | In three-arcanist teams without stage buffs that return Moxie, wasted mushroom gains remain a constant problem. |
| Tip | In four-arcanist teams there are enough cards to plant mushrooms freely; just do not waste the growth his Ultimate brings. |
| Reason | Beast damage dealers mostly grab card plays and will not wait for mushrooms, so they rarely fit him; the one that does is Spathodea, who also plays to windows. |
| Reason | Plant teams are complete systems of their own, so he is hardly worth considering there. |
| Reason | Among Mineral 6-stars, Kaalaa Baunaa works passably with him: not a special fit, but their multipliers hardly clash, so pair them as the case allows. |
| Reason | In 37 teams in ordinary stages, at Portrait 0 he tested about level with Lilya. |
| Reason | Arcanists without Eureka cannot use his Ultimate fully, so they get limited value, roughly 80% of the full effect. |

### Three-arcanist team with Spathodea as main damage dealer

|  | 春风满马 |
| --- | --- |
| Members | [Spathodea](/arcanists/spathodea/) + [Ezra](/arcanists/ezra/) + [Tooth Fairy](/arcanists/tooth-fairy/) |
| Note | Spathodea is the main damage dealer, with Ezra and Tooth Fairy beside her. |
| Reason | Spathodea is the three-arcanist main damage dealer that best suits Ezra's mechanics: both play to windows, she has ways to wait for the mushrooms, and she loses little damage doing so. |
| Reason | The catch is that Spathodea is a Beast arcanist, and Ezra with Tooth Fairy may not hold up in hard stages, so choose this team with care. |

### Double-support team with 37

|  | 春风满马 |
| --- | --- |
| Members | [37](/arcanists/37/) + [Ezra](/arcanists/ezra/) + [Tooth Fairy](/arcanists/tooth-fairy/) |
| Note | 37 and Ezra play as two supports who both deal damage, with Tooth Fairy. |
| Reason | This is the line-up the creator himself used most. |
| Reason | In ordinary stages this two-support play is a little short on damage, and after a Portrait 0 Spathodea it feels sluggish. |
| Reason | In single hits over a short stretch, a Portrait 0 Ezra is no weaker than a Portrait 0 37. |
| Reason | This team shines only in stages with buffs such as Moxie recovery or Genesis DMG Up, so it somewhat depends on the stage; in most ordinary stages Lilya with 37 is simpler and more practical. |

### Team with Regulus in place of 37

|  | 春风满马 |
| --- | --- |
| Members | [Regulus](/arcanists/regulus/) + [Ezra](/arcanists/ezra/) + [Tooth Fairy](/arcanists/tooth-fairy/) |
| Note | Regulus takes the place of 37 and waits for Ezra's buffs, with Tooth Fairy. |
| Reason | Ezra suits an arcanist who waits like Regulus, and his large DMG Bonus and Critical DMG gains feed Regulus well. |
| Tip | Watch the timing: Regulus must line up with both Ezra and Tooth Fairy, and an Insight 3 Tooth Fairy below Portrait 2 needs some rounds deliberately staggered with Regulus. |
| Reason | The damage of this team is solid. |
| Tip | In the Regulus team, watch for Moxie overflow. |

### Team with Lilya, a Star damage dealer without Eureka

|  | 春风满马 |
| --- | --- |
| Members | [Lilya](/arcanists/lilya/) + [Ezra](/arcanists/ezra/) + [Tooth Fairy](/arcanists/tooth-fairy/) |
| Note | Lilya is a Star main damage dealer without Eureka, buffed by Ezra, with Tooth Fairy. |
| Reason | For a non-Eureka Star damage dealer like Lilya, the effect is less dramatic than expected; the gain is discounted, but the team still works. |
| Reason | Compared with the classic pairing with Bkornblume, it is not worth putting resources into. |
| Reason | Swapping in Charlie discounts the gain further: her low Critical Rate drags down the Critical DMG gain, and her Insight 3 already covers a DMG multiplier. |

### Standard four-arcanist team

|  | 春风满马 |
| --- | --- |
| Members | [Lilya](/arcanists/lilya/) or [6](/arcanists/6/) + [37](/arcanists/37/) + [Ezra](/arcanists/ezra/) + [Tooth Fairy](/arcanists/tooth-fairy/) |
| Note | Three damage sources: Lilya, 37, and Ezra with Tooth Fairy; 6 replaces Lilya where Genesis DMG carries the fight. |
| Reason | A very standard four-arcanist team that handles many situations with good burst. |
| Tip | In stages that hinge on Genesis DMG, where Lilya cannot hurt the boss late on and only feeds 37 Eureka, bring 6 instead to support 37 and Ezra. |
| Reason | The downside is that 6, 37 and Ezra make three Eureka arcanists in one team, which is truly hectic to play. |
| Reason | At Portrait 0 the version with 6 is less good than it looks: outside stages with Genesis DMG bonuses or fast Moxie recovery its overall damage is weak, and the Lilya version plays better. |

## Card play

|  | [春风满马](https://www.bilibili.com/video/BV1qb4y1V7Uh/) |
| --- | --- |
| Tip | Spend the 2 Eureka he enters battle with before his first Ultimate, or 1 Eureka overflows. |
| Reason | With both mushroom types on the field, any incantation spends 2 Eureka but grows only its own kind, halving the value. |
| Tip | Try to play two of the same incantation within one or two rounds, so both mushrooms are the same kind and both grow when sped up. |
| Tip | Two Stimulus to the Mind cards played together waste one Shield, so plant Ghost Fungus in separate rounds as the fight allows; Discernment comes a round later, but this works out slightly better. |
| Tip | Before his Ultimate, let the planted mushrooms mature and free the spaces, so the Ultimate gets the most out of them. |
| Tip | Cast his Ultimate even with freshly planted mushrooms on the field: it forces every mushroom to mature and trigger at once. |
| Reason | When his and the main damage dealer's Ultimates are ready together with no Vulnerability up, casting his first means the damage dealer misses the Moxie, and casting the other first misses the Vulnerability. |
| Tip | Cast his Ultimate apart from the main damage dealer's, unless Vulnerability stacks are still up. |
| Tip | At Portrait 0, plan his Ultimate for round 4 or 5. |
| Reason | At Portrait 0 his loop only gets going, barely, from the second Ultimate cycle. |
| Tip | To start him faster, try to have three of his cards in round 1, or merge cards early for Moxie; his Ultimate is then ready in round 3. |
| Tip | One way is to plant Ghost Fungus first and let his Ultimate add Honey Fungus, covering both multipliers at once; do not hold out for it, though, and adjust in battle. |
