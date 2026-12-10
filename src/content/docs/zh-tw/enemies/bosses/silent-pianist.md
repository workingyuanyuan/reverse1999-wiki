---
title: "緘默鋼琴師"
description: "緘默鋼琴師是靈靈感首領，造成精神創傷，出現於深眠域。"
appliesTo: "重返未來：1999，國際版用戶端 111.0.1077（3.9 版）與中國大陸版用戶端 113.0.1422（4.1 版）"
caveat: "等級與生命依關卡而定：同一首領在其他關卡或模式的數值不同。"
lastVerified: 2026-12-09
aliases:
  - "Silent Pianist"
  - "缄默钢琴师"
  - "沈黙のピアニスト"
  - "침묵의 피아니스트"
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
| 第 49 期 EX-5・戰鬥 2 | 深眠域 | 洞悉三10級 | 80,683 |

## 簡介

> 他將思緒化為指尖的敲擊，誰說音樂不能言語？

## 技能

### 被動

**頑固**：每損失10%的生命，受到傷害降低5%

**勿忘我**：受到攻擊後，若生命低於50%，則回復50%的已損失生命，進入【復仇傀儡】狀態（最多觸發1次）

**連續行動Ⅰ**：行動點+1

**悲愴協奏Ⅱ**：回合開始時，自身擁有【屬性提升】【狀態增益】則獲得1層【音律】，但受到至終的儀式攻擊時會驅散自身所有【屬性提升】【狀態增益】

**序曲**：場上沒有其他友方時，每行動一次獲得三層【音律】

### 咒語

**深淵樂章・1 階**：單體攻擊，造成100%精神創傷；若自身處於至少2個【屬性提升】【狀態增益】中，則使其陷入【石化】狀態1回合

**深淵樂章・2 階**：單體攻擊，造成150%精神創傷；若自身處於至少2個【屬性提升】【狀態增益】中，則使其陷入【石化】狀態1回合，並賦予其1層【脆弱】

**虛空樂章・1 階**：群體攻擊，對2名敵方造成135%精神創傷；自身每擁有1個【屬性提升】【狀態增益】，則額外造成15%精神創傷

**虛空樂章・2 階**：群體攻擊，對2名敵方造成200%精神創傷；自身每擁有1個【屬性提升】【狀態增益】，則額外造成25%精神創傷

### 至終的儀式

**於地獄仰望天堂**：群體攻擊，對敵方全體造成240%精神本源創傷；命中時使其陷入【腐蝕】狀態3回合，每回合結束時受到35%當前生命的本源創傷，最高不超過使用者最大生命的35%

## 狀態

- **復仇傀儡**：創傷加成+30%，吸血率+30%，行動後失去15%當前生命（不可驅散）
- **音律**：創傷加成增加2%，可疊加
- **石化**：無法行動，受到現實創傷攻擊後解除
- **脆弱**：被攻擊時，受創減免-50%（生效後減少1層）
- **腐蝕**：回合結束時，受到基於持有者當前生命的本源創傷

## 名稱

| 英文 | 簡體中文 | 繁體中文 | 日文 | 韓文 |
| --- | --- | --- | --- | --- |
| Silent Pianist | 缄默钢琴师 | 緘默鋼琴師 | 沈黙のピアニスト | 침묵의 피아니스트 |
