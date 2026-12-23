---
title: "Isolde guide"
description: "The strength and play of Isolde were evaluated by 春风满马 in version 1.7."
aliases:
  - "伊索爾德攻略"
  - "イゾルデ攻略"
  - "이졸데 공략"
  - "伊索尔德攻略"
appliesTo: "Version 1.7, CN server; 1 guide by 春风满马 (Bilibili, published 2024-02-22; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未来1999】不绑可燃点能玩？伊索尔德0塑造全面评测丨机制详解 技能解析 循环建议  副本表现 (Bilibili, 春风满马, 2024-02-22)"
    url: https://www.bilibili.com/video/BV15v421C7AR/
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

|  | [春风满马](https://www.bilibili.com/video/BV15v421C7AR/) |
| --- | --- |
| Reason | In Finale she is strong as both support and damage dealer: each turn the whole team gets 1 stack of Power Burst (25% DMG Bonus), and her Intermezzo uses that stack plus 15% Incantation Might. |
| Reason | She does both on her own, needing basically none of the team's card plays, a true hands-off buffer. |
| Reason | She turns the Burn halving at turn end from a pure loss into a gain: early in a fight you want as many stacks as possible to decay so she reaches Finale sooner. |
| Reason | She is the best and most fitting buffer for Burn teams, even the core of the Burn system, because she strengthens Burn itself rather than one Burn arcanist. |
| Reason | She is not tied to Spathodea: besides buffing Burn she buffs Reality crit, so she can join any main damage dealer with Reality damage and high crit. |
| Reason | Spathodea and Ulu speed up her warm-up only a little, entering Finale 1 to 2 turns sooner with Interlude in turn 2 either way, so she counts as a general Reality crit buffer. |
| Reason | She suits long stages, where she has time to warm up and the usual four-person teams speed up her stage changes further. |
| Reason | In short stages she is only average. |
| Reason | Her biggest weakness: Burn that vanishes when an enemy dies does not turn into Heat, so she struggles in stages with many waves. |
| Reason | She strengthens the Burn system as its new core without being bound to it, balancing a dedicated Burn buffer with a general buffer. |
| Reason | At Portrait 0 her strong rank-1 buff and debuff cards already make her very capable, and she may become a must-have like Tooth Fairy and 6. |

## Incantations and Insight

|  | [春风满马](https://www.bilibili.com/video/BV15v421C7AR/) |
| --- | --- |
| Reason | Twirling Melody adds damage, speeds up Burn growth and raises Intermezzo damage: its 2 Burn stacks later return 1 Heat and add 20% to the Intermezzo multiplier. |
| Reason | At ranks 1 and 2, Twirling Melody keeps the standard 150% and 225% of an AoE incantation yet also adds 2 Burn stacks and, in Interlude and Finale, high Penetration Rate, an overtuned card that far outclasses the second incantation of Ulu. |
| Reason | At rank 3 Twirling Melody falls short of the usual 2.5 times its rank-1 multiplier, the price paid for its strong rank 1. |
| Reason | Since her targets almost always carry Burn, treat Desired Freedom as a 25% Critical DEF and 20% Reality DEF cut; at rank 1 it is slightly stronger than the same-rank debuff cards of Bkornblume and Shamane. |
| Reason | Raising Desired Freedom to a higher rank, by any means, is a very poor trade: the Reality DEF cut and the duration stay the same and only the Critical DEF cut grows. |
| Reason | Choking on Blood looks like a damage-less debuff Ultimate, but its follow-up Intermezzo starts at 150% on the main target and 100% on the rest and uses Rousing Morale, so with a little more Burn on the target it hits very hard. |
| Tip | When she has no other Incantation Might buff, let Burn overflow on her Ultimate turn: 15% Incantation Might per stack for this Intermezzo beats keeping the stack for 10% multiplier on the next one. |
| Reason | The reason is that final damage is the product of separate multiplier zones, so with nothing else in play 15% Incantation Might is worth more than 10% multiplier. |

## Psychubes

|  | [春风满马](https://www.bilibili.com/video/BV15v421C7AR/) |
| --- | --- |
| Tip | Knock on the Door, her exclusive Psychube, fits her best: good ATK plus the Critical Rate, DMG Bonus and Incantation Might she needs most. |
| Reason | Knock on the Door is too specialised: besides her, only 37 in Burn teams could use it, and 37 has her own exclusive Psychube. |
| Tip | Raising Knock on the Door just for her is not recommended; look at other Psychubes instead. |
| Tip | Yearning Desire at full Amplify is a good choice, since its Incantation Might stat lets her benefit from its passive. |
| Tip | His Bounden Duty is a good choice, with the highest ATK in the game and DMG Bonus. |
| Tip | Her Second Life, the general pick for arcanists whose AoE Ultimate deals no damage, is a good choice. |
| Tip | Blasphemer of Night is a good choice when teammates help trigger it. |
| Tip | Leave out Balance, Please: her Ultimate deals no damage, so its Ultimate Might stat does nothing for her. |

## Resonance

|  | [春风满马](https://www.bilibili.com/video/BV15v421C7AR/) |
| --- | --- |
| Reason | Her Critical Technique matches that of A Knight, upper-middle among all arcanists (tenth among 6-stars), her debuff card raises crit gains, and her kit rarely touches the damage-increase multiplier. |
| Tip | Lay out her Resonance mainly for crit, with DMG Bonus second, at Resonance 9 and at Resonance 10. |

## Teams

|  | [春风满马](https://www.bilibili.com/video/BV15v421C7AR/) |
| --- | --- |
| Tip | Let teammates who seldom play attack cards bank Preignition, storing Burn in advance for Spathodea and her. |
| Reason | This also eases the way Spathodea takes most card plays: teammates left without plays spend the time banking Preignition. |
| Reason | The numbers of Ulu are on the low side, so bringing Ulu into a Burn team may pay off less than bringing a strong arcanist. |
| Tip | Fill a Burn team with strong arcanists of your choice even if they inflict no Burn: the Preignition she gives each turn makes them half Burn arcanists. |
| Reason | Spathodea and Ulu help her mainly by raising the extra Intermezzo multiplier and, above all, by making the extra Incantation Might of her Ultimate easier to reach. |
| Reason | With Jessica or Jiu Niangzi as main damage dealer, she is a stand-in for a missing key arcanist rather than the best fit. |
| Reason | Jessica does not rely on crits, so she gains little from the Critical DEF cut of Isolde. |
| Reason | Jiu Niangzi relies on crits, but her follow-up splits her damage in two and only the first part uses the stack-consuming buffs of Isolde. |
| Tip | A Poison team without Sotheby can run Jessica, Isolde and another healer: it lacks the extra Poison gains but can still trigger Blasphemer of Night. |
| Tip | A Jiu Niangzi team without 6 can put Isolde in the slot of 6, as Jiu Niangzi, Isolde and Tooth Fairy, adding 37 or Getian in teams of four as needed. |
| Reason | That team has flaws: Power Burst and Rousing Morale arrive only with Finale and her Ultimate, and Desired Freedom overrides the Critical DEF cut of Tooth Fairy. |

### Reality high-crit main damage dealer team

|  | 春风满马 |
| --- | --- |
| Members | [Spathodea](/arcanists/spathodea/) or [Centurion](/arcanists/centurion/) or [A Knight](/arcanists/a-knight/) + [Isolde](/arcanists/isolde/) + [Tooth Fairy](/arcanists/tooth-fairy/) or [Medicine Pocket](/arcanists/medicine-pocket/) or [Sotheby](/arcanists/sotheby/) or [Balloon Party](/arcanists/balloon-party/) or [Yenisei](/arcanists/yenisei/) |
| Note | A main damage dealer with Reality damage and high crit deals the damage, Isolde buffs and debuffs, and any healer takes the third slot. |
| Reason | Spathodea is clearly the best main damage dealer for her: Reality damage and high crit, Burn that speeds her to Finale and strengthens Intermezzo, and high-value single actions that suit her stack-consuming Power Burst and Rousing Morale. |
| Reason | Centurion also makes high-value single actions, so she uses Power Burst and Rousing Morale fully. |
| Reason | A Knight uses Power Burst and Rousing Morale to raise the damage of each hit, securing kills and speeding up the whole skill cycle. |
| Tip | Any healer works in the third slot, with little difference between them. |
| Reason | Tooth Fairy is no longer the best healer here, since Desired Freedom overrides her Critical DEF cut, but her Confusion and Critical Resist Rate cut still steady the crit gains of the main damage dealer. |
| Reason | Medicine Pocket gives the team solid survival and eases the turns before Power Burst and Rousing Morale, when Isolde gives the main damage dealer no DMG Bonus. |
| Tip | For higher damage per minute, accepting the risk of missed crits, give the main damage dealer Blasphemer of Night and take Sotheby as the healer to trigger it. |
| Reason | Unlike the other two 6-star healers, Sotheby has an AoE damage card, which with Preignition puts Burn on several enemies at once for Intermezzo. |
| Reason | Balloon Party and Yenisei also work: they keep the team alive well but bring less utility. |

## Card play

|  | [春风满马](https://www.bilibili.com/video/BV15v421C7AR/) |
| --- | --- |
| Reason | Her need for card plays drops as she moves through her three stages, and the weaker rank 3 keeps her from growing too strong late in a fight. |
| Tip | In Prelude, play Twirling Melody every turn to build Heat faster. |
| Tip | In Interlude, Intermezzo lets you play Twirling Melody less often. |
| Tip | In Finale her damage comes mainly from Intermezzo, so usually hold Twirling Melody and play it only to finish off enemies for the main damage dealer. |
| Tip | Burn can overflow outside Burn teams too: let a healer who seldom plays attack cards bank Preignition and release it all on the turn of her Ultimate. |
| Reason | Burn teams get the overflow bonus of her Ultimate more easily. |
| Tip | In a team of three without Spathodea or Ulu, save her Ultimate for turn 5 and play one incantation each turn before it, two in turn 1. |
| Reason | This way she enters Interlude in turn 2 and Finale with her Ultimate, assuming all Burn of the first five turns sits on one enemy that survives. |
| Reason | With Spathodea in the team she enters Interlude in turn 2 and Finale in turn 4, and her turn-5 Ultimate gets 150% Incantation Might; with Ulu as well, she may enter Finale in turn 3 with luck, and that Ultimate gets up to 150%. |
| Tip | With Spathodea in the team, keep the third teammate's card slot free in turn 4 as far as possible. |
| Tip | With Spathodea but not Ulu, the third teammate plays an attack card in turn 5 before her Ultimate. |
