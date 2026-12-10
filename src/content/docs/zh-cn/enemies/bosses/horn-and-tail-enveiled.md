---
title: "角与尾的虚像"
description: "角与尾的虚像是木灵感首领，造成现实创伤，出现于深眠域。"
appliesTo: "重返未来：1999，国际版客户端 111.0.1077（3.9 版）与中国大陆版客户端 113.0.1422（4.1 版）"
caveat: "等级与生命依关卡而定：同一首领在其他关卡或模式的数值不同。"
lastVerified: 2026-12-09
aliases:
  - "Horn and Tail Enveiled"
  - "角與尾的虛像"
  - "角と尻尾の虚像"
  - "뿔과 꼬리의 허상"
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
| 创伤类型 | 现实 |
| 出现章节 | [深眠域](/zh-cn/enemies/limbo/) |

## 关卡

| 关卡 | 模式 | 等级 | 生命 |
| --- | --- | --- | --- |
| 第 51 期 EX-7・战斗 2 | 深眠域 | 洞悉三45级 | 441,063 |

## 简介

> 一类殊异的意识化身。包裹于氤氲之雾，以迷离难辨的姿态现世。
>
> 其形如信徒朝拜的图腾，其状若黑夜颓朽的形骸。其于牧神的迷宫中得以分娩，其于堕落与罪恶中觅求救赎。

## 技能

### 被动

**额外款待**：回合开始时，对最左侧敌方角色释放1次【拥怀于缠绵】，自身激情+1

**注目典礼**：敌方回合开始时，赋予上个回合第1个主动使用咒语的敌方角色【袒露】，持续1回合

**衍生崇拜**：免疫激情降低；受到群体攻击时，受到伤害降低70%；每受到3次群体攻击后，释放1次1阶咒语1进行攻击

### 咒语

**舔舐于荆棘・1 阶**：单体攻击，造成200%现实创伤；优先攻击处于【袒露】状态的目标，攻击后使其向前位移3位，并使其陷入【重伤】状态，持续3回合

**拥怀于缠绵・1 阶**：单体攻击，造成200%现实创伤，若目标携带【蛊惑】，则额外造成250%现实伤害；否则攻击后会使其陷入【蛊惑】状态，持续4回合；不会主动释放

### 至终的仪式

**一并，坠入深渊**：群体攻击，对敌方全体造成250%现实创伤；攻击后使目标激情-5，并使随机目标向前位移2位；若目标处于【蛊惑】状态，使目标回复其攻击力200%的生命

## 状态

- **拥怀于缠绵**：单体攻击，造成200%现实创伤，若目标携带【蛊惑】，则额外造成250%现实伤害；否则攻击后会使其陷入【蛊惑】状态，持续4回合；不会主动释放
- **袒露**：受创减免-25%，将成为【舔舐于荆棘】的攻击目标
- **重伤**：受到的治疗效果-50%
- **蛊惑**：受创减免-40%，创伤加成+40%，免疫激情降低
- **舔舐于荆棘**：单体攻击，造成200%现实创伤；优先攻击处于【袒露】状态的目标，攻击后使其向前位移3位，并使其陷入【重伤】状态，持续3回合

## 名称

| 英文 | 简体中文 | 繁体中文 | 日文 | 韩文 |
| --- | --- | --- | --- | --- |
| Horn and Tail Enveiled | 角与尾的虚像 | 角與尾的虛像 | 角と尻尾の虚像 | 뿔과 꼬리의 허상 |
