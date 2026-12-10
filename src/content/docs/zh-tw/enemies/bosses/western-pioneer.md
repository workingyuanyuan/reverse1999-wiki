---
title: "西部開拓者"
description: "西部開拓者是木靈感首領，造成現實創傷，出現於深眠域。"
appliesTo: "重返未來：1999，國際版用戶端 111.0.1077（3.9 版）與中國大陸版用戶端 113.0.1422（4.1 版）"
caveat: "等級與生命依關卡而定：同一首領在其他關卡或模式的數值不同。"
lastVerified: 2026-12-09
aliases:
  - "Western Pioneer"
  - "西部开拓者"
  - "西部の開拓者"
  - "서부 개척자"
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
| 靈感 | 木 |
| 創傷類型 | 現實 |
| 出現章節 | [深眠域](/zh-tw/enemies/limbo/) |

## 關卡

| 關卡 | 模式 | 等級 | 生命 |
| --- | --- | --- | --- |
| 第 53 期 EX-5・戰鬥 1 | 深眠域 | 洞悉三10級 | 28,771 |

## 簡介

> 深具冒險精神的開拓者。
>
> 這裡黃沙漫天，荒無人煙，直到她的到來。

## 技能

### 被動

**百眼神跡**：回合結束時，若【百眼】達到3層，則消耗3層立刻釋放一次至終的儀式(每回合最多觸發1次)；友方退場時，獲得3層【百眼】

**荒野豪情**：受到攻擊後，釋放自身1階咒語進行反擊(每回合最多觸發2次)

**撕裂彈**：命中後隨機賦予目標【狀態異常集合】中的1種，持續2回合

### 咒語

**霰彈禮花・1 階**：單體攻擊，造成200%現實創傷，使己方全體獲得【煙霧屬性集合】中的1種狀態；自身獲得1層【百眼】

**目光所指・1 階**：單體削弱，使目標陷入【繳械】狀態2回合；且獲得【減益集合】中的2種狀態，持續2回合

### 至終的儀式

**線索牽引準星**：單體攻擊，造成500%現實創傷；使己方全體獲得【煙霧屬性集合】中的2種狀態，敵方全體獲得【減益集合】中的2種狀態，持續2回合

## 狀態

- **百眼**：回合結束時達到3層，將立刻釋放至終的儀式
- **狀態異常集合**：共有5種效果：【傷口】，【污染】，【中毒】，【腐蝕】，【流血】（優先賦予未擁有的效果）
- **煙霧屬性集合**：包含除生命、暴擊技巧外的所有屬性提升效果
- **繳械**：無法使用攻擊類普通咒語
- **減益集合**：共有6種效果：暴擊防禦-30%，現實防禦-20%，精神防禦-20%，【致盲】，【失準】，【裂傷Ⅰ】（優先賦予未擁有的效果）
- **傷口**：被攻擊時，額外受到自身攻擊\*20%的本源創傷
- **污染**：行動後受到使用者攻擊\*20%的本源創傷（可以疊加）
- **中毒**：回合結束時，受到基於釋放者攻擊的本源創傷（可以疊加）
- **腐蝕**：回合結束時，受到基於持有者當前生命的本源創傷
- **流血**：行動後，受到使用者攻擊\*100%的本源創傷
- **致盲**：單體攻擊時，創傷加成-30%
- **失準**：群體攻擊時，創傷加成-30%
- **裂傷Ⅰ**：被攻擊時，額外受到使用者攻擊\*20%的本源創傷

## 名稱

| 英文 | 簡體中文 | 繁體中文 | 日文 | 韓文 |
| --- | --- | --- | --- | --- |
| Western Pioneer | 西部开拓者 | 西部開拓者 | 西部の開拓者 | 서부 개척자 |
