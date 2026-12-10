---
title: "“雅典市民”"
description: "“雅典市民”是星灵感首领，造成现实创伤，出现于醒梦域。"
appliesTo: "重返未来：1999，国际版客户端 111.0.1077（3.9 版）与中国大陆版客户端 113.0.1422（4.1 版）"
caveat: "等级与生命依关卡而定：同一首领在其他关卡或模式的数值不同。"
lastVerified: 2026-12-09
aliases:
  - "\"Athenian\""
  - "「アテナイの市民」"
  - "‘아테네 시민’"
sources:
  - title: "re1999-data，中国大陆版客户端 113.0.1422：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk_ver2.json, weekwalk_ver2_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data，中国大陆版客户端 113.0.1422：CharacterDataConfig.lua（敌人的生命）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data，中国大陆版客户端 113.0.1422：WeekWalk_2HeartResultView.lua（醒梦域）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk_2/view/WeekWalk_2HeartResultView.lua
  - title: "re1999-data-global，国际版客户端 111.0.1077：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk_ver2.json, weekwalk_ver2_scene.json与各语言的文字"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| 项目 | 内容 |
| --- | --- |
| 灵感 | 星 |
| 创伤类型 | 现实 |
| 出现章节 | [醒梦域](/zh-cn/enemies/lucidscape/) |

## 关卡

| 关卡 | 模式 | 等级 | 生命 |
| --- | --- | --- | --- |
| 第 7 期 EX-4・战斗 2 | 醒梦域 | 洞悉三45级 | 212,082 |

## 简介

> 装扮成雅典市民的士兵，服从于秩序神教。
>
> 以秩序之名，他们将繁华与欢乐变为混乱。

## 技能

### 被动

**共同伪装**：受到攻击时，每存在1名友方，受到伤害降低15%

**机敏防御**：受到【刺杀】攻击后，使自身【目击值】大幅提升（每回合最多触发1次）

**为了秩序**：进入战斗及每3回合开始时，赋予自身【秩序至上】，受到【刺杀】攻击后解除

### 咒语

**冲撞・1 阶**：单体攻击，造成160%精神创伤；若目标不处于【属性提升】【状态增益】中，额外造成80%精神创伤

**冲撞・2 阶**：单体攻击，造成240%精神创伤；若目标不处于【属性提升】【状态增益】中，额外造成80%精神创伤

**践踏・1 阶**：单体攻击，造成200%精神创伤；攻击后驱散目标1种【属性提升】【状态增益】

**践踏・2 阶**：单体攻击，造成300%精神创伤；攻击后驱散目标2种【属性提升】【状态增益】

### 至终的仪式

**秩序的伪装**：群体攻击，对敌方全体造成250%精神创伤；攻击后驱散目标所有【属性提升】【状态增益】

## 状态

- **刺杀**：与攻击目标每差距100点暴击技巧，本次攻击最终造成伤害提升5%
- **目击值**：受到【刺杀】攻击时，受到伤害提升50%

  无目击值或者低目击值可以被任意攻击触发【刺杀】；

  中目击值或者高目击值受到伤害减少30%；

  目击值提升至高时，将获得其最大生命\*30%的【护盾】，【护盾】被击破后目击值清零
- **秩序至上**：术法威力提升40%，穿透率提升30%
- **护盾**：持续时间内，抵挡一定创伤

## 名称

| 英文 | 简体中文 | 繁体中文 | 日文 | 韩文 |
| --- | --- | --- | --- | --- |
| "Athenian" | “雅典市民” | “雅典市民” | 「アテナイの市民」 | ‘아테네 시민’ |
