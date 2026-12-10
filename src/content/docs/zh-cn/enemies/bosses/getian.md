---
title: "葛天（首领）"
description: "葛天（首领）是星灵感首领，造成现实创伤，出现于回声屿。"
appliesTo: "重返未来：1999，国际版客户端 111.0.1077（3.9 版）与中国大陆版客户端 113.0.1422（4.1 版）"
caveat: "等级与生命依关卡而定：同一首领在其他关卡或模式的数值不同。"
lastVerified: 2026-12-09
aliases:
  - "Getian (Boss)"
  - "葛天（首領）"
  - "葛天（ボス）"
  - "갈천 (보스)"
  - "Getian"
  - "葛天"
  - "갈천"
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
| 灵感 | 星 |
| 创伤类型 | 现实 |
| 出现章节 | [回声屿](/zh-cn/enemies/isle-of-echoes/) |

## 关卡

| 关卡 | 模式 | 等级 | 生命 |
| --- | --- | --- | --- |
| 木魅山鬼 SP-1 | 回声屿 | 洞悉三45级 | 285,600 |

## 简介

> 行踪叵测的羽人。
>
> 他识遍了骸骨，同雀鸟与万寿之树，仅此而已。

## 技能

### 被动

**相术之法**：回合开始时，随机使1名敌方陷入【识破】状态

**尽在掌握**：被非2/3阶咒语攻击后，自身激情+1，攻击来源获得【识破】

**睥睨众生**：行动力+2，受到非2/3阶咒语攻击时，受创减免+30%

**即刻奉还**：受到非2/3阶咒语攻击时，若自身激情为5，则直接释放至终的仪式

**闪烁打击**：额外行动造成的伤害提升30%

### 咒语

**骨的遗志・1 阶**：群体攻击，对2名敌方造成120%现实创伤；若有至少一个目标处于【识破】状态，额外造成30%现实创伤

**骨的遗志・2 阶**：群体攻击，对2名敌方造成140%现实创伤；若有至少一个目标处于【识破】状态，额外造成30%现实创伤

**往昔笛音・1 阶**：群体攻击，对2名敌方造成120%现实创伤；若有至少一个目标处于【识破】状态，额外使用1阶咒语-骨的遗志追击1次

**往昔笛音・2 阶**：群体攻击，对2名敌方造成140%现实创伤；若有至少一个目标处于【识破】状态，额外使用1阶咒语-骨的遗志追击1次

### 至终的仪式

**枝桠之上的诘问**：群体攻击，对敌方全体造成350%现实创伤；命中时使目标陷入【识破】状态

## 状态

- **识破**：减益印记，主动使用咒语后解除；若未解除且受到特定攻击时，触发额外效果

## 名称

| 英文 | 简体中文 | 繁体中文 | 日文 | 韩文 |
| --- | --- | --- | --- | --- |
| Getian | 葛天 | 葛天 | 葛天 | 갈천 |
