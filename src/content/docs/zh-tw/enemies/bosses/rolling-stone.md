---
title: "搖滾孤魂"
description: "搖滾孤魂是岩靈感首領，造成精神創傷，出現於回聲嶼。"
appliesTo: "重返未來：1999，國際版用戶端 111.0.1077（3.9 版）與中國大陸版用戶端 113.0.1422（4.1 版）"
caveat: "等級與生命依關卡而定：同一首領在其他關卡或模式的數值不同。"
lastVerified: 2026-12-09
aliases:
  - "Rolling Stone"
  - "摇滚孤魂"
  - "ロックンロールの魂"
  - "로큰롤 고스트"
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
| 靈感 | 岩 |
| 創傷類型 | 精神 |
| 出現章節 | [回聲嶼](/zh-tw/enemies/isle-of-echoes/) |

## 關卡

| 關卡 | 模式 | 等級 | 生命 |
| --- | --- | --- | --- |
| 星體災兆 8 | 回聲嶼 | 洞悉三30級 | 305,524 |

## 簡介

> 永遠自由自在，永遠迎風破浪，所有星星都在看著你呢，別害羞了！搖滾起來！

## 技能

### 被動

**聽聽新玩意**：當本回合未主動使用過咒語，回合結束進入【躁動的心】狀態

**搖滾未亡**：釋放至終的儀式後，回收所有隨行音響

**三重奏**：回合結束時，若生命低於80%/60%/40%/20%，依次召喚3個隨行音響（每個階段最多觸發1次）

**控制抗性**：當回合結束時，若處於【控制】，則賦予自身1層【控制抗性】

### 咒語

**洗洗耳朵・1 階**：單體攻擊，造成200%精神創傷

**洗洗耳朵・2 階**：單體攻擊，造成300%精神創傷

**曬曬眼睛・1 階**：群體攻擊，對2名敵方造成150%精神創傷

**曬曬眼睛・2 階**：群體攻擊，對2名敵方造成175%精神創傷；暴擊時，使其激情-1

### 至終的儀式

**狂歡與不眠夜**：群體攻擊，對敵方全體造成300%精神創傷

## 狀態

- **躁動的心**：暴擊率+50%，溢出暴擊率轉化為暴擊創傷；暴擊後消失
- **控制**：眩暈，石化，噩夢，冰凍，繳械，緘默，封印等限制角色行動的效果
- **控制抗性**：疊加4層時轉為永久控制免疫

## 名稱

| 英文 | 簡體中文 | 繁體中文 | 日文 | 韓文 |
| --- | --- | --- | --- | --- |
| Rolling Stone | 摇滚孤魂 | 搖滾孤魂 | ロックンロールの魂 | 로큰롤 고스트 |
