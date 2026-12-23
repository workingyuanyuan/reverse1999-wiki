---
title: "Paper Heron guide"
description: "The strength and play of Paper Heron were evaluated by 春风满马 in version 3.4."
aliases:
  - "鷺鷥剪攻略"
  - "鷺切攻略"
  - "노사전 공략"
  - "鹭鸶剪攻略"
appliesTo: "Version 3.4, CN server; 1 guide by 春风满马 (Bilibili and YouTube, published 2026-01-20; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未來1999】又強又省心！全自動戰神！打破魔咒的新春限定！鷺鷥剪0塑造評測丨機制解析 出牌思路 配隊建議 心相選擇 共鳴擺放 (YouTube, 春风满马, 2026-01-25)"
    url: https://www.youtube.com/watch?v=PQBF_u4_InU
  - title: "【重返未来1999】又强又省心！全自动战神！打破魔咒的新春限定！鹭鸶剪0塑造评测丨机制解析 出牌思路 配队建议 心相选择 共鸣摆放 (Bilibili, 春风满马, 2026-01-20)"
    url: https://www.bilibili.com/video/BV1BdkLBEEy6/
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

|  | [春风满马](https://www.youtube.com/watch?v=PQBF_u4_InU) |
| --- | --- |
| Reason | Paper Heron is quite strong and also very easy to play. |
| Reason | Nearly all of her effects start by themselves when she enters battle, so there is little to manage. |
| Tip | She leads an Inspiration team of Plant Reality DMG that relies on few but heavy Impromptu Incantation hits, with split attacks and a bonus against few enemies. |
| Reason | This sets her team clearly apart from the older Inspiration team around Barcarola, built on Star Mental DMG and many waves of Impromptu Incantation. |
| Reason | With those two points covered her passives do the rest; she needs no warm-up and is at full strength as soon as she enters. |
| Reason | She combines reliable strength, effortless mechanics and comfortable play. |

## Incantations and Insight

|  | [春风满马](https://www.youtube.com/watch?v=PQBF_u4_InU) |
| --- | --- |
| Reason | At Insight 3, she plus two other Inspiration arcanists puts Qi Panorama at its top level from the start of battle. |
| Reason | Her Array is easy to keep: level 3 lasts 4 rounds and then drops only to level 2, the lower levels last for good, and a replaced Array keeps its level when she takes it back. |
| Tip | Her Ultimate matters less for its damage than for keeping Qi Panorama at level 3 and, through her Insight 1 passive, taking it back after an enemy replaces it. |
| Reason | When her Ultimate retakes a replaced Array through her Insight 1 passive, it also raises the level, so an Array lost at level 2 returns at level 3. |
| Reason | Impromptu Incantation uses the team's average stats, so the Auspicious Wind that Reader of Qi gives everyone also raises it. |
| Reason | Reader of Qi is hard to waste: each cast pays off, Valley Wind stacks, and recasting extends Auspicious Wind, so there are no rounds to count. |

## Psychubes

|  | [春风满马](https://www.youtube.com/watch?v=PQBF_u4_InU) |
| --- | --- |
| Tip | Impromptu Incantation takes the team's average stats, so pick Psychubes that buff the whole team. |
| Tip | Her own Psychube Wayfarer of the Dao is the first choice. |
| Reason | At full Amplification Wayfarer of the Dao gives the whole team 12% DMG and 12% Incantation Might, generous numbers. |
| Tip | In Their Figures is her second choice. |
| Tip | Aurora After Winter and Parting's Quiet Lament are better carried by Kiperina and An-an Lee in the team. |

## Resonance

|  | [春风满马](https://www.youtube.com/watch?v=PQBF_u4_InU) |
| --- | --- |
| Tip | Max out her ATK Resonance cubes first. |
| Reason | Her own ATK sets the size of the ATK buff her teammates get on entry, so she is the member of the Plant Inspiration team most worth investing in. |
| Tip | For the Resonance Pattern, choose Hyper to max out ATK. |

## Teams

|  | [春风满马](https://www.youtube.com/watch?v=PQBF_u4_InU) |
| --- | --- |
| Reason | Barcarola and Aleph clash with the Plant Inspiration team and cannot show their full strength there, but they work as a stopgap. |
| Reason | Raising the Array level on entry needs enough Inspiration arcanists, so without fitting teammates for Paper Heron, either of them is better than nothing. |
| Tip | With Paper Heron and Barcarola together, the one placed further right decides the type of Impromptu Incantation, so when you want the fast start of Paper Heron and Star DMG for an Afflatus advantage, it is worth trying Barcarola on the right. |

### Plant Inspiration team

|  | 春风满马 |
| --- | --- |
| Members | [Paper Heron](/arcanists/paper-heron/) + [Tooth Fairy](/arcanists/tooth-fairy/) + [An-an Lee](/arcanists/an-an-lee/) + [Kiperina](/arcanists/kiperina/) |
| Note | Paper Heron sets how the team deals damage, Tooth Fairy with Euphoria buffs that damage, An-an Lee with Euphoria gives attack-count buffs, and Kiperina keeps the team alive. |
| Reason | Its few-but-heavy hits make full use of the attack-count buffs from An-an Lee with Euphoria, with some left over. |
| Reason | Paper Heron is the core of the team's mechanics, and Tooth Fairy with Euphoria the core of its damage buffs. |
| Reason | Tooth Fairy with Euphoria gives Critical Rate and Critical DMG, one more Continuous Action point and many Inspiration points, and her Ultimate puts 3 stacks of Neuralgia on one enemy. |
| Reason | Neuralgia copies 30% of one Impromptu Incantation attack's total damage, split hits included, onto the enemy that holds it, and the undecayed split under the Array of Paper Heron makes the most of it. |
| Tip | Against an enemy with very high DMG reduction, put Neuralgia on it first and then aim Impromptu Incantation at the less protected enemies around it. |
| Reason | Kiperina is the best pick for the survival slot, because Tooth Fairy with Euphoria buffs damage here rather than keeping the team alive. |
| Reason | The cap of 3 attacks on Impromptu Incantation keeps Kiperina from building enough Eureka for her automatic shield, but the Eureka that Paper Heron restores to everyone each round makes up for it. |
| Tip | The team plays well on Auto Combat. |
| Tip | Played by hand, keep the incantation buffs of Paper Heron and An-an Lee with Euphoria running. |
| Tip | When Paper Heron plays cards to build Moxie, favour Reader of Qi. |
| Tip | Give Tooth Fairy first claim on the team's card plays, so she casts her Ultimate and applies Neuralgia as often as possible. |
| Tip | When Tooth Fairy plays cards to build Moxie, keep her first incantation going. |
| Tip | When unsure what to play, play the card carrying the most Inspiration points. |
| Tip | Matilda with Euphoria is a good substitute for a member you lack. |
| Reason | Her buffs to Impromptu Incantation are Critical Rate and a large amount of Critical DMG, which do not clash with how the team deals damage. |
| Tip | Regulus with Euphoria can also substitute: the undecayed split usually makes her single-target lock unnecessary, but it helps in stages with more than 3 enemies. |
| Reason | Her recovery of Inspiration points also works with the higher per-card cap from Paper Heron to recover more points. |
| Reason | The Plant Inspiration team does not fully replace the Star one, but it fixes several of the older team's pain points. |
| Tip | Real fights vary, so the card order is only a reference; it aims to cast the Ultimates of Tooth Fairy and An-an Lee together in round 4. |
| Tip | With that reference order, use First Melody for Tuning. |
| Tip | In that reference order, among the free card slots, include at least one incantation of Paper Heron and the second incantation of An-an Lee in rounds 3 and 4, and in rounds 6 to 8 also one incantation of Tooth Fairy. |
| Tip | After round 8 of that reference order, repeat rounds 5 to 8. |

## Card play

|  | [春风满马](https://www.youtube.com/watch?v=PQBF_u4_InU) |
| --- | --- |
| Tip | The one thing to do by hand is cast her Ultimate at least once every 4 rounds so the Array stays at level 3. |
| Tip | The other is keeping the buffs of Reader of Qi running. |
