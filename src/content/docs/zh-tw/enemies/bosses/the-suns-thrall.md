---
title: "太陽的寵臣"
description: "太陽的寵臣是岩靈感首領，造成精神創傷，出現於鬃毛郵報。"
appliesTo: "重返未來：1999，國際版用戶端 111.0.1077（3.9 版）與中國大陸版用戶端 113.0.1422（4.1 版）"
caveat: "等級與生命依關卡而定：同一首領在其他關卡或模式的數值不同。"
lastVerified: 2026-12-09
aliases:
  - "The Sun's Thrall"
  - "太阳的宠臣"
  - "太陽の寵臣"
  - "태양의 충신"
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
| 靈感 | 岩 |
| 創傷類型 | 精神 |
| 出現章節 | [鬃毛郵報](/zh-tw/enemies/manes-bulletin/) |

## 關卡

| 關卡 | 模式 | 等級 | 生命 |
| --- | --- | --- | --- |
| 太陽的寵臣 | 鬃毛郵報 | 洞悉三60級 | 100,000,000 |

## 簡介

> 非現實屬類。體型龐大，與多種異象伴生，永不停止吹奏。人們舉起雙手，迎接太陽王與美好年代的輝光覆蓋當下，直至在號角聲中融入倒影。
>
> 我們活在這樣的年頭——城市從天上來，雨向著天空去。下一樁怪事會是什麼？

## 技能

### 被動

**未褪色的**：受到攻擊後，隱匿度-2（每回合至多觸發5次）；受到克制攻擊後，隱匿度-3（每回合至多觸發2次）；免疫控制狀態，將其改為隱匿度-10；受到【術具】攻擊後，隱匿度-5（每回合至多觸發3次）；自身隱匿度清空後，對方獲得【目擊回合】以及額外分數（獲得額外分數最多4次），【目擊回合】結束後，隱匿度恢復

**將歸來的**：受到主動行動攻擊視為被克制；若技能效果獲得至少1次提升，則在回合結束時，使自身觀測點+1

**尚閃耀的**：回合開始時，移除並賦予敵方全體1層【仰望】狀態，若技能效果獲得1/2次提升，則回合開始賦予敵方全體2/3層【仰望】；受到攻擊後，若攻擊者處於【仰望】，賦予敵方全體1層【仰望】狀態，之後移除攻擊者2層【仰望】狀態

**超脫**：主動行動後，觀測點+1，觀測點滿後，釋放至終的儀式

**福祉**：受到非克制攻擊時，獲得100%暴擊防禦；單次受到傷害不超過30段生命；若已損失20/40/100段生命，受到的本源創傷降低30%/60%/90%，獲得20%/40%/60%最終免傷，獲得0%/40%/60%最終增傷；之後每損失100段生命，獲得5%最終減傷，10%最終增傷（最多獲得6次）；若已損失40/100段生命，自身效果獲得1次/2次提升

**再造**：回合開始時，若不在【目擊回合】中，獲得1層【再造·新】，並同步所有本方單位；11回合及之後，自身額外獲得2層【再造·威力】

### 咒語

**誇耀舊日・1 階**：群體傷害，對敵方全體造成150%精神創傷；命中後若敵人處於【空置】狀態，則額外對其造成當前生命值40%的本源創傷並移除其【空置】，否則賦予其【空置】狀態；若技能效果獲得提升，則創傷倍率提高50%

### 至終的儀式

**復歸輝煌之海**：群體傷害，對敵方全體造成250%精神創傷，賦予敵方全體【保守主義】，持續1回合；若技能效果獲得2次提升，則【保守主義】改為持續2回合

## 狀態

- **術具**：角色標籤帶有\[術具\]的角色
- **目擊回合**：目擊回合中，敵方無法主動行動；進入目擊回合時，戰鬥回合上限隨著提升
- **仰望**：術法威力-15%，儀式威力-15%，造成本源創傷-15%（無法驅散，至多疊加5層）
- **再造·新**：術法威力+5%，儀式威力+5%，受創減免+5%（效果可疊加，不可驅散）
- **再造·威力**：術法威力+5%，儀式威力+5%（效果可疊加，不可驅散）
- **空置**：會使太陽的寵臣對持有者造成額外本源創傷
- **保守主義**：額外行動時，暴擊率降低50%，暴擊創傷降低70%

## 名稱

| 英文 | 簡體中文 | 繁體中文 | 日文 | 韓文 |
| --- | --- | --- | --- | --- |
| The Sun's Thrall | 太阳的宠臣 | 太陽的寵臣 | 太陽の寵臣 | 태양의 충신 |
