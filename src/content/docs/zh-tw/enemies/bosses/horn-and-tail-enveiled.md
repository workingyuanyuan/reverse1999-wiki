---
title: "角與尾的虛像"
description: "角與尾的虛像是木靈感首領，造成現實創傷，出現於深眠域。"
appliesTo: "重返未來：1999，國際版用戶端 111.0.1077（3.9 版）與中國大陸版用戶端 113.0.1422（4.1 版）"
caveat: "等級與生命依關卡而定：同一首領在其他關卡或模式的數值不同。"
lastVerified: 2026-12-09
aliases:
  - "Horn and Tail Enveiled"
  - "角与尾的虚像"
  - "角と尻尾の虚像"
  - "뿔과 꼬리의 허상"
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
| 創傷類型 | 現實 |
| 出現章節 | [深眠域](/zh-tw/enemies/limbo/) |

## 關卡

| 關卡 | 模式 | 等級 | 生命 |
| --- | --- | --- | --- |
| 第 51 期 EX-7・戰鬥 2 | 深眠域 | 洞悉三45級 | 441,063 |

## 簡介

> 一類殊異的意識化身。包裹於氤氳之霧，以迷離難辨的姿態現世。
>
> 其形如信徒朝拜的圖騰，其狀若黑夜頹朽的形骸。其於牧神的迷宮中得以分娩，其於墮落與罪惡中覓求救贖。

## 技能

### 被動

**額外款待**：回合開始時，對最左側敵方角色釋放1次【擁懷於纏綿】，自身激情+1

**注目典禮**：敵方回合開始時，賦予上個回合第1個主動使用咒語的敵方角色【袒露】，持續1回合

**衍生崇拜**：免疫激情降低；受到群體攻擊時，受到傷害降低70%；每受到3次群體攻擊後，釋放1次1階咒語1進行攻擊

### 咒語

**舔舐於荊棘・1 階**：單體攻擊，造成200%現實創傷；優先攻擊處於【袒露】狀態的目標，攻擊後使其向前位移3位，並使其陷入【重傷】狀態，持續3回合

**擁懷於纏綿・1 階**：單體攻擊，造成200%現實創傷，若目標攜帶【蠱惑】，則額外造成250%現實傷害；否則攻擊後會使其陷入【蠱惑】狀態，持續4回合；不會主動釋放

### 至終的儀式

**一併，墜入深淵**：群體攻擊，對敵方全體造成250%現實創傷；攻擊後使目標激情-5，並使隨機目標向前位移2位；若目標處於【蠱惑】狀態，使目標回復其攻擊力200%的生命

## 狀態

- **擁懷於纏綿**：單體攻擊，造成200%現實創傷，若目標攜帶【蠱惑】，則額外造成250%現實傷害；否則攻擊後會使其陷入【蠱惑】狀態，持續4回合；不會主動釋放
- **袒露**：受創減免-25%，將成為【舔舐於荊棘】的攻擊目標
- **重傷**：受到的治療效果-50%
- **蠱惑**：受創減免-40%，創傷加成+40%，免疫激情降低
- **舔舐於荊棘**：單體攻擊，造成200%現實創傷；優先攻擊處於【袒露】狀態的目標，攻擊後使其向前位移3位，並使其陷入【重傷】狀態，持續3回合

## 名稱

| 英文 | 簡體中文 | 繁體中文 | 日文 | 韓文 |
| --- | --- | --- | --- | --- |
| Horn and Tail Enveiled | 角与尾的虚像 | 角與尾的虛像 | 角と尻尾の虚像 | 뿔과 꼬리의 허상 |
