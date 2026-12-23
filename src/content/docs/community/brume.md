---
title: "Brume guide"
description: "The strength and play of Brume were evaluated by 春风满马 in version 3.2."
aliases:
  - "灰調藍攻略"
  - "グレイッシュブルー攻略"
  - "브룸 공략"
  - "灰调蓝攻略"
appliesTo: "Version 3.2, CN server; 1 guide by 春风满马 (Bilibili and YouTube, published 2025-11-20; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未來1999】電能體系新開拓！不止於告死鳥專輔！灰調藍0塑造評測丨機制解析 實戰手法 配隊思維 心相選擇 共鳴擺放 (YouTube, 春风满马, 2025-11-21)"
    url: https://www.youtube.com/watch?v=9lYcL1V7uVE
  - title: "【重返未来1999】电能体系新开拓！不止于告死鸟专辅！灰调蓝0塑造评测丨机制解析 实战手法 配队思路 心相选择 共鸣摆放 (Bilibili, 春风满马, 2025-11-20)"
    url: https://www.bilibili.com/video/BV18FyFBbEzr/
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

|  | [春风满马](https://www.youtube.com/watch?v=9lYcL1V7uVE) |
| --- | --- |
| Tip | Brume is a new Dynamo team member who both supports the team and deals damage with follow-up attacks. |
| Reason | She pairs well with Corvus, but does not depend on her. |
| Reason | With every bonus in place she deals three 900% single-target follow-up attacks and one 1200% mass follow-up attack in a round; among support damage dealers, this ceiling stands beside the 2600% Ultimate of Ulrich. |

## Incantations and Insight

|  | [春风满马](https://www.youtube.com/watch?v=9lYcL1V7uVE) |
| --- | --- |
| Reason | Her passives gain Dynamo and transfer it into the field on their own, so this part needs no effort. |
| Reason | For Mental DMG arcanists, Testing Flame adds a further 10% Incantation Might and 40% Ultimate Might. |
| Reason | Testing Flame gives DMG Bonus, Might and, through Disguise Dissolved, lower enemy Critical Resist Rate and Critical DEF in one card, which makes it quite good. |
| Reason | Her Ultimate puts Freeloader on its target for 1 round, and her single-target follow-up attacks go to that enemy first, for precise strikes. |

## Psychubes

|  | [春风满马](https://www.youtube.com/watch?v=9lYcL1V7uVE) |
| --- | --- |
| Tip | As a support damage dealer or support, take The Third Commitment first. |
| Reason | At full Amplification, it adds 12% Incantation Might and Ultimate Might to the field she deploys. |
| Tip | With The Third Commitment, if other field arcanists are in the team, place her ahead of them so the field counts as hers. |
| Tip | Her exclusive Psychube Her Willful Leap is also an option, a second-best one. |
| Reason | At full Amplification it gives her 360 ATK and 16% Critical Rate, 16% DMG Bonus to the team in the round she starts a channel, and 8% Ultimate Might per follow-up attack, up to 24%. |
| Reason | Its trigger conditions are somewhat demanding, which puts it behind The Third Commitment. |
| Tip | Without either, use a support Psychube such as Family Mentor or Off the Scene for the time being. |
| Tip | As a support damage dealer or support, the order is The Third Commitment first, Transcendent Love second, and Family Mentor or Off the Scene as replacements. |
| Tip | As the main damage dealer, take On the Hand of Time first. |
| Reason | She brings plenty of Critical DMG herself, yet its Critical DMG is not much diluted, and its 28% Penetration Rate on channeled follow-up attacks makes up for her low ATK. |
| Tip | Long Night Talk, Outside the City and Luxurious Leisure are also worth considering. |

## Resonance

|  | [春风满马](https://www.youtube.com/watch?v=9lYcL1V7uVE) |
| --- | --- |
| Reason | She already provides some Critical Rate and Critical DMG buffs herself. |
| Tip | Build Resonance on ATK and DMG Bonus first. |
| Tip | For the Resonance Pattern, Elucidation, which raises Ultimate Might, is an option. |

## Teams

|  | [春风满马](https://www.youtube.com/watch?v=9lYcL1V7uVE) |
| --- | --- |
| Tip | With Corvus in the team, when card plays run short, give them to Corvus first so she builds her Ultimate. |
| Reason | The Dynamo team of Corvus suits her well: as a support damage dealer there she gives Corvus her full buffs. |
| Reason | Her multi-hit follow-ups and Freeloader focus on the enemy Corvus marks with Welding, speeding her warm-up and DEF reduction so that both deal solid damage. |
| Reason | Charon is the foundation of Dynamo teams, and his place goes without saying. |
| Reason | She is not an ideal match for Lucy with Euphoria: Lucy deals Reality DMG and gets only 10% Incantation Might from her Might buffs, so even with the DMG Bonus and Disguise Dissolved she cannot replace Ulrich there. |

### Three support damage dealers

|  | 春风满马 |
| --- | --- |
| Members | [Ulrich](/arcanists/ulrich/) + [Brume](/arcanists/brume/) + [Charon](/arcanists/charon/) + [Kiperina](/arcanists/kiperina/) or [Ezra](/arcanists/ezra/) or [Fatutu](/arcanists/fatutu/) |
| Note | Ulrich, Brume and Charon buff one another and all deal damage; the fourth slot takes Kiperina, Dynamo Ezra or Fatutu. |
| Reason | This three-support-damage-dealer approach is quite viable. |
| Reason | Ulrich brings Ultimate Might and DMG Bonus, Brume Might, DMG Bonus, Critical Rate and Critical DMG, and Charon damage buffs plus overflow Critical Rate turned into Critical DMG and Ultimates that save AP. |
| Reason | All three deal good damage of their own, so none of the buffs from the others go to waste. |
| Reason | In name the three are support damage dealers, but Brume deals clearly more than Ulrich and Charon, which in a sense makes her the main damage dealer. |
| Tip | When the three cannot use all of the team's card plays, bring Dynamo Ezra to take them and run a 133 field cycle. |
| Tip | During the Lv.1 field, play the Ultimate of Ulrich and any two cards of Ezra: that fills 90 Dynamo in one round and goes straight to Lv.3. |

## Card play

|  | [春风满马](https://www.youtube.com/watch?v=9lYcL1V7uVE) |
| --- | --- |
| Tip | First have Pulsing Field Lv.3, Crystalline Discharge, the Testing Flame buff and plenty of Thermoelectric Conversion ready, then play Calculated Path to start the follow-up attacks. |
| Tip | In the opening round there is no need to play Improvised Detour for Crystalline Discharge: Insight 3 grants it on entry. |
| Tip | When she has her Ultimate, cast it before Calculated Path: it marks the target and extends the Testing Flame buff to cover the Lv.3 field. |
| Reason | This card order aims to get the most out of her buffs and damage; in real fights, adapt it to the situation. |
