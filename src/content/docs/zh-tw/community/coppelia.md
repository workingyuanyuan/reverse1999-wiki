---
title: "琺瑯眼攻略"
description: "琺瑯眼的強度與玩法，由春風滿馬在 3.7 版評測。"
aliases:
  - "Coppélia guide"
  - "コッペリア攻略"
  - "코펠리아 공략"
  - "珐琅眼攻略"
appliesTo: "3.7 版，國服；春風滿馬的 1 份攻略（Bilibili，2026-04-30 發布，2026-12-02 讀取）"
lastVerified: 2026-12-02
caveat: "每項數字與評價都是創作者在該列條件下、於其所玩版本與伺服器的看法。"
sources:
  - title: "【重返未来1999】全新术具体系怎么玩？ 珐琅眼0塑造评测丨术具机制解析 配队建议 心相选择 共鸣摆放（Bilibili，春風滿馬，2026-04-30）"
    url: https://www.bilibili.com/video/BV1yA9hBFEXp/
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

|  | [春風滿馬](https://www.bilibili.com/video/BV1yA9hBFEXp/) |
| --- | --- |
| 技巧 | 琺瑯眼是術具體系的輔助角色。 |
| 理由 | 不過她的理論上限頗高。 |
| 理由 | 術具玩法讓人重新嚐到新鮮感，可選的策略也更多。 |
| 理由 | 她機制不錯，可惜同體系隊友稀少；全隊能量想盤活，得等後續能共用能量或共享術具增益的隊友。 |

## 咒語與洞悉

|  | [春風滿馬](https://www.bilibili.com/video/BV1yA9hBFEXp/) |
| --- | --- |
| 理由 | 至終的儀式的回合就是她的爆發回合：放完自動轉入指法深造，術具耗能多了 4 級、術具調諧Ⅰ又減少耗能，起始倍率更高，還能多放幾次。 |

## 心相

|  | [春風滿馬](https://www.bilibili.com/video/BV1yA9hBFEXp/) |
| --- | --- |
| 技巧 | 她當主輸出時，首選專屬心相聖歌應緘默。 |
| 理由 | 它提供她需要的暴擊創傷與術具威力。 |
| 技巧 | 次選生者的苦旅；缺點是她每放一次至終的儀式，這件心相的創傷加成就得從頭疊起。 |
| 技巧 | 再退一步，就只能用單純加暴擊創傷的心相，例如秒針棲息地。 |
| 技巧 | 她當輔助時，還可以考慮惶然的貝殼或天地一悠遊。 |
| 理由 | 惶然的貝殼讓她和隊友各多約 10% 暴擊創傷；天地一悠遊則讓全隊創傷加成最多提高 12%。 |

## 共鳴

|  | [春風滿馬](https://www.bilibili.com/video/BV1yA9hBFEXp/) |
| --- | --- |
| 技巧 | 共鳴（10 至 15 級）以暴擊創傷為主，因為齊奏給的加成取決於她自己的暴擊創傷。 |
| 技巧 | 她強度有限，共鳴調頻開不開看個人喜好；要開就選希冀，再拉高暴擊創傷。 |

## 配隊

|  | [春風滿馬](https://www.bilibili.com/video/BV1yA9hBFEXp/) |
| --- | --- |
| 理由 | 術具體系不夠完整，純術具隊的表現遠不如主流隊伍。 |
| 理由 | 癥結在於術具角色彼此幫不上忙：琺瑯眼與星銻的能量、術具增益都不共用，出牌綁手綁腳，星銻也不帶別種增益，火力自然不夠。 |
| 理由 | 補上小瑞安儂也無濟於事：百靈百驗讓她能以術具隊員身分入隊，可是她不帶能量卡，術具轉不快，傷害依舊不高。 |
| 技巧 | 真心喜歡她、或想嘗鮮術具新玩法的玩家，可以讓她當主輸出，也可以讓她當輔助。 |

### 琺瑯眼主輸出隊

|  | 春風滿馬 |
| --- | --- |
| 成員 | [琺瑯眼](/zh-tw/arcanists/coppelia/) + [卡戎](/zh-tw/arcanists/charon/) + [烏爾里希](/zh-tw/arcanists/ulrich/) + [啞謎](/zh-tw/arcanists/enigma/) |
| 備註 | 琺瑯眼擔任主輸出，烏爾里希與卡戎維持增益，隊中三名電能角色撐起湧動電場的循環。 |
| 理由 | 這隊能給她大量儀式威力，外加一些術法威力。 |
| 理由 | 三名電能角色同隊，湧動電場 1、3、3 級的循環很好維持。 |
| 技巧 | 她的至終的儀式三回合一輪，剛好落在 3 級電場；在那之前能量卡先扣著，同調值靠不耗能量的增益咒語與每回合開頭的效果攢起來。 |
| 技巧 | 她的至終的儀式就緒那回合，盡量多打能量卡，一口氣爆發。 |
| 技巧 | 烏爾里希和卡戎要讓增益不斷檔；烏爾里希的至終的儀式可考慮在 1 級電場時放，以保住 1、3、3 的循環。 |
| 技巧 | 位置依序為烏爾里希、卡戎、琺瑯眼、啞謎（一至四號位）。 |

| 角色 | 心相（春風滿馬） |
| --- | --- |
| 烏爾里希 | 第三次信任 |

### 琺瑯眼輔助隊

|  | 春風滿馬 |
| --- | --- |
| 成員 | [梁月](/zh-tw/arcanists/liang-yue/)或[天使娜娜](/zh-tw/arcanists/anjo-nala/) + [紙信圈兒](/zh-tw/arcanists/flutterpage/) + [琺瑯眼](/zh-tw/arcanists/coppelia/) + [瑪爾紗](/zh-tw/arcanists/marsha/) |
| 備註 | 第一格放任一額外行動主輸出，例如梁月或天使娜娜；這隊看中的是琺瑯眼的齊奏，暴擊率與暴擊創傷都加得不少，疊上紙信圈兒的告別大地。 |
| 理由 | 推薦梁月和天使娜娜：兩人都是比較強力的額外行動主輸出，又和紙信圈兒綁得很緊。 |
| 理由 | 實戰手感普通：她大致只負責加雙暴，能量卡還可能塞住手牌。 |
| 技巧 | 用天使娜娜時，締約對象選紙信圈兒，不要選琺瑯眼。 |
| 理由 | 締約琺瑯眼，天使娜娜什麼也拿不到：琺瑯眼根本沒有激情，出能量卡時天使娜娜得不到激情，額外行動的追擊同樣不會發動。 |
| 理由 | 測試中天使娜娜的至終的儀式帶不出琺瑯眼的至終的儀式；締約紙信圈兒更能省下行動點。 |

## 出牌

|  | [春風滿馬](https://www.bilibili.com/video/BV1yA9hBFEXp/) |
| --- | --- |
| 技巧 | 無調性序列給的混沌交感能量可當任何一種能量用；手動調整術具順序（不耗行動點），讓當回合傷害較高的角色拿去用。 |
| 技巧 | 要放母音啟蒙的回合別打她的能量卡：這招不耗能量、放完當回合就停用，打出的能量會白白浪費。 |
