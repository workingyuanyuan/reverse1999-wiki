---
title: "旧日的荣耀"
description: "旧日的荣耀是兽灵感首领，造成精神创伤，出现于鬃毛邮报。"
appliesTo: "重返未来：1999，国际版客户端 111.0.1077（3.9 版）与中国大陆版客户端 113.0.1422（4.1 版）"
caveat: "等级与生命依关卡而定：同一首领在其他关卡或模式的数值不同。"
lastVerified: 2026-12-09
aliases:
  - "Glory Days Manifest"
  - "舊日的榮耀"
  - "旧日の栄光"
  - "지난날의 영광"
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
  - title: "Reverse: 1999 Wiki (Fandom)：Glory Days Manifest (Enemy)，修订版本 86803"
    url: https://reverse1999.fandom.com/wiki/Glory_Days_Manifest_(Enemy)?oldid=86803
---
| 项目 | 内容 |
| --- | --- |
| 灵感 | 兽 |
| 创伤类型 | 精神 |
| 出现章节 | [鬃毛邮报](/zh-cn/enemies/manes-bulletin/) |

## 关卡

| 关卡 | 模式 | 等级 | 生命 |
| --- | --- | --- | --- |
| 旧日的荣耀 | 鬃毛邮报 | 洞悉三60级 | 100,000,000 |

## 简介

> 非现实属类，形如战士，蝶翼鸟爪，永远执着于逝去的荣耀。
>
> ”但枯萎的龙舌兰知道，化作蝴蝶不过是烧成碎片；但血腥的蜂蜜知道，化作蜂鸟只是凯旋的谎言。“
>
> 他们说，荣耀是太阳的血，滴落在黑曜石的锋尖上。

## 技能

### 被动

**不屈者反击**：受到攻击后，隐匿度-2（每回合至多触发5次）；受到克制攻击后，隐匿度-3（每回合至多触发2次）；获得控制状态时，隐匿度-10；受到【属性提升】【状态增益】种类大于6/8的单位攻击时，隐匿度-3/6（每回合最多生效6次）；自身隐匿度清空后，对方获得【目击回合】以及额外分数（获得额外分数最多4次），【目击回合】结束后，隐匿度恢复

**殉道者矢志**：友方死亡时，自身获得1层【据守】

**重义者偏执**：攻击时，若目标【属性提升】【状态增益】数量低于8/6，穿透率提升10%/20%；回合结束时，若本回合未行动过，获得1层【郁愤】

**超脱**：主动行动后，观测点+1，观测点满后，释放至终的仪式

**福祉**：受到非克制攻击时，获得100%暴击防御；单次受到伤害不超过30段生命；若已损失20/40/100段生命，受到的本源创伤降低30%/60%/90%，获得20%/40%/60%最终免伤，获得0%/40%/60%最终增伤；之后每损失100段生命，获得5%最终减伤，10%最终增伤（最多获得6次）；若已损失40/100段生命，自身效果获得1次/2次提升

**再造**：回合开始时，若不在【目击回合】中，获得1层【再造·新】，并同步所有本方单位；11回合及之后，自身额外获得2层【再造·威力】

### 咒语

**怯懦者罹难・1 阶**：单体攻击，造成200%精神创伤，自身能力获得1次/2次提升时，额外造成50%/100%精神创伤；若场上不存在殊荣的遗影，则重新进行召唤

**英勇者加冕・1 阶**：单体增强，每存在1名友方，自身获得1层【荆棘】；若场上不存在盛誉的葬仪，则重新进行召唤

### 至终的仪式

**无畏者冲锋**：群体攻击，对敌方全体造成300%精神创伤，若主目标【属性提升】【状态增益】数量低于8，使其获得1层【麻痹】，自身能力获得1次/2次提升时，额外造成50%/100%精神创伤；目标持有6/8种【属性提升】【状态增益】时，降低100%/200%精神创伤

## 状态

- **目击回合**：目击回合中，敌方无法主动行动；进入目击回合时，战斗回合上限随着提升
- **据守**：暴击防御提升3%，最多叠加10层；
- **郁愤**：精神防御，现实防御，抗暴率-5%，最多叠加5层；
- **再造·新**：术法威力+5%，仪式威力+5%，受创减免+5%（效果可叠加，不可驱散）
- **再造·威力**：术法威力+5%，仪式威力+5%（效果可叠加，不可驱散）
- **荆棘**：反弹对方自身攻击\*15%的本源创伤（可以叠加，最多叠加50层，不可驱散）
- **麻痹**：叠加到2层时，变为眩晕或使已存在的眩晕持续时间+1

## 名称

| 英文 | 简体中文 | 繁体中文 | 日文 | 韩文 |
| --- | --- | --- | --- | --- |
| Glory Days Manifest | 旧日的荣耀 | 舊日的榮耀 | 旧日の栄光 | 지난날의 영광 |
