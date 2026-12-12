---
title: "紅斗篷"
description: "紅斗篷是 4 星岩靈感神秘學家，能同時對 2 名敵人造成現實創傷並裝填銀光子彈。"
appliesTo: "重返未來：1999，國際版用戶端 111.0.1077（3.9 版）與中國大陸版用戶端 113.0.1422（4.1 版）"
caveat: "一發銀彈只對生命高於 50% 的目標追加傷害，一場揮舞只對生命低於 50% 的目標追加傷害；塑造會將這兩個門檻分別調整為 40% 與 60%。"
lastVerified: 2026-11-22
aliases:
  - "Mondlicht"
  - "红斗篷"
  - "モントリヒト"
  - "빨간 망토"
art:
  - title: "Reverse: 1999 Wiki (Fandom)，File:Mondlicht.png"
    url: https://reverse1999.fandom.com/wiki/File:Mondlicht.png
  - title: "圖片檔，2023-11-04 上傳"
    url: https://static.wikia.nocookie.net/reverse1999/images/3/3b/Mondlicht.png/revision/latest?cb=20231104185712
sources:
  - title: "re1999-data-global，國際版用戶端 111.0.1077：角色與技能資料表"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
  - title: "re1999-data-global，國際版用戶端 111.0.1077：英文文字"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/7308a19ec644c60fd539034c9815cfaa23237dda/data/configs/language/language_en.json
  - title: "re1999-data，中國大陸版用戶端 113.0.1422：character.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json/character.json
  - title: "re1999-data，中國大陸版用戶端 113.0.1422：character_level.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json/character_level.json
  - title: "re1999-data，中國大陸版用戶端 113.0.1422：character_rank.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json/character_rank.json
  - title: "re1999-data，中國大陸版用戶端 113.0.1422：SkillConfig.lua（各等級與洞悉的屬性）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/SkillConfig.lua
  - title: "re1999-data，中國大陸版用戶端 113.0.1422：HeroMo.lua（屬性畫面的基礎數值）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/model/HeroMo.lua
  - title: "Reverse: 1999 Wiki (Fandom)，Mondlicht，修訂版 88285"
    url: https://reverse1999.fandom.com/wiki/Mondlicht?oldid=88285
---

![紅斗篷全身立繪](/art/characters/mondlicht.webp)

| 項目 | 內容 |
| --- | --- |
| 稀有度 | 4 星 |
| 靈感 | 岩 |
| 創傷類型 | 現實 |
| 標籤 | 輸出、子彈 |
| 生日 | 1 月 1 日 |
| 共鳴調頻 | [Z 形組](/zh-tw/systems/resonance/)：洞徹、赤誠、憐憫、安恬泰然、循序平衡 |
| 遊戲內推薦的心相 | [大娛樂至上](/zh-tw/psychubes/luxurious-leisure/)、[必要的記錄](/zh-tw/psychubes/his-bounden-duty/) |
| 中國大陸版上線 | 2023-05-31 |
| 國際版上線 | 2023-10-26 |
| 衣著 | [銀槍管](/zh-tw/garments/events/) |
| 檔案 | [封面、單品、文化、衣著與語音](/zh-tw/arcanists/mondlicht/profile/) |

## 屬性

| 洞悉 | 等級 | 生命 | 攻擊 | 現實防禦 | 精神防禦 | 暴擊技巧 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,237 | 242 | 99 | 121 | 150 |
| 0 | 30 | 1,877 | 368 | 150 | 184 | 150 |
| 1 | 40 | 3,146 | 616 | 252 | 308 | 170 |
| 2 | 50 | 4,691 | 919 | 376 | 459 | 190 |

每次洞悉增加 1 級數值的 13.4%（無條件捨去），表中數值已計入。心相與共鳴在這些基礎數值之上另外加成。

## 咒語

### 一發銀彈

**1 階**：群體攻擊，對2名敵方造成120%現實創傷；若目標當前生命高於50%，則額外造成50%現實創傷

**2 階**：群體攻擊，對2名敵方造成180%現實創傷；若目標當前生命高於50%，則額外造成75%現實創傷

**3 階**：群體攻擊，對2名敵方造成300%現實創傷；若目標當前生命高於50%，則額外造成125%現實創傷

### 一場揮舞

**1 階**：群體攻擊，對2名敵方造成120%現實創傷；若目標當前生命低於50%，則額外造成50%現實創傷

**2 階**：群體攻擊，對2名敵方造成180%現實創傷；若目標當前生命低於50%，則額外造成75%現實創傷

**3 階**：群體攻擊，對2名敵方造成300%現實創傷；若目標當前生命低於50%，則額外造成125%現實創傷

## 至終的儀式：比大壞狼更可怕

單體攻擊，造成450%現實創傷；回復本次造成傷害\*50%生命

## 傳承

**洞悉 1・獵手本能**：進入戰鬥及之後的每3回合，裝備1顆【銀質子彈】

**洞悉 2・獵手本能Ⅱ**：進入戰鬥時，攻擊提升5%

| 洞悉 | 等級上限 | 材料 |
| --- | --- | --- |
| 1 | 40 | 利齒子兒 8,000；岩中典殘篇 ×4；苦鹽簇 ×3；幸運咒語 ×2 |
| 2 | 50 | 利齒子兒 25,000；岩中典孤卷 ×8；未知種根骨 ×2；齧咬盒 ×2 |

## 塑造

**塑造 1**：**比大壞狼更可怕**造成的現實創傷提升至500%

**塑造 2**：**一發銀彈**造成額外現實創傷的條件變為目標生命高於40%

**塑造 3**：**一場揮舞**造成額外現實創傷的條件變為目標生命低於60%

**塑造 4**：**比大壞狼更可怕**造成的現實創傷提升至550%

**塑造 5**：**比大壞狼更可怕**造成的現實創傷提升至600%

## 狀態

- **銀質子彈**：攻擊後，使主目標3回合內現實防禦-20%（生效後減少1層）

## 名稱

| 英文 | 簡體中文 | 繁體中文 | 日文 | 韓文 |
| --- | --- | --- | --- | --- |
| Mondlicht | 红斗篷 | 紅斗篷 | モントリヒト | 빨간 망토 |
