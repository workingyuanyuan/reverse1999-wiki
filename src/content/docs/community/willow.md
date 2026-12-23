---
title: "Willow guide"
description: "The strength and play of Willow were evaluated by 春风满马 in version 2.3."
aliases:
  - "篤篤骨攻略"
  - "ヴィロー攻略"
  - "윌로우 공략"
  - "笃笃骨攻略"
appliesTo: "Version 2.3, CN server; 1 guide by 春风满马 (Bilibili, published 2024-10-31; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未来1999】 毒队「全新」升级！笃笃骨0塑造全面评测丨机制解析 出牌思路 角色定位 适配队友 心相＆共鸣 (Bilibili, 春风满马, 2024-10-31)"
    url: https://www.bilibili.com/video/BV1cGSEYHEYB/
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

|  | [春风满马](https://www.bilibili.com/video/BV1cGSEYHEYB/) |
| --- | --- |
| Tip | Willow is a Poison main damage dealer: her Insight 1 poisons enemies every round on its own, and her skills set off large poison bursts within one round. |
| Reason | She is the main damage dealer that poison-burst teams had been waiting for. |
| Reason | Poison teams are split into one built around Jessica for direct damage and one built around Tuesday for Poison damage; she does not change that split but strengthens the second. |
| Reason | What the Poison damage team most needed was a strong main damage dealer built on Poison damage, preferably one who deals damage fast through a poison burst; she fills that gap in its damage. |
| Reason | Poison is Genesis DMG, which has a big edge against bosses with high DMG Taken Reduction, so the team should do well in Mane's Bulletin. |
| Reason | She is the main damage dealer best suited to Tuesday. |

## Incantations and Insight

|  | [春风满马](https://www.bilibili.com/video/BV1cGSEYHEYB/) |
| --- | --- |
| Reason | Within a round, each resolve of Hag's Bane multiplies the damage of the next, so the more resolves in one round, the higher the total damage. |
| Tip | To make Hag's Bane hit hard, stack many of it on one target and have it resolve many times in the same round. |
| Tip | Hag's Bane comes only from her first incantation, Hag's Advice, and from her Ultimate, and Hag's Advice is the one used most. |
| Reason | Hag's Advice is simple and effective, and it in effect renews Poison: among Poison of equal strength it converts the one with the fewest rounds left, yet the Hag's Bane it makes still lasts 2 rounds. |
| Tip | The Poison that Hag's Advice converts can come from allies who apply Poison, such as Tuesday and Sotheby, or from her own Insight 1. |
| Reason | Her Insight 3 (+5 max Moxie and +1 Moxie per incantation cast or moved while channeling) is there so she stores and regains enough Moxie each round to keep the Channel of her Ultimate going. |
| Reason | Ending Pose, the AoE attack when the Channel ends, pays off decently, but next to the Ritual's other two effects it is a minor extra: some damage as a fallback, or a hit of direct damage when it counts. |
| Tip | Cast her Ultimate to put more Hag's Bane on enemies and raise how many times it resolves. |
| Reason | Her second incantation, Hag's Gratitude, adds resolves within the round more directly than the Ultimate, which needs rounds to build up; it is her main source of burst, and the Ultimate mainly speeds up its damage. |

## Psychubes

|  | [春风满马](https://www.bilibili.com/video/BV1cGSEYHEYB/) |
| --- | --- |
| Tip | Psychubes: first her signature Offbeat Strides; next Her Mournful Face at full Amplification or Transcendent Love; after those, His Bounden Duty and Going Along Alone. |
| Reason | Offbeat Strides has a good stat line: its 10% ATK is the stat Poison arcanists value most and raises her Poison damage well. |
| Reason | Its passive is even better: +1 Moxie at battle start brings her Ultimate sooner, and it raises Genesis DMG and Poison DMG, two separate multipliers that she has few ways to open apart from Tuesday. |
| Reason | Running her without Tuesday is not recommended, but Offbeat Strides does lessen her reliance on Tuesday to some extent, giving players who lack Tuesday but want to play her a way to do so. |
| Tip | Her Mournful Face also opens the Poison DMG multiplier for her; if you lack the resources to raise her signature and own a copy at high or full Amplification, it is worth a try, though overall not really recommended. |
| Reason | Compared with her signature, its ATK stat is a little weaker, and only part of its passive is of use to her. |
| Tip | Among ATK Psychubes, Transcendent Love has a top base ATK of 390, but consider it only with Tuesday in the team. |
| Reason | It is chosen for its passive that stacks Critical Rate and Critical DMG when she casts incantations while channeling, which does nothing for her without Tuesday. |
| Tip | Without any of the above, His Bounden Duty will do, with its base ATK of 410. |
| Tip | An idle Going Along Alone also works with Tuesday in the team: it gives ATK, and its passive adds 6% Critical Rate. |

## Resonance

|  | [春风满马](https://www.bilibili.com/video/BV1cGSEYHEYB/) |
| --- | --- |
| Tip | With Tuesday in the team, build her Resonance for Critical Rate to secure the crit multiplier. |
| Tip | Without Tuesday in the team, build her Resonance mainly for ATK. |
| Reason | A Resonance Pattern is poor value for her even as a main damage dealer: none of the patterns for her Z-shaped set raises ATK or crit much, and she has no use for Incantation Might or Ultimate Might. |
| Tip | If you do unlock one, take Equibalance: it raises everything a little with no clear weakness, ATK included. |

## Teams

|  | [春风满马](https://www.bilibili.com/video/BV1cGSEYHEYB/) |
| --- | --- |
| Reason | With Sotheby, whose Euphoria strengthens her healing and poisoning, the Poison damage team is complete. |
| Reason | She really is tied to Tuesday. |
| Reason | Tuesday opens three damage multipliers for her Poison damage: crit, Genesis DMG and Poison DMG. |
| Reason | The Array of Tuesday makes her Poison damage resolve once more at round start and keeps her Poison and Hag's Bane from losing rounds. |
| Reason | Room Service of Tuesday stores her overflowing Moxie, giving her more room for error. |
| Reason | Through Fear's Cradle and her first incantation, Tuesday applies Poison efficiently, supplying what the two incantations of Willow convert and consume. |
| Reason | The pair is like Isolde and Spathodea, only tighter: without Isolde, Spathodea merely gives up stacking Burn and the extra Critical DMG on her Ultimate, but without Tuesday, Willow loses a large share of her damage. |
| Reason | Without Tuesday, whether she belongs in the team at all is in doubt. |
| Tip | Every team for her includes Tuesday as a fixed partner. |
| Reason | The Poison damage team still lacks a buffer for the whole team that truly suits it. |

### Willow + Tuesday + Sotheby with Euphoria

|  | 春风满马 |
| --- | --- |
| Members | [Willow](/arcanists/willow/) + [Tuesday](/arcanists/tuesday/) + [Sotheby](/arcanists/sotheby/) + [Kakania](/arcanists/kakania/) |
| Note | Willow deals the damage, Tuesday boosts her Poison, Sotheby with Euphoria heals and poisons, and Kakania joins in teams of four. |
| Reason | This is the most orthodox Poison damage team. |
| Reason | All three apply Poison, so Willow has enough Poison for her incantations, and their incantations include five Debuff cards, so Fear's Cradle triggers often. |
| Reason | Euphoria greatly improves the poisoning and healing of Sotheby; one of her cards now both poisons and heals, making her the healer best suited to Poison damage. |
| Tip | In a team of four, an arcanist who buffs the whole team would fit best; hardly any suits Poison damage, and Kakania is likely the best choice. |
| Reason | Kakania pairs well with Poison teams, above all through her ATK buff for the arcanists who apply Poison. |
| Reason | The Poison damage team is very strong, with Willow dealing damage, Tuesday boosting it and Sotheby with Euphoria healing. |

### Willow + Tuesday + Kakania

|  | 春风满马 |
| --- | --- |
| Members | [Willow](/arcanists/willow/) + [Tuesday](/arcanists/tuesday/) + [Kakania](/arcanists/kakania/) + [Vila](/arcanists/vila/) |
| Note | Kakania takes the survival slot in place of Sotheby, and Vila joins in teams of four. |
| Reason | The ATK buff of Kakania raises the damage of Poison and Hag's Bane. |
| Reason | The Genesis DMG AoE that Kakania deals through her Insight 3 benefits from the Genesis DMG increase of Tuesday. |
| Reason | Until the enemy round ends, the Ultimate of Kakania keeps recording the damage its target takes, so the damage from Poison and Hag's Bane resolving is counted too. |
| Tip | In a team of four, add Vila for three supports and one damage dealer, a compromise because few buffers suit Poison teams. |
| Reason | The Critical Rate and Critical DMG buff of Vila keeps the crit multiplier of Willow steady. |
| Tip | Skip the Ultimate of Vila and buff with her incantations only; no one in a Poison team needs its extra multiplier. |

### Willow + Tuesday + any survival arcanist

|  | 春风满马 |
| --- | --- |
| Members | [Willow](/arcanists/willow/) + [Tuesday](/arcanists/tuesday/) + [Isolde](/arcanists/isolde/) or [Mercuria](/arcanists/mercuria/) + [Vila](/arcanists/vila/) or [Tooth Fairy](/arcanists/tooth-fairy/) |
| Note | Any survival arcanist you have fills a team of three; a team of four adds a well-built main or sub damage dealer, preferably one who raises damage. |
| Reason | The core of the Poison team is Willow and Tuesday; with both in, the other slots are not picky. |
| Tip | Without Sotheby with Euphoria or Kakania, bring any survival arcanist, such as Vila or Tooth Fairy. |
| Reason | Their damage buffs may overlap or fit poorly, but the team can make do. |
| Tip | In a team of four, the survival slot can be whoever you have built well, and the fourth can be a well-built main or sub damage dealer, ideally one who raises damage. |
| Tip | For example Isolde, who gives Critical DMG and applies debuffs, or Mercuria, who gives Critical Rate. |

### Willow + Tuesday + Anjo Nala

|  | 春风满马 |
| --- | --- |
| Members | [Willow](/arcanists/willow/) + [Tuesday](/arcanists/tuesday/) + [Anjo Nala](/arcanists/anjo-nala/) + [Sotheby](/arcanists/sotheby/) |
| Note | Willow feeds Moxie to Anjo Nala, Tuesday stores the overflow, and Sotheby with Euphoria heals in teams of four. |
| Reason | Being Bound by Anjo Nala does leave Willow short of Moxie to keep her Channel going. |
| Reason | Still, with no Moxie deducted on her Ultimate round, for that round and the next each card of Willow gains 2 Moxie plus 1 from Anjo Nala, charging the Ultimate of Anjo Nala so fast that Tuesday has to store the overflow. |
| Tip | Building around Anjo Nala at the cost of some Poison damage is something to try only in short fights; in long fights its payoff lags well behind a standard Poison team. |
| Tip | Avoid it in four-person Mane's Bulletin fights; in four-person Limbo stages it is worth a try. |
| Tip | As the fourth, bring Sotheby with Euphoria: her much stronger healing eases the HP strain when Anjo Nala casts her Ultimate often and Willow keeps losing HP. |

## Card play

|  | [春风满马](https://www.bilibili.com/video/BV1cGSEYHEYB/) |
| --- | --- |
| Tip | Have Kakania give her Solace before she applies Poison or Hag's Bane: whoever applied the Poison, Hag's Bane deals damage on her ATK at the moment of conversion, and it does not update later. |
| Tip | Poison that her incantations convert or consume deals no damage, so cast both incantations when they are needed instead of waiting for the Array of Tuesday. |
| Tip | Her loop: Insight 1 applies Poison, Hag's Advice turns it into Hag's Bane, Hag's Gratitude deals the main damage, and the Ultimate, enhanced by Insight 3, stacks Hag's Bane and adds resolves. |
| Tip | Playing at most two of her cards per round is enough. |
| Reason | Whether the team has three or four, if she uses too many actions in a round, allies act less, and the Poison supply may then fall short of what her two incantations convert and consume, so their payoff is lost. |
| Tip | Ideally, play two incantations on the round she casts her Ultimate, when no Moxie is deducted, to bank Moxie; keeping two cards a round after that carries the Channel to its third round. |
| Reason | Lasting to the Channel's second round is enough: by then it counts as 3 resolves, and with the resolves from Hag's Gratitude, Hag's Bane reaches its cap of 4 damage increases, before even the usual resolve at round end. |
| Tip | Her team must take the Tuning Unfinished Tune. |
| Reason | Only Unfinished Tune can sustain her loop, which needs a card in hand nearly every round and two Hag's Gratitude back to back on burst rounds. |
| Tip | Give her ATK buffs before she applies Poison, and Critical Rate and Critical DMG buffs before the Poison resolves. |
| Reason | Poison and Hag's Bane damage takes her ATK from when she applies them and her Critical Rate and Critical DMG from when they resolve. |
| Tip | Once Hag's Bane reaches its cap of 10 stacks, stop casting Hag's Advice: it would only use up Poison for nothing. |
