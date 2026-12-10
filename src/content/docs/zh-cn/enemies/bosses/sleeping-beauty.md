---
title: "睡美人"
description: "睡美人是木灵感首领，造成精神创伤，出现于回声屿。"
appliesTo: "重返未来：1999，国际版客户端 111.0.1077（3.9 版）与中国大陆版客户端 113.0.1422（4.1 版）"
caveat: "等级与生命依关卡而定：同一首领在其他关卡或模式的数值不同。"
lastVerified: 2026-12-09
aliases:
  - "Sleeping Beauty"
  - "眠り姫"
  - "잠자는 숲속의 공주"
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
| 创伤类型 | 精神 |
| 出现章节 | [回声屿](/zh-cn/enemies/isle-of-echoes/) |

## 关卡

| 关卡 | 模式 | 等级 | 生命 |
| --- | --- | --- | --- |
| 戏剧的折射 10 | 回声屿 | 洞悉三40级 | 403,056 |

## 简介

> 噩梦缠身,等待命定之人的唤醒

## 技能

### 被动

**睡美人**：进入战斗时,获得【无梦之梦】;当自身处于【无梦之梦】时,每回合开始创伤加成、受创减免+15%;其他友方退场时,失去25%最大生命;回合开始时不存在其他友方,则驱散【无梦之梦】

**梦之纱**：回合结束时,若不处于【无梦之梦】且没有【护盾】,则获得已损失生命\*20%的护盾.【护盾】消失时,失去10%最大生命

**日升夜临**：回合结束时,全场单位获得【白昼】；回合开始时,全场单位获得【黑夜】

**连续行动Ⅰ**：行动点+1

### 咒语

**盘旋的哼唱・1 阶**：群体攻击，对2名敌方造成120%现实创伤；命中时赋予目标2层【燃烧】

**盘旋的哼唱・2 阶**：群体攻击，对2名敌方造成150%现实创伤；命中时赋予目标2层【燃烧】

**意愿的自由・1 阶**：群体削弱，使敌方全体暴击防御-15%，现实防御-15%,持续2回合

**意愿的自由・2 阶**：群体削弱，使敌方全体暴击防御-20%，现实防御-20%,持续2回合

### 至终的仪式

**等血液涌上咽喉**：对目标赋予10层燃烧,对目标以外的其他敌方赋予5层燃烧,赋予全体己方1层【激昂】，追加使用一次【间奏曲】，且本次攻击术法威力提高5%\*主目标溢出的燃烧层数

## 状态

- **无梦之梦**：无法行动,受到伤害固定为1(不可驱散)
- **护盾**：持续时间内，抵挡一定创伤
- **白昼**：攻击-15%，受创减免-15%
- **黑夜**：攻击+15%，受创减免+15%
- **燃烧**：受到治疗效果降低15%（效果不叠加)；回合结束时受到基于携带者攻击\*4%的本源创伤（效果可叠加，最多可叠加30层，多层燃烧仅视为1个【状态异常】，生效后扣除一半层数)
- **激昂**：攻击时，创伤加成+50%（生效后减少1层）
- **间奏曲**：对敌方全体造成50%的现实创伤，若目标陷入【燃烧】状态，则每层【燃烧】状态将额外造成10%现实创伤

## 名称

| 英文 | 简体中文 | 繁体中文 | 日文 | 韩文 |
| --- | --- | --- | --- | --- |
| Sleeping Beauty | 睡美人 | 睡美人 | 眠り姫 | 잠자는 숲속의 공주 |
