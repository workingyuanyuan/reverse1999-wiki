---
title: "警戒的慢慢吞"
description: "警戒的慢慢吞是星靈感首領，造成現實創傷，出現於回聲嶼。"
appliesTo: "重返未來：1999，國際版用戶端 111.0.1077（3.9 版）與中國大陸版用戶端 113.0.1422（4.1 版）"
caveat: "等級與生命依關卡而定：同一首領在其他關卡或模式的數值不同。"
lastVerified: 2026-12-09
aliases:
  - "Wary Munchalo"
  - "警戒するノロリン"
  - "경계의 식사"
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
| 木魅山鬼 SP-2 | 回聲嶼 | 洞悉三50級 | 391,432 |

## 簡介

> 一直在嚼、嚼、嚼的魔精。
>
> 它憑藉良好的胃口和獨特的消化殘渣，在魔精公司贏得了一份終身合同

## 技能

### 被動

**大胃王**：免疫所有【屬性削弱】。每次行動後，獲得2層【變大】，回合結束時使敵方全體失去慢慢吞最大生命\*0.5%的生命

**化疼痛為食欲**：進入戰鬥及每2回合結束時，進入【警戒】狀態；被攻擊時若處於【警戒】狀態，則獲得1層【變大】

### 咒語

**好牙口・1 階**：自我治療，回復攻擊\*200%的生命

**保溫層・1 階**：自我強化，獲得3層【堅固】

### 至終的儀式

**無“食”無刻**：自我治療，回復20%已損失生命，獲得10層【變大】

## 狀態

- **變大**：最大生命提升1%(可以疊加)
- **警戒**：受到傷害降低30%，被攻擊後激情+1
- **堅固**：被攻擊時，受創減免+25%（生效後減少1層）

## 名稱

| 英文 | 簡體中文 | 繁體中文 | 日文 | 韓文 |
| --- | --- | --- | --- | --- |
| Wary Munchalo | 警戒的慢慢吞 | 警戒的慢慢吞 | 警戒するノロリン | 경계의 식사 |
