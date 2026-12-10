---
title: "春·露萨尔姬"
description: "春·露萨尔姬是木灵感首领，造成现实创伤，出现于回声屿。"
appliesTo: "重返未来：1999，国际版客户端 111.0.1077（3.9 版）与中国大陆版客户端 113.0.1422（4.1 版）"
caveat: "等级与生命依关卡而定：同一首领在其他关卡或模式的数值不同。"
lastVerified: 2026-12-09
aliases:
  - "Spring · Mavka"
  - "春·露薩爾姬"
  - "マフカ・春"
  - "봄·루살키"
sources:
  - title: "re1999-data，中国大陆版客户端 113.0.1422：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, tower_boss.json, tower_boss_episode.json, tower_boss_time.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data，中国大陆版客户端 113.0.1422：CharacterDataConfig.lua（敌人的生命）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data，中国大陆版客户端 113.0.1422：TowerConfig.lua（回声屿）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/tower/config/TowerConfig.lua
  - title: "re1999-data，中国大陆版客户端 113.0.1422：TowerEpisodeMo.lua（回声屿）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/tower/model/TowerEpisodeMo.lua
  - title: "re1999-data-global，国际版客户端 111.0.1077：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, tower_boss.json, tower_boss_episode.json, tower_boss_time.json与各语言的文字"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| 项目 | 内容 |
| --- | --- |
| 灵感 | 木 |
| 创伤类型 | 现实 |
| 出现章节 | [回声屿](/zh-cn/enemies/isle-of-echoes/) |

## 关卡

| 关卡 | 模式 | 等级 | 生命 |
| --- | --- | --- | --- |
| 原始欢乐 SP-1 | 回声屿 | 洞悉三50级 | 313,146 |

## 简介

> 木质灵感的魔精。浑身湿漉漉的女性。
>
> 当人们注意到那股奇异花香的时候，一切都已经太晚太晚了。

## 技能

### 被动

**天有四时**：进入战斗时开启术阵【天有四时】,持续4回合;每5回合开始时,若不处于术阵【天有四时】,则再次开启4回合【天有四时】

**春生**：攻击后赋予目标1层3回合【中毒】,回合结束时受到使用者攻击\*30%的本源创伤;若处于术阵【天有四时】,则额外赋予1层

### 咒语

**悲怨·木・1 阶**：群体攻击，对2名敌方造成120%现实创伤；若目标处于【属性削弱】【状态异常】【控制】中，则本次攻击穿透率提升40%

**惩戒·木・1 阶**：群体攻击，对2名敌方造成80%现实创伤；命中时使其陷入【中毒】状态2回合，每回合结束时，对其造成使用者攻击\*30%的本源创伤

### 至终的仪式

**失去一切的舞·木**：群体攻击，对敌方全体造成350%现实创伤，命中时立即结算目标的【中毒】状态

## 状态

- **天有四时**：术阵:受创回复+20%,攻击力+10%,穿透率+20%,暴击创伤+30%;回合结束时获得1层\[四季流转\];回合开始时若拥有4层\[四季流转\],则全部消耗并立刻释放至终的仪式
- **中毒**：回合结束时，受到基于释放者攻击的本源创伤（可以叠加）
- **控制**：眩晕，石化，噩梦，冰冻，缴械，缄默，封印等限制角色行动的效果
- **四季流转**：叠加至4层后,回合开始释放至终的仪式

## 名称

| 英文 | 简体中文 | 繁体中文 | 日文 | 韩文 |
| --- | --- | --- | --- | --- |
| Spring · Mavka | 春·露萨尔姬 | 春·露薩爾姬 | マフカ・春 | 봄·루살키 |
