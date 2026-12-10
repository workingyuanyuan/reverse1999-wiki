---
title: "执剑之人"
description: "执剑之人是兽与木灵感首领，造成精神创伤，出现于深眠域。"
appliesTo: "重返未来：1999，国际版客户端 111.0.1077（3.9 版）与中国大陆版客户端 113.0.1422（4.1 版）"
caveat: "等级与生命依关卡而定：同一首领在其他关卡或模式的数值不同。"
lastVerified: 2026-12-09
aliases:
  - "Sword Bearer"
  - "執劍之人"
  - "剣を持つ者"
  - "칼을 든 자"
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
| 灵感 | 兽、木 |
| 创伤类型 | 精神 |
| 出现章节 | [深眠域](/zh-cn/enemies/limbo/) |

## 关卡

| 关卡 | 模式 | 灵感 | 等级 | 生命 |
| --- | --- | --- | --- | --- |
| 第 48 期 EX-6・战斗 2 | 深眠域 | 兽 | 洞悉三20级 | 324,750 |
| 第 63 期 EX-6・战斗 2 | 深眠域 | 木 | 洞悉三20级 | 354,750 |

## 简介

> 执掌利刃的法官。
>
> 以眼还眼，以牙还牙——她同她肩上的火焰都对此十分笃定。

## 技能

### 被动

**忒弥斯之剑**：攻击时，若自身生命百分比高于目标，则攻击提升30%；若自身生命百分比低于目标，则吸血率提升60%

**忒弥斯之秤**：回合结束时，每损失25%最大生命，下回合行动点+1

**盲眼者**：每次造成伤害后，获得1层【疑虑】；每次受到精神伤害后，获得1层【疑虑】；【疑虑】达到10层后，转为【迟疑】状态，持续1回合

**控制免疫**：不会受到【控制】的影响

### 咒语

**强权・1 阶**：单体攻击，造成200%精神创伤

**强权・2 阶**：单体攻击，造成200%精神创伤；额外附加自身攻击\*50%的本源创伤

### 至终的仪式

**出格的审判官**：单体攻击，驱散自身所有【属性削弱】【状态异常】【控制】，并进入【免疫】1回合；对目标造成400%精神创伤，额外造成攻击\*100%的本源创伤

## 状态

- **疑虑**：受创减免-5%（可以叠加，上限10层，不可驱散）
- **迟疑**：无法行动，受创减免-50%，无视免疫
- **控制**：眩晕，石化，噩梦，冰冻，缴械，缄默，封印等限制角色行动的效果
- **免疫**：不会受到【属性削弱】【状态异常】【控制】影响

## 名称

| 英文 | 简体中文 | 繁体中文 | 日文 | 韩文 |
| --- | --- | --- | --- | --- |
| Sword Bearer | 执剑之人 | 執劍之人 | 剣を持つ者 | 칼을 든 자 |
