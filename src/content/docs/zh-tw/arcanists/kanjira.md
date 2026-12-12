---
title: "坎吉拉"
description: "坎吉拉是 5 星木靈感神秘學家，造成精神創傷、使敵人中毒，並輪流切換三種運勢。"
appliesTo: "重返未來：1999，國際版用戶端 111.0.1077（3.9 版）與中國大陸版用戶端 113.0.1422（4.1 版）"
caveat: "她的額外效果取決於當回合持有的運勢：翡翠運勢、明珠運勢與瑪瑙運勢每回合依序輪替一次，每種只強化一個技能。"
lastVerified: 2026-11-22
aliases:
  - "Kanjira"
  - "カンジーラ"
  - "칸지라"
art:
  - title: "Reverse: 1999 Wiki (Fandom)，File:Kanjira.png"
    url: https://reverse1999.fandom.com/wiki/File:Kanjira.png
  - title: "圖片檔，2023-11-18 上傳"
    url: https://static.wikia.nocookie.net/reverse1999/images/9/9b/Kanjira.png/revision/latest?cb=20231118210035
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
  - title: "Reverse: 1999 Wiki (Fandom)，Kanjira，修訂版 85005"
    url: https://reverse1999.fandom.com/wiki/Kanjira?oldid=85005
---

![坎吉拉全身立繪](/art/characters/kanjira.webp)

| 項目 | 內容 |
| --- | --- |
| 稀有度 | 5 星 |
| 靈感 | 木 |
| 創傷類型 | 精神 |
| 標籤 | 輸出、中毒、輔助 |
| 生日 | 4 月 8 日 |
| 共鳴調頻 | [Z 形組](/zh-tw/systems/resonance/)：洞徹、赤誠、憐憫、安恬泰然、循序平衡 |
| 遊戲內推薦的心相 | [黯然失色](/zh-tw/psychubes/her-mournful-face/) |
| 中國大陸版上線 | 2023-09-07 |
| 國際版上線 | 2024-01-18 |
| 衣著 | [午夜來客](/zh-tw/garments/pass/) |
| 檔案 | [封面、單品、文化、衣著與語音](/zh-tw/arcanists/kanjira/profile/) |

## 屬性

| 洞悉 | 等級 | 生命 | 攻擊 | 現實防禦 | 精神防禦 | 暴擊技巧 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,312 | 237 | 112 | 120 | 196 |
| 0 | 30 | 1,992 | 360 | 169 | 182 | 196 |
| 1 | 40 | 3,339 | 602 | 284 | 304 | 222 |
| 2 | 50 | 4,979 | 897 | 423 | 454 | 248 |
| 3 | 60 | 5,857 | 1,055 | 498 | 534 | 274 |

每次洞悉增加 1 級數值的 13.4%（無條件捨去），表中數值已計入。心相與共鳴在這些基礎數值之上另外加成。

## 咒語

### 嘿，噴吉！

**1 階**：單體攻擊，造成150%精神創傷；命中時使其陷入【中毒】狀態2回合，每回合結束時，對其造成使用者攻擊\*30%的本源創傷；處於【翡翠運勢】時額外賦予目標1個相同【中毒】

**2 階**：單體攻擊，造成250%精神創傷；命中時使其陷入【中毒】狀態2回合，每回合結束時，對其造成使用者攻擊\*30%的本源創傷；處於【翡翠運勢】時額外賦予目標1個相同【中毒】

**3 階**：單體攻擊，造成450%精神創傷；命中時使其陷入【中毒】狀態2回合，每回合結束時，對其造成使用者攻擊\*30%的本源創傷；處於【翡翠運勢】時額外賦予目標1個相同【中毒】

### 噢，占卜！

**1 階**：單體攻擊，造成200%精神創傷；處於【明珠運勢】時額外賦予目標1層【明昧】

**2 階**：單體攻擊，造成300%精神創傷；處於【明珠運勢】時額外賦予目標1層【明昧】

**3 階**：單體攻擊，造成500%精神創傷；處於【明珠運勢】時額外賦予目標1層【明昧】

## 至終的儀式：流浪之歌與舞

群體攻擊，對敵方全體造成300%精神創傷，本次攻擊儀式威力提升10%；處於【瑪瑙運勢】時儀式威力額外提升15%

## 傳承

**洞悉 1・流浪的學問**：回合開始時，進行1次占卜，每回合依次獲得

【翡翠運勢】【明珠運勢】【瑪瑙運勢】

**洞悉 2・流浪的學問Ⅱ**：進入戰鬥時，受到傷害降低8%

**洞悉 3・流浪的學問Ⅲ**：攻擊處於【狀態異常】的目標時，自身儀式威力提升10%

| 洞悉 | 等級上限 | 材料 |
| --- | --- | --- |
| 1 | 40 | 利齒子兒 12,000；木娑典殘篇 ×6；顫顫之齒 ×4；精磨苦鹽 ×3 |
| 2 | 50 | 利齒子兒 30,000；木娑典孤卷 ×8；未知種根骨 ×5；祝聖秘銀 ×4 |
| 3 | 60 | 利齒子兒 120,000；木娑典全章 ×12；狂人絮語 ×5；分別善惡之果 ×2 |

## 塑造

**塑造 1**：**流浪的學問**處於【翡翠運勢】時，釋放【嘿，噴吉！】時施加的【中毒】持續時間+1

**塑造 2**：**噢，占卜**！在咒語1/2/3階時，造成的精神創傷提升至220/330/550%

**塑造 3**：**流浪的學問**處於【瑪瑙運勢】時，釋放【流浪之歌與舞】時儀式威力額外提升15%

**塑造 4**：**嘿，噴吉**！在咒語1/2/3階時，造成的精神創傷提升至170/280/500%

**塑造 5**：**流浪之歌與舞**造成的精神創傷提升至350%

## 狀態

- **中毒**：回合結束時，受到基於釋放者攻擊的本源創傷（可以疊加）
- **翡翠運勢**：【嘿，噴吉！】獲得強化（不可驅散）
- **明珠運勢**：【噢，占卜！】獲得強化（不可驅散）
- **明昧**：抗暴率-25%（效果可疊加，每層時間獨立計算）
- **瑪瑙運勢**：【流浪之歌與舞】獲得強化（不可驅散）

## 名稱

| 英文 | 簡體中文 | 繁體中文 | 日文 | 韓文 |
| --- | --- | --- | --- | --- |
| Kanjira | 坎吉拉 | 坎吉拉 | カンジーラ | 칸지라 |
