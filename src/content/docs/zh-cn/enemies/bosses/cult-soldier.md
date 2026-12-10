---
title: "秩序神教士兵"
description: "秩序神教士兵是岩灵感首领，造成现实创伤，出现于醒梦域。"
appliesTo: "重返未来：1999，国际版客户端 111.0.1077（3.9 版）与中国大陆版客户端 113.0.1422（4.1 版）"
caveat: "等级与生命依关卡而定：同一首领在其他关卡或模式的数值不同。"
lastVerified: 2026-12-09
aliases:
  - "Cult Soldier"
  - "コスモスの兵士"
  - "코스모스 교단 병사"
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
| 灵感 | 岩 |
| 创伤类型 | 现实 |
| 出现章节 | [醒梦域](/zh-cn/enemies/lucidscape/) |

## 关卡

| 关卡 | 模式 | 等级 | 生命 |
| --- | --- | --- | --- |
| 第 7 期 EX-4・战斗 1 | 醒梦域 | 洞悉三45级 | 530,206 |

## 简介

> 服从于秩序神教的士兵。
>
> 混沌与秩序都太遥远，但德谟斯的暴怒十分真实。

## 技能

### 被动

**协同经验**：受到攻击时，每存在1名友方，受到伤害降低15%

**众目睽睽**：受到【刺杀】攻击后，使其他友方【目击值】提升（每回合最多触发1次）

**为了秩序**：进入战斗及每3回合开始时，赋予自身【秩序至上】，受到【刺杀】攻击后解除

### 咒语

**戳刺・1 阶**：单体攻击，造成160%现实创伤；若目标处于【属性削弱】【状态异常】【控制】中，额外造成80%现实创伤

**戳刺・2 阶**：单体攻击，造成240%现实创伤；若目标处于【属性削弱】【状态异常】【控制】中，额外造成80%现实创伤

**突击・1 阶**：单体攻击，造成200%现实创伤；命中时使其陷入【重伤】状态2回合

**突击・2 阶**：单体攻击，造成300%现实创伤；命中时使其陷入【重伤】状态2回合

### 至终的仪式

**秩序的征伐**：群体攻击，对敌方全体造成250%现实创伤；命中时赋予目标3层【钝化】

## 状态

- **刺杀**：与攻击目标每差距100点暴击技巧，本次攻击最终造成伤害提升5%
- **目击值**：受到【刺杀】攻击时，受到伤害提升50%

  无目击值或者低目击值可以被任意攻击触发【刺杀】；

  中目击值或者高目击值受到伤害减少30%；

  目击值提升至高时，将获得其最大生命\*30%的【护盾】，【护盾】被击破后目击值清零
- **秩序至上**：术法威力提升40%，穿透率提升30%
- **控制**：眩晕，石化，噩梦，冰冻，缴械，缄默，封印等限制角色行动的效果
- **重伤**：受到的治疗效果-50%
- **钝化**：造成伤害降低25%（使用咒语暴击后减少1层）
- **护盾**：持续时间内，抵挡一定创伤

## 名称

| 英文 | 简体中文 | 繁体中文 | 日文 | 韩文 |
| --- | --- | --- | --- | --- |
| Cult Soldier | 秩序神教士兵 | 秩序神教士兵 | コスモスの兵士 | 코스모스 교단 병사 |
