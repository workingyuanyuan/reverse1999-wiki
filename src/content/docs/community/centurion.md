---
title: "Centurion guide"
description: "The strength and play of Centurion were evaluated by 春风满马 in version 1.3."
aliases:
  - "百夫長攻略"
  - "ケントゥリオン攻略"
  - "센츄리온 공략"
  - "百夫长攻略"
appliesTo: "Version 1.3, CN server; 1 guide by 春风满马 (Bilibili, published 2023-09-18; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未来1999】不留大招？百夫长0塑造全面评测丨共鸣 技能 组合搭配 操作教学 (Bilibili, 春风满马, 2023-09-18)"
    url: https://www.bilibili.com/video/BV1P94y1s7w7/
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

|  | [春风满马](https://www.bilibili.com/video/BV1P94y1s7w7/) |
| --- | --- |
| Tip | Centurion is a main damage dealer. |
| Reason | She is a truly ferocious damage dealer: since launch, both her mechanics and her numbers have ranked with the very best. |
| Tip | New and veteran players alike can build her as soon as they have her, and her damage repays the investment well. |

## Incantations and Insight

|  | [春风满马](https://www.bilibili.com/video/BV1P94y1s7w7/) |
| --- | --- |
| Reason | Her real strengths lie in Insight 1 and Insight 2. |
| Reason | For a damage dealer chasing maximum output, the Insight 3 healing adds little once her build far outclasses the enemy, and it partly clashes with Insight 1. |
| Reason | Insight 1 adds 6% damage per Moxie point, 30% on paper at full Moxie, and is one reason players hold on to her Ultimate. |
| Tip | Her Insight 3 can wait: take her to Insight 2 Lv. 50, raise her Resonance to level 10, then break through to Insight 3. |
| Tip | Sooner or later, take her to Insight 3 Lv. 60 without hesitation: for a main damage dealer the stats from the breakthrough matter, not the passive. |
| Reason | Where enemies or the stage drain her Moxie, Insight 3 gives her considerable survivability, but such cases are few. |
| Reason | The other reason to hold her Ultimate: Victorious General's multiplier grows with her Moxie, to 220% at rank 1, 330% at rank 2 and 550% at rank 3 at full Moxie, before Insight 1's bonus. |
| Reason | That Moxie scaling, with Insight 1 on top, is what makes her single hits so huge. |
| Reason | Outdoor Superstar is a mass attack with modest multipliers; in her rotation it serves to build Moxie. |
| Reason | Her Ultimate hits all enemies with a low multiplier, because the Weakness it puts on all of them takes up part of its value. |

## Psychubes

|  | [春风满马](https://www.bilibili.com/video/BV1P94y1s7w7/) |
| --- | --- |
| Tip | In regular cases Hopscotch is the best Psychube for her and the first pick. |
| Tip | The alternative is His Bounden Duty, which gives some sustain and covers many kinds of fights. |
| Tip | Thunderous Applause is not recommended for her. |
| Reason | It limits her too much: only one of her three cards can trigger it, and a single-target card is not always in hand. |
| Reason | Its edge is plain from where she fights: against groups it stacks its passive, and where enemies are few it still gives steady Incantation Might. |
| Tip | Even in a team with Shamane, Hopscotch remains her best Psychube. |

## Resonance

|  | [春风满马](https://www.bilibili.com/video/BV1P94y1s7w7/) |
| --- | --- |
| Tip | Use a Critical-focused Resonance layout at level 9 or 10. |

## Teams

### Original Beast National Team

|  | [春风满马](https://www.bilibili.com/video/BV1P94y1s7w7/) |
| --- | --- |
| Members | [Centurion](/arcanists/centurion/) + [Tennant](/arcanists/tennant/) or [An-an Lee](/arcanists/an-an-lee/) or [Sonetto](/arcanists/sonetto/) + [Medicine Pocket](/arcanists/medicine-pocket/) |
| Note | Centurion deals the damage, Tennant supports and Medicine Pocket heals. |
| Reason | Tennant brings a large DEF reduction that lifts the team's damage a good deal, and a strong shield that also cuts damage taken. |
| Reason | Together with the Sturdiness from Medicine Pocket's healing and the Weakness from Centurion's Ultimate, that makes the team very hard to break. |
| Tip | Tennant can be swapped for another support such as An-an Lee or Sonetto: the usual substitutes all work in a damage, support and healer team. |

### Beast National Team with Shamane

|  | 春风满马 |
| --- | --- |
| Members | [Centurion](/arcanists/centurion/) + [Shamane](/arcanists/shamane/) + [Tooth Fairy](/arcanists/tooth-fairy/) or [Medicine Pocket](/arcanists/medicine-pocket/) |
| Note | Centurion deals the damage, Shamane supports and Tooth Fairy takes the healer slot. |
| Reason | Tooth Fairy replaces Medicine Pocket because she lifts the team so much. |
| Reason | For the most brutal damage this line-up is ferocious, but it depends heavily on how well Tooth Fairy is built. |
| Reason | A lightly built Tooth Fairy is easily taken out by enemies with the Afflatus advantage over her. |
| Tip | If you would rather not invest heavily in a healer, an Insight 2 Lv. 50 Medicine Pocket works fine here. |
| Reason | Her vulnerability buff then clashes with Shamane, and she is left to her basic job of healing and protecting. |
| Tip | When survival is under pressure, Medicine Pocket can replace Tooth Fairy. |

## Card play

|  | [春风满马](https://www.bilibili.com/video/BV1P94y1s7w7/) |
| --- | --- |
| Tip | With two Outdoor Superstar cards at the start, move to merge them, cast the rank-2 card (it gives 1 extra Moxie) together with a Victorious General card, and her Ultimate is ready in the second round. |
| Reason | Moxie is settled before she acts, and the Insight 1 bonus follows the Moxie she holds at that moment. |
| Reason | Players hesitate because casting it empties her Moxie, while holding it ties up a card slot and leaves her a card short. |
| Reason | Casting her Ultimate whenever it is ready never puts you behind. |
| Tip | Do not save her Ultimate on purpose, above all against several enemies; this comes from many Limbo runs with at most three enemies on the field. |
| Tip | Better not to merge her Outdoor Superstar cards yourself. |
| Tip | With three enemies on the field, consider merging a rank-2 Outdoor Superstar yourself to reach her Ultimate sooner. |
| Tip | Lean on Outdoor Superstar at low Moxie and on Victorious General at high Moxie. |
