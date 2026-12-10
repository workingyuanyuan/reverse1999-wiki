---
title: "超限的囚徒·Ⅱ型"
description: "超限的囚徒·Ⅱ型是首领，造成精神创伤，出现于鬃毛邮报。"
appliesTo: "重返未来：1999，国际版客户端 111.0.1077（3.9 版）与中国大陆版客户端 113.0.1422（4.1 版）"
caveat: "超限的囚徒·Ⅱ型的技能依关卡而异。"
lastVerified: 2026-12-09
aliases:
  - "Captive of Transcendentality Type II"
  - "超越の囚人・Ⅱ型"
  - "한계 초월의 죄수·Ⅱ형"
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
| 灵感 | — |
| 创伤类型 | 精神 |
| 出现章节 | [鬃毛邮报](/zh-cn/enemies/manes-bulletin/) |

## 关卡

| 关卡 | 模式 | 等级 | 生命 | 技能组 |
| --- | --- | --- | --- | --- |
| 超限的囚徒·Ⅱ型 | 鬃毛邮报 | 洞悉三60级 | 200,000,000 | 1 |
| 超限的囚徒·Ⅱ型 | 鬃毛邮报活动模式 | 洞悉三60级 | 200,000,000 | 2 |

## 简介

> 非现实属类，它存在于文字与文字之间、墙角不起眼的裂隙中、镜子背面、一粒尘埃，以及一片枯萎的玫瑰花瓣上。
>
> “它并无意义，是的，我们总试图在无意义中寻求意义，借以填满长到可以被称为无限，又短到转瞬即逝的生命。”

## 技能组 1

超限的囚徒·Ⅱ型・鬃毛邮报

### 被动

**有问无答**：回合结束敌方获得【回答】3层，受到群体/单体攻击后移除攻击者1/2层【回答】

**意识干涉**：敌方受到攻击时，在该次攻击中每损失25%最大生命时，获得1层【麻痹】【洗脑】

**多重顾问的桎梏**：每回合结束时，获得5层【礼仪】，自身能力获得1/2次提升时，额外获得5/10层【礼仪】；受到单体至终的仪式攻击后，失去5层【礼仪】

**超脱**：主动行动后，观测点+1，观测点满后，释放至终的仪式

**控制免疫**：不会受到【控制】的影响

**福祉**：单次受到伤害不超过60段生命；若已损失20/40/100段生命，受到的本源创伤降低30%/60%/90%，获得20%/40%/60%最终免伤，获得0%/40%/60%最终增伤；之后每损失100段生命，获得5%最终减伤，10%最终增伤（最多获得6次）；若已损失40/100段生命，自身效果获得1次/2次提升

**再造**：回合开始时，若不处于韧性击破状态，获得1层【再造·新】，并同步所有本方单位；11回合及之后，自身额外获得2层【再造·威力】

### 咒语

**梦境的边缘・1 阶**：单体攻击，对1名敌人造成300%精神创伤；赋予目标1层【洗脑】，持续2回合；自身能力获得1/2次提升时，额外造成100%/200%精神创伤

**现实的虚妄・1 阶**：单体攻击，对1名敌人造成300%精神创伤；并额外附加1层【麻痹】；自身能力获得1/2次提升时，额外附加1/2层【麻痹】

### 至终的仪式

**自我指涉的悖论**：单体攻击，对1名敌人造成400%精神创伤；赋予目标【思辨】状态，持续1回合；自身能力获得2次提升时，额外造成100%精神创伤

## 技能组 2

超限的囚徒·Ⅱ型・鬃毛邮报活动模式

### 被动

**有问无答**：回合结束敌方获得【回答】3层，受到群体/单体攻击后移除攻击者1/2层【回答】

**意识干涉**：敌方受到攻击时，在该次攻击中每损失25%最大生命时，获得1层【麻痹】【洗脑】

**多重顾问的桎梏**：每回合结束时，获得5层【礼仪】，自身能力获得1/2次提升时，额外获得5/10层【礼仪】；受到单体至终的仪式攻击后，失去5层【礼仪】

**超脱**：主动行动后，观测点+1，观测点满后，释放至终的仪式

**控制免疫**：不会受到【控制】的影响

**福祉**：单次受到伤害不超过60段生命；若已损失30/60/120段生命，受到的本源创伤降低30%/60%/96%，获得20%/40%/60%最终免伤，获得0%/40%/60%最终增伤；之后每损失80段生命，获得5%最终减伤，10%最终增伤（最多获得7次）；若已损失40/100段生命，自身效果获得1次/2次提升

**再造**：回合开始时，若不处于韧性击破状态，获得1层【再造·新】，并同步所有本方单位；11回合及之后，自身额外获得2层【再造·威力】

### 咒语

**梦境的边缘・1 阶**：单体攻击，对1名敌人造成300%精神创伤；赋予目标1层【洗脑】，持续2回合；自身能力获得1/2次提升时，额外造成100%/200%精神创伤

**现实的虚妄・1 阶**：单体攻击，对1名敌人造成300%精神创伤；并额外附加1层【麻痹】；自身能力获得1/2次提升时，额外附加1/2层【麻痹】

### 至终的仪式

**自我指涉的悖论**：单体攻击，对1名敌人造成400%精神创伤；赋予目标【思辨】状态，持续1回合；自身能力获得2次提升时，额外造成100%精神创伤

## 状态

- **回答**：术法威力-5%，仪式威力-5%（可叠加，至多叠加20层）
- **麻痹**：叠加到2层时，变为眩晕或使已存在的眩晕持续时间+1
- **洗脑**：最大生命-20%（可叠加4层，分别计算回合数）
- **礼仪**：仪式威力提升3%（效果可叠加，最多叠加100层，不可驱散，释放至终的仪式后消失）
- **控制**：眩晕，石化，噩梦，冰冻，缴械，缄默，封印等限制角色行动的效果
- **再造·新**：术法威力+5%，仪式威力+5%，受创减免+5%（效果可叠加，不可驱散）
- **再造·威力**：术法威力+5%，仪式威力+5%（效果可叠加，不可驱散）
- **思辨**：创伤加成-200%；主动使用咒语后，激情+1

## 名称

| 英文 | 简体中文 | 繁体中文 | 日文 | 韩文 |
| --- | --- | --- | --- | --- |
| Captive of Transcendentality Type II | 超限的囚徒·Ⅱ型 | 超限的囚徒·Ⅱ型 | 超越の囚人・Ⅱ型 | 한계 초월의 죄수·Ⅱ형 |
