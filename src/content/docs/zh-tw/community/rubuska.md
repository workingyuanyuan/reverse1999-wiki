---
title: "野樹莓攻略"
description: "野樹莓的強度與玩法，由春風滿馬、雪霽霽_、麒麟Kt、問就是操作解決在 4.2 版評測。"
aliases:
  - "Rubuska guide"
  - "ルブシカ攻略"
  - "루부스카 공략"
  - "野树莓攻略"
appliesTo: "4.2 版，國服；春風滿馬、雪霽霽_、麒麟Kt、問就是操作解決的 4 份攻略（Bilibili、YouTube，2026-12-10 至 2026-12-11 發布，2026-12-21、2026-12-22、2026-12-25、2026-12-26 讀取）"
lastVerified: 2026-12-26
caveat: "每項數字與評價都是創作者在該列條件下、於其所玩版本與伺服器的看法。"
sources:
  - title: "【重返未來1999】這是狂想？明明是重做！野樹莓&伽菈波那「狂想」增幅解析！角色簡評 增幅效果 開啓建議 心相共鳴（YouTube，春風滿馬，2026-12-13）"
    url: https://www.youtube.com/watch?v=afrg5-vvA-U
  - title: "【重返未来1999】这是狂想？明明是重做！野树莓&伽菈波那「狂想」增幅解析！角色简评 增幅效果 开启建议 心相共鸣（Bilibili，春風滿馬，2026-12-11）"
    url: https://www.bilibili.com/video/BV1EuC4zPEkp/
  - title: "【1999】狂想改命成功！野树莓最新测评（雪霁献唱版）（Bilibili，雪霽霽_，2026-12-10）"
    url: https://www.bilibili.com/video/BV1GHCLzxEPx/
  - title: "【1999角色解析】爱丝琳+狂想野树莓薪血队测评 I 配队/出牌轴/共鸣心相/技能详解/实战解析（Bilibili，麒麟Kt，2026-12-10）"
    url: https://www.bilibili.com/video/BV1CwC6zLEQD/
  - title: "【重返未来1999】野树莓狂想增幅篇（Bilibili，問就是操作解決，2026-12-10）"
    url: https://www.bilibili.com/video/BV1vfCLzcEEq/
  - title: "re1999-data-global，國際版用戶端 112.0.1112：key_binding.json（預設按鍵）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/json/key_binding.json
  - title: "re1999-data-global，國際版用戶端 112.0.1112：fight_technique.json（戰鬥技巧教學）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/json/fight_technique.json
  - title: "re1999-data-global，國際版用戶端 112.0.1112：FightViewHandCard.lua（手牌、按鍵與回合開始）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/view/FightViewHandCard.lua
  - title: "re1999-data-global，國際版用戶端 112.0.1112：FightOperationDataMgr.lua（行動結束的條件、敵人鎖定）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/model/data/FightOperationDataMgr.lua
---

## 預設按鍵

| 動作 | 滑鼠或觸控 | 鍵盤（PC） |
| --- | --- | --- |
| 施放咒語或至終的儀式 | 點擊該張牌 | 1 至 9，由手牌最左邊數起 |
| 移動一張牌、融合兩張牌 | 拖動該張牌 | 無 |
| 鎖定敵人作為目標 | 點擊該敵人 | Q：往左。E：往右 |
| 撤銷本回合所有行動 | 點擊行動區 | R |

- 同一種咒語、同一階次的兩張牌相鄰時，會融合成高一階的一張。
- 施放一張牌與移動一張牌各消耗 1 個行動點，最後一個行動點用掉後回合自動開始（[操作方法](/zh-tw/systems/controls/)）。

## 定位與評價

|  | [春風滿馬](https://www.youtube.com/watch?v=afrg5-vvA-U) |
| --- | --- |
| 理由 | 她的狂想提高了增益數值與至終的儀式的覆蓋率，也補上了原本缺的功能：解控、免控、全隊激情存儲，以及薪血隊友的至終的儀式不再佔手牌上限。 |
| 技巧 | 要玩薪血隊，就強烈推薦開啟她的狂想。 |
| 理由 | 狂想後，她對單體的增益合計：60% 創傷加成、約 5,100 生命值、約 27% 術法／儀式威力、約 27% 暴擊創傷。 |
| 技巧 | 以 4.2 版來說，狂想後的她是薪血隊的最優生存位，在薪血隊外也相當可靠：保人、激情回轉與屬性增益幾乎不依賴薪血隊友，激情存儲也和佩施塔一樣沒有條件。 |

|  | [雪霽霽_](https://www.bilibili.com/video/BV1GHCLzxEPx/) |
| --- | --- |
| 理由 | 狂想的增幅程度非常高，但其實只是把她提升到一位新薪血奶媽應有的強度，因為之前的她太弱，要機制沒機制、要數值沒數值。 |
| 技巧 | 創作者的結論是：狂想後她對薪血隊內的傷害提升總量大約在 40% 到 50% 之間，比之前可謂相當不小。 |

|  | [麒麟Kt](https://www.bilibili.com/video/BV1CwC6zLEQD/) |
| --- | --- |
| 理由 | 狂想 3 級起，她在場時全隊每回合共有 4 次免控，每名隊友最多可多儲存 3 點激情，薪血角色的大招也不佔手牌上限，她只少了佩施塔那樣的 30% 減傷；創作者認為合理，畢竟薪血隊挨打也能攢薪血。 |

## 咒語與洞悉

|  | [春風滿馬](https://www.youtube.com/watch?v=afrg5-vvA-U) |
| --- | --- |
| 理由 | 狂想後，她的閃念 3 讓隊伍每回合最多免疫 4 次控制，只要她在場就有，沒有其他前提。 |
| 理由 | 狂想後，她的二技能也多了解控，薪血隊碰到需要解控的環境時，不必再被迫請圖圖石子當外援。 |
| 理由 | 原本只能替自己存 3 點溢出激情的被動，狂想後變成替所有隊友各存 3 點激情。 |
| 理由 | 她的閃念 3 讓我方全體薪血角色的至終的儀式不再佔手牌上限，告別了大招反覆卡手牌的痛苦。 |
| 理由 | 狂想後，她的一技能從燒自己的血改為燒全隊的血，原本牌效尷尬的小牌變成一張能收 4 點薪血的正常手牌，在薪血隊裡牌效甚至排得上前列。 |
| 理由 | 狂想後，她的影子行頭改為每 200 點提供儀式威力（原本 300 點），還多給等量的術法威力，0 塑造時儀式威力從約 15% 提高到約 25%，另有等量術法威力。 |
| 理由 | 狂想後，她開大給予影子盛宴時，每 4,000 生命上限追加 12% 創傷加成，最多 60%；只要 20,000 生命上限就能給滿，即使沒有薪血隊友加血量上限也很容易達成。 |

|  | [雪霽霽_](https://www.bilibili.com/video/BV1GHCLzxEPx/) |
| --- | --- |
| 理由 | 關鍵點是體系內儀式不再佔用手牌上限：原本手裡的增益卡開不出來，諾諦卡的反擊卡也開不了，非常難受。 |
| 理由 | 狂想後，激情存儲改為我方全體生效，一方面提升泛用性，另一方面讓循環過快的角色（例如瑪麗安娜、塞梅爾維斯）的儀式可以隨便開。 |

|  | [麒麟Kt](https://www.bilibili.com/video/BV1CwC6zLEQD/) |
| --- | --- |
| 理由 | 她大招的 60% 創傷加成只給單一目標，不是全隊。 |

## 塑造

|  | [雪霽霽_](https://www.bilibili.com/video/BV1GHCLzxEPx/) |
| --- | --- |
| 技巧 | 狂想直接送了一塑的部分效果，但一塑除了前兩行字，後面仍能正常提升傷害；兩者疊加後持續三回合。 |

## 心相

|  | [問就是操作解決](https://www.bilibili.com/video/BV1vfCLzcEEq/) |
| --- | --- |
| 技巧 | 被問到心相帶什麼，創作者回答她自己的專屬心相流浪即興曲。 |

## 共鳴

|  | [雪霽霽_](https://www.bilibili.com/video/BV1GHCLzxEPx/) |
| --- | --- |
| 技巧 | 非常建議提升她的共鳴並調頻饜足：她所有機制都與生命值掛鉤，狂想更依最大生命提升創傷加成，而共鳴管不著別人，只能提升她自己的生命。 |

|  | [麒麟Kt](https://www.bilibili.com/video/BV1CwC6zLEQD/) |
| --- | --- |
| 技巧 | 在薪血隊裡，她的共鳴順位第二，僅次於諾諦卡。 |
| 技巧 | 創作者為她列的共鳴調頻是饜足。 |

## 狂想

|  | [麒麟Kt](https://www.bilibili.com/video/BV1CwC6zLEQD/) |
| --- | --- |
| 理由 | 她的狂想約值 2,465 點生命（1,040 基礎生命加 18%），比共鳴 10 升到 15 的 2,289 還多；她進場時自身的生命上限又會提高影子行頭的上限。 |
| 理由 | 狂想 1 級起，每 200 點影子行頭提供 1% 暴擊創傷、術法威力與儀式威力；滿塑造時每 100 點就有。 |
| 理由 | 狂想 4 級時，大招增益多持續 1 回合（0 塑造共 2 回合），並給目標最高 60% 創傷加成，開大時她有 2 萬生命上限就能吃滿。 |

|  | [問就是操作解決](https://www.bilibili.com/video/BV1vfCLzcEEq/) |
| --- | --- |
| 技巧 | 創作者建議薪血隊玩家直接開她的狂想；非薪血隊玩家可以看重她的保人能力，當通用生存位使用；除此之外不推薦開。 |
| 理由 | 創作者估計她的狂想綜合提升約 40% 到 50%，僅供參考。 |

## 配隊

### 薪血隊

|  | [麒麟Kt](https://www.bilibili.com/video/BV1CwC6zLEQD/) |
| --- | --- |
| 成員 | [諾諦卡](/zh-tw/arcanists/nautika/) + 愛絲琳 + [野樹莓](/zh-tw/arcanists/rubuska/) + [塞梅爾維斯](/zh-tw/arcanists/semmelweis/)或[小瑞安儂](/zh-tw/arcanists/rhiannon/) |
| 備註 | 諾諦卡、愛絲琳、野樹莓是固定的三人；小瑞安儂僅限高塑造且有剋制時。 |

| 角色 | 心相（麒麟Kt） | 備註 |
| --- | --- | --- |
| 野樹莓 | 流浪即興曲 | 專屬心相。 |

## 出牌

|  | [春風滿馬](https://www.youtube.com/watch?v=afrg5-vvA-U) |
| --- | --- |
| 技巧 | 狂想後，她的大招增益從 1 回合延長為 2 回合；1 塑造時可達 3 回合，省下的行動點可以換成更多薪血點數。 |

|  | [雪霽霽_](https://www.bilibili.com/video/BV1GHCLzxEPx/) |
| --- | --- |
| 技巧 | 狂想後，一技能和諾諦卡一樣能燒全隊的血，她的是讓己方全體失去 10% 當前生命；缺循環時直接放一技能，收益最大。 |

|  | [麒麟Kt](https://www.bilibili.com/video/BV1CwC6zLEQD/) |
| --- | --- |
| 技巧 | 狂想 2 級起，她的攻擊牌會燒全隊 10% 當前生命，能出但不必優先：諾諦卡的一階獻身於裂隙與塞梅爾維斯的大招都是當前生命的 20%，前者每人最多失去諾諦卡生命上限的 20%。 |
