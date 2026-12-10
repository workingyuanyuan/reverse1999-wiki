---
title: "急性猩紅症"
description: "急性猩紅症是木靈感首領，造成精神創傷，出現於鬃毛郵報。"
appliesTo: "重返未來：1999，國際版用戶端 111.0.1077（3.9 版）與中國大陸版用戶端 113.0.1422（4.1 版）"
caveat: "等級與生命依關卡而定：同一首領在其他關卡或模式的數值不同。"
lastVerified: 2026-12-09
aliases:
  - "Insatiable Bloodsucker"
  - "急性猩红症"
  - "急性渇血症"
  - "급성 선홍증"
sources:
  - title: "re1999-data，中國大陸版用戶端 113.0.1422：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, activity.json, activity128_stage.json, activity128_episode.json, activity128_countboss.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data，中國大陸版用戶端 113.0.1422：CharacterDataConfig.lua（敵人的生命）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data，中國大陸版用戶端 113.0.1422：BossRushController.lua（鬃毛郵報）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/bossrush/controller/BossRushController.lua
  - title: "re1999-data，中國大陸版用戶端 113.0.1422：Activity128Config.lua（鬃毛郵報）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/versionactivity1_4/act128/config/Activity128Config.lua
  - title: "re1999-data-global，國際版用戶端 111.0.1077：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, activity.json, activity128_stage.json, activity128_episode.json, activity128_countboss.json與各語言的文字"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| 項目 | 內容 |
| --- | --- |
| 靈感 | 木 |
| 創傷類型 | 精神 |
| 出現章節 | [鬃毛郵報](/zh-tw/enemies/manes-bulletin/) |

## 關卡

| 關卡 | 模式 | 等級 | 生命 |
| --- | --- | --- | --- |
| 急性猩紅症 | 鬃毛郵報 | 洞悉三60級 | 100,000,000 |

## 簡介

> “我也想有一個如假包換的血食怪叔叔。報社的郵件催促不動那些拖欠稿件的傢伙，但血翼和獠牙或許可以。”
>
> 是否只要足夠渴求，就可以看見理想實現的那一天。

## 技能

### 被動

**超脫**：主動行動後，觀測點+1，觀測點滿後，釋放至終的儀式

**福祉**：受到非克制攻擊時，獲得100%暴擊防禦；單次受到傷害不超過30段生命；若已損失20/40/100段生命，受到的本源創傷降低30%/60%/90%，獲得20%/40%/60%最終免傷，獲得0%/40%/60%最終增傷；之後每損失100段生命，獲得5%最終減傷，10%最終增傷（最多獲得6次）；若已損失40/100段生命，自身效果獲得1次/2次提升

**再造**：回合開始時，若不在【目擊回合】中，獲得1層【再造·新】，並同步所有本方單位；11回合及之後，自身額外獲得2層【再造·威力】

**夜翼之下**：受到攻擊後，隱匿度-2（每回合至多觸發5次）；受到克制攻擊後，隱匿度-3（每回合至多觸發2次）；免疫控制狀態，將其改為隱匿度-10；受到群體攻擊後，隱匿度-2（每回合至多觸發8次）；自身隱匿度清空後，對方獲得【目擊回合】以及額外分數（獲得額外分數最多4次），【目擊回合】結束後，隱匿度恢復

**血裔傳播**：回合開始時，若我方戰場有空位，則至多召喚2個渴血患者；回合開始時【渴血】達到6層，則展開術陣【血食瘟疫】；自身能力獲得2次提升時，【渴血】達到5層即會展開術陣【血食瘟疫】

**無盡吸食**：敵方被【控制】時，獲得1層【渴血】；受到處於吟誦狀態下的角色攻擊時，賦予其1層【吟誦干擾】；回合結束時，賦予敵方全體2層【血侵】；自身基礎現實和精神防禦提升20%

### 咒語

**猩紅入侵・1 階**：單體攻擊，造成250%精神創傷，並為目標賦予5層【血侵】；自身能力獲得至少1次提升時，額外造成100%精神創傷

**鮮血渴求・1 階**：群體攻擊，對敵方全體造成150%精神創傷，為目標賦予3層【血侵】；並賦予自身1層【渴血】；自身能力獲得至少1次提升時，額外造成60%精神創傷

### 至終的儀式

**贈夜幕以饗祭**：群體攻擊，對敵方全體造成400%精神創傷，目標每有1層【血侵】，本次攻擊額外造成10%精神創傷；攻擊後賦予敵方全體3層【血侵】，為自身賦予1層【渴血】；自身能力獲得2次提升時，額外造成150%精神創傷

## 狀態

- **目擊回合**：目擊回合中，敵方無法主動行動；進入目擊回合時，戰鬥回合上限隨著提升
- **再造·新**：術法威力+5%，儀式威力+5%，受創減免+5%（效果可疊加，不可驅散）
- **再造·威力**：術法威力+5%，儀式威力+5%（效果可疊加，不可驅散）
- **渴血**：若回合開始時達到6層，則展開術陣【血食瘟疫】（最多疊加6層，不可驅散）；自身能力獲得2次提升時，【渴血】達到5層即會展開術陣【血食瘟疫】
- **血食瘟疫**：【術陣】效果：回合開始時，急性猩紅症獲得現實防禦+30%，持續1回合；回合結束時，對敵方全體造成其最大生命\*30%的本源創傷
- **控制**：眩暈，石化，噩夢，冰凍，繳械，緘默，封印等限制角色行動的效果
- **吟誦干擾**：疊加至3層時獲得【眩暈】狀態2回合（不可驅散）
- **血侵**：受到的治療效果-30%（效果不疊加）；單回合內我方累計使用3次及以上的增益類、反制類咒語或至終的儀式後，減少10層（最多疊加20層，不可驅散）
- **術陣**：戰場效果，能夠持續影響場上角色（敵我雙方同時只能存在1種術陣）
- **眩暈**：無法行動

## 名稱

| 英文 | 簡體中文 | 繁體中文 | 日文 | 韓文 |
| --- | --- | --- | --- | --- |
| Insatiable Bloodsucker | 急性猩红症 | 急性猩紅症 | 急性渇血症 | 급성 선홍증 |
