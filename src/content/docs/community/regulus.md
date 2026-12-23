---
title: "Regulus guide"
description: "The strength and play of Regulus were evaluated by 春风满马 in version 1.2."
aliases:
  - "星銻攻略"
  - "レグルス攻略"
  - "레굴루스 공략"
  - "星锑攻略"
appliesTo: "Version 1.2, CN server; 1 guide by 春风满马 (Bilibili, published 2023-08-07; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未来1999】新手别碰？星锑0塑造全面评测丨共鸣 技能 组合搭配 培养建议 (Bilibili, 春风满马, 2023-08-07)"
    url: https://www.bilibili.com/video/BV1Dp4y137pw/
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

|  | [春风满马](https://www.bilibili.com/video/BV1Dp4y137pw/) |
| --- | --- |
| Tip | Regulus is a sub damage dealer; strictly speaking she fills a support slot, or a support that also deals damage. |
| Reason | Some play her as the main damage dealer, which is not recommended because her strength drops in that role. |
| Reason | She deals the heaviest damage in the fewest turns, a fit for a sub damage dealer; if you skip the pauses her passive asks for, her overall value drops. |
| Tip | Unless you have no other choice, do not make her your main damage dealer on a young account; more damage dealers come along later. |
| Reason | Moxie control is a strategy that works almost anywhere, except where enemies are immune to it. |
| Reason | With her passive active she has high damage, high burst and strong AoE, and her Moxie reduction and life-saving Ultimate let her slot into many teams: she is very versatile. |
| Reason | For a new player, building her early costs too much to be worth it. |
| Reason | As a sub damage dealer she is decent: she controls Moxie and her damage is not low either. |

## Incantations and Insight

|  | [春风满马](https://www.bilibili.com/video/BV1Dp4y137pw/) |
| --- | --- |
| Tip | To get the most out of her, play to her Insight passives: all but Insight 2 revolve around Restless Heart, which she gains by not casting for a round. |
| Reason | Insight 3 returns the Moxie she gives up by pausing a round; it often overflows but still greatly raises her Ultimate rate and the payoff of pausing. |
| Reason | Treat for the Ears is a pure damage card that hits very hard on a single target. |
| Reason | Challenge for the Eyes is the card she plays most, and many pick her for it: it is a counter that cuts enemy Moxie and holds back their Ultimates. |
| Reason | Sleepless Rave is the strongest defensive skill: Riot and Roll dodges everything that is not an Ultimate, attacks, control and debuffs alike, which makes it a lifesaver under heavy pressure. |
| Reason | Before Insight 3 her Ultimate comes too slowly, and pausing a turn or not makes little difference. |
| Reason | She and Voyager start to pay off once both are at Insight 2 level 50 with Resonance 9, or both at Insight 3 with Resonance to match. |
| Tip | If you raise her together with Voyager, bring both to Resonance 9 first and leave Insight 3 for later. |
| Reason | At Insight 3 she hits very hard. |

## Psychubes

|  | [春风满马](https://www.bilibili.com/video/BV1Dp4y137pw/) |
| --- | --- |
| Tip | A well-built Regulus takes Brave New World. |
| Reason | At Resonance 10 she has 45.2% Critical Rate before buffs and about 95% with her passive, so she hardly lacks Critical Rate. |
| Reason | Thunderous Applause used to be worth it only while low investment kept her Critical Rate down. |
| Reason | Most of the bonus effect of Thunderous Applause goes to waste on her, since two of her three cards hit more than one enemy. |
| Reason | With higher investment and the Moxie from Insight 3 her Ultimate comes often, even with Moxie to spare, so she gets the full bonus of Brave New World, above all beside Tooth Fairy. |
| Tip | She can take Thunderous Applause when the main damage dealer is strong enough to need none of her damage, or when the team has no passive from Tooth Fairy, so she cannot reach full Critical Rate. |
| Reason | Taking Thunderous Applause means choosing steadier Moxie reduction; this rests on hands-on feel, not on an expected-value calculation. |
| Tip | If Sotheby supports her, Blasphemer of Night also works. |
| Reason | Thunderous Applause is very stable. |
| Reason | Her Psychubes perform about the same, so swap them to suit the stage; Brave New World fits almost anywhere. |
| Reason | Hopscotch cannot finish enemies off, so it may work poorly on boss floors; it shines on floors of minor enemies. |

## Resonance

|  | [春风满马](https://www.bilibili.com/video/BV1Dp4y137pw/) |
| --- | --- |
| Tip | Give her a Critical Resonance layout, at Resonance 9 or 10, because she is closely tied to Critical stats. |

## Teams

|  | [春风满马](https://www.bilibili.com/video/BV1Dp4y137pw/) |
| --- | --- |
| Tip | Her recommended teams are built for Limbo. |
| Tip | Voyager certainly makes it more comfortable, but a team without her still works with another counter card in that slot. |
| Tip | Do not copy the line-ups rigidly: what matters is a damage dealer not at an Afflatus disadvantage, ideally at an advantage, and support and healing cards not at a disadvantage. |

### Regulus, Voyager and Tooth Fairy

|  | 春风满马 |
| --- | --- |
| Members | [Regulus](/arcanists/regulus/) + [Voyager](/arcanists/voyager/) + [Tooth Fairy](/arcanists/tooth-fairy/) or [Balloon Party](/arcanists/balloon-party/) |
| Note | Regulus and Voyager are two supports who also deal the damage, and Tooth Fairy heals. |
| Tip | Without Tooth Fairy, take Balloon Party. |
| Tip | This is a two-support team: both she and Voyager need Resonance 9 at least. |
| Reason | Raising her high while leaving Voyager behind is a common mistake that leaves the team short of damage. |
| Tip | Against groups she clears enemies and controls Moxie while Voyager keeps up her counters; against a lone boss she uses Treat for the Ears and Voyager her Ultimate. |
| Tip | With three arcanists deployed, Tooth Fairy at Insight 2 matches her habit of dealing damage on even turns. |
| Reason | Two supports cost more to build than a classic single-damage-dealer team, but this team copes with every kind of stage. |
| Tip | Basic rhythm: Voyager and Tooth Fairy act on odd turns and she acts on even turns, or she acts once Tooth Fairy has cast her first incantation, Empty Gums. |
| Reason | The two-support setup demands a high level of investment, or it lacks damage. |
| Tip | In this team she should be at Insight 3 at least. |

| Arcanist | Psychube (春风满马) |
| --- | --- |
| Regulus | Brave New World |
| Voyager | Luxurious Leisure or His Bounden Duty |
| Tooth Fairy | That Inquisitive Dear |

### Lilya, Regulus and Tooth Fairy

|  | 春风满马 |
| --- | --- |
| Members | [Lilya](/arcanists/lilya/) + [Regulus](/arcanists/regulus/) + [Tooth Fairy](/arcanists/tooth-fairy/) or [Balloon Party](/arcanists/balloon-party/) |
| Note | Lilya is the main damage dealer, Regulus fills the gaps in her damage, and Tooth Fairy heals. |
| Tip | Lilya stands for any damage dealer not at an Afflatus disadvantage on the stage, ideally one at an advantage. |
| Tip | When Lilya has spent her cards and the hand runs thin, play one Tooth Fairy card with two of hers, or slip in a card of Lilya, so the damage never stops. |
| Reason | She also covers the weak AoE and frailty of Lilya. |
| Tip | Baby Blue fits poorly beside her and Tooth Fairy; take Charlie, Blonney or Lilya instead. |

## Card play

|  | [春风满马](https://www.bilibili.com/video/BV1Dp4y137pw/) |
| --- | --- |
| Tip | When an enemy is about to reach full Moxie, or already has, merge Challenge for the Eyes straight to rank 2 and count on her high Critical Rate to drain it. |
| Tip | At Portrait 0, cast Sleepless Rave as the last card of the turn, or play no more cards after it and merge cards instead, since it covers only the turn it is cast. |
