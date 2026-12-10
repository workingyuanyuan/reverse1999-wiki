---
title: "罗波那像"
description: "罗波那像是岩灵感首领，造成现实创伤，出现于回声屿。"
appliesTo: "重返未来：1999，国际版客户端 111.0.1077（3.9 版）与中国大陆版客户端 113.0.1422（4.1 版）"
caveat: "等级与生命依关卡而定：同一首领在其他关卡或模式的数值不同。"
lastVerified: 2026-12-09
aliases:
  - "Ravana Statue"
  - "羅波那像"
  - "ラーヴァナ像"
  - "라바나상"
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
  - title: "Reverse: 1999 Wiki (Fandom)：Ravana Statue (Enemy)，修订版本 109680"
    url: https://reverse1999.fandom.com/wiki/Ravana_Statue_(Enemy)?oldid=109680
---
| 项目 | 内容 |
| --- | --- |
| 灵感 | 岩 |
| 创伤类型 | 现实 |
| 出现章节 | [回声屿](/zh-cn/enemies/isle-of-echoes/) |

## 关卡

| 关卡 | 模式 | 等级 | 生命 |
| --- | --- | --- | --- |
| 星体灾兆 5 | 回声屿 | 洞悉三10级 | 125,874 |

## 简介

> 受操控的罗刹像，跨越了虚妄与真实的界限。
>
> 它带来暴虐与哀泣，且不知懊悔。

## 技能

### 被动

**土崩瓦解**：进入战斗时，获得最大生命\*30%的【金刚加护】（最多触发1次）；失去【金刚加护】后，陷入【易碎】状态2回合

**连续行动Ⅰ**：行动点+1

**卫星**：进入战斗时，获得15层【卫星】，每次受到攻击后减少1层

### 咒语

**引祸・1 阶**：单体攻击，造成160%现实创伤；命中时使目标造成伤害降低15%，持续1回合

**恶念・1 阶**：群体攻击，对2名敌方造成120%现实创伤；命中时使其暴击创伤降低30%，持续1回合

### 至终的仪式

**世界需消亡一次**：群体攻击，对敌方全体造成300%现实创伤；自身受创回复提升30%，失去护盾后该效果消失；若未处于【护盾】中，并获得自身最大生命\*30%的【金刚加护】，持续3回合

## 状态

- **金刚加护**：护盾；暴击防御+20%，受创减免+20%；不会陷入易碎状态
- **易碎**：受创减免-30%，暴击防御-30%
- **卫星**：受创减免+70%，受到攻击后减少1层
- **护盾**：持续时间内，抵挡一定创伤

## 名称

| 英文 | 简体中文 | 繁体中文 | 日文 | 韩文 |
| --- | --- | --- | --- | --- |
| Ravana Statue | 罗波那像 | 羅波那像 | ラーヴァナ像 | 라바나상 |
