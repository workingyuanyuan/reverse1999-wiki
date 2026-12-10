---
title: "超限的囚徒"
description: "超限的囚徒是灵灵感首领，造成精神创伤，出现于鬃毛邮报。"
appliesTo: "重返未来：1999，国际版客户端 111.0.1077（3.9 版）与中国大陆版客户端 113.0.1422（4.1 版）"
caveat: "等级与生命依关卡而定：同一首领在其他关卡或模式的数值不同。"
lastVerified: 2026-12-09
aliases:
  - "Captive of Transcendentality"
  - "超越の囚人"
  - "한계 초월의 죄수"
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
  - title: "Reverse: 1999 Wiki (Fandom)：Captive of Transcendentality (Enemy)，修订版本 87123"
    url: https://reverse1999.fandom.com/wiki/Captive_of_Transcendentality_(Enemy)?oldid=87123
---
| 项目 | 内容 |
| --- | --- |
| 灵感 | 灵 |
| 创伤类型 | 精神 |
| 出现章节 | [鬃毛邮报](/zh-cn/enemies/manes-bulletin/) |

## 关卡

| 关卡 | 模式 | 等级 | 生命 |
| --- | --- | --- | --- |
| 超限的囚徒 | 鬃毛邮报 | 洞悉三60级 | 100,000,000 |

## 简介

> 非现实属类，它存在于文字与文字之间、墙角不起眼的裂隙中、镜子背面、一粒尘埃，以及一片枯萎的玫瑰花瓣上。
>
> “它并无意义，是的，我们总试图在无意义中寻求意义，借以填满长到可以被称为无限，又短到转瞬即逝的生命。”

## 技能

### 被动

**文学交流**：受到攻击后，隐匿度-2（每回合至多触发5次）；受到克制攻击后，隐匿度-3（每回合至多触发2次）；免疫控制状态，将其改为隐匿度-10；成为主动释放的单体非仪式咒语的目标后，隐匿度-5；自身隐匿度清空后，对方获得【目击回合】以及额外分数（获得额外分数最多4次），【目击回合】结束后，隐匿度恢复

**有问必答**：受到攻击时，攻击方术法威力-30%，受到单体额外行动攻击时，攻击方仪式威力+30%；回合结束时，若不在【目击回合】中，赋予敌方全体3层【回答】状态；受到群体/单体攻击后，移除攻击者1/2层【回答】

**多重顾问的局限**：回合结束时，若不在【目击回合】中，赋予自身5层【礼仪】；自身能力获得1次/2次提升时，改为获得10/20层；受到单体至终的仪式攻击后，失去5层【礼仪】

**超脱**：主动行动后，观测点+1，观测点满后，释放至终的仪式

**福祉**：受到非克制攻击时，获得100%暴击防御；单次受到伤害不超过30段生命；若已损失20/40/100段生命，受到的本源创伤降低30%/60%/90%，获得20%/40%/60%最终免伤，获得0%/40%/60%最终增伤；之后每损失100段生命，获得5%最终减伤，10%最终增伤（最多获得6次）；若已损失40/100段生命，自身效果获得1次/2次提升

**再造**：回合开始时，若不在【目击回合】中，获得1层【再造·新】，并同步所有本方单位；11回合及之后，自身额外获得2层【再造·威力】

### 咒语

**理念的裂隙・1 阶**：群体攻击，对2名敌人造成250%精神创伤；赋予目标1层【洗脑】，持续2回合；自身能力获得至少1次提升时，额外造成100%精神创伤

**存在的消散・1 阶**：群体攻击，对2名敌人造成250%精神创伤；并额外造成目标已损失生命20%的本源创伤；自身能力获得至少1次提升时，额外造成100%精神创伤

### 至终的仪式

**无限递归的答案**：群体攻击，对所有敌人造成250%精神创伤；赋予目标【思辨】状态，持续1回合；自身能力获得2次提升时，额外造成100%精神创伤

## 状态

- **目击回合**：目击回合中，敌方无法主动行动；进入目击回合时，战斗回合上限随着提升
- **回答**：术法威力-5%，仪式威力-5%（可叠加，至多叠加20层）
- **礼仪**：仪式威力提升3%（效果可叠加，最多叠加100层，不可驱散，释放至终的仪式后消失）
- **再造·新**：术法威力+5%，仪式威力+5%，受创减免+5%（效果可叠加，不可驱散）
- **再造·威力**：术法威力+5%，仪式威力+5%（效果可叠加，不可驱散）
- **洗脑**：最大生命-20%（可叠加4层，分别计算回合数）
- **思辨**：创伤加成-200%；主动使用咒语后，激情+1

## 名称

| 英文 | 简体中文 | 繁体中文 | 日文 | 韩文 |
| --- | --- | --- | --- | --- |
| Captive of Transcendentality | 超限的囚徒 | 超限的囚徒 | 超越の囚人 | 한계 초월의 죄수 |
