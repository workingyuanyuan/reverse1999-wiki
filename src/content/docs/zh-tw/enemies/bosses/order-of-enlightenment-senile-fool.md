---
title: "啟明會·癡人老者"
description: "啟明會·癡人老者是岩靈感首領，造成現實創傷，出現於醒夢域。"
appliesTo: "重返未來：1999，國際版用戶端 111.0.1077（3.9 版）與中國大陸版用戶端 113.0.1422（4.1 版）"
caveat: "等級與生命依關卡而定：同一首領在其他關卡或模式的數值不同。"
lastVerified: 2026-12-09
aliases:
  - "Order of Enlightenment · Senile Fool"
  - "启明会·痴人老者"
  - "イルミナシオン・愚か者の老人"
  - "계명회·어리석은 노인"
sources:
  - title: "re1999-data，中國大陸版用戶端 113.0.1422：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk_ver2.json, weekwalk_ver2_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data，中國大陸版用戶端 113.0.1422：CharacterDataConfig.lua（敵人的生命）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data，中國大陸版用戶端 113.0.1422：WeekWalk_2HeartResultView.lua（醒夢域）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk_2/view/WeekWalk_2HeartResultView.lua
  - title: "re1999-data-global，國際版用戶端 111.0.1077：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk_ver2.json, weekwalk_ver2_scene.json與各語言的文字"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| 項目 | 內容 |
| --- | --- |
| 靈感 | 岩 |
| 創傷類型 | 現實 |
| 出現章節 | [醒夢域](/zh-tw/enemies/lucidscape/) |

## 關卡

| 關卡 | 模式 | 等級 | 生命 |
| --- | --- | --- | --- |
| 第 12 期 EX-3・戰鬥 2 | 醒夢域 | 洞悉三20級 | 506,406 |

## 簡介

> 啟明會的信徒，癡迷神秘術的危險老者。
>
> 對於禁忌的執念支撐著他殘存的人生，而信仰令那具老邁之軀再次充滿活力。

## 技能

### 被動

**所哀慟者**：若攻擊時任意目標處於【狀態異常】，攻擊後使自身獲得1層【堅固】，最多觸發5次

**所敬獻者**：攻擊命中時隨機賦予目標【減益集合】中的1種，持續2回合

### 咒語

**一場告解・1 階**：自我反制，進入【嘲諷】狀態，且受到傷害降低40%；持續1回合

**一場告解・2 階**：自我反制，進入【嘲諷】狀態，且受到傷害降低40%；持續2回合

**一句勸誡・1 階**：單體攻擊，造成180%現實創傷，命中時目標攜帶3個及以上【狀態異常】則額外賦予其1層【虛弱】

**一句勸誡・2 階**：單體攻擊，造成220%現實創傷，命中時目標攜帶3個及以上【狀態異常】則額外賦予其1層【虛弱】

### 至終的儀式

**虔誠熊熊燃燒**：群體攻擊，對敵方全體造成150%現實創傷，命中時賦予目標2層【虛弱】；攻擊後若任意目標生命低於80%，則額外釋放1次

## 狀態

- **堅固**：被攻擊時，受創減免+25%（生效後減少1層）
- **減益集合**：共有6種效果：暴擊防禦-30%，現實防禦-20%，精神防禦-20%，【致盲】，【失準】，【裂傷Ⅰ】（優先賦予未擁有的效果）
- **嘲諷**：吸引敵人注意。受到部分攻擊時，會優先成為攻擊目標
- **虛弱**：攻擊時，創傷加成-25%（生效後減少1層）
- **致盲**：單體攻擊時，創傷加成-30%
- **失準**：群體攻擊時，創傷加成-30%
- **裂傷Ⅰ**：被攻擊時，額外受到使用者攻擊\*20%的本源創傷

## 名稱

| 英文 | 簡體中文 | 繁體中文 | 日文 | 韓文 |
| --- | --- | --- | --- | --- |
| Order of Enlightenment · Senile Fool | 启明会·痴人老者 | 啟明會·癡人老者 | イルミナシオン・愚か者の老人 | 계명회·어리석은 노인 |
