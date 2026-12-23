---
title: "Argus guide"
description: "The strength and play of Argus were evaluated by 春风满马 in version 2.1."
aliases:
  - "阿爾古斯攻略"
  - "アルゴス攻略"
  - "아르고스 공략"
  - "阿尔古斯攻略"
appliesTo: "Version 2.1, CN server; 1 guide by 春风满马 (Bilibili, published 2024-08-29; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未来1999】马库斯与水星的连接桥梁？——阿尔古斯0塑造全面评测丨机制详解 技能解析 配队 心相＆共鸣 (Bilibili, 春风满马, 2024-08-29)"
    url: https://www.bilibili.com/video/BV1Rw4m1k7eL/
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

|  | [春风满马](https://www.bilibili.com/video/BV1Rw4m1k7eL/) |
| --- | --- |
| Tip | Argus is a strong addition to rank-up teams. |
| Reason | She deals damage, removes buffs, supports, ranks up cards, fires shots on her own and marks one enemy for the team to focus. |
| Reason | Penetrating Eye marks the target, Shotgun Shower supplies rank-ups and Insight 1 supports, while her real damage comes from her Ultimate and the Insight 3 follow-up. |
| Reason | Unlike arcanists who spread buffs or debuffs over the field, she pins one enemy with a sharper, harsher damage boost and steers the team's fire onto it. |

## Incantations and Insight

|  | [春风满马](https://www.bilibili.com/video/BV1Rw4m1k7eL/) |
| --- | --- |
| Tip | Her kit centres on Pinpointed. |
| Reason | Penetrating Eye removes buffs from rank 1, quick and handy, though it reaches fewer targets and kinds of buff than the second incantation of Pickles, which hits two enemies and also works on Counter but needs rank 2. |
| Reason | The single-target removal is only a bonus: the real value of Penetrating Eye is putting Pinpointed on an enemy. |
| Reason | At full stacks Pinpointed cuts 43% of the DMG Taken Reduction and Critical DEF of its target, a large gain even on a single enemy. |
| Reason | Pinpointed is hard to shake once applied: every Penetrating Eye on the same enemy adds stacks and resets it to 3 rounds, so only a cleanse, the enemy's death or her moving it ends it. |
| Reason | Only one Pinpointed can exist on the field: putting it on another enemy wipes the stacks built on the previous one. |
| Reason | Her Ultimate cannot apply Pinpointed, so a ready Ultimate with no marked enemy means a loss: 1 Moxie spent on another Penetrating Eye, or an Ultimate without its bonus. |
| Reason | With Tuesday in the team, she may avoid having her Ultimate ready while no enemy carries Pinpointed. |
| Reason | Through Pinpointed and its own effects, one cast of her Ultimate stacks Penetration Rate, Critical Rate, DMG Bonus and Critical DMG, so it hits hard despite a moderate multiplier. |
| Reason | Stacking Pinpointed with rankless extra attacks is impractical, since each hit adds only one stack. |
| Tip | She can also get high-rank incantations herself through Shotgun Shower. |
| Reason | In theory Empower Incantation II keeps ranking up the next Shotgun Shower without end, but since the card must be cast to gain the buff, it rarely stays in hand, and most rank-ups land on Penetrating Eye. |
| Reason | That is no great loss: a reshuffle can pass those ranks to allies, and a high-rank Penetrating Eye adds more Pinpointed stacks, a larger Insight 1 DMG Bonus, and helps trigger her Insight 3 follow-up. |
| Reason | Tested: Grave Digger always resolves last in the round, so a rank-2 shot in a round with her Ultimate does not waste Moxie, and her cycle stays steady. |
| Reason | Fired at round end, Grave Digger gives an Insight 1 DMG Bonus that lasts one round in practice; this matters little, as she fires one almost every round and the higher of same-name buffs is kept. |

## Psychubes

| Item | Gain ([春风满马](https://www.bilibili.com/video/BV1Rw4m1k7eL/)) | Conditions |
| --- | --- | --- |
| Outside the City | Outside the City (full) (Priming Up complete): 117.43% / 115.44%; Outside the City (full): 95.59% / 95.86%; Outside the City (Priming Up complete): 93.34% / 92.83%; Outside the City: 90.06% / 90.53% | Two charts: the first figure assumes her Ultimate without its extra effect, the second with it; percent of Stray Off the Path without (full), set at 100% |
| Stray Off the Path | Stray Off the Path (full): 113.49% / 112.59%; Stray Off the Path: 100% / 100% | Two charts: the first figure assumes her Ultimate without its extra effect, the second with it; percent of Stray Off the Path without (full), set at 100% |
| Blasphemer of Night | Blasphemer of Night full coverage (full): 105.84% / 103.92%; Blasphemer of Night full coverage: 97.57% / 96.29%; Blasphemer of Night half coverage (full): 97.57% / 96.29%; Blasphemer of Night half coverage: 93.44% / 92.48% | Two charts: the first figure assumes her Ultimate without its extra effect, the second with it; percent of Stray Off the Path without (full), set at 100% |
| Hopscotch | Hopscotch 4 stacks (full): 98.49% / 102.13%; Hopscotch 4 stacks: 94.33% / 95.80%; Hopscotch 2 stacks (full): 94.33% / 95.80%; Hopscotch 2 stacks: 92.25% / 92.63% | Two charts: the first figure assumes her Ultimate without its extra effect, the second with it; percent of Stray Off the Path without (full), set at 100% |
| For Rehabilitation | For Rehabilitation (full) (second passive only): 97.58% / 97.61%; For Rehabilitation (second passive only): 91.60% / 92.03% | Two charts: the first figure assumes her Ultimate without its extra effect, the second with it; percent of Stray Off the Path without (full), set at 100% |
| Thunderous Applause | Thunderous Applause (full): 96.58% / 98.20%; Thunderous Applause: 89.86% / 91.16% | Two charts: the first figure assumes her Ultimate without its extra effect, the second with it; percent of Stray Off the Path without (full), set at 100% |
| Luxurious Leisure | Luxurious Leisure (full): 94.97% / 98.45%; Luxurious Leisure: 90.93% / 94.59% | Two charts: the first figure assumes her Ultimate without its extra effect, the second with it; percent of Stray Off the Path without (full), set at 100% |
| Another Story | Another Story (first passive only) (full): 93.96% / 97.48%; Another Story (first passive only): 88.57% / 92.33% | Two charts: the first figure assumes her Ultimate without its extra effect, the second with it; percent of Stray Off the Path without (full), set at 100% |
| Brave New World | Brave New World (full): 93.41% / 95.46%; Brave New World: 89.23% / 92.22% | Two charts: the first figure assumes her Ultimate without its extra effect, the second with it; percent of Stray Off the Path without (full), set at 100% |
| Yearning Desire | Yearning Desire full coverage (full): 92.80% / 92.17% | Two charts: the first figure assumes her Ultimate without its extra effect, the second with it; percent of Stray Off the Path without (full), set at 100% |
| His Bounden Duty | His Bounden Duty: 91.25% / 92.05% | Two charts: the first figure assumes her Ultimate without its extra effect, the second with it; percent of Stray Off the Path without (full), set at 100% |
| Let's Set Sail | Let's Set Sail full coverage (full): 90.53% / 93.11% | Two charts: the first figure assumes her Ultimate without its extra effect, the second with it; percent of Stray Off the Path without (full), set at 100% |

| Item | Gain ([春风满马](https://www.bilibili.com/video/BV1Rw4m1k7eL/)) | Conditions |
| --- | --- | --- |
| Silent Gaze | Silent Gaze (full): 90.09% / 90.96% | Two charts: the first figure assumes her Ultimate without its extra effect, the second with it; percent of Stray Off the Path without (full), set at 100% |
| Going Along Alone | Going Along Alone full coverage (full): 89.66% / 93.91% | Two charts: the first figure assumes her Ultimate without its extra effect, the second with it; percent of Stray Off the Path without (full), set at 100% |
| The Carat of a Heart | The Carat of a Heart (full): 88.23% / 91.37% | Two charts: the first figure assumes her Ultimate without its extra effect, the second with it; percent of Stray Off the Path without (full), set at 100% |

|  | 春风满马 |
| --- | --- |
| Tip | Her exclusive Stray Off the Path is the first choice, Luxurious Leisure the second. |
| Tip | After those come the exclusive Psychubes of Windsong and Marcus. |
| Tip | Last come general-purpose Psychubes such as Brave New World and His Bounden Duty. |
| Tip | Among 5-star Psychubes, Going Along Alone and Let's Set Sail at full Amplify are good choices, though both come only from the Anecdotes of specific arcanists, so new players may lack them. |
| Reason | Stray Off the Path gives 380 base ATK, and the Incantation Might and Critical DMG of its passive are all things she needs. |
| Tip | Stray Off the Path can go to Windsong or Jiu Niangzi, but it is not much recommended. |
| Reason | The second incantation of Windsong and the Ultimate of Jiu Niangzi clear the Critical DMG it has built up, so it starts over. |
| Reason | Its Incantation Might needs an actively cast single-target incantation: Windsong gets it only on the first card after her Ultimate and the chant follow-ups of Jiu Niangzi never do, so the gain is small. |
| Reason | Outside the City, the exclusive of Jiu Niangzi, tops the chart, yet it is not recommended for ordinary fights: on her it needs full Amplify and at least 10 rounds of Priming Up, the latter above all. |
| Tip | Outside the City can be tried in drawn-out stages such as Mane's Bulletin or high-difficulty roguelike runs. |
| Reason | Blasphemer of Night scores well, but its passive depends on allies, as she cannot trigger it alone. |
| Tip | Blasphemer of Night moves up to the priority of Luxurious Leisure when an ally applies a second Neg Status, such as Annotate from Marcus. |
| Tip | Give her Thunderous Applause only at full Amplify, where it ranks level with a fully amplified Luxurious Leisure; without any Amplify it is not recommended at all. |

## Resonance

|  | [春风满马](https://www.bilibili.com/video/BV1Rw4m1k7eL/) |
| --- | --- |
| Tip | Her Resonance layout changes with whether a teammate raises Critical Rate, such as Mercuria; each case has one layout for Resonance level 9 and one for level 10. |
| Tip | Unlocking a Resonance Pattern for her is not much recommended. |
| Tip | If you do change her Resonance Pattern, Equibalance is worth considering. |
| Reason | Equibalance raises everything and so offsets her low DEF; she has to survive to keep Pinpointed on the enemy. |

## Teams

|  | [春风满马](https://www.bilibili.com/video/BV1Rw4m1k7eL/) |
| --- | --- |
| Tip | To stack Pinpointed with high-rank attack incantations, teammates such as Marcus, who ranks up her own cards often, or Mercuria with Rank Up supply many high-rank cards. |
| Tip | For ranked extra attacks that stack Pinpointed, pair her with Lucy, whose kill follow-up adds 3 stacks, or Windsong, who stacks it very high during her Ultimate. |
| Reason | Grave Digger is a ranked extra incantation queued before it fires, so it stacks Cosmic Energy for Mercuria, raises the multiplier of her first incantation that round, and benefits from Rank Up. |
| Reason | Her main gift to Mercuria is easier Cosmic Energy: with Grave Digger nearly every round, a team of three reaches the Incantation Might buff more often, and a team of four can fit in an Ultimate without losing it. |
| Reason | Mercuria in turn gives her the Incantation Might she lacks and more Critical and DMG Bonus, and the borrowed ranks of Rank Up make rank-2 and rank-3 Grave Digger easier, so the two pair extremely well. |
| Reason | In a team of three, Marcus is better served by her than by Mercuria, though in a team of four the place of Mercuria stays secure. |
| Reason | The pair lift each other: the frequent self rank-ups of Marcus raise her damage, and her strong, quick buff makes up for the middling single-target damage of Marcus. |
| Reason | Rank-up teams stay held back because Ultimates have no rank, while every member of the archetype speeds up their Ultimates. |
| Tip | Whether she plays damage dealer or support, her best partners are other rank-up arcanists, or at least someone with ranked extra actions. |
| Tip | Her teams of four mostly extend her teams of three. |
| Reason | Grave Digger meshes with Marcus and Mercuria: their kits trigger it and its follow-up pays them back, binding rank-up arcanists closer together. |

### Team of three with Marcus

|  | 春风满马 |
| --- | --- |
| Members | [Argus](/arcanists/argus/) + [Marcus](/arcanists/marcus/) + [Vila](/arcanists/vila/) or [Tooth Fairy](/arcanists/tooth-fairy/) or [Kakania](/arcanists/kakania/) or [Barbara](/arcanists/barbara/) |
| Note | Argus buffs Marcus and takes on part of the damage, and Vila heals. |
| Reason | This should be the team of three that suits her best. |
| Tip | Vila is the first choice of healer, as she makes a big difference to Marcus. |
| Tip | Without Vila, another healer such as Tooth Fairy or Kakania can fill the slot. |
| Tip | Barbara is another option: shields for survival, and her Dream Visit partly solves rank-up teams running out of cards to rank up. |

### Team of three with Lucy

|  | 春风满马 |
| --- | --- |
| Members | [Argus](/arcanists/argus/) + [Lucy](/arcanists/lucy/) + [Tooth Fairy](/arcanists/tooth-fairy/) or [Kakania](/arcanists/kakania/) or [Vila](/arcanists/vila/) |
| Note | Argus supports Lucy with DMG Bonus and Critical DMG, and Tooth Fairy heals. |
| Reason | The rank-2 follow-up of Lucy also helps stack Pinpointed. |
| Reason | Her follow-up does not trigger the Insight 3 Grave Digger of Argus, so the two fit less well than in the team with Marcus. |
| Reason | Against an enemy with Pinpointed, Lucy finishes single targets sooner, which covers one of her weak points. |
| Tip | For the healer, Tooth Fairy looks after Lucy and secures the Critical Rate of Argus; Kakania or Vila also work. |

### Team of three with Windsong

|  | 春风满马 |
| --- | --- |
| Members | [Windsong](/arcanists/windsong/) + [Argus](/arcanists/argus/) + [Vila](/arcanists/vila/) or [Kakania](/arcanists/kakania/) or [Tooth Fairy](/arcanists/tooth-fairy/) |
| Note | Windsong bursts, Argus buffs damage and adds some of her own, and Vila heals. |
| Reason | The Ultimate of Windsong is built for burst, and it also stacks Pinpointed high in one go. |
| Reason | Windsong beats Lucy against single targets, so this team suits tanky single bosses better. |
| Tip | For the healer, take Vila first, then Kakania or Tooth Fairy; without them, anyone will do. |

### Team of three with Argus as main damage dealer

|  | 春风满马 |
| --- | --- |
| Members | [Argus](/arcanists/argus/) + [Mercuria](/arcanists/mercuria/) + [Kakania](/arcanists/kakania/) |
| Note | Argus deals the main damage, Mercuria gives damage buffs and some damage, and Kakania takes the healer slot. |
| Reason | Under Rank Up, when Mercuria casts her first incantation in a round full of high-rank cards, Argus is no longer clearly the main damage dealer. |
| Reason | Whichever of them leads, the pair suit each other very well. |
| Reason | Her low base ATK and easily overflowing Critical stats are why this team takes Kakania over Tooth Fairy or Vila. |

### Team of four with Marcus

|  | 春风满马 |
| --- | --- |
| Members | [Argus](/arcanists/argus/) + [Marcus](/arcanists/marcus/) + [Vila](/arcanists/vila/) + [Mercuria](/arcanists/mercuria/) |
| Note | Marcus and Argus share the damage, with Vila and Mercuria in support. |
| Reason | In the rank-up team of four, Argus in place of Kakania makes card play more flexible and the team hit harder. |
| Reason | With three supports around Marcus as the only damage dealer, the team ran short of attack cards; Argus as a second damage dealer eases that a great deal. |
| Reason | This should be the most fitting rank-up team of four. |
| Reason | Without Kakania, the team leans toward two damage dealers. |
| Reason | Marcus can now fit in an occasional Ultimate: Grave Digger makes Cosmic Energy stacking more forgiving and further tempers her too-fast Ultimate cycle. |

### Team of four with Lucy

|  | 春风满马 |
| --- | --- |
| Members | [Argus](/arcanists/argus/) + [Lucy](/arcanists/lucy/) + [Vila](/arcanists/vila/) or [Tooth Fairy](/arcanists/tooth-fairy/) + [Mercuria](/arcanists/mercuria/) |
| Note | The team of three with Lucy, plus Mercuria, whose Rank Up makes Vila the first-choice healer. |
| Reason | Under Rank Up from Mercuria, every follow-up of Lucy counts as rank 3 and takes the extra 200% multiplier of Song of Passion from Vila. |
| Tip | Without Vila, Tooth Fairy takes the slot with little loss. |

### Team of four with Windsong

|  | 春风满马 |
| --- | --- |
| Members | [Argus](/arcanists/argus/) + [Windsong](/arcanists/windsong/) + [Vila](/arcanists/vila/) + [Kakania](/arcanists/kakania/) |
| Note | A lavish line-up in which three supports carry Windsong: Kakania buffs ATK, Argus DMG Bonus, and Vila Critical Rate and Critical DMG. |
| Reason | Argus out-damages other DMG Bonus supports, especially on single targets. |

### Team of four with Argus as main damage dealer

|  | 春风满马 |
| --- | --- |
| Members | [Argus](/arcanists/argus/) + [Mercuria](/arcanists/mercuria/) + [Vila](/arcanists/vila/) + [Kakania](/arcanists/kakania/) |
| Note | Three supports carry Argus: Mercuria, Vila and Kakania. |
| Reason | With Vila added to the team of three, both her own rank-ups and the borrowed ranks of Rank Up gain more from the multiplier of Song of Passion. |
| Reason | Survival is hardly a concern with Kakania and Vila, a very strong defensive pair. |
| Reason | It is recommended only to players set on making Argus their main damage dealer, since the hand may clog. |

## Card play

|  | [春风满马](https://www.bilibili.com/video/BV1Rw4m1k7eL/) |
| --- | --- |
| Tip | Focus the whole team on the enemy carrying Pinpointed, so its damage boost is not wasted. |
