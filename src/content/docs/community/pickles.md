---
title: "Pickles guide"
description: "The strength and play of Pickles were evaluated by 春风满马 in version 1.1."
aliases:
  - "皮克勒斯攻略"
  - "ピクルス攻略"
  - "피클즈 공략"
appliesTo: "Version 1.1, CN server; 1 guide by 春风满马 (Bilibili, published 2023-07-06; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未来1999】岩系拼图？皮克勒斯0塑造全面评测丨定位 技能 组合搭配 实战环境 操作教学 (Bilibili, 春风满马, 2023-07-06)"
    url: https://www.bilibili.com/video/BV1jF411R7xq/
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

|  | [春风满马](https://www.bilibili.com/video/BV1jF411R7xq/) |
| --- | --- |
| Reason | His standout stat is Mental DEF: at Insight 3 Lv. 1 he has 521 against 484 for Voyager, which makes him comfortable against Mental damage. |
| Tip | Pickles is mainly a utility support. |
| Reason | He is somewhat like Regulus: both give the most as a support. |
| Reason | Regulus can stand in as a damage dealer without her Insight effect, and he does this slightly better, since Insight 3 gives him 2 stacks of Clarified Topic from the start. |
| Reason | Tried in several teams, he did best as a support, with the double-support team alongside Voyager next. |
| Reason | His single-target damage is strong and suited to single-target burst, with burst efficiency that holds its own even among damage dealers. |
| Reason | Still, his Insight and the multiplier of Hedonism Implement make support his most rewarding role. |
| Reason | He is something like Necrologist and Regulus combined. |
| Reason | Next to Necrologist, he starts much faster and in most cases keeps his damage buff up more often. |
| Reason | The Portraits of Necrologist are easier to obtain, though; at Portrait 5 Necrologist wins on the size of the buff, and he wins on start-up speed and added damage. |
| Reason | He can also be the damage dealer when his Afflatus has the advantage, but by overall multipliers and real results, pairing him with another damage dealer works better. |
| Reason | His kit leans to single-target damage, damage buffs and dispel, and dispel is a very good counter card against enemies with many buffs. |
| Reason | Regulus leans to AoE damage, Moxie control and survival, and Moxie control is a more versatile counter card than dispel. |
| Reason | The Ultimate of Regulus is a top survival skill; each of the two has its own strong suit. |
| Reason | Among supports, he is the king of Mineral single-target damage. |
| Tip | Think of him as a dispel card that gets going very fast. |
| Reason | That depends heavily on the content, since dispel is not as versatile as Moxie reduction or control. |
| Reason | Good single-target damage also means somewhat weaker AoE damage. |
| Reason | His versatility comes mainly from his Ultimate. |
| Tip | If you already have him and do not plan to build many dispel arcanists, he is worth building, but think it over: where nothing needs dispelling he is left with high single-target damage and a damage buff, with little edge on paper over other buffers and debuffers. |
| Tip | Many counter cards deal little damage, so if your main damage dealer should not lose much damage to a counter card, he is a good fit. |

## Incantations and Insight

|  | [春风满马](https://www.bilibili.com/video/BV1jF411R7xq/) |
| --- | --- |
| Reason | His Insight passive is the Insight 1 and Insight 3 effects of Regulus rolled into one. |
| Reason | Unlike Regulus, who holds only one stack and loses it if unused, his stacks keep building, so pausing for a turn costs nothing the next turn and his cycle is more flexible. |
| Reason | Because spending stacks grants Moxie, his Moxie often overflows, wasting Insight effects. |
| Reason | His biggest difference from Regulus lies in Insight 3: he has his passive effect from the start, so he gets going faster. |
| Reason | Nihilism Abuse has a fierce single-target multiplier; at rank 3 with Clarified Topic it lands like a small nuke. |
| Reason | From rank 2, Hedonism Implement gives up multiplier in exchange for its dispel. |
| Reason | The team damage buff of Thus Spoke Pickles lets the main damage dealer hit even harder. |
| Reason | Unless the buff is kept up all the time, his own Ultimate barely benefits from it. |

## Psychubes

|  | [春风满马](https://www.bilibili.com/video/BV1jF411R7xq/) |
| --- | --- |
| Tip | Luxurious Leisure is the first-choice Psychube. |
| Reason | He builds Moxie fast, and it boosts Ultimate damage and raises his damage after a single-target Ultimate, a very good fit. |
| Tip | Without Luxurious Leisure, or if another arcanist holds it, use Brave New World. |
| Reason | He casts his Ultimate often, so Brave New World pays off often. |

## Resonance

|  | [春风满马](https://www.bilibili.com/video/BV1jF411R7xq/) |
| --- | --- |
| Tip | Use a Critical Rate and Critical DMG Resonance layout; the reference layouts give 27.5% Critical Rate and 6% Critical DMG at level 9, and 35% and 16% at level 10. |
| Reason | For him a Critical layout and an ATK layout give about the same, but the Critical layout scales better later, so it is the one recommended. |

## Teams

|  | [春风满马](https://www.bilibili.com/video/BV1jF411R7xq/) |
| --- | --- |
| Reason | His fast start lays a base for double-support play, for example with Voyager; next to Regulus he starts faster and stacks without limit, which makes him more flexible. |
| Reason | This buff clashes with team-wide damage buffs such as those of An-an Lee and Sonetto. |
| Tip | Both for Afflatus and for overlapping skills, pairing him with An-an Lee is not advised. |
| Reason | Mineral teams mostly face Beast enemies, which have the advantage over Plant, so bringing An-an Lee is not efficient. |
| Reason | Playing Ms. NewBabel felt mediocre. |
| Tip | A Knight works with him. |

### Pure Mineral team

|  | 春风满马 |
| --- | --- |
| Members | [Pickles](/arcanists/pickles/) + [Eternity](/arcanists/eternity/) + [Balloon Party](/arcanists/balloon-party/) |
| Note | The usual split of roles: Pickles supports with damage buffs and single-target damage, Eternity applies Nasty Wound and deals the damage, and Balloon Party heals when needed. |
| Reason | The team plays very comfortably: Balloon Party heals now and then without getting in the way of the other two dealing damage. |
| Reason | Its damage output is well rounded. |
| Reason | It handles fights with room to spare and is his most comfortable single-Afflatus team. |
| Reason | Pickles is the best partner for Eternity. |

### Double-support team

|  | 春风满马 |
| --- | --- |
| Members | [Pickles](/arcanists/pickles/) + [Voyager](/arcanists/voyager/) or [Regulus](/arcanists/regulus/) + [Balloon Party](/arcanists/balloon-party/) |
| Note | Pickles and Voyager are two supports side by side, and Balloon Party heals. |
| Reason | It is a double-support team that still deals solid damage. |
| Reason | While Pickles waits, Voyager keeps casting buffs, so the team plays easily. |
| Tip | Regulus can take the place of Voyager, but Voyager is quicker, easier and needs less thought. |
| Reason | Regulus and Pickles together often overflow Moxie at the same time. |
| Reason | This pairing takes little effort and gives enough counterplay and safety. |
| Reason | Its weakness: good single-target damage but weak AoE. |
| Reason | Using Regulus instead may cost some counterplay but makes up the AoE damage. |

## Card play

|  | [春风满马](https://www.bilibili.com/video/BV1jF411R7xq/) |
| --- | --- |
| Tip | Do not worry much about overflow: use every point you can, and if it overflows, let it go, as his Moxie is cheap. |
| Reason | At Insight 3, playing his cards first gives his Ultimate by turn 2 and a 3-round damage buff from turn 3: a fast start, but with drawbacks as well as gains. |
| Reason | Most main damage dealers also want cards in turn 1 to reach their own Ultimate quickly, so playing his cards first slows their tempo. |
| Tip | With a main damage dealer who relies on the Ultimate, such as Melania or A Knight, do not play his cards first, or the tempo falls apart. |
| Tip | The exception is a stage that badly needs his Ultimate early. |
| Tip | With such a damage dealer, let his stacks build while the damage dealer plays as usual, add his cards from turn 2, and treat him as a regular support. |
| Tip | Which way to play him depends on the stage and the team. |
| Tip | Merge and cast Hedonism Implement whenever it is needed; this is safe and easy. |
| Reason | With him in the team there is no need to watch Moxie and wait on an Ultimate to dispel; an incantation clears the buffs. |
| Tip | Put up his Ultimate, let the main damage dealer spend its cards freely, and turn back to him when it runs dry; his passive keeps building Moxie for the next Ultimate. |
