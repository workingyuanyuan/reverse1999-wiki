---
title: "吵鬧的幽靈"
description: "吵鬧的幽靈是靈靈感首領，造成精神創傷，出現於深眠域。"
appliesTo: "重返未來：1999，國際版用戶端 111.0.1077（3.9 版）與中國大陸版用戶端 113.0.1422（4.1 版）"
caveat: "等級與生命依關卡而定：同一首領在其他關卡或模式的數值不同。"
lastVerified: 2026-12-09
aliases:
  - "Noisy Spirit"
  - "吵闹的幽灵"
  - "騒がしい幽霊"
  - "시끄러운 유령"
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
| 靈感 | 靈 |
| 創傷類型 | 精神 |
| 出現章節 | [深眠域](/zh-tw/enemies/limbo/) |

## 關卡

| 關卡 | 模式 | 等級 | 生命 |
| --- | --- | --- | --- |
| 第 54 期 EX-5・戰鬥 2 | 深眠域 | 洞悉三10級 | 51,548 |

## 簡介

> 試圖引起注意的幽靈。
>
> 傢俱自行移動，水龍頭總也關不緊，時鐘在錯誤的時間裡鳴響……顯然，這是一場團夥作案。

## 技能

### 被動

**好孩子**：進入戰鬥時，進入【隱蔽】狀態2回合（最多觸發1次）

**好孩子Ⅱ**：進入戰鬥時，受創回復提升10%

**連續行動Ⅰ**：行動點+1

**控制抗性**：當回合結束時，若處於【控制】，則賦予自身1層【控制抗性】

### 咒語

**惡作劇・1 階**：單體攻擊，造成160%精神創傷；本次攻擊穿透率提升30%

**惡作劇・2 階**：單體攻擊，造成240%精神創傷；本次攻擊穿透率提升30%

**貼耳話・1 階**：單體攻擊，造成200%精神創傷

**貼耳話・2 階**：單體攻擊，造成200%精神創傷；命中時使其精神防禦降低25%，持續2回合

### 至終的儀式

**陽光並不溫柔**：自我反制，進入【嘲諷】狀態，受到傷害降低20%，受創回復提升20%，持續3回合；同時進入【隱蔽】狀態1回合

## 狀態

- **隱蔽**：閃避非至終的儀式的現實創傷攻擊
- **控制**：眩暈，石化，噩夢，冰凍，繳械，緘默，封印等限制角色行動的效果
- **控制抗性**：疊加4層時轉為永久控制免疫
- **嘲諷**：吸引敵人注意。受到部分攻擊時，會優先成為攻擊目標

## 名稱

| 英文 | 簡體中文 | 繁體中文 | 日文 | 韓文 |
| --- | --- | --- | --- | --- |
| Noisy Spirit | 吵闹的幽灵 | 吵鬧的幽靈 | 騒がしい幽霊 | 시끄러운 유령 |
