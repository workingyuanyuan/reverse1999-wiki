---
title: "Barbara guide"
description: "The strength and play of Barbara were evaluated by 春风满马 in version 2.1."
aliases:
  - "數羊羔攻略"
  - "メェプル攻略"
  - "바바라 공략"
  - "数羊羔攻略"
appliesTo: "Version 2.1, CN server; 1 guide by 春风满马 (Bilibili, published 2024-08-09; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未来1999】独特牌权机制！数羊羔角色机制评测｜机制解读＆配队＆心相＆共鸣 (Bilibili, 春风满马, 2024-08-09)"
    url: https://www.bilibili.com/video/BV1SE421w7HM/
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

|  | [春风满马](https://www.bilibili.com/video/BV1SE421w7HM/) |
| --- | --- |
| Tip | Barbara is a support who ranks up the team's cards without acting herself. |
| Reason | The effects of Dream Visit are her whole core value to a team. |
| Reason | A larger hidden gain comes from her cards going to teammates: in a usual team of four each dealt card is the main damage dealer's with a chance of 1/4, in her team 1/3, so the main damage dealer gets 33% more cards. |
| Reason | In Dream Visit she improves the cards dealt automatically, so in the same rounds the team gets more main damage dealer cards, more high-rank cards and more Moxie; the gain is hard to put in numbers but real. |
| Reason | As she relies heavily on her Ultimate, this cycle problem weighs heavily on her. |
| Reason | Her kit lets her be a survival support who gives shields and heals, but outside Dream Visit each of her skills is plain. |
| Tip | New players without a top six-star healer can raise her moderately as the healer of their early game. |
| Tip | At Portrait 5 she ranks up cards without acting, and experienced players can try her as a general support of that kind. |
| Reason | This five-star support has a lot of potential and equally obvious flaws. |

## Incantations and Insight

|  | [春风满马](https://www.bilibili.com/video/BV1SE421w7HM/) |
| --- | --- |
| Reason | Counting Sheep, which she gets each round of Dream Visit, costs no AP, so it can rank up a strong card right when needed. |
| Reason | The healing in Dream Visit makes her a hands-off healer with real output: with an HP Psychube her Max HP easily passes 10,000, which heals each adjacent ally 1,500 HP per round. |
| Reason | A 3-round Dream Visit brings 2 Counting Sheep, each a real Rank Up: from rank 1 to 2 the multiplier rises 50%, from rank 2 to 3 by 67%. |
| Reason | Only one card per round benefits, so this damage gain, though genuine, stays narrow. |
| Reason | Her Ultimate cycle falls short, first because she has no quick start: most six-star arcanists built around the Ultimate get Moxie at battle start, but she builds her first Ultimate one card at a time. |
| Reason | Second, she barely regains Moxie in Dream Visit: she neither plays nor is dealt cards, so only the 1 Moxie at each round start comes in, 2 over 3 rounds, leaving her 3 short of the next Ultimate. |
| Tip | Troubled Sleep, her first incantation, is an average debuff card: its Scared adds 25% to the next Mental DMG an enemy takes, which suits Mental main damage dealers built on single strong hits such as Marcus, 6 and Melania. |
| Tip | Ranking up Troubled Sleep raises only its damage multiplier, not its debuff, so cast it at rank 1. |
| Reason | Chat on the Lawn, her second incantation, is a plain shield card with no extra effect, there only to fill a slot. |
| Reason | The DMG Taken Reduction of Insight 1 triggers almost throughout her Ultimate, as Counting Sheep does not count as an action, but it hardly matters: 10% is negligible most of the time. |
| Reason | The DMG Heal +8% of Insight 2, a rare kind of Insight 2 bonus, only raises her own HP a little, making it easier to stay above 90% HP and trigger the ally heal of Insight 3. |

## Portrait

| Item | Gain ([春风满马](https://www.bilibili.com/video/BV1SE421w7HM/)) | Conditions |
| --- | --- | --- |
| Portrait 1 | almost no gain to her support strength | — |
| Portrait 2 | almost no gain to her support strength | — |
| Portrait 3 | almost no gain to her support strength | — |
| Portrait 4 | almost no gain to her support strength | — |
| Portrait 5 | a qualitative change to her Ultimate cycle | — |

|  | 春风满马 |
| --- | --- |
| Reason | Ideally she would keep her Ultimate cycling without casting a single incantation, but at Portrait 0 a seamless cycle is almost impossible. |
| Reason | Portrait 5 adds a round to Dream Visit, which brings one more Counting Sheep and 1 more Moxie per Ultimate, so keeping her Ultimate up goes from 3 Moxie in 3 rounds to 2 Moxie in 4 rounds. |
| Reason | Building Moxie during the Ultimate stays hard, but at Portrait 5 she falls asleep sooner and sleeps much longer. |
| Reason | Put at the extreme, without Portrait 5 she is hardly strong enough for mainstream teams; at Portrait 5 her kit lets her serve in some teams as a support who ranks up cards without acting. |

## Psychubes

|  | [春风满马](https://www.bilibili.com/video/BV1SE421w7HM/) |
| --- | --- |
| Reason | A Psychube can strengthen only one of her shields and her healing: the shields grow with ATK, the healing with Max HP. |
| Reason | She mostly shields while awake and heals while asleep, and as she sleeps most of the time, healing comes first. |
| Tip | The Fighter's Best Wishes and Beyond Wonderland both suit her, as each raises Max HP. |
| Tip | Laughter and Laughter, which fits any healer, is a sound five-star pick. |

## Resonance

|  | [春风满马](https://www.bilibili.com/video/BV1SE421w7HM/) |
| --- | --- |
| Tip | Her Resonance needs no trade-offs: stack DEF, HP and ATK to the top. |
| Tip | For the Resonance Pattern, Overindulgence, which adds HP, also works, to raise her healing while asleep. |

## Teams

### Rank Up team

|  | [春风满马](https://www.bilibili.com/video/BV1SE421w7HM/) |
| --- | --- |
| Members | [Mercuria](/arcanists/mercuria/) + [Barbara](/arcanists/barbara/) + [Marcus](/arcanists/marcus/) + [Vila](/arcanists/vila/) |
| Note | Marcus takes the buffs as main damage dealer, Vila and Mercuria give them, and Barbara supplies rank-ups. |
| Reason | For a Rank Up team her card rank-ups are exactly the right skill, so she fits in with no friction. |
| Reason | Marcus needs cards in hand at round end to trigger her Rank Up effect, so the extra main damage dealer cards Barbara brings pay off here. |
| Reason | Her rank-ups free Vila and Mercuria to put more into buffs, which Marcus takes in full. |
| Reason | Vila also gives her extra Moxie, so she can cast her Ultimate back to back. |

### Windsong team

|  | 春风满马 |
| --- | --- |
| Members | [Kakania](/arcanists/kakania/) + [Barbara](/arcanists/barbara/) + [Windsong](/arcanists/windsong/) + [Vila](/arcanists/vila/) |
| Reason | Ranking up Practicability, the second incantation of Windsong, pays off greatly, letting her quickly build a large hand and start her burst. |
| Reason | Since Windsong can unload her whole hand at once, every card Barbara converts for her gets used and none is wasted. |

## Card play

|  | [春风满马](https://www.bilibili.com/video/BV1SE421w7HM/) |
| --- | --- |
| Tip | Plan the card order so that the Rank Down that Counting Sheep gives the card behind it does no harm. |
| Tip | A rank 1 card right behind Counting Sheep loses nothing, as it cannot go any lower. |
| Tip | Special cards such as Song of Inspiration of Vila can sit behind Counting Sheep without losing a rank. |
| Tip | An Ultimate card behind Counting Sheep is not ranked down either, since Ultimates have no rank. |
| Tip | Use Counting Sheep before the slots fill up: the turn ends the moment they do, and one still in hand is lost. |
| Reason | With her two kinds of cards gone from the deal, the hand also gets many more chances to merge. |
| Tip | When the main damage dealer's cards are spent and hers all converted, only the four cards of the two sub damage dealers remain: watch for automatic merges and let them merge often. |
| Tip | Treat each card she plays while awake as Moxie for her next Ultimate; her strength lies in her sleep. |
