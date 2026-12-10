---
title: "信仰的移位"
description: "信仰的移位是灵灵感首领，造成精神创伤，出现于鬃毛邮报。"
appliesTo: "重返未来：1999，国际版客户端 111.0.1077（3.9 版）与中国大陆版客户端 113.0.1422（4.1 版）"
caveat: "等级与生命依关卡而定：同一首领在其他关卡或模式的数值不同。"
lastVerified: 2026-12-09
aliases:
  - "Distortion of Faith"
  - "信仰の変遷"
  - "신앙의 이동"
sources:
  - title: "re1999-data，中国大陆版客户端 113.0.1422：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, activity.json, activity128_stage.json, activity128_episode.json, activity128_countboss.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data，中国大陆版客户端 113.0.1422：CharacterDataConfig.lua（敌人的生命）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data，中国大陆版客户端 113.0.1422：BossRushController.lua（鬃毛邮报）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/bossrush/controller/BossRushController.lua
  - title: "re1999-data，中国大陆版客户端 113.0.1422：Activity128Config.lua（鬃毛邮报）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/versionactivity1_4/act128/config/Activity128Config.lua
  - title: "re1999-data-global，国际版客户端 111.0.1077：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, activity.json, activity128_stage.json, activity128_episode.json, activity128_countboss.json与各语言的文字"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
  - title: "Reverse: 1999 Wiki (Fandom)：Distortion of Faith (Enemy)，修订版本 86895"
    url: https://reverse1999.fandom.com/wiki/Distortion_of_Faith_(Enemy)?oldid=86895
---
| 项目 | 内容 |
| --- | --- |
| 灵感 | 灵 |
| 创伤类型 | 精神 |
| 出现章节 | [鬃毛邮报](/zh-cn/enemies/manes-bulletin/) |

## 关卡

| 关卡 | 模式 | 等级 | 生命 |
| --- | --- | --- | --- |
| 信仰的移位 | 鬃毛邮报 | 洞悉三60级 | 100,000,000 |

## 简介

> 非现实属类，比信仰更深入心灵，比传说更牵动思绪。它如一首美妙的歌、一句柔和的言语，像母亲，像长姐，像无形之手轻轻掠过心口，安抚着你，慰藉着你，随时随地。

## 技能

### 被动

**信仰解离**：受到攻击后，隐匿度-2（每回合至多触发5次）；受到克制攻击后，隐匿度-3（每回合至多触发2次）；免疫控制状态，将其改为隐匿度-10；成为主动使用的减益咒语目标后，隐匿度-5；自身隐匿度清空后，对方获得【目击回合】以及额外分数（获得额外分数最多4次），【目击回合】结束后，隐匿度恢复

**意识侵染**：受到攻击时，每有1名友方，自身受创减免、抗暴率、暴击防御提升30%，若不存在友方，攻击者术法威力-20%；成为主动释放的减益咒语目标后，获得1层【侵染】，释放至终的仪式后，移除自身【侵染】

**异端审判**：攻击时，自身每有1种【状态增益】，伤害提升50%；自身能力获得1次/2次提升时，伤害提升效果改为100%/200%

**超脱**：主动行动后，观测点+1，观测点满后，释放至终的仪式

**福祉**：受到非克制攻击时，获得100%暴击防御；单次受到伤害不超过30段生命；若已损失20/40/100段生命，受到的本源创伤降低30%/60%/90%，获得20%/40%/60%最终免伤，获得0%/40%/60%最终增伤；之后每损失100段生命，获得5%最终减伤，10%最终增伤（最多获得6次）；若已损失40/100段生命，自身效果获得1次/2次提升

**再造**：回合开始时，若不在【目击回合】中，获得1层【再造·新】，并同步所有本方单位；11回合及之后，自身额外获得2层【再造·威力】

### 咒语

**心灵浪潮・1 阶**：群体攻击，对2名敌人造成200%精神创伤；攻击后召唤1个福祉的先兆；自身能力获得至少1次提升时，额外造成60%精神创伤

**乐园破碎・1 阶**：群体攻击，对敌方全体造成100%精神创伤；赋予目标1层【崩溃】状态，攻击后召唤一个恩典的表象；自身能力获得至少1次提升时，额外造成40%精神创伤并额外赋予1层【崩溃】状态

### 至终的仪式

**自由意志湮灭**：群体攻击，对敌方全体造成160%精神创伤；赋予目标2层【崩溃】状态；每存在1名友方，额外造成100%精神创伤；自身能力获得2次提升时，额外造成100%精神创伤并额外赋予2层【崩溃】状态

## 状态

- **目击回合**：目击回合中，敌方无法主动行动；进入目击回合时，战斗回合上限随着提升
- **侵染**：回合结束时，受到自身最大生命\*5%的本源创伤（可以叠加）
- **再造·新**：术法威力+5%，仪式威力+5%，受创减免+5%（效果可叠加，不可驱散）
- **再造·威力**：术法威力+5%，仪式威力+5%（效果可叠加，不可驱散）
- **崩溃**：暴击率-30%，暴击创伤-30%，受创减免-15%（可叠加，成为增益咒语的目标后移除1层，释放增益咒语后移除3层）

## 名称

| 英文 | 简体中文 | 繁体中文 | 日文 | 韩文 |
| --- | --- | --- | --- | --- |
| Distortion of Faith | 信仰的移位 | 信仰的移位 | 信仰の変遷 | 신앙의 이동 |
