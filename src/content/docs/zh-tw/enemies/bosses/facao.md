---
title: "法曹"
description: "法曹是星靈感首領，造成現實創傷，出現於回聲嶼。"
appliesTo: "重返未來：1999，國際版用戶端 111.0.1077（3.9 版）與中國大陸版用戶端 113.0.1422（4.1 版）"
caveat: "等級與生命依關卡而定：同一首領在其他關卡或模式的數值不同。"
lastVerified: 2026-12-09
aliases:
  - "Facao"
  - "법조"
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
  - title: "Reverse: 1999 Wiki (Fandom)：Facao (Enemy)，修訂版本 19016"
    url: https://reverse1999.fandom.com/wiki/Facao_(Enemy)?oldid=19016
---
| 項目 | 內容 |
| --- | --- |
| 靈感 | 星 |
| 創傷類型 | 現實 |
| 出現章節 | [回聲嶼](/zh-tw/enemies/isle-of-echoes/) |

## 關卡

| 關卡 | 模式 | 等級 | 生命 |
| --- | --- | --- | --- |
| 木魅山鬼 5 | 回聲嶼 | 洞悉三10級 | 202,297 |

## 簡介

> 沛城執掌刑法的衙役。
>
> 黎民心中的一桿秤，除卻伸張公義的利劍，他的手中再無一物。

## 技能

### 被動

**恩威並施**：主動攻擊、受到攻擊後獲得1層【威風】；主動攻擊後,若攜帶4層以上【威風】，則消耗所有【威風】追加1次攻擊

**鐵面**：每失去10%最大生命，提高5%受創減免；

若本回合未主動行動過，回合結束時回復自身25%最大生命，並使自身獲得2層【激昂】，最大觸發4次

### 咒語

**懲惡之道・1 階**：單體攻擊，造成180%現實創傷；命中時使目標陷入【謹防】狀態；攻擊前若目標已處於【謹防】狀態，則額外造成40%現實創傷，之後移除【謹防】

**懲惡之道・2 階**：單體攻擊，造成210%現實創傷；命中時使目標陷入【謹防】狀態；攻擊前若目標已處於【謹防】狀態，則額外造成60%現實創傷，之後移除【謹防】

**絕不姑息・1 階**：群體攻擊，對2名敵方造成120%現實創傷；命中時使目標現實防禦降低20%，持續2回合

**絕不姑息・2 階**：群體攻擊，對2名敵方造成140%現實創傷；命中時使目標現實防禦降低20%，持續2回合

### 至終的儀式

**黎民與道義之中**：群體攻擊，對敵方全體造成320%現實創傷；並使自身獲得1層【激昂】

## 狀態

- **威風**：增益印記，強化部分咒語效果
- **激昂**：攻擊時，創傷加成+50%（生效後減少1層）
- **謹防**：減益印記，受到特定攻擊時會觸發額外效果

## 名稱

| 英文 | 簡體中文 | 繁體中文 | 日文 | 韓文 |
| --- | --- | --- | --- | --- |
| Facao | 法曹 | 法曹 | 法曹 | 법조 |
