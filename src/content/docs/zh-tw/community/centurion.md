---
title: "百夫長攻略"
description: "百夫長的強度與玩法，由春風滿馬在 1.3 版評測。"
aliases:
  - "Centurion guide"
  - "ケントゥリオン攻略"
  - "센츄리온 공략"
  - "百夫长攻略"
appliesTo: "1.3 版，國服；春風滿馬的 1 份攻略（Bilibili，2023-09-18 發布，2026-12-02 讀取）"
lastVerified: 2026-12-02
caveat: "每項數字與評價都是創作者在該列條件下、於其所玩版本與伺服器的看法。"
sources:
  - title: "【重返未来1999】不留大招？百夫长0塑造全面评测丨共鸣 技能 组合搭配 操作教学（Bilibili，春風滿馬，2023-09-18）"
    url: https://www.bilibili.com/video/BV1P94y1s7w7/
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

|  | [春風滿馬](https://www.bilibili.com/video/BV1P94y1s7w7/) |
| --- | --- |
| 技巧 | 百夫長定位為主輸出。 |
| 理由 | 她是相當兇猛的輸出角色，機制與數值自開服起就屬於頂尖之列。 |
| 技巧 | 不論新手老手，有她就能直接培養，輸出上的回報相當可觀。 |

## 咒語與洞悉

|  | [春風滿馬](https://www.bilibili.com/video/BV1P94y1s7w7/) |
| --- | --- |
| 理由 | 她真正強的地方集中在洞悉 1 與洞悉 2。 |
| 理由 | 對追求極限輸出的角色而言，練度遠勝敵人時洞悉 3 的回血用處不大，而且和洞悉 1 有些衝突。 |
| 理由 | 洞悉 1 每點激情加 6% 傷害，滿激情時帳面上多 30%，也是不少人遲遲不放至終的儀式的一個理由。 |
| 技巧 | 洞悉 3 可以晚點再升：先練到洞悉 2 50 級、共鳴升到 10 級，再突破洞悉 3。 |
| 技巧 | 無論早晚，都該毫不猶豫升到洞悉 3 60 級：對主輸出來說，看重的是突破帶來的屬性，而非被動效果。 |
| 理由 | 遇到會扣激情的敵人或關卡環境，洞悉 3 能給她不少生存力，只是適用的場合很少。 |
| 理由 | 留著至終的儀式的另一個理由，是全勝將軍的倍率隨激情上升：滿激情時 1 階 220%、2 階 330%、3 階 550%，還沒算進洞悉 1 的增傷。 |
| 理由 | 激情加成再疊上洞悉 1，正是她單發傷害爆表的根源。 |
| 理由 | 戶外明星是群攻，倍率不高，在循環裡負責替她攢激情。 |
| 理由 | 她的至終的儀式是全體攻擊，倍率偏低，因為群體虛弱分走了一部分倍率。 |

## 心相

|  | [春風滿馬](https://www.bilibili.com/video/BV1P94y1s7w7/) |
| --- | --- |
| 技巧 | 常規情況下最適合她的心相是跳房子遊戲，列為首選。 |
| 技巧 | 備選是必要的記錄，有一定續航，能應付多種場景。 |
| 技巧 | 不推薦她帶掌聲如雷鳴。 |
| 理由 | 她三張牌中僅一張觸發得了它，手上也未必總有單體牌，限制太大。 |
| 理由 | 看她的戰鬥場景就知道它的長處：面對成群敵人時能疊起被動，敵人少時也穩定提供術法威力。 |
| 技巧 | 即使和鬃毛沙礫同隊，她仍以跳房子遊戲為最佳。 |

## 共鳴

|  | [春風滿馬](https://www.bilibili.com/video/BV1P94y1s7w7/) |
| --- | --- |
| 技巧 | 共鳴採用 9 級或 10 級的暴擊向擺法。 |

## 配隊

### 原始獸系國家隊

|  | [春風滿馬](https://www.bilibili.com/video/BV1P94y1s7w7/) |
| --- | --- |
| 成員 | [百夫長](/zh-tw/arcanists/centurion/) + [坦南特](/zh-tw/arcanists/tennant/)或[泥鯭的士](/zh-tw/arcanists/an-an-lee/)或[十四行詩](/zh-tw/arcanists/sonetto/) + [兔毛手袋](/zh-tw/arcanists/medicine-pocket/) |
| 備註 | 百夫長輸出、坦南特輔助、兔毛手袋治療。 |
| 理由 | 坦南特能大幅降低敵方防禦，明顯拉高全隊輸出，她的強力護盾本身也能減傷。 |
| 理由 | 兔毛手袋的治療會給堅固，配上百夫長至終的儀式施加的虛弱，這隊相當耐打。 |
| 技巧 | 坦南特可換成泥鯭的士、十四行詩等其他輔助；輸出、輔助、治療這類組合，常見的替換都可以。 |

### 加入鬃毛沙礫的獸系國家隊

|  | 春風滿馬 |
| --- | --- |
| 成員 | [百夫長](/zh-tw/arcanists/centurion/) + [鬃毛沙礫](/zh-tw/arcanists/shamane/) + [牙仙](/zh-tw/arcanists/tooth-fairy/)或[兔毛手袋](/zh-tw/arcanists/medicine-pocket/) |
| 備註 | 百夫長輸出、鬃毛沙礫輔助，治療位由牙仙擔任。 |
| 理由 | 換下兔毛手袋改帶牙仙，是因為她給隊伍的增幅實在太大。 |
| 理由 | 追求極致火力時這隊非常兇猛，但很吃牙仙的練度。 |
| 理由 | 牙仙練度不夠時，容易被屬性克制她的敵人打倒。 |
| 技巧 | 治療位不打算投入太多時，這裡用洞悉 2 50 級的兔毛手袋也完全可行。 |
| 理由 | 只是她的易傷增益技能會和鬃毛沙礫衝突，她也就只能專心做治療與保護。 |
| 技巧 | 生存壓力大時，可用兔毛手袋取代牙仙。 |

## 出牌

|  | [春風滿馬](https://www.bilibili.com/video/BV1P94y1s7w7/) |
| --- | --- |
| 技巧 | 開局拿到兩張戶外明星時，靠移動合成後打出（2 階額外 +1 激情），再配一張全勝將軍，第二回合就能放至終的儀式。 |
| 理由 | 激情在她行動前先結算，洞悉 1 的增傷依當下持有的激情計算。 |
| 理由 | 大家常猶豫的是：施放會讓激情歸零，留著又白白佔掉一張牌的位置。 |
| 理由 | 至終的儀式一好就放，絕不吃虧。 |
| 技巧 | 不必刻意留至終的儀式，敵人多時尤其如此；這是在深眠域多次實戰、場上最多三名敵人的條件下得出的。 |
| 技巧 | 戶外明星的牌最好別主動去合。 |
| 技巧 | 場上有三名敵人時，可考慮自己合出 2 階戶外明星，加快拿到至終的儀式。 |
| 技巧 | 激情低時多用戶外明星，激情高時多用全勝將軍。 |
