---
title: "舊日的榮耀"
description: "舊日的榮耀是獸靈感首領，造成精神創傷，出現於鬃毛郵報。"
appliesTo: "重返未來：1999，國際版用戶端 111.0.1077（3.9 版）與中國大陸版用戶端 113.0.1422（4.1 版）"
caveat: "等級與生命依關卡而定：同一首領在其他關卡或模式的數值不同。"
lastVerified: 2026-12-09
aliases:
  - "Glory Days Manifest"
  - "旧日的荣耀"
  - "旧日の栄光"
  - "지난날의 영광"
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
  - title: "Reverse: 1999 Wiki (Fandom)：Glory Days Manifest (Enemy)，修訂版本 86803"
    url: https://reverse1999.fandom.com/wiki/Glory_Days_Manifest_(Enemy)?oldid=86803
---
| 項目 | 內容 |
| --- | --- |
| 靈感 | 獸 |
| 創傷類型 | 精神 |
| 出現章節 | [鬃毛郵報](/zh-tw/enemies/manes-bulletin/) |

## 關卡

| 關卡 | 模式 | 等級 | 生命 |
| --- | --- | --- | --- |
| 舊日的榮耀 | 鬃毛郵報 | 洞悉三60級 | 100,000,000 |

## 簡介

> 非現實屬類，形如戰士，蝶翼鳥爪，永遠執著於逝去的榮耀。
>
> ”但枯萎的龍舌蘭知道，化作蝴蝶不過是燒成碎片；但血腥的蜂蜜知道，化作蜂鳥只是凱旋的謊言。“
>
> 他們說，榮耀是太陽的血，滴落在黑曜石的鋒尖上。

## 技能

### 被動

**不屈者反擊**：受到攻擊後，隱匿度-2（每回合至多觸發5次）；受到克制攻擊後，隱匿度-3（每回合至多觸發2次）；獲得控制狀態時，隱匿度-10；受到【屬性提升】【狀態增益】種類大於6/8的單位攻擊時，隱匿度-3/6（每回合最多生效6次）；自身隱匿度清空後，對方獲得【目擊回合】以及額外分數（獲得額外分數最多4次），【目擊回合】結束後，隱匿度恢復

**殉道者矢志**：友方死亡時，自身獲得1層【據守】

**重義者偏執**：攻擊時，若目標【屬性提升】【狀態增益】數量低於8/6，穿透率提升10%/20%；回合結束時，若本回合未行動過，獲得1層【鬱憤】

**超脫**：主動行動後，觀測點+1，觀測點滿後，釋放至終的儀式

**福祉**：受到非克制攻擊時，獲得100%暴擊防禦；單次受到傷害不超過30段生命；若已損失20/40/100段生命，受到的本源創傷降低30%/60%/90%，獲得20%/40%/60%最終免傷，獲得0%/40%/60%最終增傷；之後每損失100段生命，獲得5%最終減傷，10%最終增傷（最多獲得6次）；若已損失40/100段生命，自身效果獲得1次/2次提升

**再造**：回合開始時，若不在【目擊回合】中，獲得1層【再造·新】，並同步所有本方單位；11回合及之後，自身額外獲得2層【再造·威力】

### 咒語

**怯懦者罹難・1 階**：單體攻擊，造成200%精神創傷，自身能力獲得1次/2次提升時，額外造成50%/100%精神創傷；若場上不存在殊榮的遺影，則重新進行召喚

**英勇者加冕・1 階**：單體增強，每存在1名友方，自身獲得1層【荊棘】；若場上不存在盛譽的葬儀，則重新進行召喚

### 至終的儀式

**無畏者衝鋒**：群體攻擊，對敵方全體造成300%精神創傷，若主目標【屬性提升】【狀態增益】數量低於8，使其獲得1層【麻痹】，自身能力獲得1次/2次提升時，額外造成50%/100%精神創傷；目標持有6/8種【屬性提升】【狀態增益】時，降低100%/200%精神創傷

## 狀態

- **目擊回合**：目擊回合中，敵方無法主動行動；進入目擊回合時，戰鬥回合上限隨著提升
- **據守**：暴擊防禦提升3%，最多疊加10層；
- **鬱憤**：精神防禦，現實防禦，抗暴率-5%，最多疊加5層；
- **再造·新**：術法威力+5%，儀式威力+5%，受創減免+5%（效果可疊加，不可驅散）
- **再造·威力**：術法威力+5%，儀式威力+5%（效果可疊加，不可驅散）
- **荊棘**：反彈對方自身攻擊\*15%的本源創傷（可以疊加，最多疊加50層，不可驅散）
- **麻痹**：疊加到2層時，變為眩暈或使已存在的眩暈持續時間+1

## 名稱

| 英文 | 簡體中文 | 繁體中文 | 日文 | 韓文 |
| --- | --- | --- | --- | --- |
| Glory Days Manifest | 旧日的荣耀 | 舊日的榮耀 | 旧日の栄光 | 지난날의 영광 |
