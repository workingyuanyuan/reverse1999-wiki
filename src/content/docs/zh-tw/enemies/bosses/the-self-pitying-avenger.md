---
title: "自我同情者"
description: "自我同情者是首領，造成精神創傷，出現於鬃毛郵報。"
appliesTo: "重返未來：1999，國際版用戶端 111.0.1077（3.9 版）與中國大陸版用戶端 113.0.1422（4.1 版）"
caveat: "等級與生命依關卡而定：同一首領在其他關卡或模式的數值不同。"
lastVerified: 2026-12-09
aliases:
  - "The Self-Pitying Avenger"
  - "自己憐憫者"
  - "자기연민자"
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

| 關卡 | 模式 | 等級 | 生命 |
| --- | --- | --- | --- |
| 自我同情者 | 鬃毛郵報 | 洞悉三60級 | 100,000,000 |

## 簡介

> 非現實屬類，由不可辨別的呼喚構成，於封閉的球體內，傳揚的都是自己的回音。
>
> “光榮的、偉大的、先進的、表率的、聲勢浩大的、永垂不朽的——屬於死者的徽章。”
>
> 你要走得更遠一些，更遠一些。

## 技能

### 被動

**聲勢浩大**：進入戰鬥時，獲得1層【靈薄體】；回合開始時，每有1層【靈薄體】，獲得1層【振聲宣告】；回合開始時，若自身技能效果獲得2次提升並自身不處於靈感脆弱狀態，獲得2層【振聲宣告】

**捏造助理**：回合結束時，輪流召喚扭曲的觀點和躁動的情緒，若不存在友方則改為同時召喚，並失去1層【靈薄體】

**失聲**：進入靈感脆弱狀態時損失生命，並使敵方【心靈動搖】減少1回合，2回合後恢復

回合開始時，若從靈感脆弱中恢復，則將自身靈感薄弱點從星/岩中切換

**超脫**：主動行動後，觀測點+1，觀測點滿後，釋放至終的儀式

**控制免疫**：不會受到【控制】的影響

**再造**：回合開始時，若不處於韌性擊破狀態，獲得1層【再造·新】，並同步所有本方單位；11回合及之後，自身額外獲得2層【再造·威力】

**福祉**：單次受到傷害不超過30段生命；若已損失20/40/100段生命，受到的本源創傷降低30%/60%/90%，獲得20%/40%/60%最終免傷，獲得0%/40%/60%最終增傷；之後每損失100段生命，獲得5%最終減傷，10%最終增傷（最多獲得6次）；若已損失40/100段生命，自身效果獲得1次/2次提升

### 咒語

**一切實現之前・1 階**：群體攻擊，對敵方全體造成200%精神創傷，若技能效果獲得1次提升，額外造成100%精神創傷；之後若擁有5層【振聲宣告】，則消耗5層【振聲宣告】額外追加技能2攻擊

**一切遺忘之後・1 階**：群體攻擊，對敵方全體造成150%精神創傷，若技能效果獲得1次提升，額外造成100%精神創傷；命中後賦予敵方全體1層【心靈動搖】，持續2回合；之後若擁有5層【振聲宣告】，則消耗5層【振聲宣告】額外追加技能1攻擊

### 至終的儀式

**齊步向明天**：群體攻擊，對敵方全體造成400%精神創傷，消耗所有的【靈薄體】，每一層提高100%創傷倍率並賦予敵方全體2層【心靈動搖】，持續2回合；之後獲得1層【靈薄體】，若技能效果獲得2次提升，則改為獲得2層【靈薄體】

## 狀態

- **靈薄體**：抗暴率+40%，暴擊防禦+40%，受到本源創傷降低40%（不可驅散，至多疊加2層）
- **振聲宣告**：疊加至5層後，自我同情者會追加額外攻擊（至多疊加5層）
- **心靈動搖**：回合結束時失去10%最大生命（無法驅散，最多疊加5層，每層獨立計算持續時間，每回合1次，受到治療咒語影響後減少1回合）
- **控制**：眩暈，石化，噩夢，冰凍，繳械，緘默，封印等限制角色行動的效果
- **再造·新**：術法威力+5%，儀式威力+5%，受創減免+5%（效果可疊加，不可驅散）
- **再造·威力**：術法威力+5%，儀式威力+5%（效果可疊加，不可驅散）

## 名稱

| 英文 | 簡體中文 | 繁體中文 | 日文 | 韓文 |
| --- | --- | --- | --- | --- |
| The Self-Pitying Avenger | 自我同情者 | 自我同情者 | 自己憐憫者 | 자기연민자 |
