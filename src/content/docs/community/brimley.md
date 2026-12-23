---
title: "Brimley guide"
description: "The strength and play of Brimley were evaluated by 春风满马 in version 2.3."
aliases:
  - "寬簷帽攻略"
  - "つば広ハット攻略"
  - "슬라우치 햇 공략"
  - "宽檐帽攻略"
appliesTo: "Version 2.3, CN server; 1 guide by 春风满马 (Bilibili, published 2024-11-22; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未来1999】以动制动，人人都是追击C！宽檐帽0塑全面评测 丨 技能解析 同乘玩法 推荐配队 心相&共鸣&塑造 (Bilibili, 春风满马, 2024-11-22)"
    url: https://www.bilibili.com/video/BV16GBvYKEv4/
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

|  | [春风满马](https://www.bilibili.com/video/BV16GBvYKEv4/) |
| --- | --- |
| Tip | Brimley takes no extra actions himself, but Riding Double lets a teammate's incantations become extra actions. |
| Reason | The reason to bring him is that Riding Double turns incantations into follow-up attacks, not its 5% ATK, and the Insight 1 dispel is not the main reason either. |
| Tip | Brimley needs Flutterpage in the team to pay off. |
| Reason | Without Flutterpage, a follow-up costs his Hop On! and Keep Up the Pace!, two of his actions for one of the main damage dealer's, a poor trade given his low multipliers and stats. |
| Reason | Main damage dealers' incantations are usually not follow-ups, or only partly, so even at 25 Gust they gain little from Flutterpage's Force Field; he turns those incantations into follow-ups that do. |
| Reason | Without Flutterpage, what he brings alone is too little to be worth using. |
| Reason | Flutterpage does not need him: ordinary follow-up or Riposte teams already keep her at 25 Gust and her third-tier Force Field. |
| Reason | Teams of Flutterpage prefer main damage dealers such as J who deal most of their damage by Riposte or follow-up attacks, and there he looks somewhat surplus. |
| Reason | He shows his value only beside Flutterpage and a main damage dealer who has follow-ups but deals most damage otherwise, and only Lilya with Euphoria fits. |
| Reason | It is hard for him to earn a team slot, though his mechanic is fun. |

## Incantations and Insight

|  | [春风满马](https://www.bilibili.com/video/BV16GBvYKEv4/) |
| --- | --- |
| Reason | The ATK bonus of Riding Double is weak: at 1,800 ATK he adds only about 90, while Solace, also a single-target buff, adds at least 300. |
| Tip | Riding Double is worth it for the extra follow-up attacks it gives a teammate; the ATK is only a bonus. |
| Reason | Insight 3 gives him another source of Horsemanship: an extra action by any ally, not only the one with Riding Double, grants 1 stack, once per round. |
| Reason | The 3 actions that Insight 3 counts for his Moxie carry over between rounds, which matters little in real fights. |
| Reason | His Ultimate deals Mental DMG yet lowers Reality DEF, which plainly points to Flutterpage as his partner. |
| Reason | His Ultimate is mediocre in both buff and multiplier; its real job is to make the Riding Double teammate attack again. |
| Reason | The Insight 1 dispel of 2 random types treats stacks of one status as one type, clearing 5 stacks of Poison at once, so it is enough in most cases. |
| Reason | This dispel also keeps the Riding Double teammate from being controlled and missing the follow-up, which helps most in stages with many debuffing enemies, such as Reveries in the Rain. |
| Reason | Insight 2's DMG +8% barely matters: his own damage is low, and the follow-ups from Riding Double do not gain from it. |

## Portrait

| Item | Gain ([春风满马](https://www.bilibili.com/video/BV16GBvYKEv4/)) | Conditions |
| --- | --- | --- |
| Portrait 1 | small: it only raises a multiplier, and his damage still ranks low in the team | — |
| Portrait 2 | small: it only raises a multiplier, and his damage still ranks low in the team | — |
| Portrait 3 | low priority: the two types dispelled at Portrait 0 are enough in general | unless a new player's roster has no good dispeller |
| Portrait 4 | small: it only raises a multiplier, and his damage still ranks low in the team | — |
| Portrait 5 | about 140 ATK for the main damage dealer, about 5% more total damage than Portrait 0; not worth chasing | conservative estimate |

|  | 春风满马 |
| --- | --- |
| Tip | His Portraits add little overall. |
| Tip | Against many kinds of debuffs, use Vila or Tooth Fairy first. |

## Psychubes

|  | [春风满马](https://www.bilibili.com/video/BV16GBvYKEv4/) |
| --- | --- |
| Tip | Her Second Life is the first choice. |
| Reason | It adds some ATK, and since his Ultimate hits all enemies and his Moxie comes quickly, he can trigger its team heal, an extra function. |
| Tip | For long fights, consider Long Night Talk. |
| Reason | It needs stacks, but raises his ATK the most. |
| Tip | Without either, use His Bounden Duty as a stopgap for its balanced stats. |

## Resonance

|  | [春风满马](https://www.bilibili.com/video/BV16GBvYKEv4/) |
| --- | --- |
| Tip | Build Resonance mainly on ATK, which raises the ATK buff of Riding Double. |
| Tip | Do not unlock a Resonance Pattern for him. |
| Reason | He is a utility arcanist with low stat needs, and his U-shaped set gives poor stats, so the materials are better saved for others. |

## Teams

### Euphoria Lilya team of three

|  | [春风满马](https://www.bilibili.com/video/BV16GBvYKEv4/) |
| --- | --- |
| Members | [Brimley](/arcanists/brimley/) + [Flutterpage](/arcanists/flutterpage/) + [Lilya](/arcanists/lilya/) |
| Note | Lilya with Euphoria deals the damage, Flutterpage provides her Force Field, and Brimley turns Lilya's incantations into follow-ups. |
| Reason | Lilya is a leading follow-up damage dealer, and her Euphoria strengthens her extra follow-ups further. |
| Reason | Yet her follow-ups are only about 22% of her total damage, so beside Flutterpage she reaches 25 Gust easily but cannot make full use of Adieu, Mother Earth. |
| Reason | With Brimley the two help each other: Lilya feeds him plenty of Horsemanship and Moxie, and he turns her incantations themselves into follow-ups. |
| Tip | In stages for three arcanists this team seems not to need a healer. |

### Team of four with Lopera

|  | 春风满马 |
| --- | --- |
| Members | [Brimley](/arcanists/brimley/) + [Flutterpage](/arcanists/flutterpage/) + [Lilya](/arcanists/lilya/) + [Lopera](/arcanists/lopera/) |
| Note | The same three with Lopera as healer, who also gives Critical Rate and Critical DMG and puts Bullets on the whole team. |
| Tip | Teams of four still need a healer, and Lopera is a good choice. |
| Reason | Although Lilya with Euphoria turns her overflow Critical Rate into Critical DMG, Lopera still gives Critical Rate and Critical DMG while putting Incantation or Ritual Bullets on the whole team, adding the most damage of any healer here. |
| Reason | Flutterpage also eases the low DMG Bonus of Lopera teams. |

## Card play

|  | [春风满马](https://www.bilibili.com/video/BV16GBvYKEv4/) |
| --- | --- |
| Tip | Cast Keep Up the Pace! as soon as he holds 3 Horsemanship: the stacks never fire without that cast, and the cast spends them all. |
| Tip | Keep Up the Pace! cast at 2 Horsemanship already triggers the follow-up, because its own stack is added before the count is checked. |
| Tip | To use Horsemanship fully, cast Hop On! on the main damage dealer in round 1 and have a teammate take an extra action; in round 2, have a teammate take an extra action before Keep Up the Pace!, which then reaches 3 stacks and triggers. |
| Tip | Give a teammate Riding Double with Hop On!; then, when Keep Up the Pace! triggers or he casts his Ultimate, that teammate casts an incantation as a follow-up. |
