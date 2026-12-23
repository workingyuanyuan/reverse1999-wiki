---
title: "Kakania guide"
description: "The strength and play of Kakania were evaluated by 春风满马 in version 1.9."
aliases:
  - "卡卡尼亞攻略"
  - "カカニア攻略"
  - "카카니아 공략"
  - "卡卡尼亚攻略"
appliesTo: "Version 1.9, CN server; 1 guide by 春风满马 (Bilibili, published 2024-06-06; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未来1999】最强攻击辅助！——卡卡尼亚0塑造全面评测丨机制详解 技能解析 出牌思路 心相＆共鸣 (Bilibili, 春风满马, 2024-06-06)"
    url: https://www.bilibili.com/video/BV1RD421u7c3/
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

|  | [春风满马](https://www.bilibili.com/video/BV1RD421u7c3/) |
| --- | --- |
| Tip | She takes hits for the team, heals, buffs allies and deals some damage of her own. |
| Reason | The damage she takes over works like a damage reduction in its own multiplier, so it does not dilute DMG Taken Reduction or DEF Up buffs. |
| Tip | She can replace the healer in a regular three-arcanist team. |
| Tip | She can also join as a support who shares damage and raises ATK. |
| Reason | Combining support and healing makes her resemble Tooth Fairy and Vila, though her core role differs. |
| Reason | Without spending a single card play, her Insights turn the damage she takes over and the heals she receives into Genesis DMG. |
| Reason | Her strength is quite good: ATK support is rare in the game, and no arcanist before her recorded damage for a follow-up. |
| Reason | In three-arcanist teams or easy content she must often cast Association to burn her own HP, since her strength depends on Empathy, which builds slowly there. |
| Reason | In four-arcanist teams or hard content she competes with the existing sub damage dealer or support for a slot, as she often cannot carry survival alone. |
| Reason | Judged as a support alone, she is in the same class as Isolde, Getian and 6, strong sub damage dealers and supports with unique mechanics. |

## Incantations and Insight

|  | [春风满马](https://www.bilibili.com/video/BV1RD421u7c3/) |
| --- | --- |
| Reason | Her Ultimate is strong: its three effects grow stronger one after another. |
| Reason | At its ceiling, the Genesis DMG part of her Ultimate alone can pass 30,000. |
| Reason | The follow-up of her Ultimate amounts to a separate 30% damage boost on everything the target takes for the rest of the round, and it cannot be purified. |
| Reason | With Insight 3 at level 60, an HP-focused Resonance 10 and her exclusive Psychube, Solace adds roughly 300 to over 600 ATK depending on Empathy. |
| Reason | That is a large ATK buff: 37's Ultimate raises an ally's ATK by under 200, though it reaches the whole team. |
| Reason | Higher ranks of Association cost more HP while Solace keeps the same two rounds and value, so as a buff the higher ranks lose out, even though the extra HP loss adds Empathy. |
| Reason | Leaving the amount aside, her Insight 3 team heal should beat every other healer on timing. |
| Reason | Regular healers tend to heal on your own turn, well after the enemy has struck. |
| Reason | Hers comes right after the team is hit, so while Empathy is not full and she is not killed in one blow, the team can ride out several heavy attacks. |

## Portrait

| Item | Gain ([春风满马](https://www.bilibili.com/video/BV1RD421u7c3/)) | Conditions |
| --- | --- | --- |
| Portrait 1 | worth considering if you want to push her Portraits | — |
| Portrait 3 | worth considering if you want to push her Portraits | — |
| Portrait 5 | worth considering if you want to push her Portraits | — |

|  | 春风满马 |
| --- | --- |
| Tip | She is already strong at Portrait 0, and more Portraits are not needed. |

## Psychubes

|  | [春风满马](https://www.bilibili.com/video/BV1RD421u7c3/) |
| --- | --- |
| Tip | Her exclusive Psychube The Fighter's Best Wishes is the only choice. |
| Tip | Without the resources to build it, drop the passive and use Her Second Life or Beyond Wonderland. |
| Tip | Or accept lower base stats with A Free Heart at full Amplification, Silent Gaze or Laughter and Laughter. |
| Reason | All of these are only lesser stand-ins for her exclusive. |
| Reason | Its 2,800 base HP ties Her Second Life for the highest of any Psychube. |
| Reason | Its 16% HP stat is shared only by Beyond Wonderland; they are the only two 6-star Psychubes that raise HP. |
| Reason | Her HP tends to collapse, and the exclusive's first passive answers this by cutting the damage she takes. |
| Reason | The exclusive's second passive, a Genesis DMG boost, adds to her damage most directly. |

## Resonance

|  | [春风满马](https://www.bilibili.com/video/BV1RD421u7c3/) |
| --- | --- |
| Reason | Her Max HP sets how much Empathy she can hold, and her whole kit turns on Empathy. |
| Tip | HP is the backbone of her Resonance, as much as possible, with the finer direction set by the content. |
| Tip | For a finisher role, use the first set, with HP first and damage second. |
| Tip | For staying on the field and supporting the team, use the second set, HP first and survival second, at the cost of less damage than the first. |

## Teams

|  | [春风满马](https://www.bilibili.com/video/BV1RD421u7c3/) |
| --- | --- |
| Tip | Whether she joins as healer or as sub damage dealer and support, she is versatile and fits most teammates. |
| Tip | In four-arcanist teams one more ally takes hits, so pair her with a healer or with a survival support such as 6 or Ezra. |

### Three-arcanist team with Lucy

|  | 春风满马 |
| --- | --- |
| Members | [Lucy](/arcanists/lucy/) + [Kakania](/arcanists/kakania/) + [Semmelweis](/arcanists/semmelweis/) or [Isolde](/arcanists/isolde/) or [Getian](/arcanists/getian/) |
| Note | Lucy deals the damage, Kakania heals and raises ATK, and Semmelweis adds DMG bonus and early damage. |
| Reason | Lucy favours AoE, but in most stages the Ultimate of Kakania already finishes a chosen enemy, so its recorded follow-up seldom matters. |
| Reason | The relatively weak AoE of Kakania is made up for by Lucy's strong clearing of groups. |
| Reason | Her Solace ATK buff carries Lucy, whose base ATK is low, through the early turns. |
| Reason | Semmelweis gives Lucy a DMG bonus and shares the damage load early on. |
| Tip | Semmelweis can be swapped for Isolde or for Getian at Portrait 2. |
| Reason | A faster start and the Empathy Kakania gains from her make Semmelweis the better pick over those two. |

### Spathodea Burn team

|  | 春风满马 |
| --- | --- |
| Members | [Isolde](/arcanists/isolde/) + [Kakania](/arcanists/kakania/) + [Spathodea](/arcanists/spathodea/) |
| Note | Isolde buffs Spathodea, Kakania heals and raises ATK, and Spathodea deals the damage. |
| Reason | It hits single targets harder than the Lucy team, so it suits lone bosses with a lot of HP. |
| Reason | The two make a strong Burn pair: Isolde warms up sooner and hits harder thanks to Spathodea's Burn, while Spathodea, whose single actions pay off big, gets the most from Isolde's stack-consuming buffs. |
| Reason | In the place Tooth Fairy holds in the usual line-up, she gives up little in damage buffs and avoids diluting or overwriting Isolde's buffs and debuffs. |
| Reason | Kakania and Isolde do well enough together supporting another damage dealer. |

### Three-arcanist HP-burning team

|  | 春风满马 |
| --- | --- |
| Members | [Semmelweis](/arcanists/semmelweis/) + [Kakania](/arcanists/kakania/) + [Eternity](/arcanists/eternity/) |
| Note | All three lose HP through their skills: Semmelweis deals damage and buffs, Kakania heals and raises ATK, and Eternity is the main damage dealer. |
| Reason | With her the team reaches a normal level of strength. |
| Reason | She fixes the irreversible loss of Semmelweis's HP that kept the team to short fights, giving it staying power. |
| Reason | All three burn HP through their skills, stacking a high-multiplier Truth Revealed for Semmelweis to deal damage with. |
| Reason | She keeps the team alive by healing the moment it takes damage. |
| Reason | Eternity reaches a passable main damage dealer level on the DMG buff of Semmelweis and the ATK buff of Kakania. |
| Reason | The three take turns dealing damage, and the team plays very smoothly. |

### Windsong team

|  | 春风满马 |
| --- | --- |
| Members | [Vila](/arcanists/vila/) + [Kakania](/arcanists/kakania/) + [Windsong](/arcanists/windsong/) |
| Note | Vila buffs and heals, Kakania raises ATK as sub damage dealer and support, and Windsong is the main damage dealer. |
| Reason | Vila gives Windsong high Critical Rate and Critical DMG, and through Song of Passion extra multipliers on her incantations. |
| Reason | Vila's automatic heals trigger the Insight 3 of Kakania for AoE Genesis DMG. |
| Tip | Cast her Ultimate, then Windsong's Ultimate to unleash a burst of high-damage incantations. |

| Arcanist | Psychube (春风满马) | Note |
| --- | --- | --- |
| Windsong | Blasphemer of Night or For Rehabilitation or Long Night Talk | No teammate supplies the bonus she lacks, so a Psychube has to make up for it. |

### Marcus team

|  | 春风满马 |
| --- | --- |
| Members | [Marcus](/arcanists/marcus/) + [Kakania](/arcanists/kakania/) + [Vila](/arcanists/vila/) |
| Note | Marcus is the main damage dealer, Kakania raises ATK and shares damage, and Vila buffs and heals. |
| Reason | The Afflatus of Vila and Kakania meets the condition for Marcus to gain Perusal. |
| Reason | Marcus relies on the Eureka and Moxie from Vila's Song of Inspiration to reach higher-rank incantations and to avoid wasted Moxie. |
| Reason | Neither of her functions clashes with Vila: her ATK buff stacks apart from the critical and damage buffs, and her damage sharing lightens Vila's healing load. |
| Reason | What the team gives up against the usual line-up with 6 is a way to rank up Marcus's cards, so she cannot help trigger Perusal or the extra multiplier of Song of Passion. |
| Reason | It does better in stages that demand certain Afflatus, but all one can say is that the idea can be tried. |

### Repeated-healing team

|  | 春风满马 |
| --- | --- |
| Members | [Vila](/arcanists/vila/) + [Kakania](/arcanists/kakania/) + [Tooth Fairy](/arcanists/tooth-fairy/) |
| Note | Vila heals often, Kakania turns each heal into Insight 3 damage, and Tooth Fairy heals often as well. |
| Reason | The automatic heals of Tooth Fairy and Vila serve this well. |
| Reason | Because the three cover each other and keep HP high, an attacking enemy often takes the automatic Genesis DMG of Kakania before the team suffers at all. |
| Tip | Anyone who owns all three should try this team. |

| Arcanist | Psychube (春风满马) | Note |
| --- | --- | --- |
| Vila | Dawn Is Coming | If well built, so that all her incantations trigger the Insight 3 of Kakania. |
| Tooth Fairy | That Inquisitive Dear | If well built, so that all her incantations trigger the Insight 3 of Kakania. |

### Four-arcanist team with Lucy

|  | 春风满马 |
| --- | --- |
| Members | [Lucy](/arcanists/lucy/) + [Kakania](/arcanists/kakania/) + [Semmelweis](/arcanists/semmelweis/) + [6](/arcanists/6/) or [Ezra](/arcanists/ezra/) |
| Note | Lucy deals the damage, Kakania heals and raises ATK, Semmelweis adds DMG bonus, and 6 adds survival and DMG buffs. |
| Reason | 6 brings several DMG buffs that do not overwrite those of Semmelweis or Kakania, and keeps the team alive as well. |
| Tip | When survival is hard, swap 6 for Ezra. |

### Four-arcanist HP-burning team

|  | 春风满马 |
| --- | --- |
| Members | [Eternity](/arcanists/eternity/) + [Kakania](/arcanists/kakania/) + [Semmelweis](/arcanists/semmelweis/) + [Tooth Fairy](/arcanists/tooth-fairy/) or [Ezra](/arcanists/ezra/) |
| Note | Eternity deals the damage in place of Lucy, Kakania heals and raises ATK, Semmelweis adds DMG bonus, and Tooth Fairy keeps the team alive. |
| Reason | It is an option for players fond of Eternity or HP-burning play, though naturally weaker than the Lucy team. |
| Tip | When survival pressure is low, swap Tooth Fairy for Ezra. |
| Reason | With Ezra, every member burns HP, so all four get the full DMG bonus of Blood Domain. |

## Card play

|  | [春风满马](https://www.bilibili.com/video/BV1RD421u7c3/) |
| --- | --- |
| Tip | Cast Association on herself mainly as an emergency heal when her HP is in danger. |
| Tip | Play Association at rank 1 on allies to buff them as soon as you draw it. |
| Tip | Keep an Association that ranked up on its own unplayed for healing herself. |
