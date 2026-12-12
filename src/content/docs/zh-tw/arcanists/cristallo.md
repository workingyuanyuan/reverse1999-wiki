---
title: "鉛玻璃"
description: "鉛玻璃是 4 星岩靈感輔助角色，造成現實創傷，提高全隊防禦並降低敵人防禦。"
appliesTo: "重返未來：1999，國際版用戶端 111.0.1077（3.9 版）與中國大陸版用戶端 113.0.1422（4.1 版）"
caveat: "籠中鳥從 2 階起才降低現實防禦；在 1 階它只是單純的 200% 攻擊。"
lastVerified: 2026-11-22
aliases:
  - "Cristallo"
  - "铅玻璃"
  - "クリスタッロ"
  - "크리스탈로"
art:
  - title: "Reverse: 1999 Wiki (Fandom)，File:Cristallo.png"
    url: https://reverse1999.fandom.com/wiki/File:Cristallo.png
  - title: "圖片檔，2023-11-04 上傳"
    url: https://static.wikia.nocookie.net/reverse1999/images/8/8f/Cristallo.png/revision/latest?cb=20231104161833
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
  - title: "Reverse: 1999 Wiki (Fandom)，Cristallo，修訂版 89899"
    url: https://reverse1999.fandom.com/wiki/Cristallo?oldid=89899
---

![鉛玻璃全身立繪](/art/characters/cristallo.webp)

| 項目 | 內容 |
| --- | --- |
| 稀有度 | 4 星 |
| 靈感 | 岩 |
| 創傷類型 | 現實 |
| 標籤 | 輔助 |
| 生日 | 12 月 30 日 |
| 共鳴調頻 | [U 形組](/zh-tw/systems/resonance/)：亢奮、饜足、沉靜、節制、安恬泰然 |
| 遊戲內推薦的心相 | [漫長悄悄話](/zh-tw/psychubes/long-night-talk/)、[步此苦旅](/zh-tw/psychubes/take-the-hard-journey/)、[勇往直前](/zh-tw/psychubes/lets-set-sail/) |
| 中國大陸版上線 | 2023-05-31 |
| 國際版上線 | 2023-10-26 |
| 衣著 | [玻璃窗前的夢](/zh-tw/garments/events/) |
| 檔案 | [封面、單品、文化、衣著與語音](/zh-tw/arcanists/cristallo/profile/) |

## 屬性

| 洞悉 | 等級 | 生命 | 攻擊 | 現實防禦 | 精神防禦 | 暴擊技巧 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,662 | 231 | 77 | 77 | 150 |
| 0 | 30 | 2,523 | 351 | 117 | 117 | 150 |
| 1 | 40 | 4,229 | 588 | 196 | 196 | 170 |
| 2 | 50 | 6,305 | 876 | 292 | 292 | 190 |

每次洞悉增加 1 級數值的 13.4%（無條件捨去），表中數值已計入。心相與共鳴在這些基礎數值之上另外加成。

## 咒語

### 籠中鳥

**1 階**：單體攻擊，造成200%現實創傷

**2 階**：單體攻擊，造成200%現實創傷；命中時使其現實防禦降低25%，持續2回合

**3 階**：單體攻擊，造成350%現實創傷；命中時使其現實防禦降低35%，持續3回合

### 無塵花

**1 階**：群體增強，賦予己方全體1層【堅固】；現實防禦、精神防禦提升10%，持續2回合

**2 階**：群體增強，賦予己方全體1層【堅固】；現實防禦、精神防禦提升15%，持續2回合

**3 階**：群體增強，賦予己方全體1層【堅固】；現實防禦、精神防禦提升20%，持續2回合

## 至終的儀式：注意放射性療法

群體削弱，使敵方全體陷入【重傷】【放射治療】狀態2回合，回合結束時受到使用者攻擊\*100%的本源創傷

## 傳承

**洞悉 1・祈福頁**：受到攻擊後，為生命百分比最低的其他友方回復自身攻擊\*40%的生命

**洞悉 2・祈福頁Ⅱ**：進入戰鬥時，受創回復提升10%

| 洞悉 | 等級上限 | 材料 |
| --- | --- | --- |
| 1 | 40 | 利齒子兒 8,000；岩中典殘篇 ×4；破碎骨片 ×2；液化戰慄 ×2 |
| 2 | 50 | 利齒子兒 25,000；岩中典孤卷 ×8；粗糙銀錠 ×5；鹽封曼德拉 ×2 |

## 塑造

**塑造 1**：**注意放射性療法**本源創傷提升至攻擊\*110%

**塑造 2**：**籠中鳥**在咒語2/3階時，現實防禦降低的效果變為30/40%

**塑造 3**：**注意放射性療法**本源創傷提升至攻擊\*120%

**塑造 4**：**注意放射性療法**本源創傷提升至攻擊\*130%

**塑造 5**：**注意放射性療法**本源創傷提升至攻擊\*140%

## 狀態

- **堅固**：被攻擊時，受創減免+25%（生效後減少1層）
- **重傷**：受到的治療效果-50%
- **放射治療**：受創減免-15%，回合結束時受到基於釋放者攻擊的本源創傷

## 名稱

| 英文 | 簡體中文 | 繁體中文 | 日文 | 韓文 |
| --- | --- | --- | --- | --- |
| Cristallo | 铅玻璃 | 鉛玻璃 | クリスタッロ | 크리스탈로 |
