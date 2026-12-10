---
title: "大廈的頂點"
description: "大廈的頂點是獸靈感首領，造成現實創傷，出現於深眠域。"
appliesTo: "重返未來：1999，國際版用戶端 111.0.1077（3.9 版）與中國大陸版用戶端 113.0.1422（4.1 版）"
caveat: "等級與生命依關卡而定：同一首領在其他關卡或模式的數值不同。"
lastVerified: 2026-12-09
aliases:
  - "The Peak"
  - "大厦的顶点"
  - "ビルの頂点"
  - "건물 꼭대기"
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
| 靈感 | 獸 |
| 創傷類型 | 現實 |
| 出現章節 | [深眠域](/zh-tw/enemies/limbo/) |

## 關卡

| 關卡 | 模式 | 等級 | 生命 |
| --- | --- | --- | --- |
| 第 49 期 EX-6・戰鬥 1 | 深眠域 | 洞悉三20級 | 128,815 |

## 簡介

> 她總能在艱難時期找到最佳的應對策略。用她的原話來說——浪潮越大，則越有直抵頂點的可能。

## 技能

### 被動

**寒冬期**：戰鬥開始和回合結束時陷入【冰凍】狀態；若自身處於【冰凍】狀態，則受創減免+15%

**新手段**：每2回合開始時，若處於【冰凍】狀態，則賦予自身1層【傾力】（可疊加）；若未處於【冰凍】狀態，則釋放【新浪潮】

**宣講家**：進入戰鬥時，自身激情+5

### 咒語

**舊觀念・1 階**：單體攻擊，造成120%現實創傷；額外附加自身現實防禦\*80%的本源創傷

**舊觀念・2 階**：單體攻擊，造成180%現實創傷；額外附加自身現實防禦\*120%的本源創傷；攻擊後若自身處於【護盾】中，則自身激情+1

**新浪潮・1 階**：群體增強，使己方全體獲得使用者現實防禦\*150%的護盾，持續2回合

**新浪潮・2 階**：群體增強，使己方全體獲得使用者現實防禦\*225%的護盾，持續2回合

### 至終的儀式

**未來，近在咫尺**：自我反制，進入【嘲諷】【獠牙夥伴】狀態，免疫控制且被攻擊後反擊，造成100%現實創傷和現實防禦\*100%的本源創傷；持續2回合

## 狀態

- **冰凍**：無法行動，受到精神創傷攻擊後解除
- **傾力**：造成傷害提升5%（可以疊加，最多疊加50層，不可驅散）
- **新浪潮**：群體增強，使己方全體獲得使用者現實防禦\*225%的護盾，持續2回合
- **護盾**：持續時間內，抵擋一定創傷
- **嘲諷**：吸引敵人注意。受到部分攻擊時，會優先成為攻擊目標
- **獠牙夥伴**：不會受到【控制】影響；受到攻擊時反擊，該反擊視為1次額外行動
- **控制**：眩暈，石化，噩夢，冰凍，繳械，緘默，封印等限制角色行動的效果

## 名稱

| 英文 | 簡體中文 | 繁體中文 | 日文 | 韓文 |
| --- | --- | --- | --- | --- |
| The Peak | 大厦的顶点 | 大廈的頂點 | ビルの頂点 | 건물 꼭대기 |
