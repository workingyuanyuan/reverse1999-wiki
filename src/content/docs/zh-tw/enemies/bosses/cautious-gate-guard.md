---
title: "謹慎的城門郎"
description: "謹慎的城門郎是星靈感首領，造成現實創傷，出現於回聲嶼。"
appliesTo: "重返未來：1999，國際版用戶端 111.0.1077（3.9 版）與中國大陸版用戶端 113.0.1422（4.1 版）"
caveat: "等級與生命依關卡而定：同一首領在其他關卡或模式的數值不同。"
lastVerified: 2026-12-09
aliases:
  - "Cautious Gate Guard"
  - "谨慎的城门郎"
  - "注意深い門番"
  - "신중한 성 문지기"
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
| 木魅山鬼 3 | 回聲嶼 | 洞悉三1級 | 168,974 |

## 簡介

> 恪盡職守的城門郎。
>
> 一把銅打鐵鑄的好鎖，奉承與賄賂無縫可入，只有風可自由進出。

## 技能

### 被動

**威武氣概**：受到攻擊後獲得1層【威風】；行動後,若攜帶4層以上【威風】,則消耗所有【威風】追加1次攻擊

**訓馬人Ⅰ**：行動後，召喚1匹紅尾斑紋馬，每回合限生效1次；若自身處於3個及以上【中毒】，則無法進行召喚

**戍衛**：回合開始時，獲得2層【頑抗Ⅱ】；自身【控制】移除時，獲得2回合【控制免疫】

### 咒語

**武力驅逐・1 階**：單體攻擊，造成180%現實創傷；命中時使目標陷入【謹防】狀態；攻擊前若目標已處於【謹防】狀態，則額外造成40%現實創傷，之後移除【謹防】

**武力驅逐・2 階**：單體攻擊，造成210%現實創傷；命中時使目標陷入【謹防】狀態；攻擊前若目標已處於【謹防】狀態，則額外造成60%現實創傷，之後移除【謹防】

**威武不屈・1 階**：自我反制，進入【嘲諷】狀態2回合；並使自身現實防禦提升25%，持續2回合

**威武不屈・2 階**：自我反制，進入【嘲諷】狀態2回合；並使自身現實防禦提升35%，持續3回合

### 至終的儀式

**驅以破竹之勢**：群體攻擊，對敵方全體造成300%現實創傷；並使己方全體造成傷害提升30%，持續2回合

## 狀態

- **威風**：增益印記，強化部分咒語效果
- **中毒**：回合結束時，受到基於釋放者攻擊的本源創傷（可以疊加）
- **頑抗Ⅱ**：被攻擊時，受創減免+50%（生效後減少1層，不可驅散）
- **控制**：眩暈，石化，噩夢，冰凍，繳械，緘默，封印等限制角色行動的效果
- **控制免疫**：不會受到【控制】影響（不可驅散）
- **謹防**：減益印記，受到特定攻擊時會觸發額外效果
- **嘲諷**：吸引敵人注意。受到部分攻擊時，會優先成為攻擊目標

## 名稱

| 英文 | 簡體中文 | 繁體中文 | 日文 | 韓文 |
| --- | --- | --- | --- | --- |
| Cautious Gate Guard | 谨慎的城门郎 | 謹慎的城門郎 | 注意深い門番 | 신중한 성 문지기 |
