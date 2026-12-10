---
title: "防暴員警"
description: "防暴員警是岩靈感首領，造成現實創傷，出現於醒夢域。"
appliesTo: "重返未來：1999，國際版用戶端 111.0.1077（3.9 版）與中國大陸版用戶端 113.0.1422（4.1 版）"
caveat: "等級與生命依關卡而定：同一首領在其他關卡或模式的數值不同。"
lastVerified: 2026-12-09
aliases:
  - "Shielded Security"
  - "防暴警察"
  - "機動警察"
  - "진압 경찰"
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
| 第 12 期 EX-3・戰鬥 2 | 醒夢域 | 洞悉三20級 | 158,062 |

## 簡介

> 倫敦員警廳的一員，他們維護秩序，為了生存，為了身後的家庭。
>
> 循規蹈矩，不願改變，盾牌是他對惡徒們最大的包容。

## 技能

### 被動

**再生Ⅰ**：每擁有1點激情，受創回復提升10%

**仗勢淩人**：回合開始時，若場上有2名以上友方存活，自身激情+1；友方退場時，自身激情-1

### 咒語

**威嚇・1 階**：群體攻擊，對2名敵方造成150%現實創傷

**威嚇・2 階**：群體攻擊，對2名敵方造成225%現實創傷

**勸誡・1 階**：群體增強，使己方全體造成傷害提升15%，受到傷害降低15%，持續2回合

**勸誡・2 階**：群體增強，使己方全體造成傷害提升20%，受到傷害降低20%，持續2回合

### 至終的儀式

**武力勸服**：群體攻擊，對敵方全體造成250%現實創傷；使自身獲得【嘲諷】【麻痹反制】狀態，且受到傷害降低50%，持續1回合

## 狀態

- **嘲諷**：吸引敵人注意。受到部分攻擊時，會優先成為攻擊目標
- **麻痹反制**：受到攻擊後，使對方獲得1層【麻痹】
- **麻痹**：疊加到2層時，變為眩暈或使已存在的眩暈持續時間+1

## 名稱

| 英文 | 簡體中文 | 繁體中文 | 日文 | 韓文 |
| --- | --- | --- | --- | --- |
| Shielded Security | 防暴警察 | 防暴員警 | 機動警察 | 진압 경찰 |
