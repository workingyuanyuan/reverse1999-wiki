---
title: "信仰的移位·Ⅱ型"
description: "信仰的移位·Ⅱ型是首領，造成精神創傷，出現於鬃毛郵報。"
appliesTo: "重返未來：1999，國際版用戶端 111.0.1077（3.9 版）與中國大陸版用戶端 113.0.1422（4.1 版）"
caveat: "信仰的移位·Ⅱ型的技能依關卡而異。"
lastVerified: 2026-12-09
aliases:
  - "Distortion of Faith Type II"
  - "信仰の変遷・Ⅱ型"
  - "신앙의 이동·Ⅱ형"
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
| 信仰的移位·Ⅱ型 | 鬃毛郵報 | 洞悉三60級 | 200,000,000 | 1 |
| 信仰的移位·Ⅱ型 | 鬃毛郵報活動模式 | 洞悉三60級 | 200,000,000 | 2 |

## 簡介

> 非現實屬類，更加輕柔，更加黏稠，就像你夢中最渴求的歸宿。是啊，你表示過拒絕，但你感受到手指探入你的眼窩、腦髓與骨節，似曾相識，而又嶄新。
>
> 噓，藍色，新的藍色，一個藍色的夢。

## 技能組 1

信仰的移位·Ⅱ型・鬃毛郵報

### 被動

**眾目所歸**：每回合開始，賦予敵方隨機單體【迷亂】狀態；靈感耐受度清空後，失去2段生命，1回合後回復全部靈感耐受度

**盲目虔誠**：每回合結束時，獲得8層【虔信】，自身能力獲得2次提升時，額外獲得2層【虔信】；【虔信】到達40層時，移除自身全部的【虔信】立刻釋放【迷亂擾動】

**真誠禱告**：敵方使用減益類型咒語時，獲得1層【禱言迴響】，持續3回合；回合結束時，若敵方本回合使用超過5張減益咒語，自身受創減免-50%，持續1回合

**超脫**：主動行動後，觀測點+1，觀測點滿後，釋放至終的儀式

**福祉**：單次受到傷害不超過30段生命；若已損失20/40/100段生命，受到的本源創傷降低30%/60%/90%，獲得20%/40%/60%最終免傷，獲得0%/40%/60%最終增傷；之後每損失100段生命，獲得5%最終減傷，10%最終增傷（最多獲得6次）；若已損失40/100段生命，自身效果獲得1次/2次提升

**再造**：回合開始時，若不處於靈感脆弱狀態，獲得1層【再造·新】，並同步所有本方單位；11回合及之後，自身額外獲得2層【再造·威力】

**控制免疫**：不會受到【控制】的影響

### 咒語

**崇敬浪潮・1 階**：群體攻擊，對2名敵人造成200%精神創傷；攻擊後獲得1層【堅固】和1層【激昂】，自身能力獲得至少1次提升時，額外獲得1層【堅固】和1層【激昂】

**樂園裂隙・1 階**：群體攻擊，對敵方全體造成100%精神創傷；攻擊後賦予目標1層【崩潰】狀態，自身能力獲得至少1次提升時，額外賦予1層【崩潰】

### 至終的儀式

**迷狂信仰復歸**：群體攻擊，對敵方全體造成160%精神創傷；攻擊後獲得【虔信昇華】，持續3回合，【虔信昇華】：回合結束時，每存在一名未處於【控制】狀態的友方，獲得2層【虔信】

## 技能組 2

信仰的移位·Ⅱ型・鬃毛郵報活動模式

### 被動

**眾目所歸**：每回合開始，賦予敵方隨機單體【迷亂】狀態；靈感耐受度清空後，失去2段生命，1回合後回復全部靈感耐受度

**盲目虔誠**：每回合結束時，獲得8層【虔信】，自身能力獲得2次提升時，額外獲得2層【虔信】；【虔信】到達40層時，移除自身全部的【虔信】立刻釋放【迷亂擾動】

**真誠禱告**：敵方使用減益類型咒語時，獲得1層【禱言迴響】，持續3回合；回合結束時，若敵方本回合使用超過5張減益咒語，自身受創減免-50%，持續1回合

**超脫**：主動行動後，觀測點+1，觀測點滿後，釋放至終的儀式

**福祉**：單次受到傷害不超過60段生命；若已損失30/60/120段生命，受到的本源創傷降低30%/60%/96%，獲得20%/40%/60%最終免傷，獲得0%/40%/60%最終增傷；之後每損失80段生命，獲得5%最終減傷，10%最終增傷（最多獲得7次）；若已損失40/100段生命，自身效果獲得1次/2次提升

**再造**：回合開始時，若不處於靈感脆弱狀態，獲得1層【再造·新】，並同步所有本方單位；11回合及之後，自身額外獲得2層【再造·威力】

**控制免疫**：不會受到【控制】的影響

### 咒語

**崇敬浪潮・1 階**：群體攻擊，對2名敵人造成200%精神創傷；攻擊後獲得1層【堅固】和1層【激昂】，自身能力獲得至少1次提升時，額外獲得1層【堅固】和1層【激昂】

**樂園裂隙・1 階**：群體攻擊，對敵方全體造成100%精神創傷；攻擊後賦予目標1層【崩潰】狀態，自身能力獲得至少1次提升時，額外賦予1層【崩潰】

### 至終的儀式

**迷狂信仰復歸**：群體攻擊，對敵方全體造成160%精神創傷；攻擊後獲得【虔信昇華】，持續3回合，【虔信昇華】：回合結束時，每存在一名未處於【控制】狀態的友方，獲得2層【虔信】

## 狀態

- **迷亂**：回合開始時，獲得1張咒語【應當無言】，回合結束時，若剩餘咒語中存在【應當無言】，隨機凍結兩張咒語
- **虔信**：到達40層時，移除自身全部的【虔信】立刻釋放【迷亂擾動】
- **迷亂擾動**：群體攻擊，對敵方全體造成300%精神創傷，每有1層【禱言迴響】，額外減少10%精神創傷，自身能力獲得2次提升時，額外造成200%的精神傷害
- **禱言迴響**：受創減免-2%，可疊加10層，存在【禱言迴響】時，【迷亂擾動】的傷害會被降低
- **再造·新**：術法威力+5%，儀式威力+5%，受創減免+5%（效果可疊加，不可驅散）
- **再造·威力**：術法威力+5%，儀式威力+5%（效果可疊加，不可驅散）
- **控制**：眩暈，石化，噩夢，冰凍，繳械，緘默，封印等限制角色行動的效果
- **堅固**：被攻擊時，受創減免+25%（生效後減少1層）
- **激昂**：攻擊時，創傷加成+50%（生效後減少1層）
- **崩潰**：暴擊率-30%，暴擊創傷-30%，受創減免-15%（可疊加，成為增益咒語的目標後移除1層，釋放增益咒語後移除3層）
- **虔信昇華**：回合結束時，每存在一名未處於【控制】狀態的友方，獲得2層【虔信】
- **應當無言**：減益咒語，我方隨機單體獲得【繳械】（2回合）
- **繳械**：無法使用攻擊類普通咒語

## 名稱

| 英文 | 簡體中文 | 繁體中文 | 日文 | 韓文 |
| --- | --- | --- | --- | --- |
| Distortion of Faith Type II | 信仰的移位·Ⅱ型 | 信仰的移位·Ⅱ型 | 信仰の変遷・Ⅱ型 | 신앙의 이동·Ⅱ형 |
