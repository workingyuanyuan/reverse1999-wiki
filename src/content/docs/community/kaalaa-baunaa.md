---
title: "Kaalaa Baunaa guide"
description: "The strength and play of Kaalaa Baunaa were evaluated by 春风满马, 元气少年老约翰, 雪霁霁_ and 问就是操作解决 in version 4.2."
aliases:
  - "伽菈波那攻略"
  - "カーラ・ボナー攻略"
  - "갈라보나 공략"
appliesTo: "Version 4.2, CN server; 4 guides by 春风满马, 元气少年老约翰, 雪霁霁_, 问就是操作解决 (Bilibili and YouTube, published 2026-12-10 to 2026-12-11; read 2026-12-21, 2026-12-23, 2026-12-24, 2026-12-30)"
lastVerified: 2026-12-30
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未來1999】這是狂想？明明是重做！野樹莓&伽菈波那「狂想」增幅解析！角色簡評 增幅效果 開啓建議 心相共鳴 (YouTube, 春风满马, 2026-12-13)"
    url: https://www.youtube.com/watch?v=afrg5-vvA-U
  - title: "【重返未来1999】这是狂想？明明是重做！野树莓&伽菈波那「狂想」增幅解析！角色简评 增幅效果 开启建议 心相共鸣 (Bilibili, 春风满马, 2026-12-11)"
    url: https://www.bilibili.com/video/BV1EuC4zPEkp/
  - title: "【1999】伽菈波那狂想评测：有舞伶还开狂想吗？要抽塑造吗？术具队怎么出牌？ (Bilibili, 元气少年老约翰, 2026-12-11)"
    url: https://www.bilibili.com/video/BV17tCWzWETJ/
  - title: "【1999新狂想】高塑能替代舞伶吗？没舞伶要抽吗？全新术具实战教学测评 (Bilibili, 雪霁霁_, 2026-12-10)"
    url: https://www.bilibili.com/video/BV1wyC7zEEXX/
  - title: "【重返未来1999】伽菈波那狂想增幅篇（二狂流变） (Bilibili, 问就是操作解决, 2026-12-10)"
    url: https://www.bilibili.com/video/BV1NBCLzyEA6/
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

|  | [春风满马](https://www.youtube.com/watch?v=afrg5-vvA-U) |
| --- | --- |
| Tip | Her second Euphoria makes her a single-target Mineral main damage dealer for Conduit teams. |
| Tip | Her Euphoria gives her ample multipliers and self buffs, smoother play and a strong Portray curve, making her the pick for Conduit main damage dealer for players who missed The Twins. |

|  | [元气少年老约翰](https://www.bilibili.com/video/BV17tCWzWETJ/) |
| --- | --- |
| Reason | With everyone at Portrait 0 and a single target only, the creator puts her damage with the Euphoria level with The Twins; with even Portrait 1 she beats The Twins at Portrait 0. |
| Reason | She has next to nothing against groups: her first incantation and her Ultimate are single-target, and her second, the only one that hits several enemies, is hardly used in practice. The creator therefore calls her half a substitute for The Twins, half a lesser version of them. |

|  | [雪霁霁_](https://www.bilibili.com/video/BV1wyC7zEEXX/) |
| --- | --- |
| Reason | Her biggest drawback is that she cannot fight groups: her Ultimate, where her damage is concentrated, and her first incantation are both single-target. |
| Reason | She does poorly in Focused Flashback, which rarely has a lone boss: most come with one or two other enemies. |
| Reason | The creator's verdict on her Euphoria: a lesser substitute for The Twins, but close to a must for a Conduit team without The Twins. |
| Tip | At high Portraits she can just about rival The Twins against a single target; the creator notes that a bug was raising her damage when the video was made, so even this is uncertain. |

|  | [问就是操作解决](https://www.bilibili.com/video/BV1NBCLzyEA6/) |
| --- | --- |
| Tip | Asked in the comments, the creator says a player with The Twins at Portrait 1 does not need to raise her for single-target fights. |

## Incantations and Insight

|  | [春风满马](https://www.youtube.com/watch?v=afrg5-vvA-U) |
| --- | --- |
| Reason | With her second Euphoria, much as The Twins gather 12 energy into one Ultimate, she folds several follow-up attacks into one attack, and she no longer needs much care over the colour of her orbs, since a Conduit arcanist usually casts one kind of incantation a round. |
| Reason | Once her incantations have spent the Conduit energy and she has enough Harmonization, she casts her Ultimate last, which uses that round's energy level in full, since her Ultimate's multiplier and Ultimate Might rise with it. |
| Reason | She casts her Ultimate every round: both incantations turn each energy into about 10 Harmonization on average, and her Ultimate supplies energy of its own. |
| Reason | With her second Euphoria (at Portrait 0), her Ultimate crushes her orbs and leaves two white ones; crushing three of one colour, the usual case, gives an AP-free card next round worth 2 energy plus 8% ATK and 10% Critical Rate that round. |
| Reason | With her second Euphoria (at Portrait 0), a white orb pushed out becomes a 3-round stack of 24% Incantation Might, up to 3 stacks, so once the loop runs she needs only 6 more energy a round to cast her Ultimate every round with up to 72% Incantation Might. |
| Reason | With her second Euphoria, her first incantation spends 2 energy on a 900% (at Portrait 0) single-target hit for 20 Harmonization, and can spend up to 4 more energy, each 2 adding another 900% and 20 Harmonization. Every 2 energy spent, the first 2 included, creates a yellow orb before the hit lands, so 6 energy makes 3. |
| Reason | With her second Euphoria, her second incantation works the same way with a 675% (at Portrait 0) hit on two targets and red orbs instead. |

|  | [雪霁霁_](https://www.bilibili.com/video/BV1wyC7zEEXX/) |
| --- | --- |
| Reason | Her Ultimate fires by itself as her Harmonization rises, which works so well with Coppélia that in this respect she even surpasses The Twins. |

## Portrait

|  | [春风满马](https://www.youtube.com/watch?v=afrg5-vvA-U) |
| --- | --- |
| Reason | With her Euphoria, Portrait 2 leaves both 1-energy cards of her deck at 2 energy, raises the self buffs of her three Divinations, the effects her orbs leave when removed, and gives one more white orb, which brings one more energy at the start of each round and a chance at one more attack. |
| Tip | Under her Euphoria, Portrait 1, 2 and 5 give somewhat larger gains than 3 and 4, but the curve is smooth overall. |

| Item | Gain ([元气少年老约翰](https://www.bilibili.com/video/BV17tCWzWETJ/)) | Conditions |
| --- | --- | --- |
| Portrait 1 | about 20% | — |
| Portrait 3 | about 20% | — |
| Portrait 5 | at least 15% | — |

|  | 元气少年老约翰 |
| --- | --- |
| Tip | The creator sees no need to add Portraits, as she is quite strong at Portrait 0. For those who still want to, 1, 3 and 5 are worth considering; 2 and 4 are not recommended, though stopping there is no loss and needs no further Portraits. |

|  | [雪霁霁_](https://www.bilibili.com/video/BV1wyC7zEEXX/) |
| --- | --- |
| Tip | The creator does not recommend playing her at Portrait 0 and suggests at least Portrait 2, where both her cards of 1 Mineral energy become 2, so her hand no longer gets stuck. |
| Tip | She is unlikely to replace even a Portrait 0 The Twins; at full Portrait it is still hard. |
| Tip | The creator does not recommend adding Portrait levels for her. |

## Psychubes

|  | [春风满马](https://www.youtube.com/watch?v=afrg5-vvA-U) |
| --- | --- |
| Reason | Though The Silent Anthem is a Conduit support Psychube, its self buff and its team buff, which the wearer also receives, add up; with 380 ATK, 24% Critical DMG and, at Amplification 5, 16% DMG Bonus on a Mineral wearer and up to 16% Conduit Might, no other Psychube rivals it. The main reason is that Conduit teams have few good general damage Psychubes. |

|  | [元气少年老约翰](https://www.bilibili.com/video/BV17tCWzWETJ/) |
| --- | --- |
| Tip | No Psychube suits her especially well; the creator makes do with The Silent Anthem, which belongs to Coppélia. |

|  | [雪霁霁_](https://www.bilibili.com/video/BV1wyC7zEEXX/) |
| --- | --- |
| Tip | The creator gives her Coppélia's own Psychube, The Silent Anthem. |

|  | [问就是操作解决](https://www.bilibili.com/video/BV1NBCLzyEA6/) |
| --- | --- |
| Tip | The creator recommends Coppélia's Psychube for her, The Silent Anthem. |
| Tip | In a reply the creator names Faded Epitaphs as another Psychube to consider. |

## Resonance

|  | [春风满马](https://www.youtube.com/watch?v=afrg5-vvA-U) |
| --- | --- |
| Tip | The creator keeps her Critical Rate at its cap in Resonance and stacks as much ATK as possible. |
| Tip | For Resonance Patterns, Elucidation, which adds Ultimate Might, is recommended; Genuinity, which adds Incantation Might, is not the best but close, so a player who already unlocked it can keep it. |

|  | [元气少年老约翰](https://www.bilibili.com/video/BV17tCWzWETJ/) |
| --- | --- |
| Tip | Put Resonance mainly into ATK, with a little Critical Rate. |
| Tip | The creator does not recommend a Resonance Pattern. If you do want one, take Elucidation; Genuinity can stay if already unlocked, since her Incantation damage is also a fair share of the total. At Portrait 5, Genuinity becomes the best. |

|  | [雪霁霁_](https://www.bilibili.com/video/BV1wyC7zEEXX/) |
| --- | --- |
| Tip | The creator's Resonance Pattern for her is Genuinity; the rest of her Resonance needs no change for the Euphoria. |

|  | [问就是操作解决](https://www.bilibili.com/video/BV1NBCLzyEA6/) |
| --- | --- |
| Tip | Genuinity and Elucidation both work as her Resonance Pattern. |

## Euphoria

|  | [元气少年老约翰](https://www.bilibili.com/video/BV17tCWzWETJ/) |
| --- | --- |
| Tip | The creator recommends her Euphoria only to players who lack The Twins and do want to play a Conduit team. Those who have The Twins, or do not play Conduit, have no need for it. |

|  | [问就是操作解决](https://www.bilibili.com/video/BV1NBCLzyEA6/) |
| --- | --- |
| Tip | The creator's provisional verdict on her second Euphoria, for single-target fights at Portrait 0, has two cases: above Coppélia if her Ultimate really gets both Saturn Divination and Mars Divination, which her kit text says cannot coexist; level with The Twins if that is only a display error. |
| Tip | In a reply the creator adds: against a single target at Portrait 0, she is far stronger than The Twins as long as both Divinations count. |

## Teams

### pure Mineral Conduit team

|  | [春风满马](https://www.youtube.com/watch?v=afrg5-vvA-U) |
| --- | --- |
| Members | [Kaalaa Baunaa](/arcanists/kaalaa-baunaa/) + [Everecho](/arcanists/everecho/) + [Hedone](/arcanists/hedone/) + [Coppélia](/arcanists/coppelia/) |
| Note | Her best team: Everecho, Hedone and Coppélia are the same Conduit trio that The Twins uses. |
| Reason | At Portrait 0, Rhiannon cannot replace Hedone, whose Energy refill and high buffs stand apart; and with Rhiannon in place of Coppélia, her Critical Rate falls below 50% and her expected damage drops sharply. |

| Arcanist | Psychube (春风满马) | Note |
| --- | --- | --- |
| Kaalaa Baunaa | The Silent Anthem | She takes Coppélia's signature Psychube. |
| Everecho | A Dream Beyond Light | Her own signature Psychube. |
| Hedone | Arrow of Verdict | Her own signature Psychube. |
| Coppélia | Faded Epitaphs | She hands her own signature Psychube to Kaalaa Baunaa. |

|  | [元气少年老约翰](https://www.bilibili.com/video/BV17tCWzWETJ/) |
| --- | --- |
| Reason | She cannot go into teams of other kinds and depends heavily on Conduit teammates. |

### Conduit team

|  | 元气少年老约翰 |
| --- | --- |
| Members | [Everecho](/arcanists/everecho/) + [Hedone](/arcanists/hedone/) + [Coppélia](/arcanists/coppelia/) + [Kaalaa Baunaa](/arcanists/kaalaa-baunaa/) |
| Note | Stand in this order. Kaalaa Baunaa with her new Euphoria. |
| Reason | Coppélia cannot be swapped for Rhiannon here, as is possible with The Twins: her Critical Rate is lower than theirs, and she needs the 40% Critical Rate that Coppélia gives. |
| Tip | Asked who replaces Hedone, the creator names Rhiannon, or waiting for a rerun to get Hedone. |

| Arcanist | Psychube (元气少年老约翰) | Note |
| --- | --- | --- |
| Everecho | A Dream Beyond Light | Her own Psychube. |
| Hedone | Arrow of Verdict | Her own Psychube. |
| Coppélia | Faded Epitaphs | — |
| Kaalaa Baunaa | The Silent Anthem | Coppélia's own Psychube, as a stopgap. |

### Conduit team

|  | [雪霁霁_](https://www.bilibili.com/video/BV1wyC7zEEXX/) |
| --- | --- |
| Members | [Kaalaa Baunaa](/arcanists/kaalaa-baunaa/) + [Everecho](/arcanists/everecho/) + [Hedone](/arcanists/hedone/) + [Coppélia](/arcanists/coppelia/) |
| Note | No match for the team with The Twins, but far simpler to play. |
| Reason | Coppélia and she burst together: Coppélia's Ultimate raises the Energy Accumulation level first, which strengthens both, and Kaalaa Baunaa's Ultimate closes the round. |
| Reason | She can cast an Ultimate every round here, because Everecho stores excess Harmonization and her own cards build it up quickly. |
| Tip | The team is quite good at short bursts, but falls behind in long fights against groups. |
| Tip | With Kaalaa Baunaa but no The Twins, it serves as a stopgap or good-value Conduit team, since she and Coppélia are both free arcanists. |
| Tip | Its one advantage is easy play, and it does well on auto too. |

| Arcanist | Psychube (雪霁霁_) | Note |
| --- | --- | --- |
| Kaalaa Baunaa | The Silent Anthem | — |
| Everecho | A Dream Beyond Light | Her own Psychube. |
| Hedone | Arrow of Verdict | Her own Psychube. |
| Coppélia | Faded Epitaphs | Strengthens Mineral damage dealers. |

### Conduit team

|  | [问就是操作解决](https://www.bilibili.com/video/BV1NBCLzyEA6/) |
| --- | --- |
| Members | [Kaalaa Baunaa](/arcanists/kaalaa-baunaa/) + [Everecho](/arcanists/everecho/) + [Coppélia](/arcanists/coppelia/) + [Hedone](/arcanists/hedone/) |
| Reason | In this team the creator calls Everecho Kaalaa Baunaa's most important teammate. |
| Tip | Asked whether she is the only main damage dealer, the creator answers that she and Coppélia fill the role together. |

## Card play

|  | [春风满马](https://www.youtube.com/watch?v=afrg5-vvA-U) |
| --- | --- |
| Tip | She enters battle with 40 Harmonization, so spending 6 energy on her at the start is enough to set the loop going. |
| Tip | 春风满马 plays her in a fixed three-round cycle: it needs 8, 14 and 18 energy in rounds 1 to 3, then 12, 12 and 18 in rounds 4 to 6, which repeat, counting energy that skills add, such as the 2 from Hedone's first incantation. |
| Tip | With her second Euphoria (at Portrait 0), she makes one AP-free 2-energy card each round, so the one already in her deck can wait for a burst round, where playing two such cards gives 16% ATK and 20% Critical Rate. |
| Tip | Her incantations spend energy in steps of 2, not 6, so with an awkward hand 8, 10 or 14 energy is fine; in ordinary rounds it is enough to build up her Ultimate. |

|  | [元气少年老约翰](https://www.bilibili.com/video/BV17tCWzWETJ/) |
| --- | --- |
| Tip | Auto Combat is fine for those who find the rotation a bother: with everyone at Portrait 0 and a single target only, the creator says that in theory she is about 10% above The Twins when both are on auto. |
| Tip | For the Tuning, take the one made for Conduit teams, Atonal Sequence. |
| Tip | In the creator's rotation chart the team spends 8 energy in round 1, 12 or 14 in round 2 and 18 in round 3, then repeats a cycle of 12, 12 and 18. Rounds 3 and 6 are the ones with the Ultimates of Hedone and Coppélia; Kaalaa Baunaa comes last in every round, with her first incantation. |
| Tip | The same chart makes one card with the Tuning in round 2, one in round 3, one in either round 4 or 5, and one in round 6. |
| Tip | In a reply the creator calls Tunings other than the Conduit one practically useless for Conduit teams, even on Auto Combat. |

|  | [雪霁霁_](https://www.bilibili.com/video/BV1wyC7zEEXX/) |
| --- | --- |
| Reason | This line-up is simple for a Conduit team: with The Twins the energy of every round must be worked out and kept to multiples of 3 for the cycle. |
| Reason | With her Euphoria, her Ultimate is a by-product: the more incantations she plays, the higher both her damage and the Ultimate that settles at the end. |
| Tip | In the burst round, the creator releases both Precast cards and Hedone's first, then both special cards, and then the highest-value Energy cards in hand (3 before 2). |
