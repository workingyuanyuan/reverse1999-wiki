---
title: "秩序神教士兵"
description: "秩序神教士兵是岩靈感首領，造成現實創傷，出現於醒夢域。"
appliesTo: "重返未來：1999，國際版用戶端 111.0.1077（3.9 版）與中國大陸版用戶端 113.0.1422（4.1 版）"
caveat: "等級與生命依關卡而定：同一首領在其他關卡或模式的數值不同。"
lastVerified: 2026-12-09
aliases:
  - "Cult Soldier"
  - "コスモスの兵士"
  - "코스모스 교단 병사"
sources:
  - title: "re1999-data，中國大陸版用戶端 113.0.1422：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk_ver2.json, weekwalk_ver2_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data，中國大陸版用戶端 113.0.1422：CharacterDataConfig.lua（敵人的生命）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data，中國大陸版用戶端 113.0.1422：WeekWalk_2HeartResultView.lua（醒夢域）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk_2/view/WeekWalk_2HeartResultView.lua
  - title: "re1999-data-global，國際版用戶端 111.0.1077：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk_ver2.json, weekwalk_ver2_scene.json與各語言的文字"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| 項目 | 內容 |
| --- | --- |
| 靈感 | 岩 |
| 創傷類型 | 現實 |
| 出現章節 | [醒夢域](/zh-tw/enemies/lucidscape/) |

## 關卡

| 關卡 | 模式 | 等級 | 生命 |
| --- | --- | --- | --- |
| 第 7 期 EX-4・戰鬥 1 | 醒夢域 | 洞悉三45級 | 530,206 |

## 簡介

> 服從於秩序神教的士兵。
>
> 混沌與秩序都太遙遠，但得摩斯的暴怒十分真實。

## 技能

### 被動

**協同經驗**：受到攻擊時，每存在1名友方，受到傷害降低15%

**眾目睽睽**：受到【刺殺】攻擊後，使其他友方【目擊值】提升（每回合最多觸發1次）

**為了秩序**：進入戰鬥及每3回合開始時，賦予自身【秩序至上】，受到【刺殺】攻擊後解除

### 咒語

**戳刺・1 階**：單體攻擊，造成160%現實創傷；若目標處於【屬性削弱】【狀態異常】【控制】中，額外造成80%現實創傷

**戳刺・2 階**：單體攻擊，造成240%現實創傷；若目標處於【屬性削弱】【狀態異常】【控制】中，額外造成80%現實創傷

**突擊・1 階**：單體攻擊，造成200%現實創傷；命中時使其陷入【重傷】狀態2回合

**突擊・2 階**：單體攻擊，造成300%現實創傷；命中時使其陷入【重傷】狀態2回合

### 至終的儀式

**秩序的征伐**：群體攻擊，對敵方全體造成250%現實創傷；命中時賦予目標3層【鈍化】

## 狀態

- **刺殺**：與攻擊目標每差距100點暴擊技巧，本次攻擊最終造成傷害提升5%
- **目擊值**：受到【刺殺】攻擊時，受到傷害提升50%

  無目擊值或者低目擊值可以被任意攻擊觸發【刺殺】；

  中目擊值或者高目擊值受到傷害減少30%；

  目擊值提升至高時，將獲得其最大生命\*30%的【護盾】，【護盾】被擊破後目擊值清零
- **秩序至上**：術法威力提升40%，穿透率提升30%
- **控制**：眩暈，石化，噩夢，冰凍，繳械，緘默，封印等限制角色行動的效果
- **重傷**：受到的治療效果-50%
- **鈍化**：造成傷害降低25%（使用咒語暴擊後減少1層）
- **護盾**：持續時間內，抵擋一定創傷

## 名稱

| 英文 | 簡體中文 | 繁體中文 | 日文 | 韓文 |
| --- | --- | --- | --- | --- |
| Cult Soldier | 秩序神教士兵 | 秩序神教士兵 | コスモスの兵士 | 코스모스 교단 병사 |
