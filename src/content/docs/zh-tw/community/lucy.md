---
title: "露西攻略"
description: "露西的強度與玩法，由暴雨科算日记在 4.1 版評測。"
aliases:
  - "Lucy guide"
  - "ルーシー攻略"
  - "루시 공략"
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

## 定位與評價

|  | [暴雨科算日记](https://www.bilibili.com/video/BV16tWi6AEB3/) |
| --- | --- |
| 理由 | 她的電能隊手動、自動強度都高，但手動的高收益伴隨高門檻。 |
| 技巧 | 搭配小瑞安儂與烏爾里希的隊伍，自動強度就夠高；覺得手動太複雜，直接開自動也可以。 |

## 咒語與洞悉

|  | [暴雨科算日记](https://www.bilibili.com/video/BV16tWi6AEB3/) |
| --- | --- |
| 理由 | 她每釋放一次昇華咒語就注入 10 點電能；一次大招、它觸發的追擊加兩張小技能共釋放四次，也就是 40 點。 |
| 技巧 | 昇華順序：電荷制導、質量加速、動能守恆。 |

## 塑造

|  | [暴雨科算日记](https://www.bilibili.com/video/BV16tWi6AEB3/) |
| --- | --- |
| 理由 | 一回合三個大招齊放、注入 125 點電能的出牌，適合 2 塑露西配 1 塑啞謎；0～1 塑露西配 0 塑啞謎時，大招增益只有 2 回合，會漏掉三級電場的最後一回合。 |

## 配隊

|  | [暴雨科算日记](https://www.bilibili.com/video/BV16tWi6AEB3/) |
| --- | --- |
| 技巧 | 沒有啞謎的話，創作者一般不建議組這些電能隊。 |

### 搭配小瑞安儂的電能隊

|  | 暴雨科算日记 |
| --- | --- |
| 成員 | [露西](/zh-tw/arcanists/lucy/) + [烏爾里希](/zh-tw/arcanists/ulrich/) + [啞謎](/zh-tw/arcanists/enigma/) + [小瑞安儂](/zh-tw/arcanists/rhiannon/) |
| 備註 | 露西、烏爾里希為狂想；啞謎站 1 號位，小瑞安儂站 4 號位。 |
| 理由 | 小瑞安儂第一回合趁傷害還低先打攻擊牌，第二回合起加攻就能疊滿。 |
| 技巧 | 0 塑啞謎每兩回合開一次大；1 塑每三回合一次、只在一級電場開，空出不少牌權。 |
| 技巧 | 有觀眾以 3 塑露西提問，創作者選 0 塑小瑞安儂，而不是 1 塑卡戎。 |

| 角色 | 心相（暴雨科算日记） | 備註 |
| --- | --- | --- |
| 露西 | 思維一激靈或行進的步音 | 長線用思維一激靈，短線用行進的步音。 |
| 烏爾里希 | 秒針棲息地或向種子呢喃 | 輸出用秒針棲息地，輔助用向種子呢喃。 |
| 啞謎 | 第三次信任或解答的邊界 | 生存壓力大時改帶解答的邊界站 4 號位。 |
| 小瑞安儂 | 昨日雨聲輕 | — |

### 搭配卡戎的電能隊

|  | 暴雨科算日记 |
| --- | --- |
| 成員 | [啞謎](/zh-tw/arcanists/enigma/) + [卡戎](/zh-tw/arcanists/charon/) + [露西](/zh-tw/arcanists/lucy/) + [烏爾里希](/zh-tw/arcanists/ulrich/) |
| 備註 | 站位依此順序，1 至 4 號位；露西、烏爾里希為狂想。 |
| 技巧 | 這隊較好上手：一回合只需注入 90 點電能，啞謎與露西各兩回合一大。 |

| 角色 | 心相（暴雨科算日记） | 備註 |
| --- | --- | --- |
| 啞謎 | 第三次信任或解答的邊界 | 生存壓力大時改帶解答的邊界站 4 號位。 |
| 卡戎 | 向種子呢喃 | 站在啞謎身後。 |
| 露西 | 漫長悄悄話 | — |
| 烏爾里希 | 秒針棲息地 | — |

## 出牌

|  | [暴雨科算日记](https://www.bilibili.com/video/BV16tWi6AEB3/) |
| --- | --- |
| 技巧 | 目標是在湧動電場lv1的回合用 4 個行動點注滿 120 點電能：她用兩個，烏爾里希一個，剩下一個隨機應變。 |
| 技巧 | 必定達標的出牌可到 125 點：啞謎、烏爾里希、露西三個大招加一張露西小技能，手牌留兩張烏爾里希的吟誦牌。 |
| 技巧 | 留存密文的手法：三級電場第二回合讓她早點出牌，趕在啞謎追擊之前；到一級電場再用電荷制導把 5 層密文注入，別太早也別太晚，以免超過 10 層上限。 |
| 技巧 | 沒有啞謎大招時，先判斷能否追擊第二次：啞謎與烏爾里希都已有 5 層密文，或循環鏈層數加這個一級電場回合的出牌數達到 10，就可以。 |
| 技巧 | 若追不出第二次，就在烏爾里希開大前先出一張吟誦牌，手上仍留兩張，再加上露西留存的 5 層密文，剛好 120 點。 |
| 技巧 | 露西與烏爾里希的電能隊都推薦用未盡的調律。 |
| 技巧 | 開局：第一回合出昇華的電荷制導，第二回合移動合牌湊滿 5 點激情，第三回合開大。 |
| 技巧 | 兩次大招之間穿插四次小技能；一級電場期間別出太多她的牌，沒什麼傷害。 |
