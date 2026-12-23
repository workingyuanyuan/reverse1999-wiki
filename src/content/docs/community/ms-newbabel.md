---
title: "Ms. NewBabel guide"
description: "The strength and play of Ms. NewBabel were evaluated by 春风满马 in version 1.3."
aliases:
  - "新巴別塔攻略"
  - "ニューバベル攻略"
  - "뉴바벨 공략"
  - "新巴别塔攻略"
appliesTo: "Version 1.3, CN server; 1 guide by 春风满马 (Bilibili, published 2023-10-10; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未来1999】另辟蹊径？新巴别塔低塑造全面解析丨痛点 定位 共鸣 心相 剖析 (Bilibili, 春风满马, 2023-10-10)"
    url: https://www.bilibili.com/video/BV168411k738/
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

|  | [春风满马](https://www.bilibili.com/video/BV168411k738/) |
| --- | --- |
| Reason | These ratings are for Ms. NewBabel at low Portrait, not at high Portrait. |
| Reason | Stacking DEF on her is not wrong, but in damage it returns little; those 50 points are not crucial. |
| Tip | Pile on Reality DEF regardless of damage in two cases: when enemy DEF is so high that only Genesis DMG gets through, or when she plays support and has to survive. |
| Reason | Where enemies die to a number of hits rather than to damage, she can work as a support, though not efficiently. |
| Tip | In that support role her damage does not matter: push her Reality DEF as high as you can so her Shields grow. |
| Reason | She needs many actions; as a support she gets too few turns and loses much Riposte damage. |
| Reason | Main damage dealers also need turns but promise more damage than she does, so it is questionable whether she deserves those turns. |
| Reason | The critical build gives up on DEF and puts her Resonance and Psychube toward her DMG part, but her multipliers are too low: damage holds while Moxie keeps her Ultimate going and drops off a cliff once it lapses. |
| Reason | Her Ripostes depend on enemy actions: when enemies spend a turn on buffs or fall in number, her damage drops, so it varies too much. |
| Reason | With her low base multipliers she cannot finish off large HP pools. |
| Reason | The critical build tries to offset the weakness of Genesis DMG by raising her DMG part, yet it does not fix the problem. |
| Reason | Against high-HP enemies or enemies with few actions she struggles as main damage dealer: the turns given to her do not pay back. |
| Reason | Her strong range is enemies with low HP, few in number but acting often, which is not common. |
| Reason | At Resonance level 10, without stacking Reality DEF, she has about 950 Reality DEF, about 750 Mental DEF and over 11,000 HP, yet she suffers under focused fire. |
| Reason | Her kit raises only Reality DEF, so against enemies dealing Mental DMG her stats and Insight go to waste. |
| Reason | The critical Thunderous Applause build is a last resort: it only lifts her damage somewhat and leaves the root problems of low multipliers, Genesis DMG from Reality DEF that cannot keep up with tougher enemy HP, and Riposte frequency tied to the enemy. |
| Reason | Unless her Moxie loop and her reliance on how often enemies act are solved, she feels like dead weight even as a support for other damage dealers. |
| Reason | Fully built, the critical build is playable and deals fair damage when every Riposte lands. |
| Reason | If her Moxie loop falters or enemies act too little, teammates must make up the damage; she fits few fights and depends on the stage. |
| Tip | She does well in stages where attacks bring an extra benefit. |
| Reason | As main damage dealer she is too unstable; only when enemies act often enough and her Ultimate never lapses is she barely enough. |
| Reason | Compared with other main damage dealers she is weak. |

## Incantations and Insight

|  | [春风满马](https://www.bilibili.com/video/BV168411k738/) |
| --- | --- |
| Reason | At Insight 3, once she has been hit 15 times she holds 25% more Reality DEF and ignores Moxie reduction, which is very good. |
| Reason | Old Idea and her Riposte each mix a Reality DMG part, which takes damage bonuses, and a Genesis DMG part set by Reality DEF alone; raising these two parts is what raises her damage. |
| Reason | Bette raises the Genesis DMG part, the one tied to Reality DEF. |
| Reason | The Shield of A New Wave is very rewarding: 150% where a usual one-off heal has about 80%. |
| Reason | An all-damage bonus such as the Ultimate of Pickles does not raise the DEF-based part of her Riposte. |
| Reason | Incantation Might on her Riposte raises only its Reality DMG part, not its DEF part. |
| Reason | The rank-1 card of Bette gives 25% DEF, about as much as a second Insight 3 for her, yet in the test it raised Old Idea of a Portrait 0 Ms. NewBabel by only about 9–10%. |
| Reason | The Genesis DMG of her Riposte grows only when her own Reality DEF does. |

## Psychubes

|  | [春风满马](https://www.bilibili.com/video/BV168411k738/) |
| --- | --- |
| Tip | As main damage dealer, assuming four Ripostes, with Psychubes at low amplification: Hopscotch first, then Thunderous Applause or His Bounden Duty about equally, then Brave New World. |
| Tip | As main damage dealer, assuming four Ripostes, with Psychubes at full amplification: Thunderous Applause, Hopscotch, His Bounden Duty, then Brave New World. |
| Tip | As a support, give her Brave New World. |
| Reason | The order is not fixed: the more Ripostes she makes, the less Brave New World gives, and the fewer, the more. |
| Reason | Each Riposte counts as an extra action and so triggers Psychube effects: every one takes the single-target Critical DMG of Thunderous Applause. |
| Reason | Her Ripostes trigger Brave New World only once, so its uptime and gain are low for her. |
| Reason | Her Ultimate deals no damage itself, so the standing Ultimate damage bonus of Brave New World goes to waste. |
| Reason | Brave New World gives slightly more Reality DEF than other Psychubes, 50 points more than Hopscotch, but those points take no damage or Incantation Might bonus, so they add little. |
| Tip | For that support role, Brave New World is a very good choice. |
| Tip | The critical Thunderous Applause build is still the one recommended, but raising the amplification of Thunderous Applause just for her is not. |

## Resonance

|  | [春风满马](https://www.bilibili.com/video/BV168411k738/) |
| --- | --- |
| Tip | Build her Resonance around Critical Rate and Critical DMG; the reference layouts give 22% Critical Rate and 9% Critical DMG at level 9, and 29.5% and 10% at level 10. |

## Teams

|  | [春风满马](https://www.bilibili.com/video/BV168411k738/) |
| --- | --- |
| Reason | The Rock 6-star main damage dealers, such as Eternity and Kaalaa Baunaa, all heal themselves, so they survive well behind her Shields. |
| Tip | In most fights she wants a damage-reduction support such as Bette or Nick Bottom. |
| Reason | The Riposte team of Ms. NewBabel, Voyager and Balloon Party that many players bring up performs only passably. |
| Tip | In teams, play her as a support: with Pickles as a double-support line-up, or with Kaalaa Baunaa dealing the damage, the team is just about playable. |
| Reason | Used as a pure support she still feels awkward. |

### Team 1

|  | 春风满马 |
| --- | --- |
| Members | [Ms. NewBabel](/arcanists/ms-newbabel/) + [Pickles](/arcanists/pickles/) + [Bette](/arcanists/bette/) |
| Note | Ms. NewBabel is the main damage dealer and takes the turns, Pickles adds to her DMG part, and Bette raises her Genesis part and protects her. |
| Reason | Even a highly amplified Thunderous Applause with Critical Psychubes does not lift her DMG part enough, so Pickles comes in to raise it further. |
| Reason | Bette raises her Genesis part as well and makes up for how fragile she is under focused fire. |

### Team 2

|  | 春风满马 |
| --- | --- |
| Members | [Ms. NewBabel](/arcanists/ms-newbabel/) + [Pickles](/arcanists/pickles/) + [Kaalaa Baunaa](/arcanists/kaalaa-baunaa/) |
| Note | Pickles buffs, and Kaalaa Baunaa either adds damage beside Ms. NewBabel or takes over as main damage dealer. |

## Card play

|  | [春风满马](https://www.bilibili.com/video/BV168411k738/) |
| --- | --- |
| Reason | She needs a great deal of Moxie: her ideal loop gains the 5 Moxie for the next Ultimate during the 2 rounds of the current one. |
| Tip | To close that loop, move cards to merge Old Idea to rank 2, put up the Shield with A New Wave, then play the rank-2 Old Idea; failing that, merge and discard as much as you can. |
| Reason | Rank-2 Old Idea is indispensable to the loop, because cast under a Shield it gives an extra Moxie. |
