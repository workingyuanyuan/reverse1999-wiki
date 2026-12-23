---
title: "操作方法"
description: "《重返未來：1999》的操作：點擊咒語牌施放，拖動來移動或融合；PC 上數字鍵 1 至 9 施放手牌。"
appliesTo: "重返未來：1999，國際版用戶端 112.0.1112 與中國大陸版用戶端 113.0.1455；按鍵為 PC 用戶端"
caveat: "最後一個行動點用掉時回合會自動開始，之後無法撤銷；沒有結束回合的按鍵。按鍵是 PC 用戶端的預設按鍵，大部分可以由玩家更改。"
lastVerified: 2026-12-23
aliases:
  - "Controls"
  - "조작법"
  - "Keybinds"
  - "Hotkeys"
  - "按鍵"
  - "快速鍵"
  - "按键"
  - "快捷键"
  - "キー設定"
  - "단축키"
  - "End turn"
sources:
  - title: "re1999-data-global，國際版用戶端 112.0.1112：key_binding.json（預設按鍵）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/json/key_binding.json
  - title: "re1999-data，中國大陸版用戶端 113.0.1455：key_binding.json（預設按鍵）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/4ebd80c77aa9a039c66af13dfede16aba3404620/data/json/key_binding.json
  - title: "re1999-data-global，國際版用戶端 112.0.1112：key_block.json（不能設定的按鍵）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/json/key_block.json
  - title: "re1999-data-global，國際版用戶端 112.0.1112：fight_technique.json（戰鬥技巧教學）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/json/fight_technique.json
  - title: "re1999-data-global，國際版用戶端 112.0.1112：guide_step.json（新手教學步驟）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/json/guide_step.json
  - title: "re1999-data-global，國際版用戶端 112.0.1112：loading_text.json（作戰手冊提示）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/json/loading_text.json
  - title: "re1999-data-global，國際版用戶端 112.0.1112：open.json（各功能的解鎖關卡）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/json/open.json
  - title: "re1999-data-global，國際版用戶端 112.0.1112：language_prefab.json（畫面上的文字）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/json/language_prefab.json
  - title: "re1999-data-global，國際版用戶端 112.0.1112：FightViewHandCard.lua（手牌、按鍵與回合開始）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/view/FightViewHandCard.lua
  - title: "re1999-data-global，國際版用戶端 112.0.1112：FightViewHandCardItem.lua（咒語牌的點擊、拖動與長按）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/view/FightViewHandCardItem.lua
  - title: "re1999-data-global，國際版用戶端 112.0.1112：FightViewPlayCardItem.lua（撤銷行動）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/view/FightViewPlayCardItem.lua
  - title: "re1999-data-global，國際版用戶端 112.0.1112：FightSkillSelectView.lua（鎖定敵人）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/view/FightSkillSelectView.lua
  - title: "re1999-data-global，國際版用戶端 112.0.1112：FightViewClothSkill.lua（律的調校）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/view/FightViewClothSkill.lua
  - title: "re1999-data-global，國際版用戶端 112.0.1112：FightQuitTipView.lua（暫停選單）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/view/FightQuitTipView.lua
  - title: "re1999-data-global，國際版用戶端 112.0.1112：FightAutoBtnView.lua（自動戰鬥）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/view/FightAutoBtnView.lua
  - title: "re1999-data-global，國際版用戶端 112.0.1112：FightModel.lua（戰鬥倍速）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/model/FightModel.lua
  - title: "re1999-data-global，國際版用戶端 112.0.1112：FightOperationDataMgr.lua（行動結束的條件、敵人鎖定）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/model/data/FightOperationDataMgr.lua
  - title: "re1999-data-global，國際版用戶端 112.0.1112：FightOperationItemData.lua（咒語牌的目標）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/model/data/FightOperationItemData.lua
  - title: "re1999-data-global，國際版用戶端 112.0.1112：FightCardDataHelper.lua（行動點消耗與融合條件）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/model/datahelper/FightCardDataHelper.lua
  - title: "re1999-data-global，國際版用戶端 112.0.1112：FightEntityMO.lua（每次行動的激情）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/model/mo/FightEntityMO.lua
  - title: "re1999-data-global，國際版用戶端 112.0.1112：StoryDialogAdapter.lua（劇情中的按鍵）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/pcInput/activityAdapter/StoryDialogAdapter.lua
  - title: "re1999-data-global，國際版用戶端 112.0.1112：KeyMapAlertView.lua（更改按鍵）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/settings/view/KeyMapAlertView.lua
  - title: "【重返未来1999】放弃燃烧？可燃点0塑造全面评测丨机制详解 技能解析 循环建议（Bilibili，春風滿馬，2023-11-30）"
    url: https://www.bilibili.com/video/BV1pb4y1M7Mp/
---
## 戰鬥按鍵

| 動作 | 滑鼠或觸控 | 鍵盤（PC） |
| --- | --- | --- |
| 施放咒語或至終的儀式 | 點擊該張牌 | 1 至 9：該張牌在手牌中從左數起的位置 |
| 選中一張牌並查看詳情 | 長按該張牌；國際版也可按滑鼠右鍵 | A：往左一張。D：往右一張 |
| 施放選中的牌 | 點擊該張牌 | 空白鍵 |
| 移動一張牌、融合兩張牌 | 把牌拖動到新位置 | 無 |
| 撤銷本回合所有行動 | 點擊行動區 | R |
| 鎖定敵人作為目標 | 點擊該敵人 | Q：左側的下一名敵人。E：右側的下一名敵人 |
| 查看敵人詳情 | 長按該敵人；國際版也可按滑鼠右鍵 | Tab（敵我情報） |
| 打開或關閉律的調校 | 點擊它的圖示 | 左 Ctrl |
| 律的調校打開後，使用 1、2 技能 | 點擊該技能 | W、S |
| 開啟或關閉自動戰鬥 | 點擊它的按鈕 | F2 |
| 戰鬥倍速 | 點擊它的按鈕 | F1 |
| 打開暫停選單（繼續戰鬥、重新開始、退出戰鬥、教學指引） | 點擊它的按鈕 | G（提示介面）或 Esc |
| 在確認視窗中確認或取消 | 點擊按鈕 | Enter、Esc |

- 數字代表位置，不代表某一張牌：有牌離開手牌後，其餘的牌會從左重新數起。
- 沒有選中任何牌時，A 從手牌最左邊開始選，D 從最右邊開始選。
- 回合結算時、自動戰鬥時與行為復現時，咒語牌的按鍵沒有作用。有其他視窗打開或正在進行教學步驟時，所有戰鬥按鍵都沒有作用。
- 對單一隊友施放的咒語會打開隊友視窗：點擊要接受效果的角色。
- 律的調校消耗司辰的激情；隊伍施放、移動、融合咒語時以及每回合都會累積司辰的激情。本回合還沒有任何行動時才能使用；已經行動過就要先撤銷（R）。
- 暫停選單打開時，按 Enter 會直接退出戰鬥，不再詢問；按 Esc 會繼續戰鬥。

## 一個回合的步驟

1. 數行動區的空位：每個空位是本回合的 1 個行動點。
2. 鎖定一名敵人。靈感克制該敵人的牌會顯示「克制」標識。每張牌打向施放時鎖定的敵人，所以同一回合的牌可以打不同的敵人。鎖定會維持到該敵人倒下，或改點另一名敵人為止。
3. 施放、移動、融合咒語，直到空位填滿。只要還剩至少 1 個行動點，點擊行動區就會撤銷本回合的所有行動，不只是最後一個。
4. 最後一個行動點用掉後，或手牌中沒有能施放的牌時，回合自動開始。不想施放咒語時可以移動牌：移動會用掉行動點，並獲得激情。

## 各種行動的行動點與激情

| 行動 | 消耗行動點 | 該張牌所屬角色的激情 |
| --- | --- | --- |
| 施放咒語 | 1 | +1 |
| 施放至終的儀式 | 1 | 消耗激情 |
| 移動一張牌 | 1 | +1 |
| 兩張牌融合 | 0 | +1 |

部分角色的能力會改變這些數值；另有八名角色累積的是其他資源而不是激情（[戰鬥基礎](/zh-tw/systems/combat/)）。

## 融合咒語

- 同一名角色的同一種咒語、階次相同且彼此相鄰，兩張就會融合成高一階的一張，最高 3 階。
- 讓它們相鄰的做法有兩種：把一張拖到另一張旁邊，或施放夾在中間的那張牌。中間的牌離開後兩張會靠攏並融合，不再消耗行動點。
- 至終的儀式不能融合。

## 什麼時候能施放至終的儀式

- 角色的激情滿了以後，至終的儀式牌會在下一回合開始時加入手牌，施放方式與其他牌相同。
- 在施放之前激情被扣除，這張牌會從手牌消失。

## 自動戰鬥、行為復現與倍速

| 功能 | 使用方式 | 作用 | 解鎖關卡 |
| --- | --- | --- | --- |
| 自動戰鬥 | 戰鬥中按 F2 或它的按鈕；再按一次關閉 | 用掉本回合剩下的行動點，並接著打之後的回合。期間不能手動施放咒語。點擊敵人可指定目標，再點一次取消。部分關卡不能使用 | 1ST-11 |
| 行為復現 | 已通關關卡的編隊畫面上的按鈕 | 以上一次通關的陣容重複同樣的指示，兩者都不能更改。達成所有目標通關時會儲存記錄，劇情關卡的首次通關除外。調高倍率時，掉落與消耗的活性以相同倍數增加。部分關卡不能使用 | 1ST-11 |
| 戰鬥倍速 | 戰鬥中按 F1 或它的按鈕 | 在 X1 與 X2 之間切換；少數模式另有 X3 | 1ST-01 |

## 戰鬥以外的按鍵

| 畫面 | 按鍵 |
| --- | --- |
| 主介面 | F1：吼吼點唱機；F2：活動中心；反引號鍵：個人主頁；E：郵件；Q：任務；B：倉庫；R：銀行；Tab：設置中心；左 Ctrl：隱藏UI介面；I：活動入口；H：活動主頁；Enter：故事；W：不休荒原；C：角色；S：徵集 |
| 第三扇門 | W、A、S、D：移動；M：打開/關閉地圖；B：打開/關閉道具欄；1 至 9：第 1 至第 9 個道具；G：提示介面；Tab：往日隱跡 |
| 不休荒原 | G：提示介面；F1：收取利齒子兒；F2：收取微塵；F3：增加角色信任；左 Ctrl：隱藏UI介面；空白鍵：古廳定位；R：購入；Tab：佈局方案；C：放置角色；Enter：荒原編輯；W、A、S、D：移動鏡頭；Q：鏡頭順時針旋轉；E：鏡頭逆時針旋轉 |
| 劇情 | F1：自動播放；F2：跳過；1 至 3：選擇回答 |

## 更改按鍵

- 在 PC 用戶端的主介面按 Tab，打開第一個分頁「鍵位設置」。分頁裡的按鍵按畫面分組：主介面、第三扇門、戰鬥介面、不休荒原。
- 點擊一個按鍵，按下新的鍵並確認。同一畫面的另一個動作已經使用該鍵時，兩個動作的按鍵會互換。
- 所有畫面的 Esc，以及戰鬥與第三扇門中的 1 至 9，既不能更改，也不能指定給其他動作。劇情與確認視窗的按鍵同樣固定，不會出現在這個分頁裡。
- 同一分頁的「鍵位提示」開關會在畫面上顯示各個按鍵，預設為關閉。

## 玩家的出牌用語

| 寫法 | 意思 | 做法 |
| --- | --- | --- |
| 小技能、小牌 | 咒語，與至終的儀式相對 | 點擊該張牌 |
| 大招、開大 | 至終的儀式 | 牌進入手牌後點擊它 |
| 1 階、2 階、3 階 | 牌的階次 | 兩張 1 階融合成 2 階，兩張 2 階融合成 3 階 |
| 合牌、合成、升階 | 把兩張牌變成高一階的一張 | 把牌拖到相同的牌旁邊，或施放夾在中間的牌 |
| 攢牌、扣 | 把牌留到之後的回合 | 把行動點用在其他牌上 |
| 過牌 | 替新的牌騰出位置 | 施放或融合手牌 |
| 牌權 | 隊伍一回合能用的行動點 | 數行動區的空位 |
| 21112、21212 | 同一名角色兩種咒語的施放順序；對[可燃點](/zh-tw/arcanists/spathodea/)來說，1 是小拳擊手，2 是「可燃點」，最後一個數字之後接至終的儀式[^1] | 從第一個數字到最後一個依次施放，需要幾個回合就用幾個回合 |

[^1]: [【重返未来1999】放弃燃烧？可燃点0塑造全面评测丨机制详解 技能解析 循环建议（Bilibili，春風滿馬，2023-11-30）](https://www.bilibili.com/video/BV1pb4y1M7Mp/)
