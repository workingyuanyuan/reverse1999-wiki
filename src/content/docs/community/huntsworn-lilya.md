---
title: "Huntsworn Lilya guide"
description: "The strength and play of Huntsworn Lilya were evaluated by 春风满马 in version 4.0."
aliases:
  - "狩勳女巫紅弩箭攻略"
  - "狩勲の魔女リーリャ攻略"
  - "사냥 훈장의 마녀 릴리아 공략"
  - "狩勋女巫红弩箭攻略"
appliesTo: "Version 4.0, CN server; 1 guide by 春风满马 (Bilibili and YouTube, published 2026-09-24; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未來1999】貫星長矛 「洞」穿一切 ！洞知體系玩法解析 狩勳紅弩箭0塑造評測 | 技能講解 配隊實戰 心相共鳴 玩法要點 (YouTube, 春风满马, 2026-10-03)"
    url: https://www.youtube.com/watch?v=IHW7cNOsxtE
  - title: "【重返未来1999】贯星长矛 「洞」穿一切 ！洞知体系玩法解析 狩勋红弩箭0塑造评测 | 技能讲解 配队实战 心相共鸣 玩法要点 (Bilibili, 春风满马, 2026-09-24)"
    url: https://www.bilibili.com/video/BV1Eeac6DEeu/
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

|  | [春风满马](https://www.youtube.com/watch?v=IHW7cNOsxtE) |
| --- | --- |
| Reason | Beyond her 洞知 attacks, her ordinary incantations and Ultimate also deal solid damage, and the two sides feed each other. |
| Reason | On her own she makes few 洞知点: 4 on entry, then 4 from one Ultimate per cycle, a poor rate. |
| Reason | Her damage spreads across incantations, her Ultimate and 洞知 attacks, but 洞知 attacks still make up about 60% of it. |
| Tip | She needs a teammate who makes 洞知点, and 37 with Euphoria is that teammate. |
| Reason | She and her new 洞知 team are quite reliably strong, on Auto Combat and in manual play alike. |

## Incantations and Insight

|  | [春风满马](https://www.youtube.com/watch?v=IHW7cNOsxtE) |
| --- | --- |
| Reason | One round of 10 洞知点 usually gives her about 17,400% in multipliers (7 single-target casts, 3 Mass Attack casts and a finishing attack), all with high Critical DMG self-buffs. |
| Reason | In real fights 弹药装填 comes easily, but 增压 is scarce, only 4 stacks per turn. |
| Reason | At Portrait 0, after the first cycle she always needs 3 turns to reach 10 增压, so her Channel cycle lasts 4 turns the first time and 5 turns after that. |

## Portrait

| Item | Gain ([春风满马](https://www.youtube.com/watch?v=IHW7cNOsxtE)) | Conditions |
| --- | --- | --- |
| Portrait 1 | one of the recommended levels | — |
| Portrait 2 | one of the recommended levels | — |
| Portrait 3 | one of the recommended levels | — |
| Portrait 5 | one of the recommended levels | — |

|  | 春风满马 |
| --- | --- |
| Tip | Each of her Portraits adds a fairly even amount. |

## Psychubes

|  | [春风满马](https://www.youtube.com/watch?v=IHW7cNOsxtE) |
| --- | --- |
| Tip | Her first choice is her exclusive Psychube, Atop the Tempest. |
| Reason | It gives high ATK and 16% DMG Bonus and stacks 洞知 Might on her during 洞知 attacks: with 10 洞知点 and 4 free casts by 37, her finishing attack carries 84% 洞知 Might. |
| Reason | Taken as a whole, its effect is worth about 54% permanent 洞知 Might, a very large gain. |
| Tip | As second choices, take Psychubes that add Critical Rate, Critical DMG or DMG Bonus, such as Where Light and Shadows Rest, Transcendent Love or For Rehabilitation. |

## Resonance

|  | [春风满马](https://www.youtube.com/watch?v=IHW7cNOsxtE) |
| --- | --- |
| Reason | Her Critical Rate is lower than that of Lilya, but she no longer lacks ATK. |
| Tip | Her Critical DMG multiplier is strong, so build Resonance to bring her Critical Rate as close to full as you can. |
| Reason | With everyone at Portrait 0 and Resonance at level 10, her Critical Rate cannot be capped unless a Psychube or a teammate other than 37 adds some; it takes Resonance level 11 or higher. |
| Tip | If 37 is at Portrait 1, which gives a large Critical Rate, her Critical Rate caps without stacking it in Resonance, so use a different layout. |
| Tip | For the Resonance Pattern, choose Aspirational, which raises Critical DMG. |

## Teams

### 洞知 team

|  | [春风满马](https://www.youtube.com/watch?v=IHW7cNOsxtE) |
| --- | --- |
| Members | [Huntsworn Lilya](/arcanists/huntsworn-lilya/) + [37](/arcanists/37/) + [Rhiannon](/arcanists/rhiannon/) or [Argus](/arcanists/argus/) or [Mercuria](/arcanists/mercuria/) or [Lopera](/arcanists/lopera/) + [J](/arcanists/j/) or [Kiperina](/arcanists/kiperina/) or [Enigma](/arcanists/enigma/) or [Marsha](/arcanists/marsha/) |
| Note | Huntsworn Lilya deals the damage, 37 with Euphoria makes 洞知点 and buffs, the third slot buffs her, and J with Euphoria or another survival arcanist keeps the team alive. |
| Reason | 37 with Euphoria is a good partner for her: when an ally casts a 洞知 incantation, 37 may get her own for free, which gives Huntsworn Lilya more casts. |
| Reason | 37 with Euphoria keeps casting while free uses remain after the 洞知点 run out, so her 本源结算 also covers the finishing attack of Huntsworn Lilya. |
| Reason | 37 with Euphoria makes 1 星系洞知点 every turn, over half of the team's output, and adds Critical Rate, ATK, Ultimates of 洞知 arcanists that take no hand slot, Continuous Action, 本源结算 and 洞知 buffs. |
| Reason | Without 37 with Euphoria, Huntsworn Lilya becomes much weaker and much less pleasant to play. |
| Tip | The best third member is Rhiannon. |
| Tip | Without Rhiannon, take a general support whose buffs are DMG Bonus, Critical Rate or Critical DMG, which cover all her damage, such as Argus, Mercuria or Lopera. |
| Tip | The best survival arcanist is J with Euphoria; without him, use another, such as Kiperina, Enigma or Marsha. |
| Reason | On Auto Combat the team reaches about 75% of its manual performance. |
| Reason | Auto Combat chooses every 洞知 skill correctly; its one small flaw may be buff coverage, which hardly matters. |
| Tip | In the all-Portrait-0 card order, move the cards of Rhiannon so she casts two Ultimates every 5 turns: her Ultimate lasts only 3 turns, the cycle lasts 5, and a 洞知 attack can only start at the start of a turn, so this keeps it fully buffed. |
| Tip | The fixed card order only makes play formulaic; in real fights, change the order as you see fit. |
| Tip | Move the cards of Huntsworn Lilya so her second Ultimate lands inside the buff of the Ultimate of J with Euphoria, letting one such Ultimate cover all her core damage. |
| Reason | Covering only her core damage instead of everything is easier and loses less than 0.2% damage, which is enough for most players. |

## Card play

|  | [春风满马](https://www.youtube.com/watch?v=IHW7cNOsxtE) |
| --- | --- |
| Tip | In manual play, make sure her Ultimate, her rank-3 first incantation and her 洞知 skills, her three sources of damage, all receive every buff from her teammates. |
| Tip | Lay down all buffs in advance, because a 洞知 attack can only be started before you play cards in a turn. |
| Tip | Outside burst turns, do not insist on buff coverage. |
| Tip | For the choice of 洞知 skills, switch Auto Combat on during the 洞知 attack and off again once it ends. |
| Tip | In a 洞知 attack, let 37 with Euphoria cast only her 洞知 incantations that cost nothing. |
| Tip | Each 洞知 incantation of 37 gives the next 洞知 attack 稳态本源结算: spend it on the finishing attack of Huntsworn Lilya without fail, then on her Mass Attacks, and on her single-target attacks only when 37 has many free casts. |
