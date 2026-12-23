---
title: "Lucy guide"
description: "The strength and play of Lucy were evaluated by 春风满马 in version 1.9."
aliases:
  - "露西攻略"
  - "ルーシー攻略"
  - "루시 공략"
appliesTo: "Version 1.9, CN server; 1 guide by 春风满马 (Bilibili, published 2024-05-16; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未来1999】加入光荣的进化吧——露西0塑造全面评测丨机制详解 技能解析 出牌思路 心相＆共鸣 (Bilibili, 春风满马, 2024-05-16)"
    url: https://www.bilibili.com/video/BV1vx4y1p7FD/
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

|  | [春风满马](https://www.bilibili.com/video/BV1vx4y1p7FD/) |
| --- | --- |
| Reason | She is both strong and not strong, and the gap between before and after warm-up is huge. |
| Reason | Once warmed up she is strong: five stacks of Data Iteration add 20% ATK, on top of many extra multipliers and effects. |
| Reason | Before warm-up she is weak: very low base ATK, and base incantations with plain multipliers and no added effects. |
| Reason | How strong she is comes down to how fast she warms up and how few rounds that takes. |
| Tip | Speed up her warm-up by defeating stage minions, bringing 37 or Marcus as a Dynamo battery, or using Artefacts and FAME Cards that grant Dynamo. |
| Tip | Long content with more rounds, such as Mane's Bulletin and the roguelike mode, shrinks the share of rounds spent warming up. |
| Reason | She leans toward long fights and suits stages with many enemies. |
| Reason | With 37, Marcus or Dynamo-granting Artefacts and FAME Cards she reaches a very high ceiling; in short fights or stages without minions she looks less impressive, measured against her own best. |
| Reason | Even so she cannot be weak, with an outstanding Critical Technique, Stronger Afflatus against every enemy and a Stronger Afflatus bonus for herself and allies. |
| Reason | Jiu Niangzi and she each have their edge: Jiu Niangzi, with a smoother damage curve, suits short fights, while Lucy, who needs warm-up, suits long ones. |
| Tip | Before warm-up, a low-Portrait Lucy fits best as the sub damage dealer, or as the second main damage dealer in a team of four, playing cards only at key moments. |
| Reason | That is because her cards return little before warm-up, she needs kills to warm up faster, and her Leadership raises allies’ Stronger Afflatus damage. |
| Reason | Her peak needs all four stages of warm-up; before that she is close to a blank slate, so she depends on faster warm-up and long stages even more than Isolde. |

## Incantations and Insight

|  | [春风满马](https://www.bilibili.com/video/BV1vx4y1p7FD/) |
| --- | --- |
| Reason | Leadership from her Insight 3 raises the Stronger Afflatus multiplier, a separate factor that other damage buffs do not dilute; this keeps her valuable and lets her help allies before she is warmed up. |
| Reason | Pragmatist makes up for how rarely an Intellect arcanist faces enemies she is Stronger against, and its own multiplier bonus makes up for Leadership not reaching her. |
| Reason | One stack of Data Iteration is worth almost as much as the ATK bonus other 5- and 6-star arcanists get from Insight 2; five stacks shore up her very low ATK. |
| Tip | Choose whether to reinforce Power of Speed or Electric Surge first to suit the fight. |
| Reason | Reinforcing Power of Speed is likely the more versatile choice, while a reinforced Electric Surge handles enemies with high Reality DEF or high DMG Taken Reduction. |
| Tip | Reinforce Conservation of Energy last if you can. |
| Reason | Its reinforced effect of ignoring Dodge and not triggering Riposte or Reflect is rarely needed, and its extra damage applies only to enemies below half HP. |

## Portrait

| Item | Gain ([春风满马](https://www.bilibili.com/video/BV1vx4y1p7FD/)) | Conditions |
| --- | --- | --- |
| Portrait 2 | recommended: lengthens her burst window and raises its quality | — |
| Portrait 3 | recommended: a large ATK boost | — |
| Portrait 5 | recommended: more ATK, and faster Dynamo gain | — |

|  | 春风满马 |
| --- | --- |
| Reason | As with Jiu Niangzi, every Portrait level brings her a sizeable gain, so no single level is the key one. |
| Reason | At Portrait 0 she is already strong; no Portrait level is a must to use her. |

## Psychubes

|  | [春风满马](https://www.bilibili.com/video/BV1vx4y1p7FD/) |
| --- | --- |
| Reason | Her kit lacks DMG Bonus and Might effects, all her damage comes from incantations, and her Insight 2 and Resonance tie in with Critical stats. |
| Tip | Pick her Psychube by Incantation Might first, DMG Bonus second and Critical stats third. |
| Tip | Her exclusive Steps Forward meets all three: DMG Bonus as its stat, Critical Rate and Incantation Might from its passive, and a very high base ATK of 390. |
| Reason | Highly specialised Psychubes are usually not worth building, but Steps Forward is strong enough to be the exception. |
| Tip | If you would rather not build it, or lack the resources for now, give her Long Night Talk in the meantime. |
| Reason | Pragmatist and Charged Ammunition are both Pos Status, and her Ultimate is a self-buff, so she gets the full effect of both its passives. |
| Tip | After those two come general DMG Psychubes such as His Bounden Duty, or Silent Gaze at full Amplification: not very strong, but usable by anyone and fine without the first two. |
| Tip | With teammates who apply debuffs, such as Isolde or Getian, Let's Set Sail and Yearning Desire at full Amplification are also worth considering. |
| Tip | To use her for auto-battle damage that finishes off enemies, a well-built, highly amplified Knock on the Door also works. |
| Reason | She cannot trigger the passives of those two by herself; teammates have to set them up. |

## Resonance

|  | [春风满马](https://www.bilibili.com/video/BV1vx4y1p7FD/) |
| --- | --- |
| Tip | Lay out her Resonance mainly for Critical stats, with DMG Bonus second. |
| Reason | Her Resonance is cross-shaped, her Insight 2 raises Critical Rate, and her kit has no DMG Bonus effect. |
| Reason | Built this way, a level 10 Resonance reaches 100% Critical Rate with Tooth Fairy and Vila in the team. |
| Tip | That layout suits Psychubes that do not raise Critical Rate; with Steps Forward, switch to a different layout. |

## Teams

|  | [春风满马](https://www.bilibili.com/video/BV1vx4y1p7FD/) |
| --- | --- |
| Tip | Because she gives up card plays before warm-up, her damage-dealing teammates should deal damage themselves and ideally gain Moxie or Eureka often, as 37 and Marcus do. |
| Tip | For the healer, take Tooth Fairy first and Vila second; look at other healers only if you have neither. |
| Reason | Her Reality damage and high Critical Rate settle that choice. |
| Reason | Getian also suits her as a buffer, but in a team of three he has no good Reality healer to pair with. |
| Tip | In a team of four, add 6 or Ezra as a further Dynamo battery. |
| Reason | They are left out of teams of three because their support leans to survival, they do not share the early damage, and they grant Dynamo less often than 37 and Marcus. |
| Tip | Another line-up to try: Lucy with Getian, Isolde and Tooth Fairy, an all-out Reality damage team for long fights. |
| Tip | Another: Lucy with Jiu Niangzi, 37 and Tooth Fairy, a costly follow-up attack team with two limited arcanists. |
| Tip | For new players, Leilani or Darley Clatter can serve as a Dynamo battery that is easy to field. |

### 37 team of three

|  | 春风满马 |
| --- | --- |
| Members | [Lucy](/arcanists/lucy/) + [37](/arcanists/37/) + [Tooth Fairy](/arcanists/tooth-fairy/) or [Vila](/arcanists/vila/) |
| Note | 37 charges Lucy with Dynamo and wears enemies down, and Tooth Fairy or Vila heals. |
| Tip | Before Lucy is warmed up, play 37 often: one action of hers gives 2 Dynamo, nearly as good as Lucy playing a card herself. |
| Reason | 37 needs some damage of her own to wear enemies down; a Portrait helps but is not required, as Lucy warms up within a few rounds with her. |
| Reason | Tooth Fairy handles a team of two damage dealers who both play often more easily; switch to Vila if you lack her or survival is too hard. |

### Marcus team of three

|  | 春风满马 |
| --- | --- |
| Members | [Lucy](/arcanists/lucy/) + [Marcus](/arcanists/marcus/) + [Vila](/arcanists/vila/) |
| Note | Marcus charges Lucy and deals damage, and Vila heals and buffs. |
| Reason | Next to the 37 team it charges her just as fast and deals more damage, but Marcus plays less flexibly and needs more planning. |
| Reason | Early on most of Vila's buffs land on Marcus, so they do little for Lucy before her warm-up. |

### Semmelweis team of three

|  | 春风满马 |
| --- | --- |
| Members | [Lucy](/arcanists/lucy/) + [Semmelweis](/arcanists/semmelweis/) or [Isolde](/arcanists/isolde/) or [Bkornblume](/arcanists/bkornblume/) + [Tooth Fairy](/arcanists/tooth-fairy/) |
| Note | Semmelweis (or Isolde or Bkornblume) buffs Lucy, who carries more of the damage, and Tooth Fairy heals. |
| Reason | This team is more versatile than the first two, since not every player has 37 or Marcus. |
| Reason | Semmelweis charges her less than those two, but not badly, since her Insight also adds Moxie. |
| Reason | Lucy has to carry more of the early damage here, which is fine: Semmelweis's DMG Bonus and Critical Rate are both very useful to her. |

### 37 team of four

|  | 春风满马 |
| --- | --- |
| Members | [Lucy](/arcanists/lucy/) + [37](/arcanists/37/) + [Tooth Fairy](/arcanists/tooth-fairy/) + [6](/arcanists/6/) or [Ezra](/arcanists/ezra/) |
| Note | The 37 team of three plus 6 or Ezra as a second Dynamo battery and extra survival. |
| Reason | 6 or Ezra speeds up her charging and makes the team sturdier in hard stages such as Mane's Bulletin. |

### Marcus team of four

|  | 春风满马 |
| --- | --- |
| Members | [Lucy](/arcanists/lucy/) + [Marcus](/arcanists/marcus/) + [Vila](/arcanists/vila/) + [Shamane](/arcanists/shamane/) or [6](/arcanists/6/) or [Ezra](/arcanists/ezra/) |
| Note | The Marcus team of three plus Shamane for more damage, or 6 or Ezra for survival. |
| Reason | Shamane's debuff that lowers both DEF types fits the team's mixed damage, and his Insight's burst of Moxie also speeds up her charging somewhat. |
| Tip | If survival is still hard, swap Shamane for 6 or Ezra, which also gives Vila a bit more Moxie at the start. |

## Card play

|  | [春风满马](https://www.bilibili.com/video/BV1vx4y1p7FD/) |
| --- | --- |
| Tip | Avoid overflowing her Moxie, or a teammate's Moxie or Eureka: points past the cap give her no Dynamo. |
| Tip | Power of Speed and Electric Surge already get their extra effect at 8 Dynamo, not 10, since casting first gives her Moxie and with it 2 Dynamo. |
| Tip | As her warm-up progresses, shift more of the team's card plays to her; once warmed up she takes most of the actions as the main damage dealer. |
| Tip | While she plays few cards before warm-up, there is no need to force her into a fixed rotation. |
| Tip | Before the first reinforcement, deliberately play out one of her two incantations and keep the other waiting to be reinforced. |
| Tip | To reinforce Power of Speed, play Electric Surge first for Moxie and Dynamo, and hold Power of Speed until after the reinforcement where normal play allows. |
| Tip | After the first reinforcement, play the reinforced incantation first, so she warms up while losing as little damage as possible. |
| Tip | Play her cards mainly during the two rounds of Pragmatist. |
| Reason | During that burst she counts as Stronger against every enemy and gets Pragmatist’s bonus on top, so her cards return more. |
| Tip | Short of her incantation cards, reshuffle with the Timekeeper skill First Melody, or fetch 2 of her cards with Unfinished Tune. |
