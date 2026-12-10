---
title: "睡美人"
description: "睡美人是木靈感首領，造成精神創傷，出現於回聲嶼。"
appliesTo: "重返未來：1999，國際版用戶端 111.0.1077（3.9 版）與中國大陸版用戶端 113.0.1422（4.1 版）"
caveat: "等級與生命依關卡而定：同一首領在其他關卡或模式的數值不同。"
lastVerified: 2026-12-09
aliases:
  - "Sleeping Beauty"
  - "眠り姫"
  - "잠자는 숲속의 공주"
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
| 創傷類型 | 精神 |
| 出現章節 | [回聲嶼](/zh-tw/enemies/isle-of-echoes/) |

## 關卡

| 關卡 | 模式 | 等級 | 生命 |
| --- | --- | --- | --- |
| 戲劇的折射 10 | 回聲嶼 | 洞悉三40級 | 403,056 |

## 簡介

> 噩夢纏身，等待命定之人的喚醒

## 技能

### 被動

**睡美人**：進入戰鬥時，獲得【無夢之夢】；當自身處於【無夢之夢】時，每回合開始創傷加成、受創減免+15%；其他友方退場時，失去25%最大生命；回合開始時不存在其他友方，則驅散【無夢之夢】

**夢之紗**：回合結束時，若不處於【無夢之夢】且沒有【護盾】，則獲得已損失生命\*20%的護盾.【護盾】消失時，失去10%最大生命

**日升夜臨**：回合結束時，全場單位獲得【白晝】；回合開始時，全場單位獲得【黑夜】

**連續行動Ⅰ**：行動點+1

### 咒語

**盤旋的哼唱・1 階**：群體攻擊，對2名敵方造成120%現實創傷；命中時賦予目標2層【燃燒】

**盤旋的哼唱・2 階**：群體攻擊，對2名敵方造成150%現實創傷；命中時賦予目標2層【燃燒】

**意願的自由・1 階**：群體削弱，使敵方全體暴擊防禦-15%，現實防禦-15%,持續2回合

**意願的自由・2 階**：群體削弱，使敵方全體暴擊防禦-20%，現實防禦-20%，持續2回合

### 至終的儀式

**等血液湧上咽喉**：對目標賦予10層燃燒，對目標以外的其他敵方賦予5層燃燒，賦予全體己方1層【激昂】，追加使用一次【間奏曲】，且本次攻擊術法威力提高5%\*主目標溢出的燃燒層數

## 狀態

- **無夢之夢**：無法行動，受到傷害固定為1(不可驅散)
- **護盾**：持續時間內，抵擋一定創傷
- **白晝**：攻擊-15%，受創減免-15%
- **黑夜**：攻擊+15%，受創減免+15%
- **燃燒**：受到治療效果降低15%（效果不疊加)；回合結束時受到基於攜帶者攻擊\*4%的本源創傷（效果可疊加，最多可疊加30層，多層燃燒僅視為1個【狀態異常】，生效後扣除一半層數)
- **激昂**：攻擊時，創傷加成+50%（生效後減少1層）
- **間奏曲**：對敵方全體造成50%的現實創傷，若目標陷入【燃燒】狀態，則每層【燃燒】狀態將額外造成10%現實創傷

## 名稱

| 英文 | 簡體中文 | 繁體中文 | 日文 | 韓文 |
| --- | --- | --- | --- | --- |
| Sleeping Beauty | 睡美人 | 睡美人 | 眠り姫 | 잠자는 숲속의 공주 |
