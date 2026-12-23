---
title: "Drake guide"
description: "The strength and play of Drake were evaluated by 春风满马 in version 4.0."
aliases:
  - "德雷克攻略"
  - "ドレイク攻略"
  - "드레이크 공략"
appliesTo: "Version 4.0, CN server; 1 guide by 春风满马 (Bilibili and YouTube, published 2026-10-15; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未來1999】助力餘輝再度登頂！德雷克0塑造評測 | 技能講解 配隊實戰 心相共鳴 玩法要點 (YouTube, 春风满马, 2026-10-21)"
    url: https://www.youtube.com/watch?v=4c8Nqm6mE4g
  - title: "【重返未来1999】助力余辉再度登顶！德雷克0塑造评测 | 技能讲解 配队实战 心相共鸣 玩法要点 (Bilibili, 春风满马, 2026-10-15)"
    url: https://www.bilibili.com/video/BV117JC6EEAr/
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

|  | [春风满马](https://www.youtube.com/watch?v=4c8Nqm6mE4g) |
| --- | --- |
| Reason | Drake has the edge over Isolde with Euphoria as her replacement, but not in every case. |
| Tip | His signature ability is raising the Lingering Glow cap. |
| Reason | A higher cap lets the follow-up attacks of Beryl (labelled 紫水晶·贝丽尔) and the Ultimate of Spathodea with Euphoria reach higher multipliers. |
| Reason | Both scale with the Lingering Glow actually held, not with the cap, so the higher cap is worth nothing unless the points climb. |
| Reason | Only some stages have 灵感耐受 bars, but wherever breaking works, a Lingering Glow team with Drake gets decent gains, as his passive adds 100 Lingering Glow once per round on a break. |
| Reason | His second incantation gives the whole team 真实意志 for 2 rounds, a sizeable buff: 48% Critical DMG plus DMG Bonus derived from his own DMG Bonus, up to 78%. |
| Reason | His Moxie and Channel cycle is excellent: active card plays by Lingering Glow teammates speed up his Channel or give him Moxie, and with 3 Lingering Glow arcanists his Ultimate is AP Free. |
| Reason | He seems not to work well as the main damage dealer of a Lingering Glow team: his follow-ups need Lingering Glow for their frequency and part of their multiplier, and he cannot supply enough of it himself. |
| Reason | Most of a Lingering Glow team's points come from Beryl or Spathodea with Euphoria, and with either of them in the team he is no longer the sole damage dealer. |
| Reason | Both at Portrait 0, Isolde with Euphoria has a slight edge against groups and high Defense (over 1000), and Drake is stronger against single targets, low to mid Defense and in break stages. |
| Reason | In short and long fights alike, Drake comes out ahead with better mechanics and more damage. |
| Reason | Overall he has more favourable conditions than Isolde with Euphoria, and in any setting his start, cycle and feel are better. |
| Reason | He is fairly versatile: against one target he gives up to 98% DMG Bonus and 48% Critical DMG, strong values that are easy to reach. |
| Reason | His drawbacks outside Lingering Glow teams: his Ultimate gives almost nothing there, and his regular buff takes about 20% of the team's card plays. |

## Incantations and Insight

|  | [春风满马](https://www.youtube.com/watch?v=4c8Nqm6mE4g) |
| --- | --- |
| Tip | Cast his Ultimate and fill its bar: at the start of the next round he enters 叛逆之行 for 1 round, which lifts the Lingering Glow cap by 250, from 750 to 1000. |
| Tip | For the full 78%, he needs only 55.7% DMG Bonus himself, an easy bar to reach. |
| Reason | Lorentz Butterfly alone gives up to 90% DMG Bonus, far more than enough, before his own DMG Bonus from Insight and Resonance. |
| Reason | The buff's value is fixed by his stats when he casts it and is not refreshed by a recast, which adds rounds rather than replacing a lower value as the second incantation of Isolde does. |
| Tip | If a 真实意志 is not at full value, let it run out on its own. |

## Portrait

| Item | Gain ([春风满马](https://www.youtube.com/watch?v=4c8Nqm6mE4g)) | Conditions |
| --- | --- | --- |
| Portrait 1 | recommended | — |
| Portrait 5 | recommended | — |

|  | 春风满马 |
| --- | --- |
| Tip | Portrait 0 is one of the levels recommended for him. |

## Psychubes

|  | [春风满马](https://www.youtube.com/watch?v=4c8Nqm6mE4g) |
| --- | --- |
| Tip | His first choices are two, and his exclusive To Choose Against Fate is one of them. |
| Reason | At full Amplification it gives him 380 ATK, 24% Critical DMG and 16% more damage, plus a 16% team Incantation Might buff he fills effortlessly, second only to the 18% of In Their Figures. |
| Tip | It also suits J with Euphoria, who likewise carries Burn on himself and attacks often. |
| Tip | His other first choice is Shadows in the Subconscious, barely behind the exclusive. |
| Reason | Most of the time, though, Shadows in the Subconscious is on Marsha. |
| Tip | If neither is built or both are taken, the support Psychubes The Fluttering Moment, Singleness of Heart and Family Mentor are second choices. |
| Reason | Next to the first two they cost some of his own damage, a minor flaw. |

## Resonance

|  | [春风满马](https://www.youtube.com/watch?v=4c8Nqm6mE4g) |
| --- | --- |
| Tip | Building his Resonance for damage is worth considering, since he deals a real share of the team's damage. |
| Reason | DMG Bonus need not be stacked on him on purpose, because his second incantation's buff reaches its cap easily. |
| Tip | The Resonance Pattern can be left unopened for value, as its gain is low; devoted fans can take Genuinity. |

## Teams

|  | [春风满马](https://www.youtube.com/watch?v=4c8Nqm6mE4g) |
| --- | --- |
| Tip | Teams with some card plays to spare, such as 洞知 or Riposte teams, can slot him in when they lack a general support. |

### Lingering Glow team

|  | 春风满马 |
| --- | --- |
| Members | [Drake](/arcanists/drake/) + [Beryl](/arcanists/beryl/) + [Lorentz Butterfly](/arcanists/lorentz-butterfly/) + [Marsha](/arcanists/marsha/) |
| Note | Drake joins Beryl with Euphoria, Lorentz Butterfly and Marsha, giving stat buffs, Lingering Glow and a higher Lingering Glow cap. |
| Reason | Cards from Lorentz Butterfly and Beryl count as active plays yet use no AP, so each of them pushes his cycle along. |
| Reason | The Lingering Glow he converts at round start is not a character action, so it does not set off the follow-up of Beryl with Euphoria, and her follow-up can be triggered after the Emanation cards are played. |
| Reason | Beryl with Euphoria seldom needs her second incantation for Vision, so his buff card takes its place in ranking up buffs with Lorentz Butterfly. |
| Reason | In Auto Combat he does fine but no more, since his Ultimate needs timing; the buffs from his incantations keep auto from collapsing. |
| Tip | For Auto Combat, swap Lorentz Butterfly for Isolde with Euphoria: he loses less than Lorentz Butterfly to a disordered rotation, and in fully automatic play this pair even has the edge. |
| Tip | In manual play, bring the Tuning labelled 洗牌调律 and repeat a plain 2-round cycle. |
| Tip | In round 2, have the Ultimate of Lorentz Butterfly copy the second incantation of Beryl to warm up Long Night Talk faster; if Beryl carries The Thousandfold Fate, copy the first incantation of Lorentz Butterfly as usual. |
| Tip | In round 4, cast his second incantation again while its buff is still up, so that every follow-up of Beryl in the next round gets it. |
| Reason | Her Emanation card also counts as an action and sets off a follow-up, and without the extra cast the buff lapses at the start of round 5; spending 1 AP on it pays off. |
| Tip | After that, repeat rounds 6 and 7 as the cycle. |

## Card play

|  | [春风满马](https://www.youtube.com/watch?v=4c8Nqm6mE4g) |
| --- | --- |
| Tip | His rotation is a 2-round cycle with one burst round, simple enough for anyone. |
