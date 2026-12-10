---
title: "聖殿騎士·長官"
description: "聖殿騎士·長官是岩靈感首領，造成現實創傷，出現於醒夢域。"
appliesTo: "重返未來：1999，國際版用戶端 111.0.1077（3.9 版）與中國大陸版用戶端 113.0.1422（4.1 版）"
caveat: "等級與生命依關卡而定：同一首領在其他關卡或模式的數值不同。"
lastVerified: 2026-12-09
aliases:
  - "Templar Commander"
  - "圣殿骑士·长官"
  - "テンプル騎士・隊長"
  - "템플 기사단·단장"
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
| 第 7 期 EX-4・戰鬥 1 | 醒夢域 | 洞悉三45級 | 369,170 |

## 簡介

> 聖殿騎士團的長官。
>
> 聽從他的命令，請馬上照辦。

## 技能

### 被動

**列邦之中**：【目擊值】達到滿值時，召喚1個聖殿騎士·兵卒（場上最多存在2名其他友方）

**盟誓**：回合開始時若存在其他友方，則自身獲得受到傷害降低20%，持續1回合；

自身退場時，使其他友方獲得受到傷害提升50%，持續2回合

**目擊值**：受到【刺殺】攻擊時，受到傷害提升50%

每回合目擊值將會提升

無目擊值或者低目擊值可以被任意攻擊觸發【刺殺】；

中目擊值或者高目擊值受到傷害減少30%；

目擊值提升至高時，將獲得其最大生命\*30%的【護盾】，【護盾】被擊破後目擊值清零

### 咒語

**長官所指・1 階**：單體攻擊，造成200%現實創傷，使己方全體造成傷害提升20%，持續2回合

**長官所指・2 階**：單體攻擊，造成300%現實創傷，使己方全體造成傷害提升20%，持續2回合

**長官所向・1 階**：單體攻擊，造成200%現實創傷，使己方全體受到傷害降低20%，持續2回合

**長官所向・2 階**：單體攻擊，造成300%現實創傷，使己方全體受到傷害降低20%，持續2回合

### 至終的儀式

**操縱者的鎮壓**：群體攻擊，對敵方全體造成250%現實創傷，並驅使其他友方進行追擊

## 狀態

- **目擊值**：受到【刺殺】攻擊時，受到傷害提升50%

  無目擊值或者低目擊值可以被任意攻擊觸發【刺殺】；

  中目擊值或者高目擊值受到傷害減少30%；

  目擊值提升至高時，將獲得其最大生命\*30%的【護盾】，【護盾】被擊破後目擊值清零
- **刺殺**：與攻擊目標每差距100點暴擊技巧，本次攻擊最終造成傷害提升5%
- **護盾**：持續時間內，抵擋一定創傷

## 名稱

| 英文 | 簡體中文 | 繁體中文 | 日文 | 韓文 |
| --- | --- | --- | --- | --- |
| Templar Commander | 圣殿骑士·长官 | 聖殿騎士·長官 | テンプル騎士・隊長 | 템플 기사단·단장 |
