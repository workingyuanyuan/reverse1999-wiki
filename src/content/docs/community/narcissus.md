---
title: "Narcissus guide"
description: "The strength and play of Narcissus were evaluated by 春风满马 in version 3.9."
aliases:
  - "納西瑟斯攻略"
  - "ナルキッソス攻略"
  - "나르키소스 공략"
  - "纳西索斯攻略"
appliesTo: "Version 3.9, CN server; 1 guide by 春风满马 (Bilibili and YouTube, published 2026-09-03; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未來1999】儀式奶完美落地！納西索斯0塑造評測 | 技能講解 配隊實戰 心相共鳴 玩法要點 (YouTube, 春风满马, 2026-09-04)"
    url: https://www.youtube.com/watch?v=HMbzTLXpdu8
  - title: "【重返未来1999】仪式奶完美落地！纳西索斯0塑造评测 | 技能讲解 配队实战 心相共鸣 玩法要点 (Bilibili, 春风满马, 2026-09-03)"
    url: https://www.bilibili.com/video/BV1srtX6AE1b/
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

|  | [春风满马](https://www.youtube.com/watch?v=HMbzTLXpdu8) |
| --- | --- |
| Tip | Narcissus is a healer and survival arcanist built for Ultimate teams. |
| Reason | Ultimate teams have long had one problem: Ultimate cards arrive often but almost none of the members' Ultimates are exempt from the hand limit, which cuts incantation draws, and arcanists who regain Moxie at particular moments miss their Ultimate card and waste Moxie. |
| Reason | Ultimate damage dealers such as Recoleta, Noire with Euphoria and Igor still rely on their incantations, and perform worse without them. |
| Reason | The hand-limit exemption and the Moxie storage work for every team member, whatever the team type. |
| Reason | She counts as an Ultimate-team healer because her buffs favour Ultimate teams. |
| Reason | Even so, her one-hit-threshold protection is only about 60% of what Marsha gives, so she has little edge in high-pressure content judged mostly by that threshold. |
| Reason | Where enemies cannot defeat an ally in one hit, her very heavy healing often lets the team survive a second or even a third hit. |
| Reason | At standard investment her healing in one round easily reaches 15,000 to 20,000 or more. |
| Reason | Healing at many moments keeps the team healthy for each enemy attack and refreshes broken Ripple, so its damage reduction stays on almost all the time. |
| Reason | This shines in Depths of Myth and in Focused Flashback, where enemies pile on debuffs. |
| Reason | She largely solves the old problems of Ultimate teams, a true Ultimate-team healer at last. |
| Reason | Her survival and utility work in any team; only her damage buffs need Ultimate damage dealers, and since many arcanists deal Ultimate damage she is fairly versatile. |

## Incantations and Insight

|  | [春风满马](https://www.youtube.com/watch?v=HMbzTLXpdu8) |
| --- | --- |
| Reason | Her Insight 3 makes every allied Ultimate exempt from the hand limit while she is on the field, so those Ultimates are dealt even at the start-of-round refill. |
| Reason | She also stores overflowing Moxie for the whole team, as Tuesday and Melania with Euphoria do. |
| Reason | The Zero-Proof Revelry of her Ultimate gives the whole team 30% Ultimate Might, plus 1.5% for each Moxie the team spends, up to 60% at 20 Moxie. |
| Reason | The extra Might counts Moxie spent by anyone on the team and is shared by all, which helps Noire with Euphoria, who spends Moxie very slowly. |
| Reason | She starts fast: she gains 4 Moxie on entry, so one card brings her Ultimate, and in Zero-Proof Revelry her Insight 1 adds 1 Moxie at each round end. |
| Reason | The Tidal Tempo damage of Fists and Fins is next to nothing; casting it is almost always about the one stack of Passion Drain. |
| Reason | Allies holding Ripple gain 20% Critical Rate and 60% Critical DMG when they attack with an Ultimate. |
| Reason | This crit buff applies only to skills counted as Ultimates, such as the special card of Ms. Stranger, her own Fists and Fins cast from her Ultimate state, and the follow-up of Getian with Euphoria after his Ultimate. |
| Reason | Incantations that scale with Ultimate Might, such as those of Centurion, Lucy and A Knight with Euphoria, do not get it, since they remain incantation attacks. |
| Reason | Each heal she gives adds Ripple; a hit smaller than the Ripple value is negated, and a larger one is reduced by 30% and clears the Ripple. |
| Reason | The immunity covers direct hits and Genesis damage over time such as Poison, Pollution and Bleed; at Insight 3 level 60, Portrait 0 and Resonance 10 the cap is just over 3,000, more than enough for that small but annoying damage. |
| Reason | Ripple is not a shield: against hits above about 3,000 (max level, Resonance 10, Portrait 0) it only gives the 30% reduction, and that 30% does not grow with the Ripple value. |
| Reason | With Insight 3 she gives 30% DMG Taken Reduction on top of Ripple's separate 30% reduction, an important way she raises the one-hit threshold. |
| Reason | Her Insight 1 heals the whole team after any allied Ultimate, 20% of her ATK per Moxie spent, and Ultimates that spend none count as one. |
| Reason | Teams that spend Moxie fast, such as those of Recoleta and Igor, easily use 15 or more in a round, so this heal can fill the team's HP in one round even though it cannot crit. |
| Reason | Go Go Daffodil heals the whole team for 160%, 200% or 360% of her ATK and grants extra Ripple, as active or off-turn healing. |
| Reason | In Zero-Proof Revelry she gains 2 stacks of Oracle's Riddle each round: an ally being hit spends one on a rank 1 Go Go Daffodil, a stack left at the end of the enemy round becomes a rank 1 Fists and Fins, and both count as 0-Moxie Ultimates that trigger her Insight 1 heal. |
| Reason | In Zero-Proof Revelry she blocks up to 4 Control effects on the team each round, and Go Go Daffodil also removes one Stats Down or Neg Status from every ally. |

## Psychubes

|  | [春风满马](https://www.youtube.com/watch?v=HMbzTLXpdu8) |
| --- | --- |
| Tip | Her exclusive Tides Held Within is the first choice. |
| Reason | It gives her high ATK and high Healing Done, and an Ultimate she casts while holding a Force Field gives the team 16% Ultimate Might for 3 rounds. |
| Tip | If you do not invest in her exclusive, use Cracks in the Shell, Arrow of Verdict or Family Mentor, or another Psychube with high ATK or a team buff. |
| Tip | Her Second Life and Melodies Old and New are listed as fallbacks. |
| Tip | Be careful with The Wandering Improviser: damage that Ripple blocks does not build its buff stacks. |
| Reason | In low-pressure content such as Focused Flashback, where enemies may not even break Ripple, The Wandering Improviser easily ends up doing nothing. |

## Resonance

|  | [春风满马](https://www.youtube.com/watch?v=HMbzTLXpdu8) |
| --- | --- |
| Tip | Her kit only needs ATK, so build Resonance on ATK first and fill the rest with survival stats. |
| Tip | For the Resonance Pattern you may take Hyper, which adds ATK. |
| Reason | Players short on resources can skip the pattern: her healing is ample without it, and her ATK does not turn into one-hit-threshold survival as it does for shield supports. |

## Teams

|  | [春风满马](https://www.youtube.com/watch?v=HMbzTLXpdu8) |
| --- | --- |
| Tip | Her best place is a full Ultimate team led by Igor, Recoleta with Euphoria or Noire with Euphoria. |

### Igor team

|  | 春风满马 |
| --- | --- |
| Members | [Igor](/arcanists/igor/) + [Moldir](/arcanists/moldir/) + [Lopera](/arcanists/lopera/) + [Narcissus](/arcanists/narcissus/) |
| Note | Igor is the main damage dealer, Moldir and Lopera are listed with Euphoria, and Narcissus heals. |
| Reason | In the team of Igor, her hand-limit exemption is vital: it stops the Ultimate of Moldir from being shut out of the hand. |
| Tip | With her, the team of Igor can take the Tuning First Melody to refresh its core incantations every round, which Ultimates taking hand slots used to spoil. |
| Reason | Once set up, the Ultimate team of Igor is very easy to play. |
| Tip | Each round play the first and second incantations of Igor as far as possible, and every two rounds one second incantation of Moldir with Euphoria; if any is missing, refresh with First Melody. |
| Tip | Spend the remaining AP on allies' Ultimates when they are ready, otherwise on cards that apply Passion Drain to gain Moxie. |

### Recoleta with Euphoria team

|  | 春风满马 |
| --- | --- |
| Members | [Recoleta](/arcanists/recoleta/) + [Moldir](/arcanists/moldir/) + [Rhiannon](/arcanists/rhiannon/) + [Narcissus](/arcanists/narcissus/) |
| Note | Recoleta with Euphoria is the main damage dealer, Moldir is listed with Euphoria, and Narcissus heals. |
| Reason | In the team of Recoleta with Euphoria she is a key piece for letting Recoleta cast an Ultimate every round. |
| Reason | Her hand-limit exemption gives Recoleta with Euphoria enough cards every round, and each of her attacks can land on Passion Drain for the most Moxie. |
| Reason | Oracle's Riddle guarantees at least one allied Ultimate action per round, which Recoleta needs, as her Insight 1 gives her 1 Moxie when an ally casts an Ultimate. |
| Tip | For Recoleta with Euphoria to cast a 10-Moxie Ultimate with doubled Ultimate Might every round, all her incantations and Ultimates must hit Passion Drain, and some ally must cast an Ultimate on their own each round. |

### Noire with Euphoria team

|  | 春风满马 |
| --- | --- |
| Members | [Noire](/arcanists/noire/) + [Hissabeth](/arcanists/hissabeth/) + [Rhiannon](/arcanists/rhiannon/) + [Narcissus](/arcanists/narcissus/) |
| Note | Noire with Euphoria is the main damage dealer, Hissabeth is listed with Euphoria, and Narcissus heals. |
| Reason | In the team of Noire with Euphoria, the hand-limit exemption lets Noire draw her second incantation steadily and stack enough Genius Idea. |
| Reason | The Moxie storage lets Noire with Euphoria start building Endless Inspiration again right after her Ultimate burst. |
| Tip | In that team, watch the Ultimate cycle of Narcissus: there is no Passion Drain for her, and the team spends less Moxie than the teams of Recoleta and Igor. |
| Tip | Each round play one second incantation of Noire with Euphoria; for Hissabeth with Euphoria, play only the buff card early, then one full cycle of her cards once set up, refreshing the buff now and then. |
| Reason | The team needs little AP, so the rest can go to allies or to Narcissus, and keeping her Ultimate going is fairly easy. |

## Card play

|  | [春风满马](https://www.youtube.com/watch?v=HMbzTLXpdu8) |
| --- | --- |
| Tip | Stack the duration of Zero-Proof Revelry so it never lapses: the extra Might count resets when it ends, even if she leaves the field only briefly. |
| Reason | Keeping her Force Field up without a break is easy: the team has AP to spare for her, as Ultimate arcanists with Euphoria hardly compete for card plays. |
