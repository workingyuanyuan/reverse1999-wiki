---
title: "Jiu Niangzi guide"
description: "The strength and play of Jiu Niangzi were evaluated by 春风满马 in version 1.6."
aliases:
  - "曲娘攻略"
  - "곡랑 공략"
appliesTo: "Version 1.6, CN server; 1 guide by 春风满马 (Bilibili, published 2024-01-11; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未来1999】强度限定！曲娘0塑造全面评测丨机制详解 技能解析 循环建议 (Bilibili, 春风满马, 2024-01-11)"
    url: https://www.bilibili.com/video/BV1FQ4y1L7d6/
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

|  | [春风满马](https://www.bilibili.com/video/BV1FQ4y1L7d6/) |
| --- | --- |
| Reason | She is very simple to play for damage, though her mechanics take a while to understand. |
| Tip | Jiu Niangzi's whole kit turns on Liquor. |
| Reason | Her follow-up counts as an extra action, which helps clear troublesome minor enemies quickly, for example in stages with fixed HP. |
| Reason | Her weak point at a low Portrait is too little Liquor: one or two hits empty it, follow-ups fail or consume few stacks, and neither Bottoms Up nor the Ultimate reach their full damage. |
| Reason | Her efficient, heavy attack rate makes her a solid T0 Mineral damage dealer, with 6 or Yenisei as a fixed buff partner keeping her Liquor cycling. |
| Reason | Unlike Eternity and Kaalaa Baunaa, who heal themselves so that their teams need little healing, she breaks clearly from that design in survival. |
| Reason | Playing her feels great: fast and brutal, alternating attacks and drinks. |
| Reason | Comparing her with Eternity or Kaalaa Baunaa misses that their roles differ: Kaalaa Baunaa deals Mental DMG, and Eternity, though Reality, leans to survival and AoE damage that eases the healer's load. |

## Incantations and Insight

|  | [春风满马](https://www.bilibili.com/video/BV1FQ4y1L7d6/) |
| --- | --- |
| Reason | Both her main damage skills draw on Liquor: the more she holds, the harder they hit. |
| Reason | Liquor is no choice between Bottoms Up and the Ultimate: Bottoms Up uses up nearly all of it unless she gains Liquor faster than she spends it. |
| Tip | To count statuses for her Insight 1, add up how many kinds of blue status icon the whole team shows; the same icon counts once. |
| Tip | Tipsy also counts as one status type for her Insight 1; filing it under Channel is a personal reading. |
| Reason | Even a rank-1 Bottoms Up reaches an expected 292% multiplier with its follow-up when she has no Cheers, which is generous. |
| Reason | Like Spathodea's second incantation, Baijiu Ladle gains her extra actions, but as a Channel card it was not stopped by Silence or Disarm in testing; only an enemy Ultimate that breaks it, or hard control, ends it. |
| Reason | At Portrait 0 her Liquor goes mostly to follow-ups, so the Ultimate's Penetration Rate bonus comes only around her second or third Ultimate. |
| Tip | The same buff on two allies counts as one type for her Insight 1, even at different values. |
| Reason | Disarm can still stop the Bottoms Up that Tipsy casts. |

## Psychubes

| Item | Gain ([春风满马](https://www.bilibili.com/video/BV1FQ4y1L7d6/)) | Conditions |
| --- | --- | --- |
| Thunderous Applause | 7,851 against one enemy, 9,281 against two, 9,894 against three | Amplification 1; calculated for the general case |
| Thunderous Applause | 8,280 against one enemy, 9,710 against two, 10,323 against three | full Amplification; calculated for the general case |
| His Bounden Duty | 8,402 against one enemy, 10,004 against two, 10,690 against three | Amplification 1; calculated for the general case |
| Let's Set Sail | 8,418 against one enemy, 10,046 against two, 10,744 against three | full Amplification; calculated for the general case |
| Outside the City | 8,781 against one enemy, 10,464 against two, 11,185 against three | Amplification 1; calculated for the general case; counted at full stacks, so real fights differ slightly |
| Yearning Desire | 8,785 against one enemy, 10,324 against two, 10,983 against three | full Amplification; calculated for the general case |
| Long Night Talk | 8,893 against one enemy, 10,404 against two, 11,052 against three | Amplification 1; calculated for the general case |
| Blasphemer of Night | 9,084 against one enemy, 10,632 against two, 11,296 against three | Amplification 1; calculated for the general case |
| Blasphemer of Night | 10,093 against one enemy, 11,814 against two, 12,551 against three | full Amplification; calculated for the general case |
| Outside the City | 10,338 against one enemy, 12,319 against two, 13,168 against three | full Amplification; calculated for the general case; counted at full stacks, so real fights differ slightly |

|  | 春风满马 |
| --- | --- |
| Tip | By calculation, in the general case, Outside the City is the first pick with Psychubes at Amplification 1, and a fully amplified Yearning Desire the alternative. |
| Reason | Blasphemer of Night and Long Night Talk also give high gains. |
| Reason | Long Night Talk pays off even without its ATK bonus, because she badly lacks DMG Bonus. |
| Reason | Neither triggers reliably: Long Night Talk cannot be triggered by her alone and depends on teammates, and Blasphemer of Night is also hard to trigger, so both look better on the chart than in play. |
| Tip | With fully amplified Psychubes, Outside the City is also the first pick. |
| Reason | Outside the City has the same 16% base Critical Rate as Thunderous Applause but 40 more base ATK, which fixes the weakness that left Thunderous Applause behind. |
| Reason | Outside the City is demanding: it stacks only from single-target extra attacks, which only Ms. NewBabel, Jiu Niangzi and Lilya have; 37's incantations are not follow-ups and her passive hits all enemies. |
| Reason | It needs 10 extra actions to fill; Ms. NewBabel depends on her Taunt Ultimate and Lilya on more first incantations, so only Jiu Niangzi fills it fast, and even she needs three rounds at best. |
| Reason | It does not make up for her lack of DMG Bonus, so Psychubes that add damage, such as Yearning Desire, do well on her. |

## Resonance

|  | [春风满马](https://www.bilibili.com/video/BV1FQ4y1L7d6/) |
| --- | --- |
| Tip | Build her Resonance to balance Critical stats and damage, using the level 9 and level 10 layouts as reference. |

## Teams

|  | [春风满马](https://www.bilibili.com/video/BV1FQ4y1L7d6/) |
| --- | --- |
| Tip | To gain Liquor faster, she relies on the whole team carrying many different buffs. |
| Reason | 6 fits her fully: only his Incantation Might overlaps with her own buffs, so he alone covers at least five types. |
| Tip | A Portrait 2 6 can supply Empower Incantation at any time; with him at Portrait 0, other arcanists make up that type. |
| Tip | The core need of her teams is buffs from outside her own Collection of Buffs. |
| Reason | Pickles's passive, Necrologist's Ultimate passive and Balloon Party's balloons, which are Counters, all add types outside her own set. |
| Reason | Ms. NewBabel should not be underrated: alone she gives four types, Shield, the Counter of her Taunt Ultimate, Reality DEF Up from Insight and Fanged Partner. |
| Reason | Outside Mineral, Tennant's passive brings a status buff and a Shield from the start, two types at once. |
| Reason | The key point: each follow-up adds one stack to 37's passive. |
| Reason | Casting Bottoms Up and Baijiu Ladle in one round gives two actions and three follow-ups, so 37 in a four-arcanist team can fire her passive every round. |
| Tip | Build her teams for as many kinds of buffs as possible, and avoid line-ups that are easily countered. |
| Tip | 37 and 6 are her first-choice core partners, at very high priority. |
| Reason | Her Critical stats are already well covered by her high crit growth and her Psychube; what she lacks is DMG Bonus. |
| Tip | So partners who add DMG Bonus suit her: Pickles, Necrologist, 6 or Sonetto. |
| Reason | An-an Lee is easily countered, so she is not recommended as a partner. |
| Tip | When HP pressure is low and the team is well built, Yenisei can take the place of Balloon Party. |
| Reason | The condition is there because Yenisei's healing falls behind a regular healer's the more allies are on the field. |
| Reason | In a four-arcanist team, her damage floor holds as long as the buffs are not far too few. |
| Tip | Players not worried about strength can try other fun arcanists beside her, since a well-built team clears either way. |
| Reason | A line-up with Ms. NewBabel was tried and dropped; Tennant would serve better. |
| Tip | In a four-arcanist team she can fight alongside Eternity or Kaalaa Baunaa. |
| Reason | A three-arcanist team of Jiu Niangzi with Ms. NewBabel is fun to play and worth a try. |
| Tip | In that team, open by merging Ms. NewBabel's first incantation to rank 2, raising the Shield and playing it, turn on her Taunt in round 2, and then Jiu Niangzi simply drinks whenever she has nothing else to do. |

### Pickles team

|  | 春风满马 |
| --- | --- |
| Members | [Jiu Niangzi](/arcanists/jiu-niangzi/) + [Pickles](/arcanists/pickles/) or [Necrologist](/arcanists/necrologist/) or [Sonetto](/arcanists/sonetto/) + [Yenisei](/arcanists/yenisei/) |
| Note | Jiu Niangzi deals the damage, Pickles adds DMG Bonus, and Yenisei heals and supplies buffs. |
| Tip | Necrologist or Sonetto can stand in for Pickles, as weaker substitutes. |
| Reason | Before his Ultimate, Pickles gives only his passive, so he restores her Liquor poorly. |
| Tip | Yenisei at full gives five buffs and Jiu Niangzi four, short of twelve, so give up on twelve and aim for eight types and 2 Liquor. |
| Reason | Pickles's high DMG Bonus suits her and fully covers the damage she lacks. |
| Reason | Yenisei's five types are not easy to reach either: her Ultimate covers only two rounds, and keeping many buffs up takes merging cards for Moxie. |

### Kaalaa Baunaa team

|  | 春风满马 |
| --- | --- |
| Members | [Jiu Niangzi](/arcanists/jiu-niangzi/) + [Kaalaa Baunaa](/arcanists/kaalaa-baunaa/) + [Balloon Party](/arcanists/balloon-party/) |
| Note | Kaalaa Baunaa is the main damage dealer, Jiu Niangzi the sub damage dealer, and Balloon Party heals. |
| Reason | As a sub damage dealer here she does fine, on stages that need no particular counters and reward raw damage. |
| Tip | Kaalaa Baunaa deals the main damage while Jiu Niangzi casts Baijiu Ladle throughout, adding Bottoms Up when the main damage dealer has no cards. |
| Reason | Overall the team plays comfortably. |
| Reason | The orbs Kaalaa Baunaa holds add to Jiu Niangzi's Liquor only once they show as a status, and they usually leave soon with her skills. |
| Reason | That matters little: she needs little Liquor in this team, and Baijiu Ladle is enough. |

### 6 team

|  | 春风满马 |
| --- | --- |
| Members | [Jiu Niangzi](/arcanists/jiu-niangzi/) + [6](/arcanists/6/) + [Balloon Party](/arcanists/balloon-party/) |
| Note | Jiu Niangzi deals the damage, 6 supplies all kinds of buffs, and Balloon Party heals. |
| Reason | It should be a very comfortable team for her, made of buffs throughout. |
| Reason | 6 alone easily fills her Liquor, with striking efficiency. |

### Four-arcanist team with 6, 37 and Tooth Fairy

|  | 春风满马 |
| --- | --- |
| Members | [Jiu Niangzi](/arcanists/jiu-niangzi/) + [6](/arcanists/6/) + [37](/arcanists/37/) + [Tooth Fairy](/arcanists/tooth-fairy/) |
| Note | Jiu Niangzi deals the damage with buffs from 6, and 37 stacks her passive nearly every round. |
| Reason | In a four-arcanist team her Liquor comes more easily: if Jiu Niangzi and 6 reach nine types, 37 makes up the twelve. |
| Tip | If Yenisei comes in alongside 37, note that both give Sturdiness, which counts as one buff type for her. |

## Card play

|  | [春风满马](https://www.bilibili.com/video/BV1FQ4y1L7d6/) |
| --- | --- |
| Reason | Reaching full Liquor every round with a Portrait 0 team is very hard, and the team is slow to get going. |
| Tip | Without Portrait 3, do not chase the maximum Liquor every round; aim for 2 per round. |
| Tip | Cast rank-1 Bottoms Up freely: ranks 2 and 3 do not raise the multiplier of its Liquor follow-up, so upgrading loses a little. |
| Reason | The Bottoms Up from Tipsy comes only after the new round's statuses have settled, so it misses effects that last one round, such as Medicine Pocket's first incantation and Tooth Fairy's Confusion. |
| Tip | So keep the Tipsy attack covered by buffs that last several rounds, or by enemy debuffs, as far as possible. |
| Reason | It does catch effects that start with the round, such as Tooth Fairy's Baby Tooth, 6's start-of-round buffs and her own newly gained buffs. |
| Reason | With 3 Liquor gained automatically each round she can save some for the Ultimate; with 2, follow-ups will most likely use it all. |
| Tip | In practice, Bottoms Up plus Baijiu Ladle plus one teammate card is simple and works; play Baijiu Ladle last. |
| Tip | At Portrait 0, 3 Liquor per round is very hard: only Jiu Niangzi with 6 and Yenisei reaches it in theory, and unreliably, so plan on 2 unless stage buffs help. |
| Tip | Save the Liquor-dumping hand of two Bottoms Up and a Baijiu Ladle for when her Liquor income has grown; before that, one of each with a teammate card does. |
| Reason | Unless two Bottoms Up are cast in one round, a Portrait 0 Jiu Niangzi keeps two separate Liquor budgets: one her incantations fill and empty, one each Ultimate leaves for the next. |
| Tip | Cast Bottoms Up relentlessly. |
