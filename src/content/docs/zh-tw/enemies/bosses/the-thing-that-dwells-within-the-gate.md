---
title: "“門”中物"
description: "“門”中物是木靈感首領，造成精神創傷，出現於深眠域。"
appliesTo: "重返未來：1999，國際版用戶端 111.0.1077（3.9 版）與中國大陸版用戶端 113.0.1422（4.1 版）"
caveat: "等級與生命依關卡而定：同一首領在其他關卡或模式的數值不同。"
lastVerified: 2026-12-09
aliases:
  - "The Thing That Dwells Within the \"Gate\""
  - "“门”中物"
  - "「扉」の中にあるもの"
  - "‘문’ 너머의 존재"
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
| 第 52 期 EX-7・戰鬥 1 | 深眠域 | 洞悉三45級 | 470,468 |
| 第 52 期 EX-7・戰鬥 1 | 深眠域 | 洞悉三45級 | 470,468 |

## 簡介

> 亙久歲月中，自“門”內壁分離的“新生兒”。
>
> 似血肉，會呼吸，它們笨拙地模仿著人類的一舉一動，它們能“消化”一切，於它們而言，“融合”便是最好的“學習”。

## 技能

### 被動

**門中幻象**：回合結束時，回復自身最大生命20%的生命；受到攻擊後，賦予自身3層【燃燒】（每回合至多2次）

**焚身之苦**：受到攻擊時，每層【燃燒】使自身暴擊防禦-3%

### 咒語

**溶解・1 階**：單體攻擊，造成180%精神創傷；若生命值百分比高於50%，失去5%最大生命值，額外造成50%精神創傷

**溶解・2 階**：單體攻擊，造成200%精神創傷；若生命值百分比高於50%，失去5%最大生命值，額外造成80%精神創傷

**派生・1 階**：群體攻擊，對2名敵方造成150%精神創傷；並賦予目標1層【蝕骨】

**派生・2 階**：群體攻擊，對2名敵方造成225%精神創傷；並賦予目標2層【蝕骨】

### 至終的儀式

**血肉所鑄就的**：群體攻擊，對敵方全體造成400%精神創傷；若主目標處於【蝕骨】狀態，本次攻擊吸血率提升20%

## 狀態

- **燃燒**：受到治療效果降低15%（效果不疊加)；回合結束時受到基於攜帶者攻擊\*4%的本源創傷（效果可疊加，最多可疊加30層，多層燃燒僅視為1個【狀態異常】，生效後扣除一半層數)
- **蝕骨**：回合結束時受到使用者攻擊\*5%的本源創傷（可以疊加）

## 名稱

| 英文 | 簡體中文 | 繁體中文 | 日文 | 韓文 |
| --- | --- | --- | --- | --- |
| The Thing That Dwells Within the "Gate" | “门”中物 | “門”中物 | 「扉」の中にあるもの | ‘문’ 너머의 존재 |
