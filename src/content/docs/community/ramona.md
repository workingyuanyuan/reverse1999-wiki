---
title: "Ramona guide"
description: "The strength and play of Ramona were evaluated by 春风满马 in version 3.5."
aliases:
  - "拉莫納攻略"
  - "ラモナ攻略"
  - "라모나 공략"
  - "拉莫纳攻略"
appliesTo: "Version 3.5, CN server; 1 guide by 春风满马 (Bilibili and YouTube, published 2026-03-26; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未來1999】毒隊重獲新生！拉莫納0塑造評測丨機制解析 出牌思路 配隊建議 心相選擇 共鳴擺放 (YouTube, 春风满马, 2026-03-30)"
    url: https://www.youtube.com/watch?v=XEEKaf0jYZY
  - title: "【重返未来1999】毒队重获新生！拉莫纳0塑造评测丨机制解析 出牌思路 配队建议 心相选择 共鸣摆放 (Bilibili, 春风满马, 2026-03-26)"
    url: https://www.bilibili.com/video/BV13AXHBLEpW/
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

|  | [春风满马](https://www.youtube.com/watch?v=XEEKaf0jYZY) |
| --- | --- |
| Reason | Ramona is not the survival arcanist poison teams hoped for, yet her effects are strong enough to put the classic poison team back among the top teams. |
| Tip | Her skill mechanics come down to two things: more Poison resolves and stronger Poison effects. |
| Reason | Even at 3 to 4 stacks she is the strongest arcanist at resolving Poison. |
| Reason | In fights where enemies fall in quick succession, she even has a chance of clearing adds continuously, which poison teams could not do before. |
| Tip | Ramona is a support who also deals damage, made for poison teams. |

## Incantations and Insight

|  | [春风满马](https://www.youtube.com/watch?v=XEEKaf0jYZY) |
| --- | --- |
| Reason | With 6 stacks of Spirit Repellent on an enemy, 6 extra rounds of Poison resolve at the end of each round, a huge amount of damage for a classic poison team. |
| Reason | At Portrait 0, card plays and the luck of the draw make 6 stacks of Spirit Repellent nearly impossible; most of the time she keeps 3 to 4. |
| Reason | Insight 3 gives her a chance at full stacks even at Portrait 0: for each enemy defeated in a round, every enemy gets a stack of Spirit Repellent at the start of the next round. |
| Tip | Against groups too tanky to thin out this way, add damage with the other effects of her Ultimate. |
| Reason | Six Poison instances to transform are easy to come by, so Expellant readily reaches its 300% base multiplier. |
| Reason | Her Ultimate comes early and stays up: 2 Moxie at battle start, 1 more on her first follow-up attack each round, and the rewritten Precast Incantation from her Ultimate keeps the cycle going. |
| Reason | Keeping Expellant longer pays less than the Hag's Bane of Willow with Euphoria: each round adds only 25%, and the bonuses add up instead of multiplying as Hag's Bane does. |
| Reason | At Portrait 0 the extra Poison damage when Expellant ends is a fixed 1050% multiplier, without the bonus it builds up each round. |
| Reason | Compared with Hag's Bane, Expellant deals damage sooner since it needs no setup, and covers groups of enemies better. |

## Psychubes

|  | [春风满马](https://www.youtube.com/watch?v=XEEKaf0jYZY) |
| --- | --- |
| Tip | Her exclusive Psychube Drown Out the Hustle is an option. |
| Reason | It has high base ATK, and at full Amplification raises her Genesis DMG by 12% and the Poison damage of the team by up to 9%. |
| Reason | Its damage bonus and support value are on the low side, though, and she deals a share of the Poison damage herself. |
| Tip | So Falling for a Sweet Phenomenon or Her Mournful Face, which greatly raise her own Poison damage, also work, and in most cases can take the place of her exclusive; the narration names Falling for a Sweet Phenomenon first, while the Psychube card lists Her Mournful Face first. |
| Tip | Against enemies that take reduced Genesis DMG, Falling for a Sweet Phenomenon, which raises Genesis DMG by a very large amount, can even beat her exclusive. |
| Tip | Without any of these, or with none levelled, fall back on high-ATK Psychubes such as Her Second Life or Never-Ending Q&A. |

## Resonance

|  | [春风满马](https://www.youtube.com/watch?v=XEEKaf0jYZY) |
| --- | --- |
| Tip | Build Resonance mainly on ATK and Critical stats. |
| Tip | For the Resonance Pattern, choose Aspirational, which raises Critical DMG. |

## Teams

|  | [春风满马](https://www.youtube.com/watch?v=XEEKaf0jYZY) |
| --- | --- |
| Tip | Do not team Ramona with Ezio Auditore. |
| Reason | Ezio Auditore adds Genesis DMG to his attacks from the number of Poison instances on the enemy, but Ramona applies few of them and her resolves do nothing for him. |

### Ramona poison team

|  | 春风满马 |
| --- | --- |
| Members | [Ramona](/arcanists/ramona/) + [Tuesday](/arcanists/tuesday/) + [Willow](/arcanists/willow/) + [Marsha](/arcanists/marsha/) or [Kiperina](/arcanists/kiperina/) or [Vila](/arcanists/vila/) or [Medicine Pocket](/arcanists/medicine-pocket/) |
| Note | Ramona and Willow with Euphoria share the damage, Tuesday with Euphoria is the core, and the last slot is a survival arcanist who needs few card plays (Vila and Medicine Pocket with Euphoria). |
| Reason | When several enemies leave in one round, every enemy has at least 2 to 3 stacks of Spirit Repellent the next round; with the Poison her Insight 1 puts on newcomers and the damage of the Array of Tuesday with Euphoria and the Hag's Bane of Willow with Euphoria, fresh adds stand a good chance of falling at once, and the fight keeps snowballing. |
| Reason | In a fight where the adds keep falling, the boss with the most HP keeps full stacks of Spirit Repellent and takes heavy Poison damage throughout. |
| Reason | Her resolves, which take nothing off the Poison and which no one else matches, set off the Hag's Bane of Willow with Euphoria again and again for solid damage. |
| Reason | When she casts her Ultimate for the rewritten Precast Ghost-Be-Gone and more resolves, the Expellant it creates also takes a share of the damage. |
| Reason | Overall it gains more than pairing Willow with Euphoria with Lorentz Butterfly. |
| Reason | Its drawback is tight card plays: Ramona needs them for her Ultimate and Possessed incantations, Willow with Euphoria mostly for Moxie and to keep her Channel going. |
| Reason | The rewrite from Exorcist-for-Hire is also unreliable: the incantations of Ramona that take it first may not be in hand, and a rewritten card may never get played. |
| Tip | In this team, weigh card plays between Ramona, Willow with Euphoria and the rest of the team. |
| Reason | Tuesday with Euphoria stays the fixed core of poison teams: she lets Poison damage crit and supplies the damage multipliers poison teams lack. |
| Reason | Expellant reaches its highest damage only when the Array of Tuesday with Euphoria holds the Poison in place. |
| Tip | With so few card plays left, pick a survival arcanist who needs none, such as Marsha or Kiperina. |
| Reason | Poison crits do not count as incantation crits and do not trigger the Insight passive of Kiperina for Eureka; she fits here thanks to the extra actions of Ramona. |
| Tip | Without either, use Vila with Euphoria or Medicine Pocket with Euphoria, survival arcanists who use few or no card plays. |
| Tip | Cast the Ultimates of Tuesday with Euphoria and Ramona in the same round, Tuesday first. |
| Tip | In the round after those two, cast the Ultimate of Willow with Euphoria. |
| Tip | Keep feeding Willow with Euphoria incantations so that the Channel of her Ultimate lasts the full 6 rounds, in step with the 3-round Array of Tuesday. |
| Tip | If Tuesday with Euphoria draws her Ultimate early, hold it: casting it replaces the Array in place and breaks the timing. |
| Tip | When the Array has one round left, play more of the resolve cards of Ramona and Willow with Euphoria. |
| Tip | Keep a few basic incantations of Ramona herself (not Precast ones) in hand, so that Exorcist-for-Hire rewrites them rather than ally cards you do not mean to play. |
| Tip | Among the cards played in rounds 2 to 4, include at least one incantation of Tuesday with Euphoria, and again in rounds 5 to 7. |

### Ramona + Lorentz Butterfly

|  | 春风满马 |
| --- | --- |
| Members | [Ramona](/arcanists/ramona/) + [Tuesday](/arcanists/tuesday/) + [Lorentz Butterfly](/arcanists/lorentz-butterfly/) or [Jessica](/arcanists/jessica/) |
| Note | Ramona is the only main damage dealer, Tuesday with Euphoria the core, Jessica with her Mycelium Mayhem stands in for Lorentz Butterfly, and the fourth slot takes any survival arcanist. |
| Tip | Without Willow with Euphoria, try a team with Ramona as the only main damage dealer, paired with Lorentz Butterfly. |
| Reason | The team is playable: next to the team where Ramona and Willow with Euphoria share the damage, it plays more smoothly but deals less. |
| Reason | It plays smoothly because nearly all card plays go to Ramona. |
| Reason | The lower damage does not come from their rewrites clashing but from Expellant, her main damage, which rates only about 70 to 80 out of 100. |
| Reason | Her high-rank resolve cards also fall short of those of Willow with Euphoria, so the cards Lorentz Butterfly prints gain less. |
| Tip | Without Lorentz Butterfly, use Jessica with her Mycelium Mayhem instead. |

## Card play

|  | [春风满马](https://www.youtube.com/watch?v=XEEKaf0jYZY) |
| --- | --- |
| Tip | In real fights, keep only one Expellant on an enemy. |
| Reason | A second Expellant costs many more card plays, and with only one Ultimate per round unless something like Recoleta helps, it lasts a round less and is not worth it. |
