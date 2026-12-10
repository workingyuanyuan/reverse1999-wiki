---
title: "食人树"
description: "食人树是木灵感首领，造成现实与精神创伤，出现于丰收时令与回声屿。"
appliesTo: "重返未来：1999，国际版客户端 111.0.1077（3.9 版）与中国大陆版客户端 113.0.1422（4.1 版）"
caveat: "食人树的技能依关卡而异。"
lastVerified: 2026-12-09
aliases:
  - "Yateveo"
  - "食人樹"
  - "食人木"
  - "식인 나무"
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
| 灵感 | 木 |
| 创伤类型 | 现实、精神 |
| 出现章节 | [丰收时令](/zh-cn/enemies/resource-stages/)、[回声屿](/zh-cn/enemies/isle-of-echoes/) |

## 关卡

| 关卡 | 模式 | 创伤类型 | 等级 | 生命 | 技能组 |
| --- | --- | --- | --- | --- | --- |
| HP-01 | 丰收时令 | 现实 | 25级 | 2,963 | 1 |
| HP-02 | 丰收时令 | 现实 | 洞悉一10级 | 4,982 | 2 |
| HP-03 | 丰收时令 | 现实 | 洞悉一25级 | 7,746 | 2 |
| HP-04 | 丰收时令 | 现实 | 洞悉二1级 | 12,026 | 3 |
| 戏剧的折射 SP-2 | 回声屿 | 精神 | 洞悉三50级 | 467,640 | 4 |

## 简介

> 以人为食的古木，树身上焦黑的粘液映现出人脸的影子。
>
> 当厉火燃尽，狰狞的面孔在余烬中消散。一场祭奠画上了休止符，以咒怨为代价。

## 技能组 1

HP-01・丰收时令

### 被动

**坚硬树皮**：进入战斗时，受创减免+50%；每次受到伤害，受创减免-5%（最多触发10次）

### 咒语

**突刺・1 阶**：群体攻击，对2名敌方造成150%现实创伤

**突刺・2 阶**：群体攻击，对2名敌方造成175%现实创伤；命中时使其现实防御降低15%，持续2回合

**缠绕・1 阶**：单体攻击，造成100%现实创伤；命中时使其陷入【中毒】状态2回合，每回合结束时，对其造成使用者攻击\*40%的本源创伤

**缠绕・2 阶**：单体攻击，造成150%现实创伤；命中时使其陷入【中毒】状态3回合，每回合结束时，对其造成使用者攻击\*40%的本源创伤

### 至终的仪式

**献祭仪典**：群体攻击，对敌方全体造成275%现实创伤

## 技能组 2

HP-02・丰收时令、HP-03・丰收时令

### 被动

**坚硬树皮**：进入战斗时，受创减免+50%；每次受到伤害，受创减免-5%（最多触发10次）

**挣脱桎梏**：回合结束时，若自身生命低于40%，净化自身【属性削弱】【状态异常】【控制】，并获得自身最大生命25%的【免疫护盾】（最多触发1次）

**渴血树魂**：回合开始时，若自身【免疫护盾】未被打破，则释放1次【献祭仪典】；且敌方每处于1种【属性提升】【状态增益】，本次攻击吸血率提升5%（最多触发1次）

### 咒语

**突刺・1 阶**：群体攻击，对2名敌方造成150%现实创伤

**突刺・2 阶**：群体攻击，对2名敌方造成175%现实创伤；命中时使其现实防御降低15%，持续2回合

**缠绕・1 阶**：单体攻击，造成100%现实创伤；命中时使其陷入【中毒】状态2回合，每回合结束时，对其造成使用者攻击\*40%的本源创伤

**缠绕・2 阶**：单体攻击，造成150%现实创伤；命中时使其陷入【中毒】状态3回合，每回合结束时，对其造成使用者攻击\*40%的本源创伤

### 至终的仪式

**献祭仪典**：群体攻击，对敌方全体造成275%现实创伤

## 技能组 3

HP-04・丰收时令

### 被动

**坚硬树皮**：进入战斗时，受创减免+50%；每次受到伤害，受创减免-5%（最多触发10次）

**挣脱桎梏**：回合结束时，若自身生命低于40%，净化自身【属性削弱】【状态异常】【控制】，并获得自身最大生命25%的【免疫护盾】（最多触发1次）

**渴血树魂**：回合开始时，若自身【免疫护盾】未被打破，则释放1次【献祭仪典】；且敌方每处于1种【属性提升】【状态增益】，本次攻击吸血率提升5%（最多触发1次）

**激昂气势Ⅰ**：回合开始时，攻击、造成伤害提升1%（该效果可叠加）

### 咒语

**突刺・1 阶**：群体攻击，对2名敌方造成150%现实创伤

**突刺・2 阶**：群体攻击，对2名敌方造成175%现实创伤；命中时使其现实防御降低15%，持续2回合

**缠绕・1 阶**：单体攻击，造成100%现实创伤；命中时使其陷入【中毒】状态2回合，每回合结束时，对其造成使用者攻击\*40%的本源创伤

**缠绕・2 阶**：单体攻击，造成150%现实创伤；命中时使其陷入【中毒】状态3回合，每回合结束时，对其造成使用者攻击\*40%的本源创伤

### 至终的仪式

**献祭仪典**：群体攻击，对敌方全体造成275%现实创伤

## 技能组 4

戏剧的折射 SP-2・回声屿

### 被动

**土地庇护**：回合开始时，获得5层【土地庇护】。自身处于【土地庇护】时，被攻击前使伤害来源失去10%当前生命；攻击后使目标失去10%当前生命（若为至终的仪式，则额外失去10%当前生命）

**扎根**：行动后获得1层【扎根】；回合开始时若处于【控制】状态，获得3层【扎根】

### 咒语

**模糊心态・1 阶**：单体攻击，造成200%精神创伤

**浅绿气氛・1 阶**：群体攻击，对2名敌方造成150%精神创伤

### 至终的仪式

**虚构的接受方式**：群体攻击，对敌方全体造成300%精神创伤

## 状态

- **中毒**：回合结束时，受到基于释放者攻击的本源创伤（可以叠加）
- **控制**：眩晕，石化，噩梦，冰冻，缴械，缄默，封印等限制角色行动的效果
- **免疫护盾**：护盾存在时，不会受到【属性削弱】【状态异常】【控制】影响
- **献祭仪典**：对敌方全体造成现实创伤
- **土地庇护**：受到伤害降低15%(最多叠加5层，被攻击扣除1层)
- **扎根**：创伤加成+3%，受创回复+3%(叠加10层后变为【繁茂】)
- **繁茂**：免疫【控制】.创伤加成+30%，受创回复+30%，被攻击使攻方受到其自身10%当前生命的本源创伤(不再获得【扎根】)

## 名称

| 英文 | 简体中文 | 繁体中文 | 日文 | 韩文 |
| --- | --- | --- | --- | --- |
| Yateveo | 食人树 | 食人樹 | 食人木 | 식인 나무 |
