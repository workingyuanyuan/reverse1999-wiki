---
title: "狼人"
description: "狼人是木靈感首領，造成精神創傷，出現於深眠域。"
appliesTo: "重返未來：1999，國際版用戶端 111.0.1077（3.9 版）與中國大陸版用戶端 113.0.1422（4.1 版）"
caveat: "等級與生命依關卡而定：同一首領在其他關卡或模式的數值不同。"
lastVerified: 2026-12-09
aliases:
  - "The Werewolf"
  - "人狼"
  - "늑대인간"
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
| 創傷類型 | 精神 |
| 出現章節 | [深眠域](/zh-tw/enemies/limbo/) |

## 關卡

| 關卡 | 模式 | 等級 | 生命 |
| --- | --- | --- | --- |
| 第 58 期 EX-7・戰鬥 2 | 深眠域 | 洞悉三45級 | 327,940 |

## 簡介

> 殘忍嗜血的怪物。
>
> 平日裡，他們是善良的獵人、耐心的鐵匠、友好的鄰居。總體而言，他們待人友善，除卻那些月圓的夜晚。

## 技能

### 被動

**連續行動Ⅰ**：行動點+1

**頭狼**：回合開始時，己方全體獲得3層【族群共生】.其他友方退場時，激情+5.場上不存在其他友方時，創傷加成提升50%

**群狼**：進入戰鬥時,獲得10層【族群共生】;若處於【族群共生】狀態,攻擊時傷害提升30%

### 咒語

**髒東西・1 階**：群體攻擊，對2名敵方造成120%精神創傷；若自身當前生命高於50%，則額外造成50%精神創傷

**髒東西・2 階**：群體攻擊，對2名敵方造成180%精神創傷；若自身當前生命高於50%，則額外造成75%精神創傷

**可憐蟲・1 階**：群體攻擊，對2名敵方造成135%精神創傷；若自身當前生命低於50%，則額外造成40%精神創傷

**可憐蟲・2 階**：群體攻擊，對2名敵方造成200%精神創傷；若自身當前生命低於50%，則額外造成60%精神創傷

### 至終的儀式

**比我更吵的傢伙們**：單體攻擊，造成500%精神創傷；己方全體回復使用者攻擊\*200%生命

## 狀態

- **族群共生**：受到攻擊時，傷害將由己方全體分攤，並扣除1層

## 名稱

| 英文 | 簡體中文 | 繁體中文 | 日文 | 韓文 |
| --- | --- | --- | --- | --- |
| The Werewolf | 狼人 | 狼人 | 人狼 | 늑대인간 |
