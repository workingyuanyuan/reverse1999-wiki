---
title: "Anjo Nala guide"
description: "The strength and play of Anjo Nala were evaluated by 春风满马 in version 2.2."
aliases:
  - "天使娜娜攻略"
  - "アンジョナナ攻略"
  - "안조 날라 공략"
appliesTo: "Version 2.2, CN server; 1 guide by 春风满马 (Bilibili, published 2024-09-19; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未来1999】能控制能输出能爆发，三种形态均可切换！—— 天使娜娜0塑造全面评测丨机制详解 技能解析 角色 配队＆心相＆共鸣 (Bilibili, 春风满马, 2024-09-19)"
    url: https://www.bilibili.com/video/BV1qhtXe6EpC/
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

|  | [春风满马](https://www.bilibili.com/video/BV1qhtXe6EpC/) |
| --- | --- |
| Reason | Anjo Nala can deal damage, control, cycle Moxie quickly, keep up pressure and charge a burst: an all-rounder. |
| Tip | Treat her as three separate sets of Insight passives: the Afflatus of her bound ally decides which damage form she takes. |
| Tip | For stages with one boss, or a big boss with adds, bind a Spirit or Intellect ally: both gain ATK and HP, frequent Feast of Lust follow-ups carry steady single-target damage, and a charged AoE burst comes on top. |
| Tip | For stages with no boss and several waves of enemies, bind a Mineral or Star ally: frequent extra Angel's Temptation brings steady AoE damage and wide-area control. |
| Tip | The Beast or Plant contract fits the widest range of stages, perhaps best those with two or more enemies with very large HP; the extra Moxie she keeps gaining speeds up her Ultimate for burst AoE damage. |
| Reason | All three forms depend on her bound ally playing cards often. |
| Tip | Anjo Nala is a strong sub damage dealer: use her beside a main damage dealer, and do not count on her carrying a team alone. |
| Reason | During Hymn every card her bound ally plays triggers her Insight 3, so her Ultimate and Angel's Temptation charge faster. |
| Reason | Her contract hinges on Afflatus, a core system of the game, so she keeps her value and her place in teams, and benefits whenever strong new arcanists arrive. |
| Reason | The Mineral or Star form gives very strong group control: most likely it Captivates every enemy once every two rounds, making earlier control arcanists look somewhat outclassed. |

## Incantations and Insight

|  | [春风满马](https://www.bilibili.com/video/BV1qhtXe6EpC/) |
| --- | --- |
| Reason | Her Ultimate spends 8 Moxie to cast two Ultimates, hers and her bound ally's, better value than the usual 5 Moxie for one. |
| Reason | The bound ally's Ultimate takes no card and no action, and lands as a concentrated burst. |
| Reason | Feast of Lust Captivates only one target, so the ATK it takes from enemies stays small. |

## Portrait

| Item | Gain ([春风满马](https://www.bilibili.com/video/BV1qhtXe6EpC/)) | Conditions |
| --- | --- | --- |
| Portrait 1 | first to consider: directly raises Angel's Temptation, her main damage; stopping at Portrait 1 or 2 is fine | — |
| Portrait 2 | first to consider: directly raises Angel's Temptation, her main damage; stopping at Portrait 1 or 2 is fine | — |
| Portrait 4 | next to consider: raises all three contract forms and needs fewer Titillated stacks to Captivate | — |
| Portrait 5 | after that: two more Neg Statuses and much higher Ultimate damage, but very costly, and the damage easily overflows | — |

|  | 春风满马 |
| --- | --- |
| Tip | Anjo Nala is strong at Portrait 0, and no Portrait level is required to use her. |
| Reason | Each Portrait gives a sizeable gain, and many favor one contract form: 1 Mineral or Star, 2 indirectly Spirit or Intellect, 3 Beast or Plant, 4 all three, and 5 again Beast or Plant through a higher Ultimate multiplier. |
| Reason | At Portrait 5 her Ultimate multiplier tops out at 1580% (600% + 7 × 140%). |

## Psychubes

| Item | Gain ([春风满马](https://www.bilibili.com/video/BV1qhtXe6EpC/)) | Conditions |
| --- | --- | --- |
| Transcendent Love | 113.99% against one enemy, 113.99% against two, 113.99% against three | Spirit or Intellect bound ally; chart row marked (满) (full); DPM as a percentage of Transcendent Love without the 满 (full) mark, which the chart sets at 100.00% |
| Blasphemer of Night | 110.83% against one enemy, 110.18% against two, 110.28% against three | Spirit or Intellect bound ally; chart row marked 全覆盖 (full coverage) and (满) (full); DPM as a percentage of Transcendent Love without the 满 (full) mark, which the chart sets at 100.00% |
| Blasphemer of Night | 99.75% against one enemy, 99.16% against two, 99.25% against three | Spirit or Intellect bound ally; chart row marked 半覆盖 (half coverage) and (满) (full); DPM as a percentage of Transcendent Love without the 满 (full) mark, which the chart sets at 100.00% |
| Blasphemer of Night | 99.75% against one enemy, 99.16% against two, 99.25% against three | Spirit or Intellect bound ally; chart row marked 全覆盖 (full coverage); DPM as a percentage of Transcendent Love without the 满 (full) mark, which the chart sets at 100.00% |
| Same Old Story | 97.39% against one enemy, 98.21% against two, 98.69% against three | Spirit or Intellect bound ally; chart row marked (满) (full); DPM as a percentage of Transcendent Love without the 满 (full) mark, which the chart sets at 100.00% |
| Yearning Desire | 96.02% against one enemy, 95.79% against two, 96.13% against three | Spirit or Intellect bound ally; chart row marked 全覆盖 (full coverage) and (满) (full); DPM as a percentage of Transcendent Love without the 满 (full) mark, which the chart sets at 100.00% |
| Hopscotch | 95.31% against one enemy, 96.34% against two, 96.95% against three | Spirit or Intellect bound ally; chart row marked 4层 (4 stacks) and (满) (full); DPM as a percentage of Transcendent Love without the 满 (full) mark, which the chart sets at 100.00% |
| Silent Gaze | 94.65% against one enemy, 94.85% against two, 95.06% against three | Spirit or Intellect bound ally; chart row marked 全覆盖 (full coverage) and (满) (full); DPM as a percentage of Transcendent Love without the 满 (full) mark, which the chart sets at 100.00% |
| Same Old Story | 94.25% against one enemy, 94.22% against two, 94.40% against three | Spirit or Intellect bound ally; chart row with no mark; DPM as a percentage of Transcendent Love without the 满 (full) mark, which the chart sets at 100.00% |
| Blasphemer of Night | 94.21% against one enemy, 93.65% against two, 93.73% against three | Spirit or Intellect bound ally; chart row marked 半覆盖 (half coverage); DPM as a percentage of Transcendent Love without the 满 (full) mark, which the chart sets at 100.00% |
| Hopscotch | 92.38% against one enemy, 92.61% against two, 92.94% against three | Spirit or Intellect bound ally; chart row marked 2层 (2 stacks) and (满) (full); DPM as a percentage of Transcendent Love without the 满 (full) mark, which the chart sets at 100.00% |
| Hopscotch | 92.38% against one enemy, 92.61% against two, 92.94% against three | Spirit or Intellect bound ally; chart row marked 4层 (4 stacks); DPM as a percentage of Transcendent Love without the 满 (full) mark, which the chart sets at 100.00% |

| Item | Gain ([春风满马](https://www.bilibili.com/video/BV1qhtXe6EpC/)) | Conditions |
| --- | --- | --- |
| His Bounden Duty | 91.50% against one enemy, 91.72% against two, 91.96% against three | Spirit or Intellect bound ally; chart row with no mark; DPM as a percentage of Transcendent Love without the 满 (full) mark, which the chart sets at 100.00% |
| Hopscotch | 90.91% against one enemy, 90.75% against two, 90.94% against three | Spirit or Intellect bound ally; chart row marked 2层 (2 stacks); DPM as a percentage of Transcendent Love without the 满 (full) mark, which the chart sets at 100.00% |
| Brave New World | 84.91% against one enemy, 85.85% against two, 86.40% against three | Spirit or Intellect bound ally; chart row marked (满) (full); DPM as a percentage of Transcendent Love without the 满 (full) mark, which the chart sets at 100.00% |
| Transcendent Love | 113.99% against one enemy, 113.99% against two, 113.99% against three | Beast or Plant bound ally; chart row marked (满) (full); DPM as a percentage of Transcendent Love without the 满 (full) mark, which the chart sets at 100.00% |
| Blasphemer of Night | 105.86% against one enemy, 105.72% against two, 106.08% against three | Beast or Plant bound ally; chart row marked 全覆盖 (full coverage) and (满) (full); DPM as a percentage of Transcendent Love without the 满 (full) mark, which the chart sets at 100.00% |
| Same Old Story | 99.78% against one enemy, 100.30% against two, 100.54% against three | Beast or Plant bound ally; chart row marked (满) (full); DPM as a percentage of Transcendent Love without the 满 (full) mark, which the chart sets at 100.00% |
| Hopscotch | 98.22% against one enemy, 98.87% against two, 99.19% against three | Beast or Plant bound ally; chart row marked 4层 (4 stacks) and (满) (full); DPM as a percentage of Transcendent Love without the 满 (full) mark, which the chart sets at 100.00% |
| Brave New World | 97.30% against one enemy, 94.15% against two, 93.07% against three | Beast or Plant bound ally; chart row marked (满) (full); DPM as a percentage of Transcendent Love without the 满 (full) mark, which the chart sets at 100.00% |
| Blasphemer of Night | 95.27% against one enemy, 95.15% against two, 95.47% against three | Beast or Plant bound ally; chart row marked 半覆盖 (half coverage) and (满) (full); DPM as a percentage of Transcendent Love without the 满 (full) mark, which the chart sets at 100.00% |
| Blasphemer of Night | 95.27% against one enemy, 95.15% against two, 95.47% against three | Beast or Plant bound ally; chart row marked 全覆盖 (full coverage); DPM as a percentage of Transcendent Love without the 满 (full) mark, which the chart sets at 100.00% |
| Silent Gaze | 94.59% against one enemy, 94.76% against two, 94.93% against three | Beast or Plant bound ally; chart row marked 全覆盖 (full coverage) and (满) (full); DPM as a percentage of Transcendent Love without the 满 (full) mark, which the chart sets at 100.00% |
| Same Old Story | 92.94% against one enemy, 93.03% against two, 93.24% against three | Beast or Plant bound ally; chart row with no mark; DPM as a percentage of Transcendent Love without the 满 (full) mark, which the chart sets at 100.00% |

| Item | Gain ([春风满马](https://www.bilibili.com/video/BV1qhtXe6EpC/)) | Conditions |
| --- | --- | --- |
| Yearning Desire | 92.29% against one enemy, 92.41% against two, 92.89% against three | Beast or Plant bound ally; chart row marked 全覆盖 (full coverage) and (满) (full); DPM as a percentage of Transcendent Love without the 满 (full) mark, which the chart sets at 100.00% |
| Hopscotch | 91.83% against one enemy, 92.09% against two, 92.37% against three | Beast or Plant bound ally; chart row marked 2层 (2 stacks) and (满) (full); DPM as a percentage of Transcendent Love without the 满 (full) mark, which the chart sets at 100.00% |
| Hopscotch | 91.83% against one enemy, 92.09% against two, 92.37% against three | Beast or Plant bound ally; chart row marked 4层 (4 stacks); DPM as a percentage of Transcendent Love without the 满 (full) mark, which the chart sets at 100.00% |
| Brave New World | 91.50% against one enemy, 90.27% against two, 89.87% against three | Beast or Plant bound ally; chart row with no mark; DPM as a percentage of Transcendent Love without the 满 (full) mark, which the chart sets at 100.00% |
| His Bounden Duty | 91.42% against one enemy, 91.62% against two, 91.82% against three | Beast or Plant bound ally; chart row with no mark; DPM as a percentage of Transcendent Love without the 满 (full) mark, which the chart sets at 100.00% |
| Blasphemer of Night | 89.98% against one enemy, 89.86% against two, 90.16% against three | Beast or Plant bound ally; chart row marked 半覆盖 (half coverage); DPM as a percentage of Transcendent Love without the 满 (full) mark, which the chart sets at 100.00% |
| Transcendent Love | 113.99% against one enemy, 113.99% against two, 113.99% against three | Mineral or Star bound ally; chart row marked (满) (full); DPM as a percentage of Transcendent Love without the 满 (full) mark, which the chart sets at 100.00% |
| Blasphemer of Night | 109.23% against one enemy, 109.11% against two, 109.37% against three | Mineral or Star bound ally; chart row marked 全覆盖 (full coverage) and (满) (full); DPM as a percentage of Transcendent Love without the 满 (full) mark, which the chart sets at 100.00% |
| Same Old Story | 105.84% against one enemy, 107.17% against two, 107.73% against three | Mineral or Star bound ally; chart row marked (满) (full); DPM as a percentage of Transcendent Love without the 满 (full) mark, which the chart sets at 100.00% |
| Blasphemer of Night | 98.31% against one enemy, 98.20% against two, 98.43% against three | Mineral or Star bound ally; chart row marked 半覆盖 (half coverage) and (满) (full); DPM as a percentage of Transcendent Love without the 满 (full) mark, which the chart sets at 100.00% |
| Blasphemer of Night | 98.31% against one enemy, 98.20% against two, 98.43% against three | Mineral or Star bound ally; chart row marked 全覆盖 (full coverage); DPM as a percentage of Transcendent Love without the 满 (full) mark, which the chart sets at 100.00% |
| Same Old Story | 97.14% against one enemy, 97.60% against two, 97.91% against three | Mineral or Star bound ally; chart row with no mark; DPM as a percentage of Transcendent Love without the 满 (full) mark, which the chart sets at 100.00% |

| Item | Gain ([春风满马](https://www.bilibili.com/video/BV1qhtXe6EpC/)) | Conditions |
| --- | --- | --- |
| Hopscotch | 96.03% against one enemy, 96.60% against two, 96.92% against three | Mineral or Star bound ally; chart row marked 4层 (4 stacks) and (满) (full); DPM as a percentage of Transcendent Love without the 满 (full) mark, which the chart sets at 100.00% |
| Yearning Desire | 94.73% against one enemy, 94.84% against two, 95.23% against three | Mineral or Star bound ally; chart row marked 全覆盖 (full coverage) and (满) (full); DPM as a percentage of Transcendent Love without the 满 (full) mark, which the chart sets at 100.00% |
| Silent Gaze | 94.56% against one enemy, 94.72% against two, 94.87% against three | Mineral or Star bound ally; chart row marked 全覆盖 (full coverage) and (满) (full); DPM as a percentage of Transcendent Love without the 满 (full) mark, which the chart sets at 100.00% |
| Blasphemer of Night | 92.84% against one enemy, 92.74% against two, 92.96% against three | Mineral or Star bound ally; chart row marked 半覆盖 (half coverage); DPM as a percentage of Transcendent Love without the 满 (full) mark, which the chart sets at 100.00% |
| Hopscotch | 92.10% against one enemy, 92.32% against two, 92.58% against three | Mineral or Star bound ally; chart row marked 2层 (2 stacks) and (满) (full); DPM as a percentage of Transcendent Love without the 满 (full) mark, which the chart sets at 100.00% |
| Hopscotch | 92.10% against one enemy, 92.32% against two, 92.58% against three | Mineral or Star bound ally; chart row marked 4层 (4 stacks); DPM as a percentage of Transcendent Love without the 满 (full) mark, which the chart sets at 100.00% |
| His Bounden Duty | 91.39% against one enemy, 91.57% against two, 91.75% against three | Mineral or Star bound ally; chart row with no mark; DPM as a percentage of Transcendent Love without the 满 (full) mark, which the chart sets at 100.00% |
| Hopscotch | 90.13% against one enemy, 90.18% against two, 90.40% against three | Mineral or Star bound ally; chart row marked 2层 (2 stacks); DPM as a percentage of Transcendent Love without the 满 (full) mark, which the chart sets at 100.00% |
| Brave New World | 86.37% against one enemy, 87.04% against two, 86.26% against three | Mineral or Star bound ally; chart row marked (满) (full); DPM as a percentage of Transcendent Love without the 满 (full) mark, which the chart sets at 100.00% |

|  | 春风满马 |
| --- | --- |
| Tip | Whatever her contract form, her signature Transcendent Love is the first choice. |
| Tip | Next come Blasphemer of Night or Same Old Story, the signature of Getian. |
| Tip | Below those come general Psychubes such as His Bounden Duty. |
| Tip | Among 5-star Psychubes, Yearning Desire and Silent Gaze at full Amplification are good choices. |
| Reason | Transcendent Love has 390 base ATK, and its passive gives Critical Rate, Critical DMG and DMG Bonus, all of which she needs. |
| Reason | Its DPM lead over Blasphemer of Night and Same Old Story is small, but it also directly raises teammates' damage, which few Psychubes do. |
| Reason | Blasphemer of Night calculates well as usual, and the random Neg Statuses from her Ultimate fully meet its condition. |
| Reason | Even without her Ultimate, her incantations reliably apply Titillated, and a teammate adding another Neg Status, such as Marcus's Annotate or Weakness, Argus's Pinpointed or Tooth Fairy's Confusion, turns its bonus on easily. |
| Reason | Same Old Story demands a Beast wearer who channels and deals damage mainly with mass attacks, and Anjo Nala meets all three. |
| Tip | Same Old Story calculates fairly well; if her signature is out of reach for now and you have it built, use it. |
| Reason | Hopscotch ranks well in the calculation but is not recommended, since it only works in stages where enemies are killed and leave the field. |
| Tip | In stages where kills stack its buff, Hopscotch is still a fun pick. |
| Reason | Outside the City, Stray Off the Path and Knock on the Door need the wearer to take Extra Actions, so each serves only one of her contract forms and wants full Amplification. |
| Tip | With a Spirit or Intellect bound ally, a built Outside the City or Stray Off the Path works. |
| Reason | At full Amplification Outside the City expects about as much damage as full-coverage Blasphemer of Night and Same Old Story; Stray Off the Path is a little lower but fine. |
| Tip | A fully amplified Knock on the Door, the signature of Isolde, can go with a Mineral or Star bound ally. |
| Reason | Its numbers are ordinary, about those of Same Old Story at Amplification 0, so it is only a stopgap. |

## Resonance

|  | [春风满马](https://www.bilibili.com/video/BV1qhtXe6EpC/) |
| --- | --- |
| Reason | Separate Resonance layouts for her three contract forms differ very little, not worth rearranging for so small a gain. |
| Tip | Use the one layout with the best DPM: Critical as main stat, DMG Bonus as secondary. |
| Reason | By the DPM data, Genuinity is best with a Spirit, Intellect, Mineral or Star bound ally, and Elucidation with a Beast or Plant one. |
| Tip | Even so, pick neither: unlock Equibalance as her Resonance Pattern. |
| Reason | Unlocking a Resonance Pattern is costly, and Equibalance covers both cases in full while making her sturdier. |

## Teams

|  | [春风满马](https://www.bilibili.com/video/BV1qhtXe6EpC/) |
| --- | --- |
| Tip | Bind a main damage dealer who plays attack cards often, not a sub damage dealer, support or healer whose cards are restricted or easily stuck. |
| Tip | With a Spirit, Intellect, Star or Mineral bound ally, where she follows up often with her incantations, Tooth Fairy, who buffs the whole team, usually comes before Vila, who buffs one ally. |
| Tip | The most recommended contract is a Spirit or Intellect main damage dealer, in practice Lucy, for single-target damage; Mineral or Star comes second. |
| Reason | While Anjo Nala is in Hymn, every card Lucy plays brings a 180% single-target follow-up, which should give the highest expected total damage of the three forms. |
| Reason | Its weak point: that follow-up locks onto the enemy with the lowest HP percentage, like the Channel follow-up of Jiu Niangzi, so in stages full of small enemies the damage can be wasted. |
| Tip | Where you need fast clearing or strong control, binding a Mineral or Star main damage dealer such as Jiu Niangzi, Windsong or 37 is a good choice. |
| Reason | While she is in Hymn, each card that Mineral or Star main damage dealer plays adds a 150% AoE hit, at most twice per round. |
| Reason | A Beast or Plant contract works, but an Ultimate at 8 Moxie with an unremarkable multiplier looks weak beside the gains of the other two forms. |
| Tip | At Portrait 0, if either of the first two forms is open to you, giving up the Beast or Plant contract is acceptable. |

### Lucy team of three

|  | 春风满马 |
| --- | --- |
| Members | [Lucy](/arcanists/lucy/) + [Anjo Nala](/arcanists/anjo-nala/) + [Tooth Fairy](/arcanists/tooth-fairy/) |
| Note | Lucy is the main damage dealer and bound ally, Anjo Nala the sub damage dealer, and Tooth Fairy heals the whole team. |
| Reason | Lucy's low ATK hardly matters, since Insight 1 shares only a small part of each other's stats. |
| Reason | At Portrait 0 Anjo Nala needs only 8 Moxie for her Ultimate, so Lucy's Ultimate comes no slower, even a little faster. |
| Reason | Her Insight 3 follow-up Feast of Lust hits the enemy with the lowest HP percentage, finishing it off and triggering Lucy's follow-up. |
| Tip | A team with two damage dealers like this is best healed by Tooth Fairy, who heals the whole team. |

### 37 team of three

|  | 春风满马 |
| --- | --- |
| Members | [37](/arcanists/37/) + [Anjo Nala](/arcanists/anjo-nala/) + [Tooth Fairy](/arcanists/tooth-fairy/) |
| Note | 37 is the main damage dealer and bound ally, Anjo Nala the sub damage dealer, and Tooth Fairy heals. |
| Reason | Every card 37 plays adds an Angel's Temptation through Insight 3; as an Extra Action it also gives 37 Eureka, so one action yields 2 Eureka. |
| Reason | The Ultimate that Anjo Nala casts on her own at the start of a round also counts as an Extra Action and builds Eureka for 37. |
| Tip | 37 should have some Portraits, so the team's damage does not suffer. |

### Windsong team of three

|  | 春风满马 |
| --- | --- |
| Members | [Windsong](/arcanists/windsong/) + [Anjo Nala](/arcanists/anjo-nala/) + [Vila](/arcanists/vila/) |
| Note | Windsong is the main damage dealer and bound ally, Anjo Nala the sub damage dealer, and Vila heals and buffs Windsong. |
| Reason | Anjo Nala's follow-ups give Windsong no Eureka, but after a critical hit they can stack her Measure. |
| Reason | Windsong's second incantation creates cards, so she plays often and has ammunition, which keeps Anjo Nala's follow-ups frequent. |
| Reason | Vila is the obvious healer here, since she raises Windsong a great deal. |
| Reason | The HP that Anjo Nala's Ultimate takes from her bound ally does not count toward Empathy; otherwise Kakania would suit the survival slot. |

### Jiu Niangzi team of three

|  | 春风满马 |
| --- | --- |
| Members | [Jiu Niangzi](/arcanists/jiu-niangzi/) + [Anjo Nala](/arcanists/anjo-nala/) + [Tooth Fairy](/arcanists/tooth-fairy/) |
| Note | Jiu Niangzi is the main damage dealer, Anjo Nala adds frequent AoE follow-ups, and Tooth Fairy heals. |
| Reason | The two have no mechanical synergy: Jiu Niangzi is chosen because both are strong and their kits do not clash, so Anjo Nala still lifts the team. |
| Reason | Jiu Niangzi already suits daily clearing stages, and Anjo Nala's frequent Angel's Temptation complements her there. |

### Melania team of three

|  | 春风满马 |
| --- | --- |
| Members | [Melania](/arcanists/melania/) + [Anjo Nala](/arcanists/anjo-nala/) + [Vila](/arcanists/vila/) |
| Note | Melania is the main damage dealer and Beast bound ally who speeds up Moxie, Anjo Nala the sub damage dealer, and Vila heals. |
| Reason | Melania speeds up the Moxie cycle and is Beast, so as bound ally she helps Anjo Nala reach her Ultimate quickly. |
| Reason | Melania's own damage is rather ordinary, so this team is mostly for players fond of her. |
| Tip | To pair Melania with Anjo Nala, Melania should preferably have Portrait 2, to gain Moxie faster. |

### Marcus team of four

|  | 春风满马 |
| --- | --- |
| Members | [Marcus](/arcanists/marcus/) + [Anjo Nala](/arcanists/anjo-nala/) + [Vila](/arcanists/vila/) + [Argus](/arcanists/argus/) or [Mercuria](/arcanists/mercuria/) |
| Note | Marcus is the main damage dealer and bound ally, Anjo Nala the sub damage dealer, Vila heals, and Argus or Mercuria joins as a further strong sub damage dealer. |
| Reason | Marcus was not suggested for a team of three: Anjo Nala is Beast, so Marcus cannot meet the condition for Perusal and loses its fast Moxie; a team of four removes the problem. |
| Reason | Marcus's rank 2 and 3 incantations give 2 Moxie per card, a very fast cycle, and the Moxie Marcus tends to overflow finally has a use. |
| Reason | Marcus also applies Annotate and Weakness, two Neg Statuses that raise Anjo Nala's extra multipliers. |
| Reason | Vila takes the healer slot: with a Beast or Plant bound ally Anjo Nala acts less often, so Vila's single-target buff keeps up. |
| Tip | Fill the fourth slot with Argus or Mercuria depending on the stage. |

### Lucy team of four

|  | 春风满马 |
| --- | --- |
| Members | [Lucy](/arcanists/lucy/) + [Anjo Nala](/arcanists/anjo-nala/) + [Tooth Fairy](/arcanists/tooth-fairy/) + [Argus](/arcanists/argus/) or [Mercuria](/arcanists/mercuria/) |
| Note | The Lucy team of three with Argus, or Mercuria against groups, as fourth member. |
| Reason | Argus joins as a DMG Bonus and Critical DMG buffer and steadily gives Anjo Nala one more Neg Status, Pinpointed, raising the extra multiplier of her follow-up Feast of Lust. |
| Reason | Single-target Pinpointed, with her follow-up that hits low-HP enemies, raises the HP line at which Lucy can finish an enemy, or kills it outright to trigger Lucy's follow-up. |

### 37 team of four

|  | 春风满马 |
| --- | --- |
| Members | [37](/arcanists/37/) + [Anjo Nala](/arcanists/anjo-nala/) + [Tooth Fairy](/arcanists/tooth-fairy/) + [Argus](/arcanists/argus/) or [Mercuria](/arcanists/mercuria/) |
| Note | The 37 team of three with Argus against single targets, or Mercuria against groups, as fourth member. |
| Reason | Argus plays the same part as in the Lucy team and covers this team's weaker single-target damage, as it excels at AoE. |
| Reason | Her follow-up Angel's Temptation has no rank, otherwise Pinpointed would stack faster. |

### Windsong team of four

|  | 春风满马 |
| --- | --- |
| Members | [Windsong](/arcanists/windsong/) + [Anjo Nala](/arcanists/anjo-nala/) + [Vila](/arcanists/vila/) + [Kakania](/arcanists/kakania/) |
| Note | Windsong and Anjo Nala are the two damage dealers, Vila heals, and Kakania is the fourth member. |
| Reason | It is a variant of the usual line-up of three supports around one damage dealer, and whether it beats the original is very doubtful. |
| Reason | Not everyone can field the original line-up, so newer players who own Windsong gain one more option. |
| Reason | With Anjo Nala in place of Mercuria, the team's damage against groups is stronger. |

### Jiu Niangzi team of four

|  | 春风满马 |
| --- | --- |
| Members | [Jiu Niangzi](/arcanists/jiu-niangzi/) + [Anjo Nala](/arcanists/anjo-nala/) + [Tooth Fairy](/arcanists/tooth-fairy/) + [Mercuria](/arcanists/mercuria/) |
| Note | The Jiu Niangzi team of three with Mercuria as fourth member, buffing both damage dealers. |
| Reason | Mercuria gives DMG Bonus, Critical Rate, Critical DMG and Incantation Might buffs, all of which Jiu Niangzi and Anjo Nala need. |
| Reason | Three of those buffs, together with Anjo Nala's Channel, help Jiu Niangzi build Liquor. |
| Reason | Jiu Niangzi, Anjo Nala and Tooth Fairy are all of Natural Afflatus, so Mercuria starts with full Moxie and reaches her Ultimate sooner, shortening the battle. |
| Reason | Jiu Niangzi and Mercuria may overlap in their Incantation Might boosts, but the effect is small. |

## Card play

|  | [春风满马](https://www.bilibili.com/video/BV1qhtXe6EpC/) |
| --- | --- |
| Tip | Her bound ally's cards come before hers: let the bound ally play as many cards as possible. |
