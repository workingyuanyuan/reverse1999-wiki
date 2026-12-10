---
title: "歌靈魅影·輕吟調"
description: "歌靈魅影·輕吟調是靈靈感首領，造成精神創傷，出現於 6TH。"
appliesTo: "重返未來：1999，國際版用戶端 111.0.1077（3.9 版）與中國大陸版用戶端 113.0.1422（4.1 版）"
caveat: "等級與生命依關卡而定：同一首領在其他關卡或模式的數值不同。"
lastVerified: 2026-12-09
aliases:
  - "Singing Phantom - Recitativo"
  - "歌灵魅影·轻吟调"
  - "オペラ座の霊・詠唱"
  - "오페라의 유령·속삭임"
sources:
  - title: "re1999-data，中國大陸版用戶端 113.0.1422：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data，中國大陸版用戶端 113.0.1422：CharacterDataConfig.lua（敵人的生命）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data-global，國際版用戶端 111.0.1077：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json與各語言的文字"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
  - title: "Reverse: 1999 Story Compendium，commit 32bb097：主線關卡的順序（關卡代號）"
    url: https://github.com/VioletWilde/Reverse1999-Story-Compendium/tree/32bb0978c14b933df871cfc60f745fd2b5af9d6c
---
| 項目 | 內容 |
| --- | --- |
| 靈感 | 靈 |
| 創傷類型 | 精神 |
| 出現章節 | [6TH 今夜星光燦爛](/zh-tw/enemies/6th/) |

## 關卡

| 關卡 | 模式 | 等級 | 生命 |
| --- | --- | --- | --- |
| 6TH-24 | 故事模式 | 洞悉三1級 | 43,146 |
| 6TH-24 | 厄險模式 | 洞悉三30級 | 48,573 |

## 簡介

> 那歇斯底里之人，所喚可憐可吟之靈。
>
> 開幕之時，她遮住面容，令世人無跡可尋；她雙目虔誠，為陶醉而陶醉，為哀號而哀號。

## 技能

### 被動

**控制免疫**：不會受到【控制】的影響

**連續行動Ⅰ**：行動點+1

**仇恨之火**：被攻擊後，自身和傷害來源獲得3層【燃燒】；若此咒語為2/3階則自身額外獲得5層【燃燒】。

**心靈餘燼**：被攻擊時受到傷害降低50%。回合開始時，若自身【燃燒】層數達到30層，則陷入【餘燼】狀態2回合，同時驅散己方術陣及敵方全體的【狀態異常】

**淒美腔調**：進入戰鬥及之後每4回合開始時，佈設術陣【淒美開幕】。回合結束時進行一次群體攻擊：對敵方全體造成150%現實創傷，攻擊後賦予目標1層【冰焰】

### 咒語

**美妙將臨・1 階**：單體攻擊，造成150%現實創傷；攻擊後賦予目標2層【冰焰】

**舞蝶如夢・1 階**：群體攻擊，對2名敵方造成100%現實創傷；攻擊後賦予目標1層【冰焰】

### 至終的儀式

**滿園鮮花凋零**：群體攻擊，對敵方全體造成200%現實創傷；攻擊後賦予目標3層【冰焰】

## 狀態

- **控制**：眩暈，石化，噩夢，冰凍，繳械，緘默，封印等限制角色行動的效果
- **燃燒**：受到治療效果降低15%（效果不疊加)；回合結束時受到基於攜帶者攻擊\*4%的本源創傷（效果可疊加，最多可疊加30層，多層燃燒僅視為1個【狀態異常】，生效後扣除一半層數)
- **餘燼**：無法行動，受到傷害提升100%，不會獲得【燃燒】。回合結束時受到自身攻擊\*120%的本源創傷
- **淒美開幕**：敵方角色回合開始時獲得2層【冰焰】
- **冰焰**：受到本源創傷提升10%（可以疊加）

## 名稱

| 英文 | 簡體中文 | 繁體中文 | 日文 | 韓文 |
| --- | --- | --- | --- | --- |
| Singing Phantom - Recitativo | 歌灵魅影·轻吟调 | 歌靈魅影·輕吟調 | オペラ座の霊・詠唱 | 오페라의 유령·속삭임 |
