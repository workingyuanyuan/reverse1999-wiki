---
title: "葛天（首領）"
description: "葛天（首領）是星靈感首領，造成現實創傷，出現於回聲嶼。"
appliesTo: "重返未來：1999，國際版用戶端 111.0.1077（3.9 版）與中國大陸版用戶端 113.0.1422（4.1 版）"
caveat: "等級與生命依關卡而定：同一首領在其他關卡或模式的數值不同。"
lastVerified: 2026-12-09
aliases:
  - "Getian (Boss)"
  - "葛天（首领）"
  - "葛天（ボス）"
  - "갈천 (보스)"
  - "Getian"
  - "葛天"
  - "갈천"
sources:
  - title: "re1999-data，中國大陸版用戶端 113.0.1422：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, tower_boss.json, tower_boss_episode.json, tower_boss_time.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data，中國大陸版用戶端 113.0.1422：CharacterDataConfig.lua（敵人的生命）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data，中國大陸版用戶端 113.0.1422：TowerConfig.lua（回聲嶼）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/tower/config/TowerConfig.lua
  - title: "re1999-data，中國大陸版用戶端 113.0.1422：TowerEpisodeMo.lua（回聲嶼）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/tower/model/TowerEpisodeMo.lua
  - title: "re1999-data-global，國際版用戶端 111.0.1077：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, tower_boss.json, tower_boss_episode.json, tower_boss_time.json與各語言的文字"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| 項目 | 內容 |
| --- | --- |
| 靈感 | 星 |
| 創傷類型 | 現實 |
| 出現章節 | [回聲嶼](/zh-tw/enemies/isle-of-echoes/) |

## 關卡

| 關卡 | 模式 | 等級 | 生命 |
| --- | --- | --- | --- |
| 木魅山鬼 SP-1 | 回聲嶼 | 洞悉三45級 | 285,600 |

## 簡介

> 行蹤叵測的羽人。
>
> 他識遍了骸骨，同雀鳥與萬壽之樹，僅此而已。

## 技能

### 被動

**相術之法**：回合開始時，隨機使1名敵方陷入【識破】狀態

**盡在掌握**：被非2/3階咒語攻擊後，自身激情+1，攻擊來源獲得【識破】

**睥睨眾生**：行動力+2，受到非2/3階咒語攻擊時，受創減免+30%

**即刻奉還**：受到非2/3階咒語攻擊時，若自身激情為5，則直接釋放至終的儀式

**閃爍打擊**：額外行動造成的傷害提升30%

### 咒語

**骨的遺志・1 階**：群體攻擊，對2名敵方造成120%現實創傷；若有至少一個目標處於【識破】狀態，額外造成30%現實創傷

**骨的遺志・2 階**：群體攻擊，對2名敵方造成140%現實創傷；若有至少一個目標處於【識破】狀態，額外造成30%現實創傷

**往昔笛音・1 階**：群體攻擊，對2名敵方造成120%現實創傷；若有至少一個目標處於【識破】狀態，額外使用1階咒語-骨的遺志追擊1次

**往昔笛音・2 階**：群體攻擊，對2名敵方造成140%現實創傷；若有至少一個目標處於【識破】狀態，額外使用1階咒語-骨的遺志追擊1次

### 至終的儀式

**枝椏之上的詰問**：群體攻擊，對敵方全體造成350%現實創傷；命中時使目標陷入【識破】狀態

## 狀態

- **識破**：減益印記，主動使用咒語後解除；若未解除且受到特定攻擊時，觸發額外效果

## 名稱

| 英文 | 簡體中文 | 繁體中文 | 日文 | 韓文 |
| --- | --- | --- | --- | --- |
| Getian | 葛天 | 葛天 | 葛天 | 갈천 |
