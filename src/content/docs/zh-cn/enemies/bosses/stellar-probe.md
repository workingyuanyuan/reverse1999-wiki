---
title: "星体勘测器"
description: "星体勘测器是岩灵感首领，造成现实创伤，出现于回声屿。"
appliesTo: "重返未来：1999，国际版客户端 111.0.1077（3.9 版）与中国大陆版客户端 113.0.1422（4.1 版）"
caveat: "等级与生命依关卡而定：同一首领在其他关卡或模式的数值不同。"
lastVerified: 2026-12-09
aliases:
  - "Stellar Probe"
  - "星體勘測器"
  - "星体観測機"
  - "천체 탐사기"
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
| 灵感 | 岩 |
| 创伤类型 | 现实 |
| 出现章节 | [回声屿](/zh-cn/enemies/isle-of-echoes/) |

## 关卡

| 关卡 | 模式 | 等级 | 生命 |
| --- | --- | --- | --- |
| 星体灾兆 3 | 回声屿 | 洞悉三1级 | 104,321 |

## 技能

### 被动

**宇宙速度**：回合结束时，若自身携带【护盾】或【反制】，获得【宇宙速度】，持续1回合

### 咒语

**被捕获者・1 阶**：单体攻击，造成160%现实创伤；若目标当前生命高于50%，则额外造成60%现实创伤

**被捕获者・2 阶**：单体攻击，造成240%现实创伤；若目标当前生命高于50%，则额外造成90%现实创伤

**无恶意者・1 阶**：自我反制，进入【嘲讽】状态，且受到伤害降低40%；持续1回合

**无恶意者・2 阶**：自我反制，进入【嘲讽】状态，且受到伤害降低40%；持续2回合

### 至终的仪式

**未来星际大战·序**：群体攻击，对敌方全体造成200%现实创伤；命中时使其陷入【缴械】【缄默】状态1回合

## 状态

- **护盾**：持续时间内，抵挡一定创伤
- **反制**：赋予持续的反制状态，被攻击时触发效果
- **宇宙速度**：受到伤害降低30%，受到本源创伤提升60%
- **嘲讽**：吸引敌人注意。受到部分攻击时，会优先成为攻击目标
- **缴械**：无法使用攻击类普通咒语
- **缄默**：无法使用增益、减益、治疗、反制类普通咒语

## 名称

| 英文 | 简体中文 | 繁体中文 | 日文 | 韩文 |
| --- | --- | --- | --- | --- |
| Stellar Probe | 星体勘测器 | 星體勘測器 | 星体観測機 | 천체 탐사기 |
