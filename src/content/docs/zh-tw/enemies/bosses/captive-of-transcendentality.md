---
title: "超限的囚徒"
description: "超限的囚徒是靈靈感首領，造成精神創傷，出現於鬃毛郵報。"
appliesTo: "重返未來：1999，國際版用戶端 111.0.1077（3.9 版）與中國大陸版用戶端 113.0.1422（4.1 版）"
caveat: "等級與生命依關卡而定：同一首領在其他關卡或模式的數值不同。"
lastVerified: 2026-12-09
aliases:
  - "Captive of Transcendentality"
  - "超越の囚人"
  - "한계 초월의 죄수"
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
  - title: "Reverse: 1999 Wiki (Fandom)：Captive of Transcendentality (Enemy)，修訂版本 87123"
    url: https://reverse1999.fandom.com/wiki/Captive_of_Transcendentality_(Enemy)?oldid=87123
---
| 項目 | 內容 |
| --- | --- |
| 靈感 | 靈 |
| 創傷類型 | 精神 |
| 出現章節 | [鬃毛郵報](/zh-tw/enemies/manes-bulletin/) |

## 關卡

| 關卡 | 模式 | 等級 | 生命 |
| --- | --- | --- | --- |
| 超限的囚徒 | 鬃毛郵報 | 洞悉三60級 | 100,000,000 |

## 簡介

> 非現實屬類，它存在於文字與文字之間、牆角不起眼的裂隙中、鏡子背面、一粒塵埃，以及一片枯萎的玫瑰花瓣上。
>
> “它並無意義，是的，我們總試圖在無意義中尋求意義，藉以填滿長到可以被稱為無限，又短到轉瞬即逝的生命。”

## 技能

### 被動

**文學交流**：受到攻擊後，隱匿度-2（每回合至多觸發5次）；受到克制攻擊後，隱匿度-3（每回合至多觸發2次）；免疫控制狀態，將其改為隱匿度-10；成為主動釋放的單體非儀式咒語的目標後，隱匿度-5；自身隱匿度清空後，對方獲得【目擊回合】以及額外分數（獲得額外分數最多4次），【目擊回合】結束後，隱匿度恢復

**有問必答**：受到攻擊時，攻擊方術法威力-30%，受到單體額外行動攻擊時，攻擊方儀式威力+30%；回合結束時，若不在【目擊回合】中，賦予敵方全體3層【回答】狀態；受到群體/單體攻擊後，移除攻擊者1/2層【回答】

**多重顧問的局限**：回合結束時，若不在【目擊回合】中，賦予自身5層【禮儀】；自身能力獲得1次/2次提升時，改為獲得10/20層；受到單體至終的儀式攻擊後，失去5層【禮儀】

**超脫**：主動行動後，觀測點+1，觀測點滿後，釋放至終的儀式

**福祉**：受到非克制攻擊時，獲得100%暴擊防禦；單次受到傷害不超過30段生命；若已損失20/40/100段生命，受到的本源創傷降低30%/60%/90%，獲得20%/40%/60%最終免傷，獲得0%/40%/60%最終增傷；之後每損失100段生命，獲得5%最終減傷，10%最終增傷（最多獲得6次）；若已損失40/100段生命，自身效果獲得1次/2次提升

**再造**：回合開始時，若不在【目擊回合】中，獲得1層【再造·新】，並同步所有本方單位；11回合及之後，自身額外獲得2層【再造·威力】

### 咒語

**理念的裂隙・1 階**：群體攻擊，對2名敵人造成250%精神創傷；賦予目標1層【洗腦】，持續2回合；自身能力獲得至少1次提升時，額外造成100%精神創傷

**存在的消散・1 階**：群體攻擊，對2名敵人造成250%精神創傷；並額外造成目標已損失生命20%的本源創傷；自身能力獲得至少1次提升時，額外造成100%精神創傷

### 至終的儀式

**無限遞迴的答案**：群體攻擊，對所有敵人造成250%精神創傷；賦予目標【思辨】狀態，持續1回合；自身能力獲得2次提升時，額外造成100%精神創傷

## 狀態

- **目擊回合**：目擊回合中，敵方無法主動行動；進入目擊回合時，戰鬥回合上限隨著提升
- **回答**：術法威力-5%，儀式威力-5%（可疊加，至多疊加20層）
- **禮儀**：儀式威力提升3%（效果可疊加，最多疊加100層，不可驅散，釋放至終的儀式後消失）
- **再造·新**：術法威力+5%，儀式威力+5%，受創減免+5%（效果可疊加，不可驅散）
- **再造·威力**：術法威力+5%，儀式威力+5%（效果可疊加，不可驅散）
- **洗腦**：最大生命-20%（可疊加4層，分別計算回合數）
- **思辨**：創傷加成-200%；主動使用咒語後，激情+1

## 名稱

| 英文 | 簡體中文 | 繁體中文 | 日文 | 韓文 |
| --- | --- | --- | --- | --- |
| Captive of Transcendentality | 超限的囚徒 | 超限的囚徒 | 超越の囚人 | 한계 초월의 죄수 |
