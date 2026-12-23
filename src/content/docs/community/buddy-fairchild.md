---
title: "Buddy Fairchild guide"
description: "The strength and play of Buddy Fairchild were evaluated by 春风满马 in version 2.8."
aliases:
  - "嚼嚼松果攻略"
  - "もぐナッツ攻略"
  - "버디 페어차일드 공략"
appliesTo: "Version 2.8, CN server; 1 guide by 春风满马 (Bilibili, published 2025-05-20; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未来1999】一个大招！上千倍率！嚼嚼松果全面评测丨机制详解 出牌思路 配队方案 心相＆共鸣 (Bilibili, 春风满马, 2025-05-20)"
    url: https://www.bilibili.com/video/BV1X9JbzqE7P/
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

|  | [春风满马](https://www.bilibili.com/video/BV1X9JbzqE7P/) |
| --- | --- |
| Tip | Buddy Fairchild bursts with a high-multiplier Ultimate that afterwards raises the whole team's damage for 3 rounds. |
| Reason | New players can use him to clear early content; experienced players should decide based on their own situation. |
| Tip | A new player whose team averages Insight 1 can push the story to chapter 3 with Leilani and Ulrich at Insight 1 Lv. 40, then go straight to chapter 10 in Breezy Mode, where clearing 10-12 unlocks him. |
| Tip | In Artificial Somnambulism he can stand in as the carry of your second team. |
| Tip | Experienced players with no Plant main damage dealer at all can build him for that slot. |
| Tip | Those who already have a usable Plant main damage dealer and are short on resources need not hurry to build him. |
| Reason | Among 5-star arcanists he stands out, bringing damage and a team buff at once. |
| Reason | As a Plant damage dealer who relies on his Ultimate, he still has a place later in Depths of Myth and similar stages. |
| Reason | Many 6-star arcanists are no stronger than he is. |

## Incantations and Insight

|  | [春风满马](https://www.bilibili.com/video/BV1X9JbzqE7P/) |
| --- | --- |
| Reason | Cards for a round are dealt at the end of the one before, so the Moxie his Insight 3 passive gives when he holds 10 stacks at round start cannot bring his Ultimate that round; without a teammate who stores overflow Moxie, the passive is partly wasted. |
| Reason | His first incantation, I Thank You, Nature!, gives few Buddy Badge stacks and has a low multiplier, so it is seldom played. |
| Reason | His second incantation, I Salute You, Pals!, is far more generous: even rank 1 gives 5 stacks, which makes it easier to reach 10 for a full-power Ultimate. |

## Portrait

| Item | Gain ([春风满马](https://www.bilibili.com/video/BV1X9JbzqE7P/)) | Conditions |
| --- | --- | --- |
| Portrait 5 | Ultimate multiplier up to 1,500% (with 10 Buddy Badge stacks consumed); a 45% damage boost for the whole team for 3 rounds after the Ultimate hits | — |

|  | 春风满马 |
| --- | --- |
| Reason | Even at Portrait 0 he deals huge damage while you progress through the story. |

## Psychubes

|  | [春风满马](https://www.bilibili.com/video/BV1X9JbzqE7P/) |
| --- | --- |
| Tip | Never-Ending Q&A, the signature Psychube of Hissabeth, and Spinning Yarns are good choices. |
| Reason | Both add a damage multiplier of his own once he has cast his Ultimate. |
| Tip | Balance, Please or Brave New World also work, both with 18% Ultimate Might as their main stat. |
| Tip | Since he has a buff card, a fully amplified Long Night Talk can serve him for now. |
| Tip | If he joins mainly as a damage-boost support, Off the Scene works too. |

## Resonance

|  | [春风满马](https://www.bilibili.com/video/BV1X9JbzqE7P/) |
| --- | --- |
| Tip | In his Resonance, prioritise DMG Bonus modules and ATK/DEF modules. |
| Reason | His Ultimate at 10 stacks is a sure crit, so he needs no Critical modules. |
| Tip | For tuning, Elucidation, which raises Ultimate Might, is an option. |

## Teams

|  | [春风满马](https://www.bilibili.com/video/BV1X9JbzqE7P/) |
| --- | --- |
| Tip | He can also be the sole damage dealer, with two supports and one survival arcanist. |
| Tip | Primitive Urge, with its Moxie storage and Passion Drain, raises his Ultimate frequency further in that setup. |
| Reason | That setup is enough for the first 300M of Depths of Myth. |

### Recommended Hissabeth team

|  | 春风满马 |
| --- | --- |
| Members | [Hissabeth](/arcanists/hissabeth/) + [Buddy Fairchild](/arcanists/buddy-fairchild/) + [Melania](/arcanists/melania/) + [Medicine Pocket](/arcanists/medicine-pocket/) or [Sotheby](/arcanists/sotheby/) or [Vila](/arcanists/vila/) |
| Note | Hissabeth and Melania with Euphoria let Buddy Fairchild cast his Ultimate more often, and the fourth slot is a healer. |
| Reason | Melania with Euphoria keeps the Moxie he overflows, so he casts his Ultimate more often. |
| Reason | Hissabeth casts Ultimates often, which speeds up his Buddy Badge stacking. |
| Reason | Once Hiss! and the Ultimate of Hissabeth, Fixed Plan of Melania with Euphoria and his Buddy Badges are in place, he can cast his Ultimate every two rounds, or even every round. |
| Tip | For the healer, prefer one that uses few card plays, such as Medicine Pocket with Euphoria; otherwise Sotheby with Euphoria, Vila or another survival arcanist. |

### Recoleta team

|  | 春风满马 |
| --- | --- |
| Members | [Recoleta](/arcanists/recoleta/) + [Buddy Fairchild](/arcanists/buddy-fairchild/) + [Melania](/arcanists/melania/) |
| Note | Buddy Fairchild takes the damage-buffer slot beside Recoleta and Melania with Euphoria, and a healer fills the fourth slot. |
| Reason | Because his Ultimate gives a good damage boost, he can join a Recoleta team as the damage buffer when you lack Pickles with Euphoria or Name Day. |
| Reason | His Ultimate timing misses the first Ultimate round of Recoleta, which makes this a stand-in line-up rather than one to assemble on purpose. |

## Card play

|  | [春风满马](https://www.bilibili.com/video/BV1X9JbzqE7P/) |
| --- | --- |
| Tip | Build Buddy Badge stacks mainly with his second incantation; overflowing them earns extra Moxie. |
| Tip | Where you can, let teammates cast Ultimates to add stacks, cast his Ultimate once he holds 10, and repeat. |
| Tip | Each cycle, play one first incantation and two second incantations for 4 Moxie, take the fifth from his Insight passive, then cast the Ultimate. |
| Reason | The damage boost of his Ultimate lands after its own damage, so his next Ultimate benefits only when he casts one every two rounds. |
