---
title: "杻陽之獸·陽"
description: "杻陽之獸·陽是星靈感首領，造成現實創傷，出現於回聲嶼。"
appliesTo: "重返未來：1999，國際版用戶端 111.0.1077（3.9 版）與中國大陸版用戶端 113.0.1422（4.1 版）"
caveat: "等級與生命依關卡而定：同一首領在其他關卡或模式的數值不同。"
lastVerified: 2026-12-09
aliases:
  - "Beast of Niuyang · Yang"
  - "杻阳之兽·阳"
  - "杻陽の獣・陽"
  - "축양의 야수·양"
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
| 木魅山鬼 10 | 回聲嶼 | 洞悉三40級 | 308,337 |

## 簡介

> 形貌近似神話野獸的造物。
>
> 千萬歲月之中，火光與炊煙裡的人們終獲了火種，從此築造了它的祠殿。

## 技能

### 被動

**自動反擊Ⅱ**：受創減免提升40%，受到本源創傷提升40%；作為主目標，受到1/2階咒語攻擊後，使用1階【踏火而去】進行反擊；

**烈火灼身**：受到1/2/3階咒語攻擊時，自身獲得2/1/0激情，傷害來源獲得0/1/2激情

**活性關節**：攻擊時，創傷加成提升30%；若自身處於3個及以上【中毒】，攻擊時，創傷加成降低60%；

### 咒語

**踏火而去・1 階**：單體攻擊，造成180%現實創傷；若目標處於【熾熱】狀態，則使目標陷入【繳械】狀態1回合

**踏火而去・2 階**：單體攻擊，造成210%現實創傷；若目標處於【熾熱】狀態，則使目標陷入【繳械】狀態1回合

**尾焰不熄・1 階**：群體攻擊，對2名敵方造成120%現實創傷；若目標處於【熾熱】狀態，則使目標獲得1層【脆弱】

**尾焰不熄・2 階**：群體攻擊，對2名敵方造成140%現實創傷；若目標處於【熾熱】狀態，則使目標獲得1層【脆弱】

### 至終的儀式

**將燃於世的火種**：群體攻擊，對敵方全體造成300%現實創傷；命中時使目標獲得2層【熾熱】

## 狀態

- **踏火而去**：單體攻擊，造成180%現實創傷；若目標處於【熾熱】狀態，則使目標陷入【繳械】狀態1回合
- **中毒**：回合結束時，受到基於釋放者攻擊的本源創傷（可以疊加）
- **熾熱**：攻擊+5%,回合結束時受到自身最大生命8%的本源創傷(效果可疊加，對杻陽之獸·陰使用咒語後移除)
- **繳械**：無法使用攻擊類普通咒語
- **脆弱**：被攻擊時，受創減免-50%（生效後減少1層）

## 名稱

| 英文 | 簡體中文 | 繁體中文 | 日文 | 韓文 |
| --- | --- | --- | --- | --- |
| Beast of Niuyang · Yang | 杻阳之兽·阳 | 杻陽之獸·陽 | 杻陽の獣・陽 | 축양의 야수·양 |
