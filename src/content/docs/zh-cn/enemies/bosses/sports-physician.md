---
title: "场边急救员"
description: "场边急救员是灵灵感首领，造成精神创伤，出现于深眠域。"
appliesTo: "重返未来：1999，国际版客户端 111.0.1077（3.9 版）与中国大陆版客户端 113.0.1422（4.1 版）"
caveat: "等级与生命依关卡而定：同一首领在其他关卡或模式的数值不同。"
lastVerified: 2026-12-09
aliases:
  - "Sports Physician"
  - "場邊急救員"
  - "会場の救急隊員"
  - "장외 구급대원"
sources:
  - title: "re1999-data，中国大陆版客户端 113.0.1422：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data，中国大陆版客户端 113.0.1422：CharacterDataConfig.lua（敌人的生命）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data，中国大陆版客户端 113.0.1422：WeekwalkElementInfoMO.lua（深眠域）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk/model/WeekwalkElementInfoMO.lua
  - title: "re1999-data-global，国际版客户端 111.0.1077：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.json与各语言的文字"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| 项目 | 内容 |
| --- | --- |
| 灵感 | 灵 |
| 创伤类型 | 精神 |
| 出现章节 | [深眠域](/zh-cn/enemies/limbo/) |

## 关卡

| 关卡 | 模式 | 等级 | 生命 |
| --- | --- | --- | --- |
| 第 56 期 EX-7・战斗 1 | 深眠域 | 洞悉三45级 | 381,194 |

## 简介

> 负责给运动员进行应急处置的医生。
>
> 随着项目规则越发冗长，对这名精力过于旺盛的医生而言，需要应急处置的病人数量很难满足他的需求。

## 技能

### 被动

**急救措施**：敌方任意行动后， 若已方任意角色的生命低于40%，则场边急救员释放一次【炼金容器】咒语，每回合最多生效1次

**森林之铃**：若自身生命百分比低于50%，则治疗率提升100%，并且治疗之后使目标进入【咒语强化Ⅰ】状态，持续2回合

**激情不息**：自身获取至终的仪式所需激情-2

### 咒语

**固有习性・1 阶**：单体攻击，造成150%精神创伤；命中时使其受到伤害提升20%，持续1回合

**固有习性・2 阶**：单体攻击，造成250%精神创伤；命中时使其受到伤害提升20%，持续1回合

**炼金容器・1 阶**：群体治疗，使己方全体回复使用者攻击\*80%生命；并额外赋予1层【坚固】

**炼金容器・2 阶**：群体治疗，使己方全体回复使用者攻击\*120%生命；并额外赋予1层【坚固】

### 至终的仪式

**二十六项次生反应**：单体攻击，造成450%精神创伤；命中时使目标陷入【眩晕】1回合；攻击后使自身激情+1

## 状态

- **咒语强化Ⅰ**：回合开始时，随机1张咒语阶次+1
- **坚固**：被攻击时，受创减免+25%（生效后减少1层）
- **眩晕**：无法行动

## 名称

| 英文 | 简体中文 | 繁体中文 | 日文 | 韩文 |
| --- | --- | --- | --- | --- |
| Sports Physician | 场边急救员 | 場邊急救員 | 会場の救急隊員 | 장외 구급대원 |
