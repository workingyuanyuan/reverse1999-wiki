---
title: "超限的囚徒·Ⅱ型"
description: "超限的囚徒·Ⅱ型是首領，造成精神創傷，出現於鬃毛郵報。"
appliesTo: "重返未來：1999，國際版用戶端 111.0.1077（3.9 版）與中國大陸版用戶端 113.0.1422（4.1 版）"
caveat: "超限的囚徒·Ⅱ型的技能依關卡而異。"
lastVerified: 2026-12-09
aliases:
  - "Captive of Transcendentality Type II"
  - "超越の囚人・Ⅱ型"
  - "한계 초월의 죄수·Ⅱ형"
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
| 超限的囚徒·Ⅱ型 | 鬃毛郵報 | 洞悉三60級 | 200,000,000 | 1 |
| 超限的囚徒·Ⅱ型 | 鬃毛郵報活動模式 | 洞悉三60級 | 200,000,000 | 2 |

## 簡介

> 非現實屬類，它存在於文字與文字之間、牆角不起眼的裂隙中、鏡子背面、一粒塵埃，以及一片枯萎的玫瑰花瓣上。
>
> “它並無意義，是的，我們總試圖在無意義中尋求意義，藉以填滿長到可以被稱為無限，又短到轉瞬即逝的生命。”

## 技能組 1

超限的囚徒·Ⅱ型・鬃毛郵報

### 被動

**有問無答**：回合結束敵方獲得【回答】3層，受到群體/單體攻擊後移除攻擊者1/2層【回答】

**意識干涉**：敵方受到攻擊時，在該次攻擊中每損失25%最大生命時，獲得1層【麻痹】【洗腦】

**多重顧問的桎梏**：每回合結束時，獲得5層【禮儀】，自身能力獲得1/2次提升時，額外獲得5/10層【禮儀】；受到單體至終的儀式攻擊後，失去5層【禮儀】

**超脫**：主動行動後，觀測點+1，觀測點滿後，釋放至終的儀式

**控制免疫**：不會受到【控制】的影響

**福祉**：單次受到傷害不超過60段生命；若已損失20/40/100段生命，受到的本源創傷降低30%/60%/90%，獲得20%/40%/60%最終免傷，獲得0%/40%/60%最終增傷；之後每損失100段生命，獲得5%最終減傷，10%最終增傷（最多獲得6次）；若已損失40/100段生命，自身效果獲得1次/2次提升

**再造**：回合開始時，若不處於韌性擊破狀態，獲得1層【再造·新】，並同步所有本方單位；11回合及之後，自身額外獲得2層【再造·威力】

### 咒語

**夢境的邊緣・1 階**：單體攻擊，對1名敵人造成300%精神創傷；賦予目標1層【洗腦】，持續2回合；自身能力獲得1/2次提升時，額外造成100%/200%精神創傷

**現實的虛妄・1 階**：單體攻擊，對1名敵人造成300%精神創傷；並額外附加1層【麻痹】；自身能力獲得1/2次提升時，額外附加1/2層【麻痹】

### 至終的儀式

**自我指涉的悖論**：單體攻擊，對1名敵人造成400%精神創傷；賦予目標【思辨】狀態，持續1回合；自身能力獲得2次提升時，額外造成100%精神創傷

## 技能組 2

超限的囚徒·Ⅱ型・鬃毛郵報活動模式

### 被動

**有問無答**：回合結束敵方獲得【回答】3層，受到群體/單體攻擊後移除攻擊者1/2層【回答】

**意識干涉**：敵方受到攻擊時，在該次攻擊中每損失25%最大生命時，獲得1層【麻痹】【洗腦】

**多重顧問的桎梏**：每回合結束時，獲得5層【禮儀】，自身能力獲得1/2次提升時，額外獲得5/10層【禮儀】；受到單體至終的儀式攻擊後，失去5層【禮儀】

**超脫**：主動行動後，觀測點+1，觀測點滿後，釋放至終的儀式

**控制免疫**：不會受到【控制】的影響

**福祉**：單次受到傷害不超過60段生命；若已損失30/60/120段生命，受到的本源創傷降低30%/60%/96%，獲得20%/40%/60%最終免傷，獲得0%/40%/60%最終增傷；之後每損失80段生命，獲得5%最終減傷，10%最終增傷（最多獲得7次）；若已損失40/100段生命，自身效果獲得1次/2次提升

**再造**：回合開始時，若不處於韌性擊破狀態，獲得1層【再造·新】，並同步所有本方單位；11回合及之後，自身額外獲得2層【再造·威力】

### 咒語

**夢境的邊緣・1 階**：單體攻擊，對1名敵人造成300%精神創傷；賦予目標1層【洗腦】，持續2回合；自身能力獲得1/2次提升時，額外造成100%/200%精神創傷

**現實的虛妄・1 階**：單體攻擊，對1名敵人造成300%精神創傷；並額外附加1層【麻痹】；自身能力獲得1/2次提升時，額外附加1/2層【麻痹】

### 至終的儀式

**自我指涉的悖論**：單體攻擊，對1名敵人造成400%精神創傷；賦予目標【思辨】狀態，持續1回合；自身能力獲得2次提升時，額外造成100%精神創傷

## 狀態

- **回答**：術法威力-5%，儀式威力-5%（可疊加，至多疊加20層）
- **麻痹**：疊加到2層時，變為眩暈或使已存在的眩暈持續時間+1
- **洗腦**：最大生命-20%（可疊加4層，分別計算回合數）
- **禮儀**：儀式威力提升3%（效果可疊加，最多疊加100層，不可驅散，釋放至終的儀式後消失）
- **控制**：眩暈，石化，噩夢，冰凍，繳械，緘默，封印等限制角色行動的效果
- **再造·新**：術法威力+5%，儀式威力+5%，受創減免+5%（效果可疊加，不可驅散）
- **再造·威力**：術法威力+5%，儀式威力+5%（效果可疊加，不可驅散）
- **思辨**：創傷加成-200%；主動使用咒語後，激情+1

## 名稱

| 英文 | 簡體中文 | 繁體中文 | 日文 | 韓文 |
| --- | --- | --- | --- | --- |
| Captive of Transcendentality Type II | 超限的囚徒·Ⅱ型 | 超限的囚徒·Ⅱ型 | 超越の囚人・Ⅱ型 | 한계 초월의 죄수·Ⅱ형 |
