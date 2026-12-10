---
title: "吵闹的幽灵"
description: "吵闹的幽灵是灵灵感首领，造成精神创伤，出现于深眠域。"
appliesTo: "重返未来：1999，国际版客户端 111.0.1077（3.9 版）与中国大陆版客户端 113.0.1422（4.1 版）"
caveat: "等级与生命依关卡而定：同一首领在其他关卡或模式的数值不同。"
lastVerified: 2026-12-09
aliases:
  - "Noisy Spirit"
  - "吵鬧的幽靈"
  - "騒がしい幽霊"
  - "시끄러운 유령"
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
| 第 54 期 EX-5・战斗 2 | 深眠域 | 洞悉三10级 | 51,548 |

## 简介

> 试图引起注意的幽灵。
>
> 家具自行移动，水龙头总也关不紧，时钟在错误的时间里鸣响……显然，这是一场团伙作案。

## 技能

### 被动

**好孩子**：进入战斗时，进入【隐蔽】状态2回合（最多触发1次）

**好孩子Ⅱ**：进入战斗时，受创回复提升10%

**连续行动Ⅰ**：行动点+1

**控制抗性**：当回合结束时，若处于【控制】，则赋予自身1层【控制抗性】

### 咒语

**恶作剧・1 阶**：单体攻击，造成160%精神创伤；本次攻击穿透率提升30%

**恶作剧・2 阶**：单体攻击，造成240%精神创伤；本次攻击穿透率提升30%

**贴耳话・1 阶**：单体攻击，造成200%精神创伤

**贴耳话・2 阶**：单体攻击，造成200%精神创伤；命中时使其精神防御降低25%，持续2回合

### 至终的仪式

**阳光并不温柔**：自我反制，进入【嘲讽】状态，受到伤害降低20%，受创回复提升20%，持续3回合；同时进入【隐蔽】状态1回合

## 状态

- **隐蔽**：闪避非至终的仪式的现实创伤攻击
- **控制**：眩晕，石化，噩梦，冰冻，缴械，缄默，封印等限制角色行动的效果
- **控制抗性**：叠加4层时转为永久控制免疫
- **嘲讽**：吸引敌人注意。受到部分攻击时，会优先成为攻击目标

## 名称

| 英文 | 简体中文 | 繁体中文 | 日文 | 韩文 |
| --- | --- | --- | --- | --- |
| Noisy Spirit | 吵闹的幽灵 | 吵鬧的幽靈 | 騒がしい幽霊 | 시끄러운 유령 |
