---
title: "重塑之手·阿尼姆斯"
description: "重塑之手·阿尼姆斯是智靈感首領，造成現實創傷，出現於深眠域。"
appliesTo: "重返未來：1999，國際版用戶端 111.0.1077（3.9 版）與中國大陸版用戶端 113.0.1422（4.1 版）"
caveat: "等級與生命依關卡而定：同一首領在其他關卡或模式的數值不同。"
lastVerified: 2026-12-09
aliases:
  - "Manus Vindictae - Animus"
  - "アニムス"
  - "재건의 손·아니무스"
sources:
  - title: "re1999-data，中國大陸版用戶端 113.0.1422：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data，中國大陸版用戶端 113.0.1422：CharacterDataConfig.lua（敵人的生命）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data，中國大陸版用戶端 113.0.1422：WeekwalkElementInfoMO.lua（深眠域）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk/model/WeekwalkElementInfoMO.lua
  - title: "re1999-data-global，國際版用戶端 111.0.1077：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.json與各語言的文字"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| 項目 | 內容 |
| --- | --- |
| 靈感 | 智 |
| 創傷類型 | 現實 |
| 出現章節 | [深眠域](/zh-tw/enemies/limbo/) |

## 關卡

| 關卡 | 模式 | 等級 | 生命 |
| --- | --- | --- | --- |
| 第 52 期 EX-7・戰鬥 2 | 深眠域 | 洞悉三45級 | 374,263 |

## 簡介

> 將重塑之手理念貫徹始終的忠實使徒。
>
> 她冷靜克制、她深謀遠慮；她忠於復甦之母，是其最初的侍奉者之一；她將自己的一生獻給了這片冰原。
>
> 只不過，無人見證她的血與淚，而更多人只會把她的提點視作久居南極者的狂人絮語。

## 技能

### 被動

**盲從**：回合結束時，賦予自身【頌禱】狀態，持續1回合；受到單體至終的儀式攻擊後，失去【頌禱】狀態

**樂園迴響**：回合開始時，賦予隨機敵方目標【樂園迴響】狀態1回合；回合結束時，此目標每擁有2種或2層【狀態異常】，對其使用一次【守護聖所】，每回合最多觸發3次

### 咒語

**守護聖所・1 階**：單體攻擊，造成200%現實創傷；【頌禱】狀態下額外使目標受到傷害提升20%，持續2回合

**守護聖所・2 階**：單體攻擊，造成250%現實創傷；【頌禱】狀態下額外使目標受到傷害提升20%，持續2回合

**統籌儀式・1 階**：群體攻擊，對2名敵方造成150%現實創傷；隨機賦予目標【狀態異常集合】中的2種，持續2回合；【頌禱】狀態下額外隨機賦予目標【狀態異常集合】中的1種，持續2回合

**統籌儀式・2 階**：群體攻擊，對2名敵方造成225%現實創傷；隨機賦予目標【狀態異常集合】中的3種，持續2回合；【頌禱】狀態下額外隨機賦予目標【狀態異常集合】中的1種，持續2回合

### 至終的儀式

**“永遠”的門徒**：群體增強，賦予己方全體【頌禱】狀態，持續3回合

## 狀態

- **頌禱**：主動使用普通咒語時，有50%機率額外釋放一次，視為額外行動
- **樂園迴響**：受到阿尼姆斯標記，回合結束時根據自身攜帶【狀態異常】數量受到阿尼姆斯的攻擊，不可驅散（最多觸發3次）
- **守護聖所**：單體攻擊，造成200%現實創傷；【頌禱】狀態下額外使目標受到傷害提升20%，持續2回合
- **狀態異常集合**：共有5種效果：【傷口】，【污染】，【中毒】，【腐蝕】，【流血】（優先賦予未擁有的效果）
- **傷口**：被攻擊時，額外受到自身攻擊\*20%的本源創傷
- **污染**：行動後受到使用者攻擊\*20%的本源創傷（可以疊加）
- **中毒**：回合結束時，受到基於釋放者攻擊的本源創傷（可以疊加）
- **腐蝕**：回合結束時，受到基於持有者當前生命的本源創傷
- **流血**：行動後，受到使用者攻擊\*100%的本源創傷

## 名稱

| 英文 | 簡體中文 | 繁體中文 | 日文 | 韓文 |
| --- | --- | --- | --- | --- |
| Manus Vindictae - Animus | 重塑之手·阿尼姆斯 | 重塑之手·阿尼姆斯 | アニムス | 재건의 손·아니무스 |
