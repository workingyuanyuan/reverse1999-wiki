---
title: "摇滚孤魂"
description: "摇滚孤魂是岩灵感首领，造成精神创伤，出现于回声屿。"
appliesTo: "重返未来：1999，国际版客户端 111.0.1077（3.9 版）与中国大陆版客户端 113.0.1422（4.1 版）"
caveat: "等级与生命依关卡而定：同一首领在其他关卡或模式的数值不同。"
lastVerified: 2026-12-09
aliases:
  - "Rolling Stone"
  - "搖滾孤魂"
  - "ロックンロールの魂"
  - "로큰롤 고스트"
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
| 创伤类型 | 精神 |
| 出现章节 | [回声屿](/zh-cn/enemies/isle-of-echoes/) |

## 关卡

| 关卡 | 模式 | 等级 | 生命 |
| --- | --- | --- | --- |
| 星体灾兆 8 | 回声屿 | 洞悉三30级 | 305,524 |

## 简介

> 永远自由自在，永远迎风破浪，所有星星都在看着你呢，别害羞了！摇滚起来！

## 技能

### 被动

**听听新玩意**：当本回合未主动使用过咒语，回合结束进入【躁动的心】状态

**摇滚未亡**：释放至终的仪式后，回收所有随行音响

**三重奏**：回合结束时，若生命低于80%/60%/40%/20%，依次召唤3个随行音响（每个阶段最多触发1次）

**控制抗性**：当回合结束时，若处于【控制】，则赋予自身1层【控制抗性】

### 咒语

**洗洗耳朵・1 阶**：单体攻击，造成200%精神创伤

**洗洗耳朵・2 阶**：单体攻击，造成300%精神创伤

**晒晒眼睛・1 阶**：群体攻击，对2名敌方造成150%精神创伤

**晒晒眼睛・2 阶**：群体攻击，对2名敌方造成175%精神创伤；暴击时，使其激情-1

### 至终的仪式

**狂欢与不眠夜**：群体攻击，对敌方全体造成300%精神创伤

## 状态

- **躁动的心**：暴击率+50%，溢出暴击率转化为暴击创伤；暴击后消失
- **控制**：眩晕，石化，噩梦，冰冻，缴械，缄默，封印等限制角色行动的效果
- **控制抗性**：叠加4层时转为永久控制免疫

## 名称

| 英文 | 简体中文 | 繁体中文 | 日文 | 韩文 |
| --- | --- | --- | --- | --- |
| Rolling Stone | 摇滚孤魂 | 搖滾孤魂 | ロックンロールの魂 | 로큰롤 고스트 |
