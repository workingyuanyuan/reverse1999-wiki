---
title: "弄臣"
description: "弄臣是 3 星星靈感神秘學家，造成精神創傷、削減敵人激情，並以腐蝕反制攻擊。"
appliesTo: "重返未來：1999，國際版用戶端 111.0.1077（3.9 版）與中國大陸版用戶端 113.0.1422（4.1 版）"
caveat: "腐蝕每回合依敵人當下生命的比例造成傷害，但上限不會超過弄臣自身最大生命的相同比例。"
lastVerified: 2026-11-22
aliases:
  - "The Fool"
  - "ジェスター"
  - "광대"
art:
  - title: "Reverse: 1999 Wiki (Fandom)，File:The Fool.png"
    url: https://reverse1999.fandom.com/wiki/File:The_Fool.png
  - title: "圖片檔，2023-10-22 上傳"
    url: https://static.wikia.nocookie.net/reverse1999/images/8/81/The_Fool.png/revision/latest?cb=20231022003331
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
  - title: "Reverse: 1999 Wiki (Fandom)，The Fool，修訂版 88261"
    url: https://reverse1999.fandom.com/wiki/The_Fool?oldid=88261
---

![弄臣全身立繪](/art/characters/the-fool.webp)

| 項目 | 內容 |
| --- | --- |
| 稀有度 | 3 星 |
| 靈感 | 星 |
| 創傷類型 | 精神 |
| 標籤 | 輸出 |
| 生日 | 9 月 4 日 |
| 共鳴調頻 | [U 形組](/zh-tw/systems/resonance/)：亢奮、饜足、沉靜、節制、安恬泰然 |
| 遊戲內推薦的心相 | [美麗新世界](/zh-tw/psychubes/brave-new-world/)、[跳房子遊戲](/zh-tw/psychubes/hopscotch/)、[第二次生命](/zh-tw/psychubes/her-second-life/) |
| 中國大陸版上線 | 2023-05-31 |
| 國際版上線 | 2023-10-26 |
| 衣著 | [影子巧挑班](/zh-tw/garments/events/) |
| 檔案 | [封面、單品、文化、衣著與語音](/zh-tw/arcanists/the-fool/profile/) |

## 屬性

| 洞悉 | 等級 | 生命 | 攻擊 | 現實防禦 | 精神防禦 | 暴擊技巧 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,460 | 198 | 112 | 125 | 151 |
| 0 | 30 | 2,216 | 301 | 169 | 190 | 151 |
| 1 | 40 | 3,715 | 503 | 284 | 318 | 171 |
| 2 | 50 | 5,540 | 750 | 424 | 474 | 191 |

每次洞悉增加 1 級數值的 13.4%（無條件捨去），表中數值已計入。心相與共鳴在這些基礎數值之上另外加成。

## 咒語

### 智者

**1 階**：單體攻擊，造成200%精神創傷

**2 階**：單體攻擊，造成250%精神創傷；命中時使其激情-1

**3 階**：單體攻擊，造成400%精神創傷；命中時使其激情-2

### 愚者

**1 階**：自我反制，進入【嘲諷】狀態1回合；當受到攻擊時，使對方陷入【腐蝕】狀態2回合，每回合結束時受到15%當前生命的本源創傷，最高不超過使用者最大生命的15%

**2 階**：自我反制，進入【嘲諷】狀態1回合；當受到攻擊時，使對方陷入【腐蝕】狀態2回合，每回合結束時受到25%當前生命的本源創傷，最高不超過使用者最大生命的25%

**3 階**：自我反制，進入【嘲諷】狀態1回合；當受到攻擊時，使對方陷入【腐蝕】狀態2回合，每回合結束時受到35%當前生命的本源創傷，最高不超過使用者最大生命的35%

## 至終的儀式：預告外的即興演出

群體攻擊，對敵方全體造成250%精神創傷；命中時若目標處於【腐蝕】狀態中，則使其持續回合+1

## 傳承

**洞悉 1・謝幕之前**：進入戰鬥時，進入【劇中愚者】狀態,持續2回合（最多觸發1次）

**洞悉 2・謝幕之前Ⅱ**：進入戰鬥時，現實防禦、精神防禦提升10%

| 洞悉 | 等級上限 | 材料 |
| --- | --- | --- |
| 1 | 40 | 利齒子兒 5,000；星升典殘篇 ×2；破碎骨片 ×2 |
| 2 | 50 | 利齒子兒 20,000；星升典孤卷 ×4；粗糙銀錠 ×2；鹽封曼德拉 ×2 |

## 塑造

**塑造 1**：**預告外的即興演出**造成的精神創傷提升至280%

**塑造 2**：**智者**在咒語1/2/3階時，造成的精神創傷提升至220/280/450%

**塑造 3**：**愚者**在咒語1/2階時，【腐蝕】造成的本源創傷提升至20/30%當前生命

**塑造 4**：**預告外的即興演出**造成的精神創傷提升至310%

**塑造 5**：**預告外的即興演出**造成的精神創傷提升至350%

## 狀態

- **嘲諷**：吸引敵人注意。受到部分攻擊時，會優先成為攻擊目標
- **腐蝕**：回合結束時，受到基於持有者當前生命的本源創傷
- **劇中愚者**：受創減免、抗暴率+25%

## 名稱

| 英文 | 簡體中文 | 繁體中文 | 日文 | 韓文 |
| --- | --- | --- | --- | --- |
| The Fool | 弄臣 | 弄臣 | ジェスター | 광대 |
