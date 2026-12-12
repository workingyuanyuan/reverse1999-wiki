---
title: "Resonance"
description: "Reverse: 1999 Resonance opens at Insight I and goes to level 15 for 5- and 6-star arcanists, 10 for the rest."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Resonance levels 11 to 15 exist for 5- and 6-star arcanists only and need Insight III; 2-, 3- and 4-star arcanists stop at level 10."
lastVerified: 2026-11-23
aliases:
  - "共鳴"
  - "共鸣"
  - "공명"
  - "Resonance Patterns"
  - "共鳴調頻"
  - "共鸣调频"
  - "共鳴の変調"
  - "공명 변조"
  - "Reasoning"
  - "覺察"
  - "觉察"
  - "察知"
  - "감지"
sources:
  - title: "re1999-data, mainland client 113.0.1422: character_talent.json, talent_mould.json, talent_style.json, talent_style_cost.json, talent_cube_attr.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data-global, global client 111.0.1077: talent_style.json and the names of materials and patterns"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/7308a19ec644c60fd539034c9815cfaa23237dda/data/json/talent_style.json
  - title: "BWIKI, 十四行诗, revision 26647 (Resonance and pattern materials)"
    url: https://wiki.biligame.com/reverse1999/%E5%8D%81%E5%9B%9B%E8%A1%8C%E8%AF%97?oldid=26647
  - title: "re1999-data, mainland client 113.0.1422: HeroMo.lua (how an Idea's values apply; getHeroType, the Insight rank that changes the type)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/model/HeroMo.lua
  - title: "re1999-data, mainland client 113.0.1422: CharacterTalentChessView.lua (how they are shown)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/view/CharacterTalentChessView.lua
  - title: "re1999-data, mainland client 113.0.1422: CharacterEnum.lua (heroType 6 shows Reasoning)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/defines/CharacterEnum.lua
  - title: "春风满马's comment under 【重返未来1999】灵光专用？爱兹拉0塑造全面评测丨机制详解 技能解析 循环建议 (Bilibili, 2023-12-22)"
    url: https://www.bilibili.com/video/BV1qb4y1V7Uh/#reply199696020720
  - title: "【重返未来1999】超强点杀！北方哨歌0塑造全面评测丨机制详解 技能解析 出牌思路 心相＆共鸣 (Bilibili, 春风满马, 2024-04-25)"
    url: https://www.bilibili.com/video/BV1qm411y73g/
  - title: "风焰的手提箱：三周年版伤害/治疗/护盾/壁障计算公式 (NGA, 欧米嘉·风焰, 2026-05-26)"
    url: https://bbs.nga.cn/read.php?tid=46855976
---
## How Resonance works

Resonance raises an arcanist's stats with Ideas: pieces of several shapes placed on a grid. Each level enlarges the grid, adds Ideas or raises their level, and raises the main Idea, the piece in the shape of the arcanist's own set. For [Aleph](/arcanists/aleph/), [Alexios](/arcanists/alexios/), [Enigma](/arcanists/enigma/), [Ezio Auditore](/arcanists/ezio-auditore/), [Ezra](/arcanists/ezra/), [Kassandra](/arcanists/kassandra/), [Mr. Duncan](/arcanists/mr-duncan/) and [Nautika](/arcanists/nautika/), the game shows the same system as Reasoning, with Reasoning Patterns; [Nautika](/arcanists/nautika/) shows Resonance again from Insight II.

| Field | Value |
| --- | --- |
| Resonance Patterns | from Resonance level 10 |
| Main Idea, max level | 10 (5 and 6 stars), 6 (2 to 4 stars) |

## Levels

| Resonance level | Insight needed | Grid | Main Idea level |
| --- | --- | --- | --- |
| 1 | Insight I | 4 × 4 | 1 |
| 2 | Insight I | 4 × 4 | 2 |
| 3 | Insight I | 5 × 4 | 2 |
| 4 | Insight I | 5 × 4 | 3 |
| 5 | Insight I | 5 × 5 | 3 |
| 6 | Insight II | 5 × 5 | 4 |
| 7 | Insight II | 6 × 5 | 4 |
| 8 | Insight II | 6 × 5 | 5 |
| 9 | Insight II | 6 × 6 | 5 |
| 10 | Insight II | 7 × 7 | 6 |
| 11 | Insight III | 7 × 7 | 7 |
| 12 | Insight III | 7 × 7 | 7 |
| 13 | Insight III | 7 × 7 | 8 |
| 14 | Insight III | 7 × 7 | 9 |
| 15 | Insight III | 7 × 7 | 10 |

## Materials

Totals over every level. Each level also takes general materials that differ by arcanist.

| Material | Levels | 6 stars | 5 stars | 4 stars | 2 and 3 stars |
| --- | --- | --- | --- | --- | --- |
| Moment of Dissonance | 2 to 4 | 15 | 12 | 9 | 6 |
| Brief Cacophony | 5 to 9 | 30 | 24 | 19 | 14 |
| one of Sinuous Howl, Interlaced Shudder, Hypocritical Murmur or Hoarse Echo, by arcanist | 10 to 15 | 6 | 6 | 1 | 1 |
| Sonorous Knell | 10 to 15 | 38 | 30 | 3 | 2 |
| Sharpodonty | 6 and 11 | 150,000 | 125,000 | 20,000 | 10,000 |

## Resonance Patterns

Patterns open at Resonance level 10. Each arcanist has one of four sets, told apart by the shape of their main Idea; every set has the default pattern Placidity and five more. A pattern changes the stats of the main Idea, and changing pattern keeps the Idea level. Compared with Placidity:

| Set | Pattern | Raises | Lowers |
| --- | --- | --- | --- |
| Z-shaped | Elucidation | DMG Bonus, Ultimate Might | HP, Reality DEF, Mental DEF, Critical Resist Rate, DMG Taken Reduction |
| Z-shaped | Genuinity | DMG Bonus, Incantation Might | HP, Reality DEF, Mental DEF, Critical Resist Rate, DMG Taken Reduction |
| Z-shaped | Mercy | DMG Taken Reduction, DMG Heal | ATK, Critical DMG, DMG Bonus |
| Z-shaped | Equanimity | HP, Reality DEF, Mental DEF, DMG Bonus | ATK, Critical Resist Rate, DMG Taken Reduction |
| Z-shaped | Equibalance | HP, ATK, Reality DEF, Mental DEF, DMG Bonus, DMG Taken Reduction | Critical Resist Rate |
| Cross-shaped | Elucidation | ATK, Critical Rate, Ultimate Might | HP, Critical Resist Rate |
| Cross-shaped | Genuinity | ATK, Critical Rate, Incantation Might | HP, Critical Resist Rate |
| Cross-shaped | Stupefaction | HP, ATK, Critical Rate | Reality DEF, Mental DEF, Critical DMG |
| Cross-shaped | Aspirational | ATK, Critical Rate, Critical DMG | HP, Critical Resist Rate |
| Cross-shaped | Hyperphrenia | HP, ATK, Reality DEF, Mental DEF, Critical Rate, Critical DMG | Critical Resist Rate |
| T-shaped | Elucidation | Ultimate Might, Penetration Rate | Reality DEF, Mental DEF, Critical Resist Rate, Critical DEF |
| T-shaped | Genuinity | Penetration Rate, Incantation Might | Reality DEF, Mental DEF, Critical Resist Rate, Critical DEF |
| T-shaped | Hyper | ATK | Reality DEF, Mental DEF, Critical Resist Rate, Critical DEF |
| T-shaped | Inspire | DMG Bonus | Reality DEF, Mental DEF, Critical Resist Rate, Critical DEF |
| T-shaped | Delirament | HP, ATK, Reality DEF, Mental DEF, DMG Bonus | Critical Resist Rate, Critical DMG, Critical DEF |
| U-shaped | Hyper | ATK | Reality DEF, Critical Rate, Critical Resist Rate, DMG Bonus, DMG Taken Reduction |
| U-shaped | Overindulgence | HP | Reality DEF, Critical Rate, Critical Resist Rate, DMG Bonus, DMG Taken Reduction |
| U-shaped | Quiescence | Reality DEF | Mental DEF, Critical Rate, Critical Resist Rate, DMG Bonus, DMG Taken Reduction |
| U-shaped | Prudentiality | Mental DEF | Reality DEF, Critical Rate, Critical Resist Rate, DMG Bonus, DMG Taken Reduction |
| U-shaped | Equanimity | HP, ATK, Reality DEF, Mental DEF, DMG Taken Reduction | Critical Rate, DMG Bonus |

For 2-, 3- and 4-star arcanists the same, except: Delirament does not lower Critical DMG.

Each pattern other than Placidity costs Sharpodonty and materials that differ by arcanist:

| Rarity | Each pattern | All five |
| --- | --- | --- |
| 6 stars | 120,000 Sharpodonty | 600,000 Sharpodonty |
| 5 stars | 100,000 Sharpodonty | 500,000 Sharpodonty |
| 4 stars | 50,000 Sharpodonty | 250,000 Sharpodonty |
| 2 and 3 stars | 20,000 Sharpodonty | 100,000 Sharpodonty |

## Main Idea stats

At the main Idea's top level, level 10 for 5- and 6-star arcanists and level 6 for 2- to 4-star ones. HP, ATK, Reality DEF and Mental DEF are percentages of the arcanist's own stats, which the game shows as whole numbers; the other stats add percentage points.

| Set | Pattern | Level 10 (5 and 6 stars) | Level 6 (2 to 4 stars) |
| --- | --- | --- | --- |
| Z-shaped | Placidity | HP 28%, ATK 23%, Reality DEF 28%, Mental DEF 28%, Critical Resist Rate 10%, Critical DMG 18%, DMG Bonus 4%, DMG Taken Reduction 8% | HP 14.6%, ATK 12%, Reality DEF 14.6%, Mental DEF 14.6%, Critical Resist Rate 10%, Critical DMG 6%, DMG Bonus 2%, DMG Taken Reduction 5% |
| Z-shaped | Elucidation | HP 19%, ATK 23%, Reality DEF 19%, Mental DEF 19%, Critical DMG 18%, DMG Bonus 12%, Ultimate Might 20% | HP 9.9%, ATK 12%, Reality DEF 9.9%, Mental DEF 9.9%, Critical DMG 6%, DMG Bonus 6%, Ultimate Might 10% |
| Z-shaped | Genuinity | HP 19%, ATK 23%, Reality DEF 19%, Mental DEF 19%, Critical DMG 18%, DMG Bonus 12%, Incantation Might 16% | HP 9.9%, ATK 12%, Reality DEF 9.9%, Mental DEF 9.9%, Critical DMG 6%, DMG Bonus 6%, Incantation Might 8% |
| Z-shaped | Mercy | HP 28%, ATK 16%, Reality DEF 28%, Mental DEF 28%, Critical Resist Rate 10%, DMG Taken Reduction 16%, DMG Heal 10% | HP 14.6%, ATK 8.3%, Reality DEF 14.6%, Mental DEF 14.6%, Critical Resist Rate 10%, DMG Taken Reduction 8%, DMG Heal 5% |
| Z-shaped | Equanimity | HP 53%, Reality DEF 53%, Mental DEF 53%, Critical DMG 18%, DMG Bonus 14% | HP 27.6%, Reality DEF 27.6%, Mental DEF 27.6%, Critical DMG 6%, DMG Bonus 7% |
| Z-shaped | Equibalance | HP 35%, ATK 29%, Reality DEF 35%, Mental DEF 35%, Critical DMG 18%, DMG Bonus 8%, DMG Taken Reduction 10% | HP 18.2%, ATK 15.1%, Reality DEF 18.2%, Mental DEF 18.2%, Critical DMG 6%, DMG Bonus 4%, DMG Taken Reduction 7% |
| Cross-shaped | Placidity | HP 28%, ATK 23%, Reality DEF 28%, Mental DEF 28%, Critical Rate 8%, Critical Resist Rate 4%, Critical DMG 15%, DMG Taken Reduction 3% | HP 14.6%, ATK 12%, Reality DEF 14.6%, Mental DEF 14.6%, Critical Rate 5%, Critical Resist Rate 2%, Critical DMG 8% |
| Cross-shaped | Elucidation | ATK 28%, Reality DEF 28%, Mental DEF 28%, Critical Rate 16%, Critical DMG 15%, DMG Taken Reduction 3%, Ultimate Might 20% | ATK 14.6%, Reality DEF 14.6%, Mental DEF 14.6%, Critical Rate 12%, Critical DMG 8%, Ultimate Might 10% |
| Cross-shaped | Genuinity | ATK 28%, Reality DEF 28%, Mental DEF 28%, Critical Rate 16%, Critical DMG 15%, DMG Taken Reduction 3%, Incantation Might 16% | ATK 14.6%, Reality DEF 14.6%, Mental DEF 14.6%, Critical Rate 12%, Critical DMG 8%, Incantation Might 8% |
| Cross-shaped | Stupefaction | HP 46%, ATK 37%, Critical Rate 23%, Critical Resist Rate 4%, DMG Taken Reduction 3% | HP 23.9%, ATK 19.2%, Critical Rate 12%, Critical Resist Rate 2% |
| Cross-shaped | Aspirational | ATK 28%, Reality DEF 28%, Mental DEF 28%, Critical Rate 16%, Critical DMG 36%, DMG Taken Reduction 3% | ATK 14.6%, Reality DEF 14.6%, Mental DEF 14.6%, Critical Rate 12%, Critical DMG 18% |
| Cross-shaped | Hyperphrenia | HP 32%, ATK 28%, Reality DEF 37%, Mental DEF 37%, Critical Rate 10%, Critical DMG 20%, DMG Taken Reduction 3% | HP 16.6%, ATK 14.6%, Reality DEF 19.2%, Mental DEF 19.2%, Critical Rate 8%, Critical DMG 12% |
| T-shaped | Placidity | HP 28%, ATK 23%, Reality DEF 28%, Mental DEF 28%, Critical Resist Rate 4%, Critical DMG 6%, Critical DEF 5%, DMG Bonus 10% | HP 14.6%, ATK 12%, Reality DEF 14.6%, Mental DEF 14.6%, Critical Resist Rate 3%, Critical DEF 3%, DMG Bonus 6% |
| T-shaped | Elucidation | HP 28%, ATK 23%, Critical DMG 6%, DMG Bonus 10%, Ultimate Might 20%, Penetration Rate 12% | HP 14.6%, ATK 12%, DMG Bonus 6%, Ultimate Might 10%, Penetration Rate 6% |
| T-shaped | Genuinity | HP 28%, ATK 23%, Critical DMG 6%, DMG Bonus 10%, Penetration Rate 12%, Incantation Might 16% | HP 14.6%, ATK 12%, DMG Bonus 6%, Penetration Rate 6%, Incantation Might 8% |
| T-shaped | Hyper | HP 28%, ATK 42%, Critical DMG 6%, DMG Bonus 10% | HP 14.6%, ATK 21.8%, DMG Bonus 6% |
| T-shaped | Inspire | HP 28%, ATK 23%, Critical DMG 6%, DMG Bonus 32% | HP 14.6%, ATK 12%, DMG Bonus 16% |
| T-shaped | Delirament | HP 37%, ATK 29%, Reality DEF 35%, Mental DEF 35%, DMG Bonus 16% | HP 19.2%, ATK 15.1%, Reality DEF 18.2%, Mental DEF 18.2%, DMG Bonus 8% |
| U-shaped | Placidity | HP 25%, ATK 23%, Reality DEF 24%, Mental DEF 24%, Critical Rate 6%, Critical Resist Rate 16%, DMG Bonus 4%, DMG Taken Reduction 4% | HP 13%, ATK 12%, Reality DEF 12.5%, Mental DEF 12.5%, Critical Rate 3%, Critical Resist Rate 10%, DMG Bonus 2%, DMG Taken Reduction 2% |
| U-shaped | Hyper | HP 25%, ATK 42%, Reality DEF 20%, Mental DEF 24%, Critical Resist Rate 10% | HP 13%, ATK 21.8%, Reality DEF 10.4%, Mental DEF 12.5%, Critical Resist Rate 5% |
| U-shaped | Overindulgence | HP 56%, ATK 23%, Reality DEF 20%, Mental DEF 24%, Critical Resist Rate 10% | HP 29.1%, ATK 12%, Reality DEF 10.4%, Mental DEF 12.5%, Critical Resist Rate 5% |
| U-shaped | Quiescence | HP 25%, ATK 23%, Reality DEF 100%, Critical Resist Rate 10% | HP 13%, ATK 12%, Reality DEF 52%, Critical Resist Rate 5% |
| U-shaped | Prudentiality | HP 25%, ATK 23%, Mental DEF 100%, Critical Resist Rate 10% | HP 13%, ATK 12%, Mental DEF 52%, Critical Resist Rate 5% |
| U-shaped | Equanimity | HP 32%, ATK 32%, Reality DEF 31%, Mental DEF 31%, Critical Resist Rate 16%, DMG Taken Reduction 8% | HP 16.6%, ATK 16.6%, Reality DEF 16.1%, Mental DEF 16.1%, Critical Resist Rate 10%, DMG Taken Reduction 4% |

## Arcanists by set

| Set | Arcanists |
| --- | --- |
| Z-shaped | 6, A Knight, Anjo Nala, Argus, Avgust, Bette, Bkornblume, Brume, Buddy Fairchild, Bunny Bunny, Cheng Heguang, Click, Cornerstone, Desert Flannel, Diggers, Dikke, Door, Drake, Druvis III, Erick, Eternity, Hedone, Horropedia, Isolde, J, Jiu Niangzi, John Titor, Kaalaa Baunaa, Kanjira, Leilani, Marsha, Melania, Mesmer Jr., Moldir, Mondlicht, Ms. Moissan, Oliver Fog, Pickles, Semmelweis, Sentinel, Shamane, Sotheby, TTT, Voyager, Willow, Windsong, X |
| Cross-shaped | 37, Alexios, Beryl, Blonney, Centurion, Coppélia, Corvus, Eagle, Evelyn, Ezio Auditore, Ezra, Flutterpage, Glyndŵr, Hissabeth, Huntsworn Lilya, Igor, Kassandra, Liang Yue, Lilya, Lopera, Lorelei, Lorentz Butterfly, Lucy, Matilda, Mercuria, Mr. Duncan, Ms. Stranger, Nautika, ONiON, Ramona, Recoleta, Satsuki, Sweetheart, Tennant, The Twins, Tooth Fairy, Ulrich |
| T-shaped | Aleph, An-an Lee, APPLe, Barcarola, Charlie, Fatutu, Getian, Jessica, La Source, Lady by the Lake, Loggerhead, Marcus, Necrologist, Noire, NORA, Paper Heron, Pavia, Rabies, Reed, Regulus, Silverwing Eagle, Spathodea, Tuesday, Ulu, Зима |
| U-shaped | aliEn T, Baby Blue, Balloon Party, Barbara, Brimley, Charon, Cristallo, Darley Clatter, Enigma, Everecho, Kakania, Kiperina, Medicine Pocket, Ms. NewBabel, Ms. Radio, Name Day, Narcissus, Nick Bottom, Perchta, Pioneer, Poltergeist, Rhiannon, Rubuska, Sonetto, Sputnik, The Fool, Twins Sleep, Vila, White Rum, Yenisei |

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Resonance | 共鸣 | 共鳴 | 共鳴 | 공명 |
| Resonance Patterns | 共鸣调频 | 共鳴調頻 | 共鳴の変調 | 공명 변조 |
| Idea Level | 思绪等级 | 思緒等級 | 思念レベル | 생각 레벨 |
| Reasoning | 觉察 | 覺察 | 察知 | 감지 |
| Reasoning Patterns | 觉察调适 | 覺察調適 | 察知の調節 | 감지 적응 |
| Placidity | 平和 | 平和 | 平穏 | 평화 |
| Elucidation | 洞彻 | 洞徹 | 通暁 | 이해 |
| Genuinity | 赤诚 | 赤誠 | 誠実 | 정성 |
| Mercy | 怜悯 | 憐憫 | 慈悲 | 연민 |
| Equanimity | 安恬泰然 | 安恬泰然 | 泰然自若 | 편안과 태연 |
| Equibalance | 循序平衡 | 循序平衡 | 均衡調和 | 순환 균형 |
| Stupefaction | 恍然惊诧 | 恍然驚詫 | 奇想天外 | 불시의 의아함 |
| Aspirational | 希冀 | 希冀 | 希望 | 희망 |
| Hyperphrenia | 瞬息迷狂 | 瞬息迷狂 | 無我夢中 | 순식간의 광증 |
| Hyper | 亢奋 | 亢奮 | 亢奮 | 광분 |
| Inspire | 鼓舞 | 鼓舞 | 鼓舞 | 격려 |
| Delirament | 纵情狂想 | 縱情狂想 | 一意専心 | 제한 없는 상상 |
| Overindulgence | 餍足 | 饜足 | 満足 | 포식 |
| Quiescence | 沉静 | 沉靜 | 沈静 | 고요 |
| Prudentiality | 节制 | 節制 | 節制 | 절제 |

## Mechanics in detail

- In version 1.5, [Ezra](/arcanists/ezra/)'s Resonance is shown as Reasoning because he is human; this is not a bug.[^1]
- In version 1.8, no Resonance Idea carries Incantation Might.[^2]
- In version 3.7, the flat ATK of a main Idea is its percentage of the arcanist's panel ATK at the highest Insight and level, rounded down, whatever the arcanist's current level: with [Lilya](/arcanists/lilya/)'s ATK of 1,100 at Insight 3, level 60, a Resonance level 10 main Idea in Placidity at 12.0% always gives 132 ATK.[^3]

[^1]: [春风满马's comment under 【重返未来1999】灵光专用？爱兹拉0塑造全面评测丨机制详解 技能解析 循环建议 (Bilibili, 2023-12-22)](https://www.bilibili.com/video/BV1qb4y1V7Uh/#reply199696020720)
[^2]: [【重返未来1999】超强点杀！北方哨歌0塑造全面评测丨机制详解 技能解析 出牌思路 心相＆共鸣 (Bilibili, 春风满马, 2024-04-25)](https://www.bilibili.com/video/BV1qm411y73g/)
[^3]: [风焰的手提箱：三周年版伤害/治疗/护盾/壁障计算公式 (NGA, 欧米嘉·风焰, 2026-05-26)](https://bbs.nga.cn/read.php?tid=46855976)
