---
title: "波澤蒂攻略"
description: "波澤蒂的強度與玩法，由問就是操作解決、雪霽霽_在 4.2 版評測。"
aliases:
  - "Bozzetto guide"
  - "ポツェッティ攻略"
  - "보제토 공략"
  - "波泽蒂攻略"
appliesTo: "4.2 版，國服；問就是操作解決、雪霽霽_的 2 份攻略（Bilibili，2026-12-10 至 2026-12-11 發布，2026-12-22、2026-12-23 讀取）"
lastVerified: 2026-12-23
caveat: "每項數字與評價都是創作者在該列條件下、於其所玩版本與伺服器的看法。"
sources:
  - title: "【重返未来1999】波泽蒂角色测评解析（Bilibili，問就是操作解決，2026-12-11）"
    url: https://www.bilibili.com/video/BV1wfCWzAEDp/
  - title: "【1999新五星】没诺蒂卡值得练吗？强度怎么样？波泽蒂机制讲解+配队解析（Bilibili，雪霽霽_，2026-12-10）"
    url: https://www.bilibili.com/video/BV1sZCjzSEvr/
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

|  | [問就是操作解決](https://www.bilibili.com/video/BV1wfCWzAEDp/) |
| --- | --- |
| 技巧 | 考慮到她整體的塑造增幅，創作者認為強度約為 0 塑造諾諦卡的 90%。 |
| 技巧 | 創作者在回覆中說明條件：滿塑造的她約有 0 塑造諾諦卡 80%～90% 的強度，屬於比較標準的五星輸出角色。 |

|  | [雪霽霽_](https://www.bilibili.com/video/BV1sZCjzSEvr/) |
| --- | --- |
| 理由 | 她是五星薪血輸出主 C，是諾諦卡的下位替代，做不到平替。 |
| 技巧 | 創作者不推薦為了她補薪血隊，但推薦在已有薪血隊的前提下培養她。 |
| 理由 | 她是岩屬性，在焦點閃回的岩屬性剋制關內打群體表現很不錯，所以免費角色在隊友齊的情況下一定建議培養。 |
| 理由 | 她作為薪血 C，燒血能力需要隊友補足；以五星定位而非六星的標準來看，有這麼多自拐與循環手段，已是很不錯的設計。 |
| 技巧 | 作為五星角色可以當作過渡，拿這個陣容打某些關卡完全沒有問題。 |

## 心相

|  | [問就是操作解決](https://www.bilibili.com/video/BV1wfCWzAEDp/) |
| --- | --- |
| 技巧 | 可以用瑪麗安娜的歸鄉哀悼詞，或諾諦卡的心音墓誌銘。 |

|  | [雪霽霽_](https://www.bilibili.com/video/BV1sZCjzSEvr/) |
| --- | --- |
| 技巧 | 心相直接選諾諦卡的專屬心音墓誌銘即可。 |

## 共鳴

|  | [問就是操作解決](https://www.bilibili.com/video/BV1wfCWzAEDp/) |
| --- | --- |
| 技巧 | 共鳴調頻推薦恍然驚詫。 |

|  | [雪霽霽_](https://www.bilibili.com/video/BV1sZCjzSEvr/) |
| --- | --- |
| 技巧 | 共鳴走生命路線，調頻選恍然驚詫。 |

## 配隊

### 薪血隊

|  | [問就是操作解決](https://www.bilibili.com/video/BV1wfCWzAEDp/) |
| --- | --- |
| 成員 | 波澤蒂 + [塞梅爾維斯](/zh-tw/arcanists/semmelweis/) + 愛絲琳 + [野樹莓](/zh-tw/arcanists/rubuska/) |

### 薪血隊

|  | [雪霽霽_](https://www.bilibili.com/video/BV1sZCjzSEvr/) |
| --- | --- |
| 成員 | 波澤蒂 + [瑪麗安娜](/zh-tw/arcanists/sentinel/)或[塞梅爾維斯](/zh-tw/arcanists/semmelweis/) + 愛絲琳 + [野樹莓](/zh-tw/arcanists/rubuska/) |
| 備註 | 沒有諾諦卡時；野樹莓為狂想。 |
| 理由 | 她的機制提供大量暴擊，所以機制上更利好瑪麗安娜；但陣容同時缺少諾諦卡與塞梅爾維斯時，缺乏群體燒血手段，疊薪血的效率非常低。 |
| 技巧 | 瑪麗安娜適合短線：只能循環兩個儀式時就打兩輪大招，每輪大招傷害盡量高。 |
| 技巧 | 長線戰鬥上塞梅爾維斯，保證群體燒血與群體受創減免，讓波澤蒂每輪穩定 3 回合開一次儀式；一個求上限，一個追穩定。 |
| 技巧 | 瑪麗安娜一定要放在波澤蒂的右側，給她掛上子彈。 |
| 技巧 | 3 回合開一次大，在短線戰鬥內還算穩定，但相對有點吃敵人的攻擊；長線戰鬥確實不如上塞梅爾維斯穩定。 |

| 角色 | 心相（雪霽霽_） |
| --- | --- |
| 波澤蒂 | 心音墓誌銘 |

## 出牌

|  | [問就是操作解決](https://www.bilibili.com/video/BV1wfCWzAEDp/) |
| --- | --- |
| 技巧 | 她的出牌很簡單：盡量多出增益牌，最多可以疊 3 層。 |
| 技巧 | 如果野樹莓開了狂想，也可以出她的攻擊牌。 |
| 技巧 | 塞梅爾維斯的大招還沒升出來時，可以考慮刷新手牌，盡量刷出扣血的牌。 |
| 技巧 | 野樹莓的大招可以直接開，反正狂想後它的持續時間延長了。 |

|  | [雪霽霽_](https://www.bilibili.com/video/BV1sZCjzSEvr/) |
| --- | --- |
| 技巧 | 上瑪麗安娜後整體出牌較緊張：傳統薪血隊開了增益該打就打，這套陣容則要靠手牌讓全隊耗血；上塞梅爾維斯就不用那麼在意，她開大就讓全隊燒血。 |
| 技巧 | 這個陣容缺乏集體燒血手段，所以野樹莓的一技能權重很高：全隊燒血比只燒自己的血好很多。 |
| 技巧 | 愛絲琳前幾回合盡量多開增益牌，以達到她的上限。 |
| 技巧 | 她自己的增益牌最多疊 3 層、持續 3 回合，每次獲得都會刷新時間，提升很多還帶一次額外攻擊，所以基本上每回合有增益牌就放。 |
| 技巧 | 剩下的牌盡量出能燒血的卡，比如掛好子彈後，野樹莓的攻擊卡權重就非常高；這個陣容裡全隊燒血才是最大的關鍵。 |
