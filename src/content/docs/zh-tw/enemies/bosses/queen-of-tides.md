---
title: "潮汐女王"
description: "潮汐女王是岩靈感首領，造成現實創傷，出現於回聲嶼。"
appliesTo: "重返未來：1999，國際版用戶端 111.0.1077（3.9 版）與中國大陸版用戶端 113.0.1422（4.1 版）"
caveat: "等級與生命依關卡而定：同一首領在其他關卡或模式的數值不同。"
lastVerified: 2026-12-09
aliases:
  - "Queen of Tides"
  - "潮汐の女王"
  - "조석의 여왕"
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
| 星體災兆 SP-2 | 回聲嶼 | 洞悉三50級 | 574,101 |

## 簡介

> 流淌著藍色血液的永生者。
>
> 傳說她曾與海洋中的未知存在進行交易，獲得了永恆的生命；至於代價，無人知曉，亦無人關注

## 技能

### 被動

**百歲孤獨**：免疫【流血】【腐蝕】【中毒】；每回合開始時，賦予自身1層【長生之血】：造成傷害提升3%，受創回復提升3%（不可驅散，效果可疊加，最多疊加5層）

**潮起潮落**：生命高於50%，攻擊時穿透率提升25%；生命低於50%，攻擊時吸血率提升25%。至終的儀式攻擊時獲得的穿透率/吸血率加倍

**海洋活力**：每次行動後，獲得2層【海洋活力】；回合結束時，每失去15%最大生命，獲得1層【海洋活力】。受到暴擊後，消耗1層【海洋活力】，使自身激情+1

**連續行動Ⅰ**：行動點+1

### 咒語

**活力手袋・1 階**：單體攻擊，造成200%現實創傷；本次攻擊附加自身50%攻擊的本源創傷

**古董貝扇・1 階**：群體攻擊，對2名敵方造成150%現實創傷；本次攻擊附加自身30%攻擊的本源創傷

### 至終的儀式

**埃克塞特的奇聞**：群體攻擊，對敵方全體造成300%現實創傷，本次攻擊吸血率提升30%

## 狀態

- **流血**：行動後，受到使用者攻擊\*100%的本源創傷
- **腐蝕**：回合結束時，受到基於持有者當前生命的本源創傷
- **中毒**：回合結束時，受到基於釋放者攻擊的本源創傷（可以疊加）
- **長生之血**：少量提升創傷加成和受創回復
- **海洋活力**：造成本源創傷提升10%，受創減免提升10%；驅散並免疫\[控制\]狀態(最多疊加8層，不可驅散)
- **控制**：眩暈，石化，噩夢，冰凍，繳械，緘默，封印等限制角色行動的效果

## 名稱

| 英文 | 簡體中文 | 繁體中文 | 日文 | 韓文 |
| --- | --- | --- | --- | --- |
| Queen of Tides | 潮汐女王 | 潮汐女王 | 潮汐の女王 | 조석의 여왕 |
