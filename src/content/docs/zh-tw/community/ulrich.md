---
title: "烏爾里希攻略"
description: "烏爾里希的強度與玩法，由暴雨科算日记在 4.1 版評測。"
aliases:
  - "Ulrich guide"
  - "ウルリッヒ攻略"
  - "울리히 공략"
  - "乌尔里希攻略"
appliesTo: "4.1 版，國服；暴雨科算日记的 1 份攻略（Bilibili，2026-11-13 發布，2026-12-25 讀取）"
lastVerified: 2026-12-25
caveat: "每項數字與評價都是創作者在該列條件下、於其所玩版本與伺服器的看法。"
sources:
  - title: "【出牌手法】4.1版本 露西/组长电能队 最新养成与出牌手法 配队/共鸣/心相/调频/站位（Bilibili，暴雨科算日记，2026-11-13）"
    url: https://www.bilibili.com/video/BV16tWi6AEB3/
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

## 咒語與洞悉

|  | [暴雨科算日记](https://www.bilibili.com/video/BV16tWi6AEB3/) |
| --- | --- |
| 理由 | 狂想 4 級的他有 50 點電能、手牌留兩張吟誦牌、結構分析與頻率分析都在時開大，只用一個行動點就注入 55 點電能：先 30，回合結束時 15，吟誦期間自動打出這兩張牌再 10。 |

## 配隊

|  | [暴雨科算日记](https://www.bilibili.com/video/BV16tWi6AEB3/) |
| --- | --- |
| 技巧 | 沒有啞謎的話，創作者一般不建議組他的電能隊。 |

### 主輸出電能隊

|  | 暴雨科算日记 |
| --- | --- |
| 成員 | [啞謎](/zh-tw/arcanists/enigma/) + [卡戎](/zh-tw/arcanists/charon/) + [烏爾里希](/zh-tw/arcanists/ulrich/) + [小瑞安儂](/zh-tw/arcanists/rhiannon/) |
| 備註 | 1 至 4 號位：啞謎、卡戎、狂想烏爾里希、小瑞安儂。 |
| 技巧 | 當主 C 時，他第三回合開大，之後兩回合內湊滿 5 點激情，後續只在一級電場開大。 |
| 技巧 | 這隊空餘牌權極多，創作者建議多用未盡的調律來印他的小技能。 |

| 角色 | 心相（暴雨科算日记） | 備註 |
| --- | --- | --- |
| 啞謎 | 第三次信任或解答的邊界 | 生存壓力大時改帶解答的邊界站 4 號位。 |
| 卡戎 | 向種子呢喃 | — |
| 烏爾里希 | 秒針棲息地 | — |
| 小瑞安儂 | 昨日雨聲輕 | — |

## 出牌

|  | [暴雨科算日记](https://www.bilibili.com/video/BV16tWi6AEB3/) |
| --- | --- |
| 理由 | 搭配 0 塑啞謎時，電能上限 50 讓他只剩 10 點可供放牌，手上留第三張吟誦牌也不會多注入電能；1 塑啞謎才行。 |
| 技巧 | 在有小瑞安儂的露西隊裡，第一回合出兩張吟誦牌，第三回合續上；之後大招只在一級電場開，每兩次大招之間穿插一張吟誦牌。 |
