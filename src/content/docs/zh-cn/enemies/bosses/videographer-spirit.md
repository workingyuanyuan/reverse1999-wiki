---
title: "跟拍的幽灵"
description: "跟拍的幽灵是木灵感首领，造成精神创伤，出现于深眠域。"
appliesTo: "重返未来：1999，国际版客户端 111.0.1077（3.9 版）与中国大陆版客户端 113.0.1422（4.1 版）"
caveat: "等级与生命依关卡而定：同一首领在其他关卡或模式的数值不同。"
lastVerified: 2026-12-09
aliases:
  - "Videographer Spirit"
  - "跟拍的幽靈"
  - "撮影者の幽霊"
  - "파파라치 유령"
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
| 第 61 期 EX-6・战斗 1 | 深眠域 | 洞悉三20级 | 187,679 |

## 简介

> 穿行于人群的幽灵。
>
> 双脚飘浮在空中，他活着的时候从未感到如此轻松。

## 技能

### 被动

**新摄影论**：每2回合开始时，进入【隐现】状态1回合

**新摄影论Ⅲ**：当自身处于【隐现】状态时，穿透率提升30%

**连续行动Ⅰ**：行动点+1

**控制抗性**：当回合结束时，若处于【控制】，则赋予自身1层【控制抗性】

### 咒语

**旁观者・1 阶**：单体攻击，造成200%精神创伤

**旁观者・2 阶**：单体攻击，造成250%精神创伤；命中时使其陷入【致盲】状态1回合

**见证者・1 阶**：单体攻击，造成200%精神创伤

**见证者・2 阶**：单体攻击，造成250%精神创伤；命中时使其激情-1

### 至终的仪式

**昂贵的好照片**：群体攻击，对敌方全体造成300%精神创伤；并使其他友方进入【隐现】状态，持续1回合

## 状态

- **隐现**：被现实创伤攻击时，受创减免+50%
- **控制**：眩晕，石化，噩梦，冰冻，缴械，缄默，封印等限制角色行动的效果
- **控制抗性**：叠加4层时转为永久控制免疫
- **致盲**：单体攻击时，创伤加成-30%

## 名称

| 英文 | 简体中文 | 繁体中文 | 日文 | 韩文 |
| --- | --- | --- | --- | --- |
| Videographer Spirit | 跟拍的幽灵 | 跟拍的幽靈 | 撮影者の幽霊 | 파파라치 유령 |

## 版本差异

- 国际版客户端中，第 61 期 EX-6・战斗 1的跟拍的幽灵的灵感为兽。
