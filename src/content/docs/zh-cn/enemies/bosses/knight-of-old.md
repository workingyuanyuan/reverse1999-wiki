---
title: "旧日骑士"
description: "旧日骑士是灵灵感首领，造成现实创伤，出现于回声屿。"
appliesTo: "重返未来：1999，国际版客户端 111.0.1077（3.9 版）与中国大陆版客户端 113.0.1422（4.1 版）"
caveat: "等级与生命依关卡而定：同一首领在其他关卡或模式的数值不同。"
lastVerified: 2026-12-09
aliases:
  - "Knight of Old"
  - "舊日騎士"
  - "在りし日の騎士"
  - "지난 날의 기사"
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
| 灵感 | 灵 |
| 创伤类型 | 现实 |
| 出现章节 | [回声屿](/zh-cn/enemies/isle-of-echoes/) |

## 关卡

| 关卡 | 模式 | 等级 | 生命 |
| --- | --- | --- | --- |
| 新世代宣告者 SP-2 | 回声屿 | 洞悉三50级 | 814,320 |

## 技能

### 被动

**猛攻**：当敌方处于【属性削弱】【状态异常】【控制】时，造成伤害提升50%

**钝击**：攻击时，自身失去10%当前生命，使自身获得1层【往日再现】，并额外造成目标最大生命\*10%的本源创伤；若攻击主目标携带护盾，则本次攻击造成伤害降低50%

**求援**：回合开始时，若自身生命低于50%，则召唤骑士仆从（场上最多存在2个单位）

### 咒语

**公义・1 阶**：单体攻击，造成180%现实创伤；若击败目标，使自身激情+1

**公义・2 阶**：单体攻击，造成250%现实创伤；若击败目标，使自身激情+2

**荣耀・1 阶**：群体攻击，对2名敌方造成150%现实创伤

**荣耀・2 阶**：群体攻击，对2名敌方造成150%现实创伤；使自身激情+1

### 至终的仪式

**公元七七八年后**：群体攻击，对敌方全体造成600%现实创伤；若击败任意目标，则赋予己方全体1层【激昂】，并额外赋予自身1层【激昂】

## 状态

- **控制**：眩晕，石化，噩梦，冰冻，缴械，缄默，封印等限制角色行动的效果
- **往日再现**：创伤加成+10%，创伤减免+5%（可以叠加）
- **激昂**：攻击时，创伤加成+50%（生效后减少1层）

## 名称

| 英文 | 简体中文 | 繁体中文 | 日文 | 韩文 |
| --- | --- | --- | --- | --- |
| Knight of Old | 旧日骑士 | 舊日騎士 | 在りし日の騎士 | 지난 날의 기사 |
