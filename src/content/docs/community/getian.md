---
title: "Getian guide"
description: "The strength and play of Getian were evaluated by 春风满马 in version 1.6."
aliases:
  - "葛天攻略"
  - "갈천 공략"
appliesTo: "Version 1.6, CN server; 1 guide by 春风满马 (Bilibili, published 2024-02-01; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未来1999】术阵新宠！0塑造葛天全面评测丨洞悉解析 技能评测 人物适配性 (Bilibili, 春风满马, 2024-02-01)"
    url: https://www.bilibili.com/video/BV1NJ4m1b7dw/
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

|  | [春风满马](https://www.bilibili.com/video/BV1NJ4m1b7dw/) |
| --- | --- |
| Reason | Getian's kit is fairly simple. |
| Reason | Only one array can be on the field, so his Ultimate replaces the arrays that stages impose from time to time. |
| Reason | If enemies bring their own arrays, leaving him out lets their bonuses stand with no answer, unless you push through on damage alone. |
| Reason | Keeping his Ultimate going takes hand-managed Moxie, so as a support he is not automatic, not even semi-automatic. |
| Reason | By contrast, Tooth Fairy heals and lowers resistance without acting and 6 fits anyone, while he serves only Reality DMG. |
| Reason | His automatic damage depends on Eureka and Moxie, his marking is clumsy, and his payoff against groups swings. |
| Tip | Judge him by his array: raising team damage and contesting the array is his core, so play around his Ultimate. |
| Reason | Getian's Ultimate outdoes Shamane's in utility, and his damage swings less. |
| Reason | With his array and passive damage, the team's overall damage rises visibly. |

## Incantations and Insight

|  | [春风满马](https://www.bilibili.com/video/BV1NJ4m1b7dw/) |
| --- | --- |
| Tip | For a faster start, field 3 Reality DMG arcanists so that his Insight 1 grants him Moxie on entry. |
| Reason | In long four-member fights the Moxie matters little, but it brings his Ultimate out soonest, and against enemies that cast arrays, overriding theirs a round earlier pays off. |
| Reason | The passive gives 3 Moxie, and with fewer than 3 Reality DMG arcanists in the team it gives nothing at all. |
| Tip | In three-member teams, meet his Insight 1 condition whenever you can. |
| Reason | Few arcanists get 5% ATK at Insight 2, and ATK is precious in this game. |
| Reason | The Reality DEF cut of Shape of Bones helps only Reality DMG, which limits it. |
| Reason | Shape of Bones overwrites rather than stacks and always gives Reality DEF -15%, but it adds to the Reality DEF cuts of 6 and Shamane. |
| Reason | At Insight 3 Lv. 60 with Resonance 10 laid out loosely, he has about 1,800 ATK, and each hit on a Shape of Bones target adds about 550 Genesis DMG. |
| Reason | With Jiu Niangzi's four hits from her first and second incantations, one Admonition under his Ultimate and one card slot still free, this Genesis DMG can pass 3,000 at the limit. |
| Reason | Shape of Bones is a Neg Status that can trigger Blasphemer of Night, but before his Ultimate it lands on random enemies, even ones already marked, which somewhat hurts AoE arcanists that rely on that Psychube. |
| Reason | Old Bones gives up about 100% of its multiplier for the mark, a steep price for the effect; against several enemies the marks land unreliably, and against one the Insight 3 marks leave the card little use. |
| Reason | Admonition stays at 120% whatever the rank of Unique Bearing. |
| Reason | Under A Prophecy Told, Insight 3 returns 1 Eureka each round, so each Admonition effectively costs 1 Eureka. |
| Reason | Admonition resolves right after your turn ends, and the Insight 3 Eureka comes back only after it has been paid. |
| Reason | Normally one Ultimate plus one Unique Bearing yields four Admonitions. |
| Tip | His Eureka count does not change Admonition's damage; it only keeps him in Bone Reading, and at 0 he needs another Unique Bearing. |
| Reason | His channel is the same buff type as Jiu Niangzi's, but enemy Ultimates can interrupt hers and not his. |
| Reason | Only Disarm, or control of every type such as Petrify, stops his Admonition; under Disarm he can still channel but deals no follow-up damage. |
| Reason | His array's numbers make it excellent against the enemies of Mane's Bulletin. |
| Reason | His Ultimate gives 3 Eureka, 6 together with Insight, enough for three rounds of Bone Reading. |
| Reason | He gains Eureka from Unique Bearing and his Ultimate, more generously than other Eureka arcanists: a rank-2 Unique Bearing gives 3, enough for two Admonitions. |

## Portrait

|  | [春风满马](https://www.bilibili.com/video/BV1NJ4m1b7dw/) |
| --- | --- |
| Reason | Without Portrait 2, a three-member team must be all Reality DMG to get the most from his Insight 1; four-member teams have more room, but with 6 and Jiu Niangzi the healer still has to be Sotheby or Balloon Party. |

## Psychubes

|  | [春风满马](https://www.bilibili.com/video/BV1NJ4m1b7dw/) |
| --- | --- |
| Reason | His exclusive Same Old Story is too specialised for anyone else to use, so raise it later if it proves worth it. |
| Tip | Use general Psychubes for him, such as Her Second Life and His Bounden Duty; Blasphemer of Night also works. |
| Reason | Blasphemer of Night is better worn by the team's main damage dealer, though. |

## Resonance

|  | [春风满马](https://www.bilibili.com/video/BV1NJ4m1b7dw/) |
| --- | --- |
| Tip | At Portrait 0, build his Resonance mainly for ATK with Crit second. |
| Reason | This keeps him a support while adding some crit damage, and his Critical Technique is low. |

## Teams

|  | [春风满马](https://www.bilibili.com/video/BV1NJ4m1b7dw/) |
| --- | --- |
| Tip | Many Reality main damage dealers suit him, such as Jiu Niangzi, Spathodea, Jessica, Eternity and Centurion. |
| Tip | For the healer, pick one of Sotheby and Balloon Party. |
| Reason | Balloon Party is easy and cheap to use but brings little utility, a drawback since healers with utility such as Tooth Fairy and Yenisei arrived. |
| Reason | Sotheby's Poison together with Shape of Bones lets allies other than Spathodea trigger Blasphemer of Night steadily, the most utility of the two, at the cost of actions. |
| Tip | Weigh the two; for convenience, Balloon Party is the pick. |
| Tip | Pair him with damage dealers that hit many times to get the most from this Genesis DMG. |
| Reason | Jiu Niangzi's channel follow-up attacks miss a Shape of Bones with 1 round left; the enemy needs 2 rounds of it before she casts her second incantation. |
| Reason | Even with steady triggers, not every arcanist needs Blasphemer of Night: Spathodea, for one, does well with Long Night Talk. |
| Reason | The array supplies the DMG Bonus multiplier that Jiu Niangzi lacks most. |
| Tip | Pair him with Reality DMG damage dealers, best of all ones with multi-hit attacks. |
| Tip | He can back any Reality DMG main damage dealer, Centurion for one, so he is fairly versatile. |
| Reason | Against a single enemy, Jiu Niangzi's follow-ups do not miss the Shape of Bones that his Insight 3 applies. |

### Spathodea team

|  | 春风满马 |
| --- | --- |
| Members | [Spathodea](/arcanists/spathodea/) + [Getian](/arcanists/getian/) + [Balloon Party](/arcanists/balloon-party/) |
| Note | Spathodea deals the damage, Getian supports with his array and Shape of Bones, and Balloon Party heals. |
| Reason | Despite lacking Jiu Niangzi's multi-hits, Spathodea is the preferred partner for Getian over her: she attacks whichever enemy is marked, so clumsy marking does not hurt her. |
| Reason | Because this team triggers his Insight 1 Moxie, short and medium three-member fights go much faster, its best point. |
| Reason | It handles both single enemies and groups well. |
| Reason | Balloon Party keeps the team alive, and her low utility is the team's one weak spot. |
| Tip | In a four-member team, add Shamane and replace Balloon Party with Medicine Pocket; in fights without an afflatus advantage, Tooth Fairy can also go in, depending on the situation. |
| Reason | This team looks made for Blasphemer of Night but is not: Spathodea must attack before her Burn lands, so her first hit misses its bonus. |

### Jiu Niangzi team

|  | 春风满马 |
| --- | --- |
| Members | [Jiu Niangzi](/arcanists/jiu-niangzi/) + [6](/arcanists/6/) + [Getian](/arcanists/getian/) + [Tooth Fairy](/arcanists/tooth-fairy/) |
| Note | Jiu Niangzi deals the damage, 6 and Getian buff her, and Tooth Fairy heals. |
| Reason | Jiu Niangzi with him belongs in four-member teams; in three-member teams 6 suits her better, since his buffs are too few and her Liquor does not refill. |
| Reason | At Portrait 0 the team works: Portrait 0 37 deals middling damage outside sea-monster-type fights, so he does more by boosting Jiu Niangzi. |
| Tip | When his mark has 1 round left Jiu Niangzi cannot use it, so he must cast Old Bones over the Insight 3 mark. |
| Reason | In practice it felt little smoother than the team called “369牙”. |
| Reason | This team misses his Insight 1 Moxie, so he starts slowly. |

## Card play

|  | [春风满马](https://www.bilibili.com/video/BV1NJ4m1b7dw/) |
| --- | --- |
| Tip | For two rounds after his Ultimate, do not cast Old Bones unless a new enemy arrives and needs the mark. |
| Reason | Marks with more rounds overwrite ones with fewer, so while the Ultimate's 3-round Shape of Bones lasts, neither Insight 3 nor Old Bones can add theirs. |
| Reason | Casting his Ultimate every three rounds wastes at least half of Old Bones and nearly all of Unique Bearing, leaving many dead cards. |
| Tip | Unless the stage speeds it up, do not try to keep his Ultimate up without gaps. |
| Reason | His Ultimate puts him in a bind: Old Bones is a pure loss then, yet without it his Moxie can come only from Unique Bearing. |
| Tip | During his Ultimate, merge his cards and only slot in a low-rank Unique Bearing for Eureka when there is room, since after the Ultimate and one Unique Bearing his Eureka is nearly full and drops by just 1 a round. |
| Reason | Merging has its own catch: casting a high-rank Unique Bearing while he still holds Eureka makes it overflow. |
| Tip | With no Moxie return, his Moxie comes only from merging cards or from the low-multiplier Old Bones. |
| Tip | Build everything around his Ultimate: Unique Bearing tops up Eureka in the gaps, and Old Bones refreshes marks on groups of enemies. |
| Tip | Against one enemy Old Bones is close to a dead card, though with Jiu Niangzi on high-rank second incantations it can refresh the mark. |
| Tip | Build Moxie and merge cards toward his Ultimate; while it is up, cast Old Bones sparingly and fit Unique Bearing in where there is room. |
| Tip | His damage works out high; in real fights get his Ultimate out as fast as possible to collect Unique Bearing's automatic damage, and cast Old Bones rarely. |
| Tip | A fixed cycle of burst windows around his Ultimate asks a lot of the hand, depends on the stage and is a little rigid; react to each fight instead. |
