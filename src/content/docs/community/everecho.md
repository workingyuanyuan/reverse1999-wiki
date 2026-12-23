---
title: "Everecho guide"
description: "The strength and play of Everecho were evaluated by 春风满马 in version 3.8."
aliases:
  - "回聲謠攻略"
  - "エバーエコー攻略"
  - "에버에코 공략"
  - "回声谣攻略"
appliesTo: "Version 3.8, CN server; 1 guide by 春风满马 (Bilibili, published 2026-06-11; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未来1999】术具补强 未来已至！回声谣0塑造评测 | 技能讲解 心相共鸣 配队推荐 出牌要点 (Bilibili, 春风满马, 2026-06-11)"
    url: https://www.bilibili.com/video/BV1Y6Ev6qE1r/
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

|  | [春风满马](https://www.bilibili.com/video/BV1Y6Ev6qE1r/) |
| --- | --- |
| Tip | Everecho is the survival slot of Conduit teams: a healer who also buffs. |
| Reason | She lets the Conduit main damage dealer cast more, without competing with it for resources. |
| Reason | Her Energy cards are all Chaotic Energy, which Conduit incantations of any Afflatus can burn, so she suits Conduit damage dealers of every Afflatus. |
| Reason | Her incantations cost no Energy, so she never fights a teammate for Chaotic Energy the way Coppélia and Conduit Regulus do. |
| Reason | Besides the standard 30% team damage reduction, she grants Soothing Song to all allies, which raises the biggest hit they can survive. |
| Reason | At Resonance level 10 her Remembrance cap is usually above 9,300. |
| Reason | That cap is somewhat lower than what shield supports such as Marsha give. |
| Reason | Shield supports usually cannot heal, so the hit a team can survive shrinks once its HP runs low; she heals enough to keep the team's HP healthy. |
| Reason | Conduits usually act late in the round, so Tomorrow's Hope cannot remove Control from Rhiannon in time, since she plays early. |
| Reason | Remembrance builds only from HP lost, so how big a hit the team can survive depends on the enemy and is often unstable. |
| Reason | Many enemy attacks hit only one or two allies, so allies hit less often have little Remembrance and survive less. |
| Reason | Remembrance is added only after the damage resolves, so she cannot cover enemies that hit hard from the very start, mostly from the middle stages of Mane's Bulletin on; earlier stages leave time to build it up. |
| Reason | Once Remembrance is built up, a heavy hit drains it first and it is rebuilt after the damage resolves, making a loop that is hard to break. |
| Reason | She does not work well as a general survival arcanist outside Conduit teams. |
| Reason | Her Conduit acts late, so her cleanse cannot reach non-Conduit allies who were Controlled earlier that round. |
| Reason | In a regular team, Light's Might is no more than a heal card, and her Chaotic Energy II cards are dead cards that clog the hand. |
| Reason | Outside Conduit teams, Past Shadows stacks slowly, her Ultimate uptime breaks, and teammates miss the 30% Critical DMG meant for Conduit allies. |
| Reason | She is a major addition to the young Conduit system. |
| Reason | In a team that runs on its own Energy mechanics, her survival slot is hard to replace with a general survival arcanist. |

## Incantations and Insight

|  | [春风满马](https://www.bilibili.com/video/BV1Y6Ev6qE1r/) |
| --- | --- |
| Reason | Tomorrow's Hope costs no Energy; the price is a card play spent on Light's Might to unlock it. |
| Reason | Yesterday's Yearning costs no Energy and Mend restarts it again and again, so she stacks Conduit Activation fast and raises the multipliers of Conduit Regulus. |
| Reason | She casts Yesterday's Yearning free once every round and each cast refreshes Past Shadows, so keeping it at full stacks is no trouble. |
| Reason | Most of her buffing comes from Echoes' Embrace: Hollow Shell lowers enemies' Reality DEF, Mental DEF and Critical DEF, and Rekindled Memory adds Critical DMG to Conduit allies. |
| Tip | Playing Light's Might twice every 3 rounds keeps Echoes' Embrace up at all times, if the team spends 16 Energy in those rounds. |
| Reason | Insight 3 lets each Conduit ally store up to 50 excess Harmonization, which helps Conduit damage dealers time their Ultimates and fit in denser bursts. |
| Reason | Tomorrow's Hope heals a great deal: one card can restore 5,000 or even 6,000 HP. |
| Reason | Each heal needs one Light's Might, so in form and in card plays it is much like a regular healer's heal card. |
| Reason | Light's Might also carries 1 Chaotic Energy, so that card play is shared with the Conduit main damage dealer. |
| Reason | The start-of-round heal based on each ally's Remembrance is not her main healing; most of her sustain comes from Tomorrow's Hope. |

## Psychubes

|  | [春风满马](https://www.bilibili.com/video/BV1Y6Ev6qE1r/) |
| --- | --- |
| Tip | A Dream Beyond Light is her first choice. |
| Reason | It gives her high ATK and 24% Healing Done, and gives the whole team 24% Critical DMG. |
| Tip | Without it, or before it is raised, Cracks in the Shell, Melodies Old and New or The Wandering Improviser can serve as second choices. |
| Reason | On her, those Psychubes use only part of their effects and give lower stat gains than her own. |

## Resonance

|  | [春风满马](https://www.bilibili.com/video/BV1Y6Ev6qE1r/) |
| --- | --- |
| Reason | Her Remembrance, her healing and the buff of Past Shadows all scale with ATK. |
| Tip | Fill her Resonance with as much ATK as it can hold first. |
| Tip | Her own damage is close to zero and her healing is ample, so skip Critical Rate and fill the remaining space with damage reduction. |
| Tip | For the Resonance Pattern, choose Hyper, which adds a large amount of ATK. |

## Teams

### Conduit team

|  | [春风满马](https://www.bilibili.com/video/BV1Y6Ev6qE1r/) |
| --- | --- |
| Members | [Everecho](/arcanists/everecho/) + [Coppélia](/arcanists/coppelia/) + [Regulus](/arcanists/regulus/) + [Rhiannon](/arcanists/rhiannon/) |
| Note | Everecho heals and adds Energy and Conduit Activation, Coppélia adds Critical stats and Conduit Might, Conduit Regulus is the main damage dealer, and Rhiannon buffs and draws cards. |
| Tip | In burst rounds, Conduit Regulus can play her Chaotic Energy II instead of Star Energy I, getting more Energy to pour out incantations. |
| Reason | The incantations of Conduit Regulus grow stronger with each cast in a round, so extra casts pay off handsomely. |
| Reason | Her top recommended team is this Conduit team with Coppélia, Conduit Regulus and Rhiannon. |
| Reason | Her damage buff is only fair, but her Energy cards and the Conduit Activation she adds clearly raise how often Conduit Regulus casts her Ultimate, her card plays in Ultimate rounds and how fast she stacks Conduit Activation. |
| Reason | Coppélia brings high Critical Rate and Critical DMG, Conduit Might, and a lower Energy cost for Conduits. |
| Tip | Coppélia can cast her 0-Energy Clarity in Clefs so that Conduit Regulus has the Chaotic Energy of that round to herself. |
| Reason | Rhiannon is the best fourth member: among buffers that fit, she both draws cards well and takes few card plays. |
| Reason | She still needs incantation cards to renew her buff, and with three Conduit arcanists fielded regular incantations are dealt far less often, so her 3-round buff may lapse. |
| Tip | For Conduit teams, it is worth raising A Dream Beyond Light. |
| Tip | With her in the team, Blasphemer of Night becomes usable at last and is the best Psychube for Conduit Regulus. |
| Tip | For the Resonance Pattern of Conduit Regulus, Genuinity, which adds Incantation Might, is now the best; if you have unlocked Hyper, keeping Hyper also works. |
| Tip | For this team with all four at Portrait 0, take Atonal Sequence, the Tuning made for Conduit teams. |
| Tip | Place Conduit Regulus behind Coppélia so she gets the Energy cost reduction from Coppélia's Ultimate; the others can stand anywhere, or as the stage requires. |
| Tip | The first Ultimates usually come from three arcanists at once: put Everecho's first so its Critical DMG buff covers the Ultimates of Conduit Regulus and Coppélia. |
| Reason | After that her buffs stay up almost permanently without any manual ordering. |
| Tip | Rhiannon draws cards without taking card plays, and Everecho loops on her own at 0 Energy with her own switching, so focus your card play on Coppélia and Conduit Regulus. |
| Tip | Rule of thumb: play low-value Energy cards in ordinary rounds and save high-value ones for the Ultimate round. |
| Tip | Discard Coppélia's Mineral Energy I with the Tuning first. |
| Tip | Play the Star Energy I of Conduit Regulus and Everecho's 1-point Chaotic card in rounds when Conduit Regulus does not cast her Ultimate; keep the 2-point cards for the Ultimate round. |
| Reason | Before her Ultimate is ready, Coppélia should pick her 0-Energy buff cards to build up to it, since her attack cards cost too much Energy. |
| Reason | The attacks of Conduit Regulus cost only 1 Energy, so small amounts of Star and Chaotic Energy are enough for her to cycle her Ultimate. |
| Tip | In the Ultimate round, spend all the high-value cards you have saved. |
| Tip | There are two ways to time the Ultimates: Coppélia and Conduit Regulus cast them in the same round, or in different rounds. |
| Tip | Same round: use the Tuning to make a Precast Chaotic Energy II, then play the exclusive card of Conduit Regulus, Star Energy II and that Precast card; Star Energy I and the 1-point Chaotic card can fill in if the 2-point ones are missing. |
| Tip | With both Ultimates in the same round, it makes no difference how you mix Chaotic Energy II and Mineral Energy II in the remaining card plays. |
| Tip | Different rounds: stagger the Ultimates of Coppélia and Conduit Regulus, and give the Tuning's Precast Chaotic Energy II to her. |
| Reason | Staggering pays off: Conduit Regulus has more Chaotic Energy to herself and gets only 2 extra hits, but both at full multiplier; each of the two plays her own Afflatus's Energy in her Ultimate round, cards cycle more comfortably and total damage is a little higher. |
| Reason | Either way the team bursts at least once every 3 rounds, sometimes every 2 rounds, and Conduit Regulus may even cast 2 Ultimates in 3 rounds. |
| Tip | A Conduit arcanist needs Energy cards as well as an Ultimate: if the Ultimate comes faster than Energy, switch it to an incantation to cycle cards, and cast it once enough Energy is saved. |
| Reason | Conduit Regulus, weak in version 3.7, can now compete with her support and keep pace with mainstream teams, though a gap remains. |

| Arcanist | Psychube (春风满马) |
| --- | --- |
| Everecho | A Dream Beyond Light |
| Regulus | Blasphemer of Night |

## Card play

|  | [春风满马](https://www.bilibili.com/video/BV1Y6Ev6qE1r/) |
| --- | --- |
| Tip | In real fights Mend usually triggers more than 4 times in 3 rounds, so you can give her even fewer card plays. |
