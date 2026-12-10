---
title: "執劍之人"
description: "執劍之人是獸與木靈感首領，造成精神創傷，出現於深眠域。"
appliesTo: "重返未來：1999，國際版用戶端 111.0.1077（3.9 版）與中國大陸版用戶端 113.0.1422（4.1 版）"
caveat: "等級與生命依關卡而定：同一首領在其他關卡或模式的數值不同。"
lastVerified: 2026-12-09
aliases:
  - "Sword Bearer"
  - "执剑之人"
  - "剣を持つ者"
  - "칼을 든 자"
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
| 靈感 | 獸、木 |
| 創傷類型 | 精神 |
| 出現章節 | [深眠域](/zh-tw/enemies/limbo/) |

## 關卡

| 關卡 | 模式 | 靈感 | 等級 | 生命 |
| --- | --- | --- | --- | --- |
| 第 48 期 EX-6・戰鬥 2 | 深眠域 | 獸 | 洞悉三20級 | 324,750 |
| 第 63 期 EX-6・戰鬥 2 | 深眠域 | 木 | 洞悉三20級 | 354,750 |

## 簡介

> 執掌利刃的法官。
>
> 以眼還眼，以牙還牙——她同她肩上的火焰都對此十分篤定。

## 技能

### 被動

**忒彌斯之劍**：攻擊時，若自身生命百分比高於目標，則攻擊提升30%；若自身生命百分比低於目標，則吸血率提升60%

**忒彌斯之秤**：回合結束時，每損失25%最大生命，下回合行動點+1

**盲眼者**：每次造成傷害後，獲得1層【疑慮】；每次受到精神傷害後，獲得1層【疑慮】；【疑慮】達到10層後，轉為【遲疑】狀態，持續1回合

**控制免疫**：不會受到【控制】的影響

### 咒語

**強權・1 階**：單體攻擊，造成200%精神創傷

**強權・2 階**：單體攻擊，造成200%精神創傷；額外附加自身攻擊\*50%的本源創傷

### 至終的儀式

**出格的審判官**：單體攻擊，驅散自身所有【屬性削弱】【狀態異常】【控制】，並進入【免疫】1回合；對目標造成400%精神創傷，額外造成攻擊\*100%的本源創傷

## 狀態

- **疑慮**：受創減免-5%（可以疊加，上限10層，不可驅散）
- **遲疑**：無法行動，受創減免-50%，無視免疫
- **控制**：眩暈，石化，噩夢，冰凍，繳械，緘默，封印等限制角色行動的效果
- **免疫**：不會受到【屬性削弱】【狀態異常】【控制】影響

## 名稱

| 英文 | 簡體中文 | 繁體中文 | 日文 | 韓文 |
| --- | --- | --- | --- | --- |
| Sword Bearer | 执剑之人 | 執劍之人 | 剣を持つ者 | 칼을 든 자 |
