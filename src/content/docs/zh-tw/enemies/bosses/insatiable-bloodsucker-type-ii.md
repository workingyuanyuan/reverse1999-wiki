---
title: "急性猩紅症·Ⅱ型"
description: "急性猩紅症·Ⅱ型是首領，造成精神創傷，出現於鬃毛郵報。"
appliesTo: "重返未來：1999，國際版用戶端 111.0.1077（3.9 版）與中國大陸版用戶端 113.0.1422（4.1 版）"
caveat: "急性猩紅症·Ⅱ型的技能依關卡而異。"
lastVerified: 2026-12-09
aliases:
  - "Insatiable Bloodsucker Type II"
  - "急性猩红症·Ⅱ型"
  - "急性渇血症・Ⅱ型"
  - "급성 선홍증·Ⅱ형"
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
| 靈感 | — |
| 創傷類型 | 精神 |
| 出現章節 | [鬃毛郵報](/zh-tw/enemies/manes-bulletin/) |

## 關卡

| 關卡 | 模式 | 等級 | 生命 | 技能組 |
| --- | --- | --- | --- | --- |
| 急性猩紅症·Ⅱ型 | 鬃毛郵報 | 洞悉三60級 | 200,000,000 | 1 |
| 急性猩紅症·Ⅱ型 | 鬃毛郵報活動模式 | 洞悉三60級 | 200,000,000 | 2 |

## 簡介

> “久未謀面的叔叔給我寄來了一封舞會邀請函，還有一顆沾滿血跡的獠牙。我是否應該前往他那所偏僻的莊園？”
>
> 在理想的泥濘中跋涉許久，發現自己早已走上了岔路。

## 技能組 1

急性猩紅症·Ⅱ型・鬃毛郵報

### 被動

**滿席夜宴**：回合開始時，移除自身所有【猩紅衛護】並賦予敵方全體同等層數的【中毒】（回合結束時受到使用者攻擊\*30%的本源創傷，持續2回合），之後獲得3層【猩紅衛護】，若技能效果獲得1/2次提升，則額外獲得1/3層【猩紅衛護】；自身受到攻擊後，移除自身1層【猩紅衛護】

**無盡子嗣**：釋放至終的儀式後，召喚2名渴血患者·Ⅱ型（數量最大為2），若技能效果獲得2次提升，則召喚更強的渴血患者·Ⅱ型；回合開始時，每有1名己方其它單位，獲得1層【安定】

**超脫**：主動行動後，觀測點+1，觀測點滿後，釋放至終的儀式

**福祉**：單次受到傷害不超過60段生命；若已損失20/40/100段生命，受到的本源創傷降低30%/60%/90%，獲得20%/40%/60%最終免傷，獲得0%/40%/60%最終增傷；之後每損失100段生命，獲得5%最終減傷，10%最終增傷（最多獲得6次）；若已損失40/100段生命，自身效果獲得1次/2次提升

**再造**：回合開始時，若不處於韌性擊破狀態，獲得1層【再造·新】，並同步所有本方單位；11回合及之後，自身額外獲得2層【再造·威力】

**控制免疫**：不會受到【控制】的影響

### 咒語

**猩紅浸潤・1 階**：單體攻擊，造成200%精神創傷，並為目標賦予2層【溶血】；若技能效果獲得提升，則創傷倍率提高100%

**初擁之禮・1 階**：群體攻擊，對敵方全體造成150%精神創傷，為目標賦予1層【溶血】；若技能效果獲得提升，則創傷倍率提高50%

### 至終的儀式

**血裔赴宴之時**：群體攻擊，對敵方全體造成200%精神創傷，每有1名己方其他單位，賦予自身一層【造血】；之後使自身現實防禦、精神防禦降低40%，持續1回合；若技能效果獲得2次提升，則創傷倍率提高100%

## 技能組 2

急性猩紅症·Ⅱ型・鬃毛郵報活動模式

### 被動

**滿席夜宴**：回合開始時，移除自身所有【猩紅衛護】並賦予敵方全體同等層數的【中毒】（回合結束時受到使用者攻擊\*30%的本源創傷，持續2回合），之後獲得3層【猩紅衛護】，若技能效果獲得1/2次提升，則額外獲得1/3層【猩紅衛護】；自身受到攻擊後，移除自身1層【猩紅衛護】

**無盡子嗣**：釋放至終的儀式後，召喚2名渴血患者·Ⅱ型（數量最大為2），若技能效果獲得2次提升，則召喚更強的渴血患者·Ⅱ型；回合開始時，每有1名己方其它單位，獲得1層【安定】

**超脫**：主動行動後，觀測點+1，觀測點滿後，釋放至終的儀式

**福祉**：單次受到傷害不超過60段生命；若已損失30/60/120段生命，受到的本源創傷降低30%/60%/96%，獲得20%/40%/60%最終免傷，獲得0%/40%/60%最終增傷；之後每損失80段生命，獲得5%最終減傷，10%最終增傷（最多獲得7次）；若已損失40/100段生命，自身效果獲得1次/2次提升

**再造**：回合開始時，若不處於韌性擊破狀態，獲得1層【再造·新】，並同步所有本方單位；11回合及之後，自身額外獲得2層【再造·威力】

**控制免疫**：不會受到【控制】的影響

### 咒語

**猩紅浸潤・1 階**：單體攻擊，造成200%精神創傷，並為目標賦予2層【溶血】；若技能效果獲得提升，則創傷倍率提高100%

**初擁之禮・1 階**：群體攻擊，對敵方全體造成150%精神創傷，為目標賦予1層【溶血】；若技能效果獲得提升，則創傷倍率提高50%

### 至終的儀式

**血裔赴宴之時**：群體攻擊，對敵方全體造成200%精神創傷，每有1名己方其他單位，賦予自身一層【造血】；之後使自身現實防禦、精神防禦降低40%，持續1回合；若技能效果獲得2次提升，則創傷倍率提高100%

## 狀態

- **猩紅衛護**：受到普通咒語攻擊時，抗暴率+10%，受創減免+10%（不可驅散，可疊加）
- **中毒**：回合結束時，受到基於釋放者攻擊的本源創傷（可以疊加）
- **安定**：被精神創傷攻擊時，受創減免+30%（生效後減少1層）
- **再造·新**：術法威力+5%，儀式威力+5%，受創減免+5%（效果可疊加，不可驅散）
- **再造·威力**：術法威力+5%，儀式威力+5%（效果可疊加，不可驅散）
- **控制**：眩暈，石化，噩夢，冰凍，繳械，緘默，封印等限制角色行動的效果
- **溶血**：創傷加成-20%，受創減免-10%，造成的本源創傷-20%（最多疊加10層）
- **造血**：創傷加成+5%，術法威力+5%（不可驅散，可疊加）

## 名稱

| 英文 | 簡體中文 | 繁體中文 | 日文 | 韓文 |
| --- | --- | --- | --- | --- |
| Insatiable Bloodsucker Type II | 急性猩红症·Ⅱ型 | 急性猩紅症·Ⅱ型 | 急性渇血症・Ⅱ型 | 급성 선홍증·Ⅱ형 |
