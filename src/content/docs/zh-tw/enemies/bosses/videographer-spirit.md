---
title: "跟拍的幽靈"
description: "跟拍的幽靈是木靈感首領，造成精神創傷，出現於深眠域。"
appliesTo: "重返未來：1999，國際版用戶端 111.0.1077（3.9 版）與中國大陸版用戶端 113.0.1422（4.1 版）"
caveat: "等級與生命依關卡而定：同一首領在其他關卡或模式的數值不同。"
lastVerified: 2026-12-09
aliases:
  - "Videographer Spirit"
  - "跟拍的幽灵"
  - "撮影者の幽霊"
  - "파파라치 유령"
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
| 靈感 | 木 |
| 創傷類型 | 精神 |
| 出現章節 | [深眠域](/zh-tw/enemies/limbo/) |

## 關卡

| 關卡 | 模式 | 等級 | 生命 |
| --- | --- | --- | --- |
| 第 61 期 EX-6・戰鬥 1 | 深眠域 | 洞悉三20級 | 187,679 |

## 簡介

> 穿行於人群的幽靈。
>
> 雙腳飄浮在空中，他活著的時候從未感到如此輕鬆。

## 技能

### 被動

**新攝影論**：每2回合開始時，進入【隱現】狀態1回合

**新攝影論Ⅲ**：當自身處於【隱現】狀態時，穿透率提升30%

**連續行動Ⅰ**：行動點+1

**控制抗性**：當回合結束時，若處於【控制】，則賦予自身1層【控制抗性】

### 咒語

**旁觀者・1 階**：單體攻擊，造成200%精神創傷

**旁觀者・2 階**：單體攻擊，造成250%精神創傷；命中時使其陷入【致盲】狀態1回合

**見證者・1 階**：單體攻擊，造成200%精神創傷

**見證者・2 階**：單體攻擊，造成250%精神創傷；命中時使其激情-1

### 至終的儀式

**昂貴的好照片**：群體攻擊，對敵方全體造成300%精神創傷；並使其他友方進入【隱現】狀態，持續1回合

## 狀態

- **隱現**：被現實創傷攻擊時，受創減免+50%
- **控制**：眩暈，石化，噩夢，冰凍，繳械，緘默，封印等限制角色行動的效果
- **控制抗性**：疊加4層時轉為永久控制免疫
- **致盲**：單體攻擊時，創傷加成-30%

## 名稱

| 英文 | 簡體中文 | 繁體中文 | 日文 | 韓文 |
| --- | --- | --- | --- | --- |
| Videographer Spirit | 跟拍的幽灵 | 跟拍的幽靈 | 撮影者の幽霊 | 파파라치 유령 |

## 版本差異

- 國際版用戶端中，第 61 期 EX-6・戰鬥 1的跟拍的幽靈的靈感為獸。
