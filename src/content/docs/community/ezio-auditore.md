---
title: "Ezio Auditore guide"
description: "The strength and play of Ezio Auditore were evaluated by 春风满马 in version S01."
aliases:
  - "埃齊歐·奧迪托雷攻略"
  - "エツィオ攻略"
  - "에지오 아디토레 공략"
  - "艾吉奥·奥迪托雷攻略"
appliesTo: "Version S01, CN server; 1 guide by 春风满马 (Bilibili and YouTube, published 2025-08-07; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未來1999】萬事皆允！進隊範圍最廣的限定角色降臨!丨艾吉奧0塑造全面評測丨機制詳解 體系分析 配隊思路 心相選擇 共鳴擺放 (YouTube, 春风满马, 2025-08-08)"
    url: https://www.youtube.com/watch?v=1v-3pzitBYY
  - title: "【重返未来1999】万事皆允！进队范围最广的限定角色降临!丨艾吉奥0塑造全面评测丨机制详解 体系分析 配队思路 心相选择 共鸣摆放 (Bilibili, 春风满马, 2025-08-07)"
    url: https://www.bilibili.com/video/BV1qrtvzJEp8/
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

|  | [春风满马](https://www.youtube.com/watch?v=1v-3pzitBYY) |
| --- | --- |
| Tip | The weapons chosen before battle set his role: main damage dealer of a pure Assassination team, or a core member of Riposte, Ultimate and Poison teams. |
| Reason | His weapon combinations adapt him to the stage: chaining Assassinations to clear groups, or focusing damage on a single boss. |
| Reason | He ranks as a top-strength main damage dealer with several forms. |
| Reason | His kit itself is simple: Assassination deals the damage and builds Synchronization; the weapon system is what changes how he plays. |
| Reason | A separate damage multiplier, large skill multipliers and Critical Technique above 1,000 make him very good overall, and his weapons let him fit into many archetypes. |

## Incantations and Insight

|  | [春风满马](https://www.youtube.com/watch?v=1v-3pzitBYY) |
| --- | --- |
| Reason | At Insight 3 and max level his Critical Technique reaches 1,106, usually 800 to 900 above enemies, so Assassination gives him about 40% to 45% more damage. |
| Reason | Every hit of his Ultimate is counted on its own, so stack-based buffs drain faster, yet Recoleta gives back more Moxie and the Primitive Urge array of Depths of Myth fires more often. |
| Reason | Teammates cannot cast his Ultimate for him, neither through the special cards of Recoleta nor the Bound Ultimate of Anjo Nala, so he has to build Synchronization himself. |
| Reason | Work in the Dark carries much of his damage: an Assassination hit with a 400% multiplier from rank 1. |
| Reason | Serve the Light sets no cap on ripostes, so the more often enemies attack, the more he strikes back during Fighting Experience. |
| Reason | Insight 1 keeps him sturdy in normal play; Insight 3 is his escape at low HP, cutting damage further and ending his place as the enemies' first target. |
| Reason | Shadowstalk is gone before your next turn, so its 30% Critical DMG reaches only a few ripostes in the enemy turn, which is worth little. |
| Reason | The Venetian Falchion with the Channeled Cinquedea is worth taking: his innate Critical Technique plus teammates' crit buffs soon push Critical Rate past the cap, and this pair turns the excess into Critical DMG. |
| Reason | With the Venetian Falchion and Butcher Knife, each enemy that falls sends a Work in the Dark at the remaining enemy with the lowest HP percentage, at most twice per turn, so he clears weak enemies faster. |
| Reason | Venetian Falchion with Sultan's Knife puts Eyes Caught on all enemies, so his ripostes bring more Synchronization and more frequent Ultimates. |
| Reason | The Condottiero War Hammer with the Channeled Cinquedea gives 15% Synchronization at each turn start; it lands before the auto-Ultimate check, so some can be wasted, but the steady bonus makes the pair worth it. |
| Reason | The War Hammer with the Butcher Knife promises much on paper, but in play he still misses his Ultimate on some turns even in a complete Ultimate team, so it charges slower than the War Hammer with the Cinquedea. |
| Reason | The strength of the War Hammer with Butcher Knife is its 30% Ultimate damage bonus in fights against a single enemy. |
| Reason | Condottiero War Hammer with Sultan's Knife chains Ultimates where weak enemies fall fast, fun to play but less versatile since it needs such stages. |
| Reason | The Captain's Sword with the Channeled Cinquedea adds one Poison per hit and works in any stage. |
| Tip | Captain's Sword with Butcher Knife, which applies 2 more Poison per hit while only one enemy is on the field, suits pure single-target fights or stages where adds are cleared fast. |
| Reason | The Captain's Sword with the Sultan's Knife spreads up to 10 Poison from each fallen enemy to every other enemy, carrying over between waves, which covers the target switching Poison teams lack. |

## Portrait

| Item | Gain ([春风满马](https://www.youtube.com/watch?v=1v-3pzitBYY)) | Conditions |
| --- | --- | --- |
| Portrait 1 | a considerable gain | — |

|  | 春风满马 |
| --- | --- |
| Tip | Past Portrait 1, each level adds only a modest step, so there is no need to push for more. |

## Psychubes

| Item | Gain ([春风满马](https://www.youtube.com/watch?v=1v-3pzitBYY)) | Conditions |
| --- | --- | --- |
| Falling for a Sweet Phenomenon | 60% Genesis DMG Bonus from its passive, stacked to full quickly by his ripostes, against 20% from As the Bell Tolls | with the Captain's Sword, Falling for a Sweet Phenomenon fully amplified |

|  | 春风满马 |
| --- | --- |
| Tip | In most cases, equip his exclusive Psychube As the Bell Tolls first. |
| Reason | It is quite generous: each 100 Critical Technique gap gives Assassination 2% more, worth 20% Final DMG in practice, plus 10% ATK from the start and 36% Critical DMG that fills up easily. |
| Reason | It lacks the Might multiplier he needs most, so for top damage pick a Psychube to fit his weapon style and team. |
| Tip | With the Venetian Falchion and Flutterpage, consider On the Hand of Time, Outside the City or Stray Off the Path, whose high crit stats raise the boost from Adieu, Mother Earth. |
| Tip | For a War Hammer Ultimate build, Psychubes such as Never-Ending Q&A supply the Might multiplier he lacks. |
| Tip | Or take Brave New World, whose Incantation Might builds up from his many multi-hit attacks for his next incantation. |
| Tip | With Brave New World, open with Work in the Dark after the Ultimate; playing Serve the Light first throws away the stored Incantation Might. |
| Tip | A Captain's Sword Poison build needs Falling for a Sweet Phenomenon, fully amplified. |
| Reason | Outside the City works without Channel: enough single-target Extra Actions fill its effect. |
| Reason | He cannot Channel, so On the Hand of Time gives him no 28% Penetration Rate, but its large Critical DMG he fills with ease. |

## Resonance

|  | [春风满马](https://www.youtube.com/watch?v=1v-3pzitBYY) |
| --- | --- |
| Tip | No single Resonance and Resonance Pattern suits all his teams; use one of two general layouts and adjust it to the team for the best result. |
| Tip | One general layout centres on ATK, for teams whose supports give Critical Rate but nothing that turns overflowing Critical Rate into Critical DMG. |
| Tip | The other general layout suits riposte and follow-up play with Flutterpage. |
| Tip | Aspirational should be the most versatile Resonance Pattern, paying off in follow-up, Ultimate and Genesis builds. |
| Tip | If follow-up teams are your main use, Genuinity can cover his missing Incantation Might. |
| Tip | If Ultimate teams are your main use, Elucidation can top up Ultimate Might. |

## Teams

### Follow-up team

|  | [春风满马](https://www.youtube.com/watch?v=1v-3pzitBYY) |
| --- | --- |
| Members | [Ezio Auditore](/arcanists/ezio-auditore/) + [Flutterpage](/arcanists/flutterpage/) + [Ms. NewBabel](/arcanists/ms-newbabel/) or [Fatutu](/arcanists/fatutu/) or [Kiperina](/arcanists/kiperina/) + [Lopera](/arcanists/lopera/) or [Vila](/arcanists/vila/) or [Mercuria](/arcanists/mercuria/) |
| Note | Ezio Auditore carries the Venetian Falchion, Flutterpage is the core, the third slot keeps the team alive and the fourth raises his Critical Rate and Critical DMG; Ms. NewBabel and Vila are listed with Euphoria. |
| Tip | Choose the sub-weapon by stage: Channeled Cinquedea against a single enemy, Butcher Knife where weak enemies fall in numbers, Sultan's Knife against groups. |
| Reason | Flutterpage's Adieu, Mother Earth ignores the crit stats his Critical Technique provides, a slight mismatch, but under the Falchion all his follow-ups, ripostes and Ultimates are Extra Actions it boosts, so the cost is small. |
| Tip | Bring Vila with Euphoria, Mercuria or Lopera to raise his Critical Rate and Critical DMG, and with them the boost from Adieu, Mother Earth. |
| Tip | Survival slot: Fatutu heals as in most follow-up teams, Ms. NewBabel with Euphoria adds riposte damage, Kiperina adds crit. |
| Reason | The team depends on stages where enemies attack a lot: Assassin Mark follow-ups do too little alone, and his ripostes are what drive Synchronization and Ultimates. |

### Ultimate team

|  | 春风满马 |
| --- | --- |
| Members | [Ezio Auditore](/arcanists/ezio-auditore/) + [Getian](/arcanists/getian/) or [Hissabeth](/arcanists/hissabeth/) + [Melania](/arcanists/melania/) + [Medicine Pocket](/arcanists/medicine-pocket/) or [Kiperina](/arcanists/kiperina/) or [Fatutu](/arcanists/fatutu/) |
| Note | Ezio Auditore carries the Condottiero War Hammer, Melania with Euphoria is the main buffer and the fourth slot keeps the team alive; Getian and Medicine Pocket are listed with Euphoria. |
| Tip | Take the Channeled Cinquedea as sub-weapon in most fights, the Butcher Knife to specialise against a single enemy, and the Sultan's Knife when small enemies leave the field often. |
| Reason | Melania with Euphoria, the usual main buffer of such teams, belongs here; Passion Drain neither feeds his Synchronization nor gets taken by him. |
| Reason | Most teammates here are Beast, across the wheel from his Star Afflatus, so the team is harder to keep alive and needs a strong survival arcanist. |

### Classic Poison team

|  | 春风满马 |
| --- | --- |
| Members | [Ezio Auditore](/arcanists/ezio-auditore/) + [Tuesday](/arcanists/tuesday/) + [Jessica](/arcanists/jessica/) or [Willow](/arcanists/willow/) + [Sotheby](/arcanists/sotheby/) |
| Note | Ezio Auditore carries the Captain's Sword; Jessica and Sotheby are listed with Euphoria. |
| Tip | Take the Channeled Cinquedea as sub-weapon against groups, the Butcher Knife against a single enemy and the Sultan's Knife for multi-wave stages. |
| Reason | Classic Poison teams wait for end-of-turn Poison and often leave enemies alive to act; his Genesis hits during your own turn speed up the kills. |
| Reason | His ripostes and multi-hit Ultimate also spread 3-turn Poison quickly, adding to every Poison payout. |

### Poison burst team

|  | 春风满马 |
| --- | --- |
| Members | [Noire](/arcanists/noire/) or [Hissabeth](/arcanists/hissabeth/) + [Ezio Auditore](/arcanists/ezio-auditore/) + [Tuesday](/arcanists/tuesday/) + [Sotheby](/arcanists/sotheby/) |
| Note | A Depths of Myth team run with Primitive Urge; Ezio Auditore carries the Captain's Sword and Sotheby is listed with Euphoria. |
| Reason | He shines most in this Depths of Myth team. |
| Tip | Sub-weapon here: Channeled Cinquedea for groups, Butcher Knife for one enemy, Sultan's Knife for stages with several waves. |
| Tip | Each Ultimate cast while the Primitive Urge array is active triggers Thanks for the Hospitality and adds a turn to enemy Poison; with Ultimates frequent enough, Poison keeps going until the team sets it all off. |
| Reason | His single Ultimate lands 4 Ultimate attacks, adding 4 turns to every Poison through Thanks for the Hospitality, which makes him the ideal accelerator here. |
| Reason | Bosses here carry 50 or even 100 Poison, and since his added Genesis DMG is uncapped, his Genesis numbers soar. |
| Tip | Pair him with Hissabeth or Noire, who also cast Ultimates often, to stack Poison faster. |
| Reason | In multi-enemy fights, Noire pulls the small enemies' Poison onto the boss, so his hits there do more. |

## Card play

|  | [春风满马](https://www.youtube.com/watch?v=1v-3pzitBYY) |
| --- | --- |
| Tip | During his Ultimate, pick Arrow of Faith or Edge of Faith by tapping the side whose icon shows a small arrow. |
