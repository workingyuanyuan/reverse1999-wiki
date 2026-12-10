---
title: "場邊急救員"
description: "場邊急救員是靈靈感首領，造成精神創傷，出現於深眠域。"
appliesTo: "重返未來：1999，國際版用戶端 111.0.1077（3.9 版）與中國大陸版用戶端 113.0.1422（4.1 版）"
caveat: "等級與生命依關卡而定：同一首領在其他關卡或模式的數值不同。"
lastVerified: 2026-12-09
aliases:
  - "Sports Physician"
  - "场边急救员"
  - "会場の救急隊員"
  - "장외 구급대원"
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
| 第 56 期 EX-7・戰鬥 1 | 深眠域 | 洞悉三45級 | 381,194 |

## 簡介

> 負責給運動員進行應急處置的醫生。
>
> 隨著項目規則越發冗長，對這名精力過於旺盛的醫生而言，需要應急處置的病人數量很難滿足他的需求。

## 技能

### 被動

**急救措施**：敵方任意行動後， 若已方任意角色的生命低於40%，則場邊急救員釋放一次【煉金容器】咒語，每回合最多生效1次

**森林之鈴**：若自身生命百分比低於50%，則治療率提升100%，並且治療之後使目標進入【咒語強化Ⅰ】狀態，持續2回合

**激情不息**：自身獲取至終的儀式所需激情-2

### 咒語

**固有習性・1 階**：單體攻擊，造成150%精神創傷；命中時使其受到傷害提升20%，持續1回合

**固有習性・2 階**：單體攻擊，造成250%精神創傷；命中時使其受到傷害提升20%，持續1回合

**煉金容器・1 階**：群體治療，使己方全體回復使用者攻擊\*80%生命；並額外賦予1層【堅固】

**煉金容器・2 階**：群體治療，使己方全體回復使用者攻擊\*120%生命；並額外賦予1層【堅固】

### 至終的儀式

**二十六項次生反應**：單體攻擊，造成450%精神創傷；命中時使目標陷入【眩暈】1回合；攻擊後使自身激情+1

## 狀態

- **咒語強化Ⅰ**：回合開始時，隨機1張咒語階級+1
- **堅固**：被攻擊時，受創減免+25%（生效後減少1層）
- **眩暈**：無法行動

## 名稱

| 英文 | 簡體中文 | 繁體中文 | 日文 | 韓文 |
| --- | --- | --- | --- | --- |
| Sports Physician | 场边急救员 | 場邊急救員 | 会場の救急隊員 | 장외 구급대원 |
