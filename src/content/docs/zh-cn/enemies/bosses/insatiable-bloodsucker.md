---
title: "急性猩红症"
description: "急性猩红症是木灵感首领，造成精神创伤，出现于鬃毛邮报。"
appliesTo: "重返未来：1999，国际版客户端 111.0.1077（3.9 版）与中国大陆版客户端 113.0.1422（4.1 版）"
caveat: "等级与生命依关卡而定：同一首领在其他关卡或模式的数值不同。"
lastVerified: 2026-12-09
aliases:
  - "Insatiable Bloodsucker"
  - "急性猩紅症"
  - "急性渇血症"
  - "급성 선홍증"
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
---
| 项目 | 内容 |
| --- | --- |
| 灵感 | 木 |
| 创伤类型 | 精神 |
| 出现章节 | [鬃毛邮报](/zh-cn/enemies/manes-bulletin/) |

## 关卡

| 关卡 | 模式 | 等级 | 生命 |
| --- | --- | --- | --- |
| 急性猩红症 | 鬃毛邮报 | 洞悉三60级 | 100,000,000 |

## 简介

> “我也想有一个如假包换的血食怪叔叔。报社的邮件催促不动那些拖欠稿件的家伙，但血翼和獠牙或许可以。”
>
> 是否只要足够渴求，就可以看见理想实现的那一天。

## 技能

### 被动

**超脱**：主动行动后，观测点+1，观测点满后，释放至终的仪式

**福祉**：受到非克制攻击时，获得100%暴击防御；单次受到伤害不超过30段生命；若已损失20/40/100段生命，受到的本源创伤降低30%/60%/90%，获得20%/40%/60%最终免伤，获得0%/40%/60%最终增伤；之后每损失100段生命，获得5%最终减伤，10%最终增伤（最多获得6次）；若已损失40/100段生命，自身效果获得1次/2次提升

**再造**：回合开始时，若不在【目击回合】中，获得1层【再造·新】，并同步所有本方单位；11回合及之后，自身额外获得2层【再造·威力】

**夜翼之下**：受到攻击后，隐匿度-2（每回合至多触发5次）；受到克制攻击后，隐匿度-3（每回合至多触发2次）；免疫控制状态，将其改为隐匿度-10；受到群体攻击后，隐匿度-2（每回合至多触发8次）；自身隐匿度清空后，对方获得【目击回合】以及额外分数（获得额外分数最多4次），【目击回合】结束后，隐匿度恢复

**血裔传播**：回合开始时，若我方战场有空位，则至多召唤2个渴血患者；回合开始时【渴血】达到6层，则展开术阵【血食瘟疫】；自身能力获得2次提升时，【渴血】达到5层即会展开术阵【血食瘟疫】

**无尽吸食**：敌方被【控制】时，获得1层【渴血】；受到处于吟诵状态下的角色攻击时，赋予其1层【吟诵干扰】；回合结束时，赋予敌方全体2层【血侵】；自身基础现实和精神防御提升20%

### 咒语

**猩红入侵・1 阶**：单体攻击，造成250%精神创伤，并为目标赋予5层【血侵】；自身能力获得至少1次提升时，额外造成100%精神创伤

**鲜血渴求・1 阶**：群体攻击，对敌方全体造成150%精神创伤，为目标赋予3层【血侵】；并赋予自身1层【渴血】；自身能力获得至少1次提升时，额外造成60%精神创伤

### 至终的仪式

**赠夜幕以飨祭**：群体攻击，对敌方全体造成400%精神创伤，目标每有1层【血侵】，本次攻击额外造成10%精神创伤；攻击后赋予敌方全体3层【血侵】，为自身赋予1层【渴血】；自身能力获得2次提升时，额外造成150%精神创伤

## 状态

- **目击回合**：目击回合中，敌方无法主动行动；进入目击回合时，战斗回合上限随着提升
- **再造·新**：术法威力+5%，仪式威力+5%，受创减免+5%（效果可叠加，不可驱散）
- **再造·威力**：术法威力+5%，仪式威力+5%（效果可叠加，不可驱散）
- **渴血**：若回合开始时达到6层，则展开术阵【血食瘟疫】（最多叠加6层，不可驱散）；自身能力获得2次提升时，【渴血】达到5层即会展开术阵【血食瘟疫】
- **血食瘟疫**：【术阵】效果：回合开始时，急性猩红症获得现实防御+30%，持续1回合；回合结束时，对敌方全体造成其最大生命\*30%的本源创伤
- **控制**：眩晕，石化，噩梦，冰冻，缴械，缄默，封印等限制角色行动的效果
- **吟诵干扰**：叠加至3层时获得【眩晕】状态2回合（不可驱散）
- **血侵**：受到的治疗效果-30%（效果不叠加）；单回合内我方累计使用3次及以上的增益类、反制类咒语或至终的仪式后，减少10层（最多叠加20层，不可驱散）
- **术阵**：战场效果，能够持续影响场上角色（敌我双方同时只能存在1种术阵）
- **眩晕**：无法行动

## 名称

| 英文 | 简体中文 | 繁体中文 | 日文 | 韩文 |
| --- | --- | --- | --- | --- |
| Insatiable Bloodsucker | 急性猩红症 | 急性猩紅症 | 急性渇血症 | 급성 선홍증 |
