---
title: "毀滅的履帶"
description: "毀滅的履帶是星靈感首領，造成現實創傷，出現於鬃毛郵報。"
appliesTo: "重返未來：1999，國際版用戶端 111.0.1077（3.9 版）與中國大陸版用戶端 113.0.1422（4.1 版）"
caveat: "等級與生命依關卡而定：同一首領在其他關卡或模式的數值不同。"
lastVerified: 2026-12-09
aliases:
  - "Caterpillar of Destruction"
  - "毁灭的履带"
  - "破滅の履帯"
  - "괴멸의 궤도"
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
| 靈感 | 星 |
| 創傷類型 | 現實 |
| 出現章節 | [鬃毛郵報](/zh-tw/enemies/manes-bulletin/) |

## 關卡

| 關卡 | 模式 | 等級 | 生命 |
| --- | --- | --- | --- |
| 毀滅的履帶 | 鬃毛郵報 | 洞悉三60級 | 100,000,000 |

## 技能

### 被動

**超脫**：主動行動後，觀測點+1，觀測點滿後，釋放至終的儀式

**福祉**：受到非克制攻擊時，獲得100%暴擊防禦；單次受到傷害不超過30段生命；若已損失20/40/100段生命，受到的本源創傷降低30%/60%/90%，獲得20%/40%/60%最終免傷，獲得0%/40%/60%最終增傷；之後每損失100段生命，獲得5%最終減傷，10%最終增傷（最多獲得6次）；若已損失40/100段生命，自身效果獲得1次/2次提升

**再造**：回合開始時，若不在【目擊回合】中，獲得1層【再造·新】，並同步所有本方單位；11回合及之後，自身額外獲得2層【再造·威力】

**硝煙雨**：受到攻擊後，隱匿度-2（每回合至多觸發5次）；受到克制攻擊後，隱匿度-3（每回合至多觸發2次）；免疫控制狀態，將其改為隱匿度-10；受到群體攻擊且為克制攻擊後，隱匿度-2（每回合至多觸發6次）；自身隱匿度清空後，對方獲得【目擊回合】以及額外分數（獲得額外分數最多4次），【目擊回合】結束後，隱匿度恢復

**增援**：回合開始時，召喚2名毀滅的信徒；自身能力獲得至少1次提升時，改為召喚1名毀滅的信徒和1名毀滅的獵犬。友軍退場時獲得【不甘咆哮】，疊加至8層時獲得【暴露】，並移除當前最高級別的【強化彈頭】

**戰壕掩護**：受到非克制的單體攻擊時，受創減免提升25%；回合開始時，獲得1層【掩護】；自身能力獲得2次提升時，額外獲得1層【掩護】

### 咒語

**火力覆蓋・1 階**：群體攻擊，對全體敵方造成200%現實創傷

自身能力獲得至少1次提升時，額外造成80%現實創傷；

自身能力獲得2次提升時，獲得1層【快速裝填】

**無盡彈藥・1 階**：自我吟誦，獲得吟誦狀態並按順序裝填1種【強化彈頭】；

自身能力獲得至少1次提升時，賦予我方全體1層【掩護】

### 至終的儀式

**戰爭轟鳴曲**：群體攻擊，對2名敵方目標造成450%的現實創傷，若目標處於【狀態異常】【控制】中，則額外造成目標20%最大生命值的本源傷害；

自身能力獲得至少1次提升時，額外造成150%現實創傷且移除目標的【掩護】；

自身能力獲得2次提升時，本次攻擊獲得50%創傷加成

## 狀態

- **目擊回合**：目擊回合中，敵方無法主動行動；進入目擊回合時，戰鬥回合上限隨著提升
- **再造·新**：術法威力+5%，儀式威力+5%，受創減免+5%（效果可疊加，不可驅散）
- **再造·威力**：術法威力+5%，儀式威力+5%（效果可疊加，不可驅散）
- **不甘咆哮**：疊加至8層時獲得【暴露】，並解除當前最高級別的【強化彈頭】
- **暴露**：獲得時驅散攜帶的【掩護】，受創減免-70%
- **強化彈頭**：共有4種：【強化彈頭Ⅰ】【強化彈頭Ⅱ】【強化彈頭Ⅲ】【強化彈頭Ⅳ】；裝填時低級彈頭優先，移除時高級彈頭優先
- **掩護**：獲得時驅散攜帶的【暴露】，每層受創減免+30%，受擊後減少1層，最多可疊加3層
- **快速裝填**：回合結束時，釋放1次【無盡彈藥】(效果可疊加，不可驅散，最多疊加2層)
- **控制**：眩暈，石化，噩夢，冰凍，繳械，緘默，封印等限制角色行動的效果
- **強化彈頭Ⅰ**：攻擊後，使目標受創減免降低20%，持續2回合；釋放至終的儀式後移除該彈頭
- **強化彈頭Ⅱ**：攻擊後，賦予目標1層【虛弱】；釋放至終的儀式後移除該彈頭
- **強化彈頭Ⅲ**：攻擊後，賦予目標1層【麻痹】；釋放至終的儀式後移除該彈頭
- **強化彈頭Ⅳ**：攻擊時，自身穿透率+30%；釋放至終的儀式後移除該彈頭
- **無盡彈藥**：自我吟誦，獲得吟誦狀態並按順序裝填1種【強化彈頭】；

  自身能力提升1次時，賦予我方全體1層【掩護】
- **虛弱**：攻擊時，創傷加成-25%（生效後減少1層）
- **麻痹**：疊加到2層時，變為眩暈或使已存在的眩暈持續時間+1

## 名稱

| 英文 | 簡體中文 | 繁體中文 | 日文 | 韓文 |
| --- | --- | --- | --- | --- |
| Caterpillar of Destruction | 毁灭的履带 | 毀滅的履帶 | 破滅の履帯 | 괴멸의 궤도 |
