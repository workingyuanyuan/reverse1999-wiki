---
title: "Lorentz Butterfly guide"
description: "The strength and play of Lorentz Butterfly were evaluated by 春风满马 in version 3.5."
aliases:
  - "洛倫茲蝴蝶攻略"
  - "ローレンツバタフライ攻略"
  - "로렌츠 버터플라이 공략"
  - "洛伦兹蝴蝶攻略"
appliesTo: "Version 3.5, CN server; 1 guide by 春风满马 (Bilibili and YouTube, published 2026-03-05; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未來1999】餘輝隊最後一塊拼圖！洛倫茲蝴蝶0塑造評測丨機制解析 出牌思路 配隊建議 心相選擇 共鳴擺放 (YouTube, 春风满马, 2026-03-30)"
    url: https://www.youtube.com/watch?v=hEdFD0MuMFc
  - title: "【重返未来1999】余辉队最后一块拼图！洛伦兹蝴蝶0塑造评测丨机制解析 出牌思路 配队建议 心相选择 共鸣摆放 (Bilibili, 春风满马, 2026-03-05)"
    url: https://www.bilibili.com/video/BV1R6PzzAE9k/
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

|  | [春风满马](https://www.youtube.com/watch?v=hEdFD0MuMFc) |
| --- | --- |
| Tip | Lorentz Butterfly is a dedicated support for Lingering Glow teams. |
| Reason | In the Lingering Glow team of Beryl she takes the place of Flutterpage, and at Portrait 0 Flutterpage can hardly win that slot back. |
| Reason | She can replace Flutterpage because her overall gain to a Lingering Glow team is large, and Flutterpage cannot win the slot back because that gain needs Lingering Glow teammates to be realised in full. |
| Reason | Compared with Flutterpage, part of her gain depends on how the cards are planned, though the planning is not complicated. |
| Reason | She lifts Lingering Glow teams considerably, in damage and in how smoothly they play. |
| Reason | Outside Lingering Glow teams, her card-copying Ultimate gives some teams a gain no one else offers. |

## Incantations and Insight

|  | [春风满马](https://www.youtube.com/watch?v=hEdFD0MuMFc) |
| --- | --- |
| Reason | Her Insight 3 team buff, at most 90% DMG Bonus and 36% Incantation Might with 3 or more Lingering Glow arcanists in the team, is not top-tier but substantial. |
| Reason | Her more important gain is the higher Burn cap on enemies: Burn stacks past the cap give no Lingering Glow, so a higher cap lets the team build more Lingering Glow. |
| Reason | Some Lingering Glow allies gain from the higher Burn cap directly: the Follow-up Attack multiplier of Isolde with Euphoria and the Ultimate Might of Spathodea with Euphoria both grow with the target's Burn stacks. |
| Reason | At rank 2 or 3, Chaos Criteria also gives The Igniting Wingbeat to Lingering Glow allies; each attack then adds only 1 Burn, but Beryl attacks often enough for it to add up. |
| Reason | The point of The Primer's Flutter at rank 2 or 3 is its Static Genesis DMG, a share of the damage allied incantations have already dealt to the target that no buff or reduction affects. |
| Reason | Like the Ultimate of Kakania and Neuralgia of Tooth Fairy with Euphoria, this effect works as a separate damage multiplier. |
| Reason | Her incantations depend heavily on rank: Chaos Criteria buffs the team only from rank 2, and one rank-3 The Primer's Flutter is worth two at rank 2. |
| Reason | Her Insight 1 ranks her cards up by herself: each of her incantations gains a rank for every other card of its type in the AP Area, teammates' cards and her own alike. |
| Reason | Her Ultimate is how she plays many The Primer's Flutter cards in one round: it copies a chosen card into 3 Precast Incantations for the next round. |
| Reason | The copies carry Fractal Dimension: they cannot be merged and give no Moxie, but they cost no AP, so she plays several The Primer's Flutter cards with ease. |
| Reason | Four The Primer's Flutter cards in one round at 600 Lingering Glow give the team's other incantation damage the equivalent of a separate 48% multiplier, a substantial gain. |

## Portrait

| Item | Gain ([春风满马](https://www.youtube.com/watch?v=hEdFD0MuMFc)) | Conditions |
| --- | --- | --- |
| Portrait 1 | makes the 2-round burst cycle steady | in the Beryl Lingering Glow team, with her Ultimate copying The Primer's Flutter |

## Psychubes

|  | [春风满马](https://www.youtube.com/watch?v=hEdFD0MuMFc) |
| --- | --- |
| Reason | Her exclusive Psychube The Fluttering Moment gives the whole team 12% Critical DMG and 12% DMG Bonus at full amplification. |
| Tip | Support Psychubes trigger easily in Lingering Glow teams, so hand them out by their other stats and effects rather than by their buffs. |
| Tip | Without these, general support Psychubes such as Off the Scene or Melodies Old and New can stand in. |

## Resonance

|  | [春风满马](https://www.youtube.com/watch?v=hEdFD0MuMFc) |
| --- | --- |
| Tip | A damage-leaning Resonance suits her, since copies of her own The Primer's Flutter deal fair damage with their good multipliers. |
| Tip | She is frail and her support does not depend on her own stats, so build her Resonance for survival when she needs to stay alive. |
| Tip | For a damage-leaning build, choose the Resonance Pattern Genuinity, which raises incantation damage. |
| Tip | For a survival build, a Resonance Pattern is hardly worth it, since hers add little survival; with resources to spare, Hyperphrenia is an option. |

## Teams

|  | [春风满马](https://www.youtube.com/watch?v=hEdFD0MuMFc) |
| --- | --- |
| Tip | In a team of Lorentz Butterfly, Mercuria with Euphoria, a support and a survival arcanist, have Lorentz Butterfly copy the rank-3 first incantation of Mercuria: each copy played gives Mercuria Preparation · Mercuria, which brings rank-2 Precast first incantations next round that merge back into rank 3, and the loop repeats. |
| Reason | In that play Lorentz Butterfly contributes almost only her Ultimate, which is still a real contribution. |
| Reason | Copies also suit Liang Yue, Willow, Centurion and Kaalaa Baunaa with Euphoria, whose rank-3 incantations pay off hugely but are hard for them to reach alone. |

### Beryl Lingering Glow team

|  | 春风满马 |
| --- | --- |
| Members | [Lorentz Butterfly](/arcanists/lorentz-butterfly/) + [Beryl](/arcanists/beryl/) + [Isolde](/arcanists/isolde/) + [Marsha](/arcanists/marsha/) |
| Note | Beryl deals the main damage, Isolde with Euphoria is the second support, Lorentz Butterfly replaces Flutterpage, and another survival arcanist can take the place of Marsha. |
| Reason | Her Ultimate does not keep the DEF-reduction debuff of Isolde with Euphoria up, but her Insight 3 solves that problem indirectly. |
| Tip | With only Lingering Glow arcanists, Ultimates take no hand slots and 8 slots stay for incantations, so refreshing with First Melody reliably brings one of each member's cards, the DEF-reduction debuff of Isolde included. |
| Reason | Because Ultimates no longer take hand slots, Isolde with Euphoria and Marsha no longer sit at full Moxie without their Ultimate card: it now arrives at the second draw at round start. |
| Reason | The Moxie she gives Lingering Glow allies matters even though Beryl, Isolde and Marsha regain Moxie well on their own: their Ultimates are strong, and a faster cycle no longer clogs the hand. |
| Reason | Without Flutterpage the DMG Bonus of Beryl drops, but Incantation Might, the higher Burn cap and the separate multiplier make up for it, and overall the team does slightly better. |
| Reason | Isolde with Euphoria keeps her place next to Lorentz Butterfly, who removes some of her small problems. |
| Reason | Much of the support of Lorentz Butterfly pays in full only at high Lingering Glow; without Isolde with Euphoria, at Portrait 0 even two thirds of it is hard to reach. |
| Tip | For Beryl, Emanation of Purple stays the first choice of crystal. |
| Reason | Emanation of Green is not the pick, because the rank-up of Lorentz Butterfly mainly serves her own cards and needs little outside help. |
| Reason | With Lorentz Butterfly, the team's Lingering Glow heads toward 750, where Emanation of Purple gives more than Blue or Green can. |
| Tip | Play Chaos Criteria together with at least one teammate's buff card, so that it rises to rank 2. |
| Tip | Cast her Ultimate, copying The Primer's Flutter, one round before Beryl bursts with her Ultimate. |
| Tip | To get the most out of The Primer's Flutter, leave those cards for the end of the round in which Beryl casts her Ultimate. |
| Tip | In the burst round, one The Primer's Flutter can also go first, to build Lingering Glow for teammates for a larger gain. |
| Tip | At Portrait 0, plan a 3-round burst cycle in which her Ultimate copies The Primer's Flutter; a 2-round cycle falls slightly short. |
| Tip | Without Flutterpage, build the Resonance of Beryl mainly on ATK instead of Critical Rate and Critical DMG, to make up for her weak ATK. |
| Tip | The Resonance Pattern of Beryl stays Genuinity, which raises Incantation Might. |

| Arcanist | Psychube (春风满马) | Note |
| --- | --- | --- |
| Lorentz Butterfly | Singleness of Heart | the lowest ATK of the three |
| Beryl | Long Night Talk or The Thousandfold Fate | Long Night Talk does slightly better than her exclusive most of the time |
| Isolde | The Fluttering Moment | the higher ATK of the other two, for a little more damage |
| Marsha | Shadows in the Subconscious | the highest ATK of the three, for larger shields |

### Spathodea Lingering Glow team

|  | 春风满马 |
| --- | --- |
| Members | [Lorentz Butterfly](/arcanists/lorentz-butterfly/) + [Spathodea](/arcanists/spathodea/) + [Isolde](/arcanists/isolde/) + [Marsha](/arcanists/marsha/) |
| Note | For players without Beryl: Spathodea with Euphoria deals the damage, and Isolde with Euphoria stays the second support. |
| Reason | Spathodea with Euphoria is tied closely to Lorentz Butterfly: the strong Ultimate of Spathodea relies on Lorentz Butterfly for Moxie, and the many cards Spathodea needs to stack Burn on one target come from the Ultimate of Lorentz Butterfly. |
| Reason | Isolde with Euphoria beats an Ultimate support here, because Spathodea with Euphoria already gets so much Ultimate Might from the high Burn cap that more of it is heavily diluted. |
| Reason | Together Spathodea with Euphoria, Lorentz Butterfly and Marsha raise the Burn cap to 70 and Lingering Glow toward 750, which lifts the Follow-up Attacks of Isolde with Euphoria a lot. |

## Card play

|  | [春风满马](https://www.youtube.com/watch?v=hEdFD0MuMFc) |
| --- | --- |
| Tip | Copying her own The Primer's Flutter is the best choice most of the time, but her Ultimate can copy any incantation the team needs to play many times. |
| Tip | When Beryl is badly short of Vision, copy her second incantation to gain a lot of it. |
| Tip | Late in a Mane's Bulletin fight, when the team's shields run short, copy the shield card of Marsha to shore up defence. |
