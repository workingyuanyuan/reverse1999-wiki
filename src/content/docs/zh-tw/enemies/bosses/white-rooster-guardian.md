---
title: "白公雞衛士"
description: "白公雞衛士是星靈感首領，造成現實創傷，出現於深眠域。"
appliesTo: "重返未來：1999，國際版用戶端 111.0.1077（3.9 版）與中國大陸版用戶端 113.0.1422（4.1 版）"
caveat: "等級與生命依關卡而定：同一首領在其他關卡或模式的數值不同。"
lastVerified: 2026-12-09
aliases:
  - "White Rooster Guardian"
  - "白公鸡卫士"
  - "白いおんどりの守護者"
  - "수탉 호위병"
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
| 靈感 | 星 |
| 創傷類型 | 現實 |
| 出現章節 | [深眠域](/zh-tw/enemies/limbo/) |

## 關卡

| 關卡 | 模式 | 等級 | 生命 |
| --- | --- | --- | --- |
| 第 31 期 EX-6・戰鬥 2 | 深眠域 | 洞悉三20級 | 108,076 |
| 第 32 期 EX-6・戰鬥 2 | 深眠域 | 洞悉三20級 | 108,076 |

## 簡介

> 禁忌的具象化，來自“切勿觸碰白公雞”的律條。
>
> 在此，騎士執劍而立。它是陌生而沉默的，也是執拗、難以通融的。你僅有一個方法通過它。

## 技能

### 被動

**英勇鳴啼**：回合結束時，若存在生命百分比低於自身的隊友，則進入【嘲諷】狀態1回合；之後平分己方全體生命至相同比例

**紅冠騎士**：被現實攻擊時，受到傷害降低30%並對傷害來源釋放1階咒語反擊。受到精神創傷驅散自身的【嘲諷】

### 咒語

**捍衛之盾・1 階**：單體攻擊，驅散目標所有【屬性提升】【狀態增益】【反制】後，對其造成200%現實創傷

**律條之劍・1 階**：群體攻擊，對2名敵方造成150%現實創傷；之後使自身激情+1

### 至終的儀式

**高亢嘹亮的宣告**：自我強化，進入【嘲諷】【白羽衛士】狀態，永久持續。

## 狀態

- **嘲諷**：吸引敵人注意。受到部分攻擊時，會優先成為攻擊目標
- **反制**：賦予持續的反制狀態，被攻擊時觸發效果
- **白羽衛士**：攻擊提升15%，現實防禦提升30%，吸血率提升30%，不會受到【控制】影響，無法獲得激情
- **控制**：眩暈，石化，噩夢，冰凍，繳械，緘默，封印等限制角色行動的效果

## 名稱

| 英文 | 簡體中文 | 繁體中文 | 日文 | 韓文 |
| --- | --- | --- | --- | --- |
| White Rooster Guardian | 白公鸡卫士 | 白公雞衛士 | 白いおんどりの守護者 | 수탉 호위병 |
