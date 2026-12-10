---
title: "星體勘測器"
description: "星體勘測器是岩靈感首領，造成現實創傷，出現於回聲嶼。"
appliesTo: "重返未來：1999，國際版用戶端 111.0.1077（3.9 版）與中國大陸版用戶端 113.0.1422（4.1 版）"
caveat: "等級與生命依關卡而定：同一首領在其他關卡或模式的數值不同。"
lastVerified: 2026-12-09
aliases:
  - "Stellar Probe"
  - "星体勘测器"
  - "星体観測機"
  - "천체 탐사기"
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
| 創傷類型 | 現實 |
| 出現章節 | [回聲嶼](/zh-tw/enemies/isle-of-echoes/) |

## 關卡

| 關卡 | 模式 | 等級 | 生命 |
| --- | --- | --- | --- |
| 星體災兆 3 | 回聲嶼 | 洞悉三1級 | 104,321 |

## 技能

### 被動

**宇宙速度**：回合結束時，若自身攜帶【護盾】或【反制】，獲得【宇宙速度】，持續1回合

### 咒語

**被捕獲者・1 階**：單體攻擊，造成160%現實創傷；若目標當前生命高於50%，則額外造成60%現實創傷

**被捕獲者・2 階**：單體攻擊，造成240%現實創傷；若目標當前生命高於50%，則額外造成90%現實創傷

**無惡意者・1 階**：自我反制，進入【嘲諷】狀態，且受到傷害降低40%；持續1回合

**無惡意者・2 階**：自我反制，進入【嘲諷】狀態，且受到傷害降低40%；持續2回合

### 至終的儀式

**未來星際大戰·序**：群體攻擊，對敵方全體造成200%現實創傷；命中時使其陷入【繳械】【緘默】狀態1回合

## 狀態

- **護盾**：持續時間內，抵擋一定創傷
- **反制**：賦予持續的反制狀態，被攻擊時觸發效果
- **宇宙速度**：受到傷害降低30%，受到本源創傷提升60%
- **嘲諷**：吸引敵人注意。受到部分攻擊時，會優先成為攻擊目標
- **繳械**：無法使用攻擊類普通咒語
- **緘默**：無法使用增益、減益、治療、反制類普通咒語

## 名稱

| 英文 | 簡體中文 | 繁體中文 | 日文 | 韓文 |
| --- | --- | --- | --- | --- |
| Stellar Probe | 星体勘测器 | 星體勘測器 | 星体観測機 | 천체 탐사기 |
