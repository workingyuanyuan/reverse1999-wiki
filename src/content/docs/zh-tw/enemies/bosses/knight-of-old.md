---
title: "舊日騎士"
description: "舊日騎士是靈靈感首領，造成現實創傷，出現於回聲嶼。"
appliesTo: "重返未來：1999，國際版用戶端 111.0.1077（3.9 版）與中國大陸版用戶端 113.0.1422（4.1 版）"
caveat: "等級與生命依關卡而定：同一首領在其他關卡或模式的數值不同。"
lastVerified: 2026-12-09
aliases:
  - "Knight of Old"
  - "旧日骑士"
  - "在りし日の騎士"
  - "지난 날의 기사"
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
| 靈感 | 靈 |
| 創傷類型 | 現實 |
| 出現章節 | [回聲嶼](/zh-tw/enemies/isle-of-echoes/) |

## 關卡

| 關卡 | 模式 | 等級 | 生命 |
| --- | --- | --- | --- |
| 新世代宣告者 SP-2 | 回聲嶼 | 洞悉三50級 | 814,320 |

## 技能

### 被動

**猛攻**：當敵方處於【屬性削弱】【狀態異常】【控制】時，造成傷害提升50%

**鈍擊**：攻擊時，自身失去10%當前生命，使自身獲得1層【往日再現】，並額外造成目標最大生命\*10%的本源創傷；若攻擊主目標攜帶護盾，則本次攻擊造成傷害降低50%

**求援**：回合開始時，若自身生命低於50%，則召喚騎士僕從（場上最多存在2個單位）

### 咒語

**公義・1 階**：單體攻擊，造成180%現實創傷；若擊敗目標，使自身激情+1

**公義・2 階**：單體攻擊，造成250%現實創傷；若擊敗目標，使自身激情+2

**榮耀・1 階**：群體攻擊，對2名敵方造成150%現實創傷

**榮耀・2 階**：群體攻擊，對2名敵方造成150%現實創傷；使自身激情+1

### 至終的儀式

**西元七七八年後**：群體攻擊，對敵方全體造成600%現實創傷；若擊敗任意目標，則賦予己方全體1層【激昂】，並額外賦予自身1層【激昂】

## 狀態

- **控制**：眩暈，石化，噩夢，冰凍，繳械，緘默，封印等限制角色行動的效果
- **往日再現**：創傷加成+10%，創傷減免+5%（可以疊加）
- **激昂**：攻擊時，創傷加成+50%（生效後減少1層）

## 名稱

| 英文 | 簡體中文 | 繁體中文 | 日文 | 韓文 |
| --- | --- | --- | --- | --- |
| Knight of Old | 旧日骑士 | 舊日騎士 | 在りし日の騎士 | 지난 날의 기사 |
