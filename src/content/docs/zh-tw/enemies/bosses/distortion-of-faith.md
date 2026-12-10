---
title: "信仰的移位"
description: "信仰的移位是靈靈感首領，造成精神創傷，出現於鬃毛郵報。"
appliesTo: "重返未來：1999，國際版用戶端 111.0.1077（3.9 版）與中國大陸版用戶端 113.0.1422（4.1 版）"
caveat: "等級與生命依關卡而定：同一首領在其他關卡或模式的數值不同。"
lastVerified: 2026-12-09
aliases:
  - "Distortion of Faith"
  - "信仰の変遷"
  - "신앙의 이동"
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
  - title: "Reverse: 1999 Wiki (Fandom)：Distortion of Faith (Enemy)，修訂版本 86895"
    url: https://reverse1999.fandom.com/wiki/Distortion_of_Faith_(Enemy)?oldid=86895
---
| 項目 | 內容 |
| --- | --- |
| 靈感 | 靈 |
| 創傷類型 | 精神 |
| 出現章節 | [鬃毛郵報](/zh-tw/enemies/manes-bulletin/) |

## 關卡

| 關卡 | 模式 | 等級 | 生命 |
| --- | --- | --- | --- |
| 信仰的移位 | 鬃毛郵報 | 洞悉三60級 | 100,000,000 |

## 簡介

> 非現實屬類，比信仰更深入心靈，比傳說更牽動思緒。它如一首美妙的歌、一句柔和的言語，像母親，像長姐，像無形之手輕輕掠過心口，安撫著你，慰藉著你，隨時隨地。

## 技能

### 被動

**信仰解離**：受到攻擊後，隱匿度-2（每回合至多觸發5次）；受到克制攻擊後，隱匿度-3（每回合至多觸發2次）；免疫控制狀態，將其改為隱匿度-10；成為主動使用的減益咒語目標後，隱匿度-5；自身隱匿度清空後，對方獲得【目擊回合】以及額外分數（獲得額外分數最多4次），【目擊回合】結束後，隱匿度恢復

**意識侵染**：受到攻擊時，每有1名友方，自身受創減免、抗暴率、暴擊防禦提升30%，若不存在友方，攻擊者術法威力-20%；成為主動釋放的減益咒語目標後，獲得1層【侵染】，釋放至終的儀式後，移除自身【侵染】

**異端審判**：攻擊時，自身每有1種【狀態增益】，傷害提升50%；自身能力獲得1次/2次提升時，傷害提升效果改為100%/200%

**超脫**：主動行動後，觀測點+1，觀測點滿後，釋放至終的儀式

**福祉**：受到非克制攻擊時，獲得100%暴擊防禦；單次受到傷害不超過30段生命；若已損失20/40/100段生命，受到的本源創傷降低30%/60%/90%，獲得20%/40%/60%最終免傷，獲得0%/40%/60%最終增傷；之後每損失100段生命，獲得5%最終減傷，10%最終增傷（最多獲得6次）；若已損失40/100段生命，自身效果獲得1次/2次提升

**再造**：回合開始時，若不在【目擊回合】中，獲得1層【再造·新】，並同步所有本方單位；11回合及之後，自身額外獲得2層【再造·威力】

### 咒語

**心靈浪潮・1 階**：群體攻擊，對2名敵人造成200%精神創傷；攻擊後召喚1個福祉的先兆；自身能力獲得至少1次提升時，額外造成60%精神創傷

**樂園破碎・1 階**：群體攻擊，對敵方全體造成100%精神創傷；賦予目標1層【崩潰】狀態，攻擊後召喚一個恩典的表象；自身能力獲得至少1次提升時，額外造成40%精神創傷並額外賦予1層【崩潰】狀態

### 至終的儀式

**自由意志湮滅**：群體攻擊，對敵方全體造成160%精神創傷；賦予目標2層【崩潰】狀態；每存在1名友方，額外造成100%精神創傷；自身能力獲得2次提升時，額外造成100%精神創傷並額外賦予2層【崩潰】狀態

## 狀態

- **目擊回合**：目擊回合中，敵方無法主動行動；進入目擊回合時，戰鬥回合上限隨著提升
- **侵染**：回合結束時，受到自身最大生命\*5%的本源創傷（可以疊加）
- **再造·新**：術法威力+5%，儀式威力+5%，受創減免+5%（效果可疊加，不可驅散）
- **再造·威力**：術法威力+5%，儀式威力+5%（效果可疊加，不可驅散）
- **崩潰**：暴擊率-30%，暴擊創傷-30%，受創減免-15%（可疊加，成為增益咒語的目標後移除1層，釋放增益咒語後移除3層）

## 名稱

| 英文 | 簡體中文 | 繁體中文 | 日文 | 韓文 |
| --- | --- | --- | --- | --- |
| Distortion of Faith | 信仰的移位 | 信仰的移位 | 信仰の変遷 | 신앙의 이동 |
