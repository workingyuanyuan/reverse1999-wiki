---
title: "春·露薩爾姬"
description: "春·露薩爾姬是木靈感首領，造成現實創傷，出現於回聲嶼。"
appliesTo: "重返未來：1999，國際版用戶端 111.0.1077（3.9 版）與中國大陸版用戶端 113.0.1422（4.1 版）"
caveat: "等級與生命依關卡而定：同一首領在其他關卡或模式的數值不同。"
lastVerified: 2026-12-09
aliases:
  - "Spring · Mavka"
  - "春·露萨尔姬"
  - "マフカ・春"
  - "봄·루살키"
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
| 靈感 | 木 |
| 創傷類型 | 現實 |
| 出現章節 | [回聲嶼](/zh-tw/enemies/isle-of-echoes/) |

## 關卡

| 關卡 | 模式 | 等級 | 生命 |
| --- | --- | --- | --- |
| 原始歡樂 SP-1 | 回聲嶼 | 洞悉三50級 | 313,146 |

## 簡介

> 木質靈感的魔精。渾身濕漉漉的女性。
>
> 當人們注意到那股奇異花香的時候，一切都已經太晚太晚了。

## 技能

### 被動

**天有四時**：進入戰鬥時開啟術陣【天有四時】，持續4回合；每5回合開始時，若不處於術陣【天有四時】，則再次開啟4回合【天有四時】

**春生**：攻擊後賦予目標1層3回合【中毒】，回合結束時受到使用者攻擊\*30%的本源創傷；若處於術陣【天有四時】，則額外賦予1層

### 咒語

**悲怨·木・1 階**：群體攻擊，對2名敵方造成120%現實創傷；若目標處於【屬性削弱】【狀態異常】【控制】中，則本次攻擊穿透率提升40%

**懲戒·木・1 階**：群體攻擊，對2名敵方造成80%現實創傷；命中時使其陷入【中毒】狀態2回合，每回合結束時，對其造成使用者攻擊\*30%的本源創傷

### 至終的儀式

**失去一切的舞·木**：群體攻擊，對敵方全體造成350%現實創傷，命中時立即結算目標的【中毒】狀態

## 狀態

- **天有四時**：術陣：受創回復+20%，攻擊力+10%，穿透率+20%，暴擊創傷+30%；回合結束時獲得1層\[四季流轉\]；回合開始時若擁有4層\[四季流轉\]，則全部消耗並立刻釋放至終的儀式
- **中毒**：回合結束時，受到基於釋放者攻擊的本源創傷（可以疊加）
- **控制**：眩暈，石化，噩夢，冰凍，繳械，緘默，封印等限制角色行動的效果
- **四季流轉**：疊加至4層後，回合開始釋放至終的儀式

## 名稱

| 英文 | 簡體中文 | 繁體中文 | 日文 | 韓文 |
| --- | --- | --- | --- | --- |
| Spring · Mavka | 春·露萨尔姬 | 春·露薩爾姬 | マフカ・春 | 봄·루살키 |
