---
title: "Aleph guide"
description: "The strength and play of Aleph were evaluated by 春风满马 in version 2.6."
aliases:
  - "阿萊夫攻略"
  - "エル・アレフ攻略"
  - "알레프 공략"
  - "阿莱夫攻略"
appliesTo: "Version 2.6, CN server; 1 guide by 春风满马 (Bilibili, published 2025-03-20; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未来1999】超忆症撞上启示队！阿莱夫0塑角色测评｜技能解析 配队组合 出牌手法 心相共鸣 (Bilibili, 春风满马, 2025-03-20)"
    url: https://www.bilibili.com/video/BV1LkXPYLER2/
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

|  | [春风满马](https://www.bilibili.com/video/BV1LkXPYLER2/) |
| --- | --- |
| Tip | Aleph is an Intellect Eureka arcanist and one more key piece of Inspiration teams. |
| Reason | He gives Impromptu Incantation Incantation Might, DMG increase and DEF reduction, each a separate multiplier, and speeds up how Inspiration teams build Eureka. |
| Reason | He can memorize incantations and replay them in the next round, which lifts the damage ceiling of Impromptu Incantation a great deal. |
| Reason | Judged by its ceiling alone, an Inspiration team with him looks excellent, but in real fights it runs into several problems. |
| Reason | Overall he gives Impromptu Incantation several kinds of buffs, more Inspiration and a stronger burst within one round. |
| Reason | He can take a large share of card plays: neither incantation is weak, and casting both in one round loses nothing to overlapping values. |
| Reason | Speed clears are the Inspiration team's strongest use: Voyager with Euphoria and Recoleta let Voyager cast two Ultimates in round 1 and clear the stage with a 20-Inspiration Impromptu Incantation, and he adds nothing to speed clears. |
| Reason | Hard stages such as deep Depths of Myth lack survival, not damage: an Inspiration team with him reaches a very high ceiling after warming up, yet almost no stage needs that much damage. |
| Reason | He hardly works as a general support in other teams: his high ceiling comes from the Inspiration members working together and the exponential growth of Impromptu Incantation, his DMG buffs are far too small on their own, and his special functions all serve Inspiration teams. |
| Reason | In other teams his Ultimate comes round even more slowly and so rarely gets cast to much effect, because his two incantations are slightly wasteful there and only Continuous Action and the memorized cards stay generally useful. |
| Reason | His Hyperthymesia design makes him fun to play without costing strength. |

## Incantations and Insight

|  | [春风满马](https://www.bilibili.com/video/BV1LkXPYLER2/) |
| --- | --- |
| Reason | At first sight Idealist's Declaration looks weak: one card gives 20% Incantation Might for 3 rounds and stacks to 40% at most, which seems to fall behind other Incantation Might supports. |
| Reason | Interpretation stacks last 3 rounds each, so an Inspiration team fills all 8 with ease and he can even carry it alone without difficulty, yet its values (at most 24% Mental DEF reduction and 24% more damage taken) are low next to newer supports. |
| Reason | His Eureka still runs short; Insight 3 helps a little, adding about 1 Eureka per round on average. |
| Reason | What Disciplinary Power is worth lies in one more card each round: the Inspiration and the buff that card carries also go into Impromptu Incantation, a change in kind for Inspiration teams. |
| Reason | His main strength is his Ultimate, Reflections of Omniscience: Impromptu Incantation gains ever faster as one round stacks more buffs and hits on it, and the Ultimate drives a single round's Impromptu Incantation to the limit. |
| Reason | Without him a round caps at about 20 Inspiration; with his Ultimate and Disciplinary Power the burst round has 5 AP plus the 2 memorized cards, so 7 cards add their Inspiration and a 30-Inspiration Impromptu Incantation at 650% per hit comes easily. |
| Reason | Each of those 7 cards also adds damage and hits to that round's Impromptu Incantation, so it can fire 10 or even 15 times. |
| Reason | Moxie is his weak spot: none of his skills grant extra Moxie, so only his own card plays charge his Ultimate, and Inspiration teams have few plays to spare. |
| Reason | The weakness is milder than it looks: the Continuous Action I of Disciplinary Power refunds the AP it uses, so the Moxie it brings each round costs almost no card play. |
| Reason | The real snag in his 3-round Ultimate cycle is the channel: he cannot act once his Ultimate is cast, so unless Disciplinary Power came first the burst round lacks an AP and the two plays the Ultimate earned are lost again. |

## Portrait

|  | [春风满马](https://www.bilibili.com/video/BV1LkXPYLER2/) |
| --- | --- |
| Reason | At Portrait 0 his Eureka runs out easily, but this barely lowers his strength: the Ultimate of Barcarola refills it, and his Eureka only serves to inflict Interpretation, which every attack after his Ultimate inflicts anyway. |

## Psychubes

|  | [春风满马](https://www.bilibili.com/video/BV1LkXPYLER2/) |
| --- | --- |
| Tip | First choice is his exclusive Psychube Mental Cage; second choice is Long Night Talk or Off the Scene at high amplification. |
| Reason | Its passive is very strong: it comes with 18% Incantation Might and, like Addio Coda, raises the whole team's damage after Eureka is spent, so the buff is not diluted by the average-stat calculation of Impromptu Incantation. |
| Reason | Because he gives himself extra AP, the team reliably gets this DMG Bonus every round and three times as much in the round his channel resolves, a welcome extra for an Inspiration team already high on crit and Incantation Might. |
| Reason | Its greatest value is 2 extra Eureka on entry: the opening round often calls for both his incantations and Interpretation builds slowly when Insight 3 does not refund, so these 2 points keep his Eureka and Interpretation coverage going even at low Portrait. |
| Reason | Its drawback is that it is narrow: it needs extra AP every round and an Intellect wearer, so besides him only 6 or Ezra, who need Eureka to warm up, might carry it. |
| Tip | With limited resources, give him Long Night Talk or Off the Scene instead. |
| Reason | Both passives trigger easily: Long Night Talk needs two kinds of status buffs, which the Quartet of Barcarola and his Clarification supply. |
| Reason | Long Night Talk gives one ally 12% Incantation Might, 8% DMG Bonus and 4% ATK for the wearer at amplification 0, which raises Impromptu Incantation damage. |
| Reason | Off the Scene gives the whole team 10% DMG Bonus at full amplification, which also raises Impromptu Incantation damage. |

## Resonance

|  | [春风满马](https://www.bilibili.com/video/BV1LkXPYLER2/) |
| --- | --- |
| Tip | Like Barcarola, he has two Resonance layouts: one weighted to Critical Rate and Critical DMG, one weighted to DMG Bonus. |
| Reason | The two differ little in damage, because Impromptu Incantation uses the team's average stats. |
| Tip | Ideally give him the same layout as Barcarola for a slightly higher Resonance gain. |
| Tip | If Barcarola and Voyager in your team already have a Resonance Pattern, consider giving him the same one to raise Impromptu Incantation damage; if they do not, opening one is not advised. |
| Reason | Opening a Pattern means opening it for the whole team, and the materials cost too much. |
| Tip | If you enjoy the Inspiration team and still want a Pattern, Genuinity or Delirament both work, with Genuinity preferred. |
| Reason | Neither Pattern changes the team's overall damage much. |

## Teams

|  | [春风满马](https://www.bilibili.com/video/BV1LkXPYLER2/) |
| --- | --- |
| Reason | Only one arcanist's Continuous Action takes effect in a team at a time. |

### Inspiration team

|  | 春风满马 |
| --- | --- |
| Members | [Barcarola](/arcanists/barcarola/) + [Aleph](/arcanists/aleph/) + [Voyager](/arcanists/voyager/) + [Medicine Pocket](/arcanists/medicine-pocket/) or [Ms. NewBabel](/arcanists/ms-newbabel/) or [Tooth Fairy](/arcanists/tooth-fairy/) |
| Note | Barcarola, Aleph and Voyager with Euphoria are the three Inspiration arcanists; the healer is Medicine Pocket or Ms. NewBabel with Euphoria, or Tooth Fairy. |
| Reason | With his DMG, DEF-reduction and Incantation Might buffs, the attack buff of Quartet from Barcarola and her Insight 3, which adds 7.5% Critical Rate and Critical DMG for each further Impromptu Incantation hit, every multiplier of Impromptu Incantation is filled. |
| Reason | His line-up is easy to settle: bring every six-star Inspiration arcanist. |
| Reason | The three Inspiration arcanists use up every card play, so the healer must keep the team alive without playing cards, which Ms. NewBabel and Medicine Pocket with Euphoria do well. |
| Tip | Take the Tuning First Melody so that the Quartet of Barcarola covers the whole team. |
| Tip | Play one Disciplinary Power every round to keep the extra AP. |
| Tip | Play Idealist's Declaration when the hand and the fight allow; there is no need for 4 stacks of Clarification throughout, only for Clarification in the burst round. |
| Reason | Chasing 4 stacks leaves him short of AP and Eureka, above all at low Portrait. |
| Tip | Reroll the opening hand, ideally until it holds one of each of the two incantations of Barcarola and of Aleph. |
| Tip | In round 2, spend one extra card move on Barcarola to fill her Moxie. |
| Tip | Before Voyager casts the Ultimate, put Quartet on Voyager with the Ultimate of Barcarola. |
| Tip | Quartet on all three members strengthens the incantations of Barcarola; give it to Aleph with her Ultimate after he plays Idealist's Declaration. |
| Tip | In the round that completes Quartet on all three, play the remaining cards that carry the most Inspiration. |
| Tip | Once warmed up, repeat a 3-round cycle: keep the Ultimate of Barcarola covering and let Aleph and Voyager cast their Ultimates as often as possible. |
| Tip | Ideally cast the Ultimate of Barcarola or Voyager in the round Hyperthymesia resolves, to give Impromptu Incantation extra Inspiration and lock it on one target. |
| Tip | For Tuning, First Melody and Unfinished Tune both work. |
| Reason | First Melody suits because the team is very short on Moxie and all three Inspiration arcanists need card plays with no clear priority, so it wastes little Inspiration and always leaves a card to play. |
| Tip | Players good at controlling cards can take Unfinished Tune instead, choosing what to refresh from the leftmost card dealt so as to trigger automatic merges for extra Moxie, which eases the Moxie shortage a lot. |

## Card play

|  | [春风满马](https://www.bilibili.com/video/BV1LkXPYLER2/) |
| --- | --- |
| Tip | In the round of his Ultimate, cast Disciplinary Power before the Ultimate, at the cost of 1 Moxie that unavoidably overflows. |
| Tip | In the round after he casts his Ultimate, his cards can be played as usual; the interface only marks them as invalid. |
| Tip | He memorizes the first two basic incantations played in the round of his Ultimate, so casting the Ultimate last in that round is fine. |
