---
title: "曲娘（首領）"
description: "曲娘（首領）是岩靈感首領，造成現實創傷，出現於回聲嶼。"
appliesTo: "重返未來：1999，國際版用戶端 111.0.1077（3.9 版）與中國大陸版用戶端 113.0.1422（4.1 版）"
caveat: "等級與生命依關卡而定：同一首領在其他關卡或模式的數值不同。"
lastVerified: 2026-12-09
aliases:
  - "Jiu Niangzi (Boss)"
  - "曲娘（首领）"
  - "曲娘（ボス）"
  - "곡랑 (보스)"
  - "Jiu Niangzi"
  - "曲娘"
  - "곡랑"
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
| 星體災兆 SP-1 | 回聲嶼 | 洞悉三45級 | 336,000 |

## 技能

### 被動

**存想**：進入戰鬥時，獲得3層【酒漿】；回合結束時，根據己方全體攜帶【屬性提升】【狀態增益】【反制】【護盾】【吟誦】的情況獲得【酒漿】（每擁有4種不同的以上狀態，獲得1層【酒漿】，最多獲得3層，不足則向下取整）

**盡興**：受到攻擊或治療後，使自身獲得1層【酒漿】；回合開始時，若自身擁有10層及以上的【酒漿】，則自身進入【醉酒】狀態1回合

**融雪舞術**：回合開始時，若攜帶【原漿】，則獲得3層【原漿】，否則獲得5層【原漿】

**薩滿律動**：受到攻擊後，失去1層【原漿】；回合結束時，若攜帶【原漿】，釋放至終的儀式

**指上打下**：額外行動造成的傷害提升30%

**協調動作**：行動力+1，釋放至終的儀式後，激情+2

### 咒語

**更盡一杯・1 階**：單體攻擊，造成160%現實創傷；若自身處於【酒漿】狀態，消耗1-3層亂數量的【酒漿】對目標追加1次現實創傷的攻擊；每消耗1層【酒漿】，提升60%現實創傷（消耗1/2/3層【酒漿】的機率為20%/40%/40%）

**更盡一杯・2 階**：單體攻擊，造成240%現實創傷；若自身處於【酒漿】狀態，消耗1-3層亂數量的【酒漿】對目標追加1次現實創傷的攻擊；每消耗1層【酒漿】，提升60%現實創傷（消耗1/2/3層【酒漿】的機率為20%/40%/40%）

**提中之物・1 階**：自我吟誦，獲得3層【酒漿】和1層【盡興】，進入【醉意】狀態1回合

**提中之物・2 階**：自我吟誦，獲得6層【酒漿】和1層【盡興】，進入【醉意】狀態1回合

### 至終的儀式

**酒與之外的事故**：群體攻擊，造成350%現實創傷；若敵人數量在3以下時，每少1人，額外造成100%現實創傷，該效果最多提升200%現實創傷；釋放前若自身【酒漿】不少於6層，則消耗6層【酒漿】，使本次攻擊穿透率提升100%；釋放前若自身【酒漿】少於6層，獲得6層【酒漿】和2層【盡興】

## 狀態

- **酒漿**：曲娘的下一次傷害咒語獲得強化（效果可疊加，不可驅散）
- **反制**：賦予持續的反制狀態，被攻擊時觸發效果
- **護盾**：持續時間內，抵擋一定創傷
- **醉酒**：行動後，額外對隨機敵方釋放1次1階咒語-更盡一杯進行追擊
- **原漿**：受創減免+5%，創傷加成+5%，不可驅散，可疊加
- **盡興**：釋放【更盡一杯】時，消耗【酒漿】的最大數量提升1層，最小數量提升1層，不足則消耗全部【酒漿】（生效後減少1層）
- **醉意**：若回合開始時仍處於該吟誦狀態，則對生命百分比最低的1名敵方釋放1階的【更盡一杯】（吟誦時無法行動，受到至終的儀式攻擊後解除）

## 名稱

| 英文 | 簡體中文 | 繁體中文 | 日文 | 韓文 |
| --- | --- | --- | --- | --- |
| Jiu Niangzi | 曲娘 | 曲娘 | 曲娘 | 곡랑 |
