---
title: "Insight and levels"
description: "Reverse: 1999 Insight: 5- and 6-star arcanists reach level 60 at Insight III, 2- to 4-star ones level 50."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Insight resets the arcanist to level 1 with a higher cap; 2-, 3- and 4-star arcanists stop at Insight II, level 50."
lastVerified: 2026-11-23
aliases:
  - "洞悉與等級"
  - "洞悉与等级"
  - "洞察とレベル"
  - "통찰과 레벨"
  - "Insight materials"
  - "Level cap"
  - "Sharpodonty"
  - "利齒子兒"
  - "利齿子儿"
  - "咬噛銭貨"
  - "톱니 동전"
sources:
  - title: "re1999-data, mainland client 113.0.1422: character_rank.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json/character_rank.json
  - title: "re1999-data, mainland client 113.0.1422: character_cosume.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json/character_cosume.json
  - title: "re1999-data, mainland client 113.0.1422: HeroConfig.lua (cost of a level-up)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/HeroConfig.lua
  - title: "re1999-data, mainland client 113.0.1422: SkillConfig.lua (stats each Insight adds)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/SkillConfig.lua
  - title: "re1999-data-global, global client 111.0.1077: character_rank.json and the names of materials"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/7308a19ec644c60fd539034c9815cfaa23237dda/data/json/character_rank.json
  - title: "Reverse: 1999 Wiki (Fandom), Insight, revision 20796"
    url: https://reverse1999.fandom.com/wiki/Insight?oldid=20796
---
## How Insight works

Insight raises an arcanist's level cap once the arcanist reaches it. Each Insight costs Sharpodonty and materials that depend on the arcanist, and returns the arcanist to level 1 of the new cap.

## Level caps

| Rarity | Insight 0 | Insight I | Insight II | Insight III |
| --- | --- | --- | --- | --- |
| 6 stars | level 30 | level 40 | level 50 | level 60 |
| 5 stars | level 30 | level 40 | level 50 | level 60 |
| 4 stars | level 30 | level 40 | level 50 | — |
| 2 and 3 stars | level 30 | level 40 | level 50 | — |

## Cost of each Insight

| Rarity | Insight I | Insight II | Insight III |
| --- | --- | --- | --- |
| 6 stars | 18,000 Sharpodonty | 40,000 Sharpodonty | 200,000 Sharpodonty |
| 5 stars | 12,000 Sharpodonty | 30,000 Sharpodonty | 120,000 Sharpodonty |
| 4 stars | 8,000 Sharpodonty | 25,000 Sharpodonty | — |
| 2 and 3 stars | 5,000 Sharpodonty | 20,000 Sharpodonty | — |

Insight III also takes a Tome of the arcanist's Afflatus and higher-rarity materials.

## Level-up cost

Raising an arcanist from level 1 to the cap of each Insight stage costs, in Dust / Sharpodonty:

| Rarity | Insight 0 | Insight I | Insight II | Insight III | All stages |
| --- | --- | --- | --- | --- | --- |
| 6 stars | 27,700 / 15,080 | 100,200 / 53,100 | 406,700 / 137,200 | 810,880 / 400,600 | 1,345,480 / 605,980 |
| 5 stars | 27,700 / 15,080 | 100,200 / 53,100 | 406,700 / 137,200 | 810,880 / 400,600 | 1,345,480 / 605,980 |
| 4 stars | 20,680 / 11,200 | 75,040 / 39,720 | 305,020 / 102,780 | — | 400,740 / 153,700 |
| 2 and 3 stars | 16,620 / 8,930 | 60,120 / 31,860 | 244,020 / 82,320 | — | 320,760 / 123,110 |

Level 1 of each stage comes with the Insight itself and costs no Dust or Sharpodonty.

## What each Insight unlocks

| Insight | Unlocks |
| --- | --- |
| Insight I | level cap 40; base stats +13.4% of their level 1 values; the first Inheritance passive |
| Insight II | level cap 50; base stats +13.4% of their level 1 values; the second Inheritance passive; for 4-star and higher arcanists, a garment (all but Sonetto) |
| Insight III | level cap 60; base stats +13.4% of their level 1 values; the third Inheritance passive (5 and 6 stars only); opens Euphoria for arcanists that have it |

Euphoria opens at Insight III level 30 for a 6-star arcanist and at Insight III level 1 for a 5-star.

## Portrait

A duplicate of an arcanist raises its Portrait by one level, up to Portrait 5; each level changes one skill.
