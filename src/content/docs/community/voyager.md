---
title: "Voyager guide"
description: "The strength and play of Voyager were evaluated by 春风满马 in version 1.1."
aliases:
  - "遠旅攻略"
  - "ボイジャー攻略"
  - "보이저 공략"
  - "远旅攻略"
appliesTo: "Version 1.1, CN server; 1 guide by 春风满马 (Bilibili, published 2023-06-27; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未来1999】上限不够？远旅0塑造全面评测丨定位 技能 组合搭配 实战环境 操作教学 (Bilibili, 春风满马, 2023-06-27)"
    url: https://www.bilibili.com/video/BV1KM4y1J7zQ/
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

|  | [春风满马](https://www.bilibili.com/video/BV1KM4y1J7zQ/) |
| --- | --- |
| Reason | Her Mental DEF and HP growth are excellent, while her ATK growth is not top-tier among 6-star arcanists. |
| Tip | Voyager is a support with some damage who cuts enemy Moxie and the damage the team takes. |
| Reason | Like a regular support, she leans heavily on a damage dealer. |
| Reason | She can work as the main damage dealer, but there is little point, as her multipliers are on the low side. |
| Reason | Her strength is how much she can shut down; her weakness is that all her answers to enemies sit in her Insight, so her skills must be arranged to line up with enemy casts. |
| Reason | Concerto in D-fense lets her take on enemies above her level: at Insight 2 Lv. 50 with Resonance level 9 she handled floor 16 of Limbo with ease. |
| Reason | For damage reduction alone, other arcanists such as An-an Lee reduce damage and buff damage at the same time. |
| Reason | As team investment grows, her Genesis DMG edge shrinks and in the late game she may feel weak, back to the normal strength of a 6-star support. |
| Reason | Early on, and in fights above your level, she is very strong: her counters and Ultimate alone can deal damage not far behind your main damage dealer. |
| Tip | When a team cannot break through a stage, try bringing her in. |
| Reason | As the sole damage dealer she makes the tempo too messy, her Insight timing is hard to control and her multipliers are not good enough, so this is not recommended. |
| Reason | A cheap rank-1 Concerto in D-fense buys a large multiplier in return, so she does very well against enemies above your level in the early, mid and late game alike. |
| Reason | Restricting enemies automatically without spending turns is enough to make her strong: not T0, but T1. |
| Reason | She is something of an all-rounder: damage, Moxie reduction, damage reduction, DEF reduction, strong counters and enemy control. |
| Reason | Her turns often fall out of step with the enemy's, so the control misses; her odd turn needs sometimes call for holding back and waiting. |
| Tip | If your Star team lacks a good counter card, try Voyager; she is usable from Insight 2 Lv. 50. |

## Incantations and Insight

|  | [春风满马](https://www.bilibili.com/video/BV1KM4y1J7zQ/) |
| --- | --- |
| Reason | Refrain at Insight 1 Silences all enemies, shutting off everything except attack cards and Ultimates, which is very strong. |
| Tip | Only cards she plays count toward Refrain; merging cards does not. |
| Reason | Insight 3 adds Seal to Refrain, so Ultimates are blocked as well and enemies are left with attack cards only. |
| Tip | Insight 2 Lv. 50 is enough for her; Insight 3 adds more strategy, but raise the main damage dealer to Insight 3 before any support. |
| Reason | From rank 2, Confusion is part of the value of Starlight Sonata, yet it lasts only 1 round, so a lone rank-2 Starlight Sonata in a turn gains nothing from it without follow-up damage cards. |
| Reason | Confusion lowers Critical Resist Rate, so even against enemies with none, the whole team in effect gains 25% Critical Rate while it lasts. |
| Reason | Confusion also suits arcanists who turn overflowing Critical Rate into Critical DMG, such as Regulus or Eagle. |
| Reason | Enemy actions per round are limited, about four for a full enemy team, so one cast covering the whole team usually meets the need for counters and damage reduction. |
| Reason | Concerto in D-fense works like a card worth up to 300% that is usually used up each round, and stacks left unused are kept, so nothing is wasted. |
| Reason | The more the enemies attack the whole team, the better it pays off; bosses with team-wide attacks are the best case. |
| Reason | At Insight 2 Lv. 50 on Limbo 16-1, one trigger of Interstellar Blessing dealt about 1,500 damage, slightly less than the counter of Ms. NewBabel, but it works the moment it is cast, the whole team shares it, and Sturdiness reduces the damage taken. |
| Reason | Unlike Ms. NewBabel, she needs no team built around her, no damage reduction and no healing set up for her. |
| Reason | Genesis DMG ignores damage bonuses, giving a high floor and a lower ceiling: it shines against high-DEF enemies, which mostly means fights above your level. |
| Reason | Against low-DEF enemies, or once your team is well invested, her counter damage matters less and most of her value shifts to damage reduction. |

## Psychubes

|  | [春风满马](https://www.bilibili.com/video/BV1KM4y1J7zQ/) |
| --- | --- |
| Tip | Luxurious Leisure is the pick for regular cases. |
| Reason | Her single-target Ultimate triggers its effect perfectly, but the high gain depends on how many turns she gets to cast her Ultimate. |
| Tip | For a more versatile option, take His Bounden Duty, which has high base stats. |
| Reason | Its DMG Bonus, its HP restore on defeating a target and its very high base ATK all suit her. |
| Tip | With neither, use whatever you have: as a support she can carry leftovers just as well. |
| Reason | His Bounden Duty still serves her first incantation and Ultimate, and it is chosen mainly for its base stats. |
| Tip | There is no need to swap Brave New World for His Bounden Duty; any Psychube will do. |

## Resonance

|  | [春风满马](https://www.bilibili.com/video/BV1KM4y1J7zQ/) |
| --- | --- |
| Tip | The counter of her second incantation scales with ATK, so keep her ATK up and fill the rest of the Resonance freely. |
| Tip | For fights where she deals more of the damage, use an ATK-first Resonance with Critical stats second, at level 9 or 10. |
| Reason | That layout is aimed at the gains of her first incantation and her Ultimate. |
| Tip | An ATK-and-DEF Resonance at level 9 is a fairly versatile choice when she plays more as a sub damage dealer; swap the DEF type to suit the enemy. |
| Reason | She draws mostly on ATK, and extra toughness also serves her very well. |
| Tip | If she does not need to deal damage at all, use a pure defence Resonance, such as level 9 Reality DEF with a little ATK: staying alive and delivering her utility is enough. |

## Teams

|  | [春风满马](https://www.bilibili.com/video/BV1KM4y1J7zQ/) |
| --- | --- |
| Tip | These line-ups are meant for Limbo 16-1 or stages with no Afflatus advantage; for resource stages any of them can be copied as is. |
| Tip | The healer slot is open: Sotheby, Balloon Party, La Source or whoever you have, but avoid Beast healers. |
| Reason | Whatever the team, Voyager needs a teammate who can deal damage, whether a support or a damage dealer. |
| Tip | In Star teams she mostly comes out against Mineral enemies, so avoid Beast arcanists in the team; in resource stages anything goes. |
| Tip | Pair her with a good damage dealer to fill her idle stretches, so she can adjust her Insight to the field, or simply hold back and give the main damage dealer more chances. |
| Tip | Voyager can be paired with Ms. NewBabel, but it is not recommended. |
| Tip | Either Eternity or A Knight works with Voyager, with A Knight the habitual partner. |

### Lilya team

|  | 春风满马 |
| --- | --- |
| Members | [Lilya](/arcanists/lilya/) or [Charlie](/arcanists/charlie/) + [Voyager](/arcanists/voyager/) + [Balloon Party](/arcanists/balloon-party/) or [Sotheby](/arcanists/sotheby/) |
| Note | Lilya deals the damage, Voyager counters, cuts damage and applies Confusion, and Balloon Party heals without using up turns. |
| Reason | Of all her line-ups, this one is the most comfortable to play. |
| Reason | In this team Voyager plays the support role. |
| Tip | Without Lilya, a Star main damage dealer such as Charlie can take her place. |
| Reason | Sotheby can take the healer slot, but Balloon Party is preferred because with Voyager she makes a double-counter team. |
| Reason | With two counters, a lucky turn in which an enemy uses a team-wide attack can bring back about 6,000 damage. |
| Reason | The team's damage is explosive: the counters and damage reduction of Voyager, with Confusion lowering Critical Resist Rate, let Lilya take off. |
| Reason | Balloon Party heals when needed without taking up turns, which suits Voyager and Lilya, who both need many turns. |
| Reason | In a finished Lilya build, at Insight 3 and Resonance level 10 with Thunderous Applause, she easily reaches 100% Critical Rate, so Confusion loses value, and the Critical Resist Rate of the stage's enemies must also be weighed. |
| Reason | The more Lilya is invested in, the less Confusion adds, and Voyager falls back to a control support role. |
| Reason | In Critical teams led by Lilya, Voyager is very comfortable early and mid game, less so later, but still playable. |
| Tip | There, lean more on her second incantation and Ultimate and play her as a utility arcanist, since Confusion is not her only use. |

### Regulus team

|  | 春风满马 |
| --- | --- |
| Members | [Voyager](/arcanists/voyager/) + [Regulus](/arcanists/regulus/) + [Balloon Party](/arcanists/balloon-party/) or [Sotheby](/arcanists/sotheby/) |
| Note | Voyager and Regulus are two sub damage dealers who also support each other, and any healer can take the third slot. |
| Reason | The idea is mechanical fit: two sub damage dealers playing together, with damage no lower than the regular teams. |
| Tip | The healer can be swapped for any healer to suit the stage. |
| Reason | At Insight 3, Voyager need not rely on her Ultimate to cut Moxie, since an incantation of Regulus does it, and Regulus makes up for her weak AoE damage. |
| Reason | Regulus can give up turns so that Voyager builds Refrain, and since Refrain leaves enemies only attack cards, the Ultimate of Regulus lets her dodge those. |
| Reason | The second incantation of Regulus puts the Confusion of Voyager to use. |
| Reason | The team covers single-target damage, AoE damage and survival. |
| Reason | With their Resonance raised, Regulus and Voyager deal enough damage together. |

### An-an Lee team

|  | 春风满马 |
| --- | --- |
| Members | [Voyager](/arcanists/voyager/) + [An-an Lee](/arcanists/an-an-lee/) + [Balloon Party](/arcanists/balloon-party/) |
| Note | An-an Lee brings heavy damage reduction, damage buffs, control and solid damage beside Voyager, and Balloon Party heals. |
| Reason | This team is close to the Regulus team and gets very good results. |

## Card play

|  | [春风满马](https://www.bilibili.com/video/BV1KM4y1J7zQ/) |
| --- | --- |
| Tip | At Insight 3, stagger Refrain and her Ultimate so that enemies waste their Ultimate turns one after another; the Seal hits every enemy. |
| Reason | Casting her single-target Ultimate in the following turn can take two actions away from one enemy, though this needs control of both the deck and her. |
| Tip | Have Refrain ready when an enemy's Moxie is nearly full or when it is about to cast a buff. |
| Tip | When her Ultimate is about to come up, merge Starlight Sonata to rank 2 before casting it, so the Ultimate deals its extra damage to a Confused target. |
| Tip | In a team built around a main damage dealer such as Lilya, also merge Starlight Sonata to rank 2 on purpose to apply Confusion. |
| Tip | When you need damage, for example against a low-HP enemy with no damage cards to follow, play two rank-1 Starlight Sonatas instead of merging them. |
| Tip | When you need her Insight effect quickly, lay down several rank-1 Starlight Sonatas: Refrain takes three played cards and the effect a fourth. |
| Tip | Play Concerto in D-fense at rank 1 without merging; the extra stack she gets at higher ranks does not matter. |
| Tip | Her Ultimate cuts Moxie even on a target without Confusion, but apply Confusion first whenever you can for the extra multiplier and Critical Rate. |
