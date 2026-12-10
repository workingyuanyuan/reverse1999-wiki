---
title: "傳道者·蘇菲亞"
description: "傳道者·蘇菲亞是靈靈感首領，造成精神創傷，出現於深眠域。"
appliesTo: "重返未來：1999，國際版用戶端 111.0.1077（3.9 版）與中國大陸版用戶端 113.0.1422（4.1 版）"
caveat: "等級與生命依關卡而定：同一首領在其他關卡或模式的數值不同。"
lastVerified: 2026-12-09
aliases:
  - "Sophia the Preacher"
  - "传道者·苏菲亚"
  - "伝道者・ソフィア"
  - "전도자·소피아"
sources:
  - title: "re1999-data，中國大陸版用戶端 113.0.1422：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data，中國大陸版用戶端 113.0.1422：CharacterDataConfig.lua（敵人的生命）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data，中國大陸版用戶端 113.0.1422：WeekwalkElementInfoMO.lua（深眠域）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk/model/WeekwalkElementInfoMO.lua
  - title: "re1999-data-global，國際版用戶端 111.0.1077：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.json與各語言的文字"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| 項目 | 內容 |
| --- | --- |
| 靈感 | 靈 |
| 創傷類型 | 精神 |
| 出現章節 | [深眠域](/zh-tw/enemies/limbo/) |

## 關卡

| 關卡 | 模式 | 等級 | 生命 |
| --- | --- | --- | --- |
| 第 55 期 EX-7・戰鬥 1 | 深眠域 | 洞悉三45級 | 736,531 |

## 簡介

> 曾經熟稔的面孔變得陌生。
>
> 而今，重新論及“選擇”，於你，於她，似乎已不再重要。

## 技能

### 被動

**聖像的庇佑**：回合開始時，隨機獲得【現實庇佑】【精神庇佑】中的1種狀態。【無理數的昇華】消失時，失去50%最大生命

**控制適應**：回合結束時，若自身處於【控制】狀態，則獲得3回合【控制免疫】

**過往痛楚**：【無理數的昇華】狀態下，攻擊後隨機賦予目標【狀態異常集合】中的1種，持續1回合

### 咒語

**摒棄過去・1 階**：單體攻擊，造成100%精神創傷；本次攻擊附加目標攻擊\*30%的本源創傷。若自身處於【無理數的昇華】狀態，本次攻擊賦予目標1層【麻痹】

**摒棄過去・2 階**：單體攻擊，造成120%精神創傷；本次攻擊附加目標攻擊\*40%的本源創傷。若自身處於【無理數的昇華】狀態，本次攻擊賦予目標1層【麻痹】

**聆聽心聲・1 階**：群體攻擊，對2名敵方造成100%精神創傷；本次攻擊附加目標6%當前生命的本源創傷。若自身處於【無理數的昇華】狀態，本次攻擊賦予目標1層【虛弱】

**聆聽心聲・2 階**：群體攻擊，對2名敵方造成120%精神創傷；本次攻擊附加目標8%當前生命的本源創傷。若自身處於【無理數的昇華】狀態，本次攻擊賦予目標1層【虛弱】

### 至終的儀式

**她所“信仰”之物**：自我強化，獲得【無理數的昇華】狀態

## 狀態

- **現實庇佑**：受到現實創傷後進行反擊，受到精神創傷被驅散
- **精神庇佑**：受到精神創傷後進行反擊，受到現實創傷被驅散
- **無理數的昇華**：抵擋自身最大生命\*50%的傷害。行動點+1，但無法獲得激情，回合結束時進行一次群體攻擊（不可驅散，不和護盾疊加）
- **控制**：眩暈，石化，噩夢，冰凍，繳械，緘默，封印等限制角色行動的效果
- **控制免疫**：不會受到【控制】影響（不可驅散）
- **狀態異常集合**：共有5種效果：【傷口】，【污染】，【中毒】，【腐蝕】，【流血】（優先賦予未擁有的效果）
- **麻痹**：疊加到2層時，變為眩暈或使已存在的眩暈持續時間+1
- **虛弱**：攻擊時，創傷加成-25%（生效後減少1層）
- **傷口**：被攻擊時，額外受到自身攻擊\*20%的本源創傷
- **污染**：行動後受到使用者攻擊\*20%的本源創傷（可以疊加）
- **中毒**：回合結束時，受到基於釋放者攻擊的本源創傷（可以疊加）
- **腐蝕**：回合結束時，受到基於持有者當前生命的本源創傷
- **流血**：行動後，受到使用者攻擊\*100%的本源創傷

## 名稱

| 英文 | 簡體中文 | 繁體中文 | 日文 | 韓文 |
| --- | --- | --- | --- | --- |
| Sophia the Preacher | 传道者·苏菲亚 | 傳道者·蘇菲亞 | 伝道者・ソフィア | 전도자·소피아 |
