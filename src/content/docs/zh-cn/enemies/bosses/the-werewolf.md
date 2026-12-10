---
title: "狼人"
description: "狼人是木灵感首领，造成精神创伤，出现于深眠域。"
appliesTo: "重返未来：1999，国际版客户端 111.0.1077（3.9 版）与中国大陆版客户端 113.0.1422（4.1 版）"
caveat: "等级与生命依关卡而定：同一首领在其他关卡或模式的数值不同。"
lastVerified: 2026-12-09
aliases:
  - "The Werewolf"
  - "人狼"
  - "늑대인간"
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
| 灵感 | 木 |
| 创伤类型 | 精神 |
| 出现章节 | [深眠域](/zh-cn/enemies/limbo/) |

## 关卡

| 关卡 | 模式 | 等级 | 生命 |
| --- | --- | --- | --- |
| 第 58 期 EX-7・战斗 2 | 深眠域 | 洞悉三45级 | 327,940 |

## 简介

> 残忍嗜血的怪物。
>
> 平日里，他们是善良的猎人、耐心的铁匠、友好的邻居。总体而言，他们待人友善，除却那些月圆的夜晚。

## 技能

### 被动

**连续行动Ⅰ**：行动点+1

**头狼**：回合开始时,己方全体获得3层【族群共生】.其他友方退场时,激情+5.场上不存在其他友方时,创伤加成提升50%

**群狼**：进入战斗时,获得10层【族群共生】;若处于【族群共生】状态,攻击时伤害提升30%

### 咒语

**脏东西・1 阶**：群体攻击，对2名敌方造成120%精神创伤；若自身当前生命高于50%，则额外造成50%精神创伤

**脏东西・2 阶**：群体攻击，对2名敌方造成180%精神创伤；若自身当前生命高于50%，则额外造成75%精神创伤

**可怜虫・1 阶**：群体攻击，对2名敌方造成135%精神创伤；若自身当前生命低于50%，则额外造成40%精神创伤

**可怜虫・2 阶**：群体攻击，对2名敌方造成200%精神创伤；若自身当前生命低于50%，则额外造成60%精神创伤

### 至终的仪式

**比我更吵的家伙们**：单体攻击，造成500%精神创伤；己方全体回复使用者攻击\*200%生命

## 状态

- **族群共生**：受到攻击时，伤害将由己方全体分摊，并扣除1层

## 名称

| 英文 | 简体中文 | 繁体中文 | 日文 | 韩文 |
| --- | --- | --- | --- | --- |
| The Werewolf | 狼人 | 狼人 | 人狼 | 늑대인간 |
