---
title: "信仰的移位·Ⅱ型"
description: "信仰的移位·Ⅱ型是首领，造成精神创伤，出现于鬃毛邮报。"
appliesTo: "重返未来：1999，国际版客户端 111.0.1077（3.9 版）与中国大陆版客户端 113.0.1422（4.1 版）"
caveat: "信仰的移位·Ⅱ型的技能依关卡而异。"
lastVerified: 2026-12-09
aliases:
  - "Distortion of Faith Type II"
  - "信仰の変遷・Ⅱ型"
  - "신앙의 이동·Ⅱ형"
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
| 信仰的移位·Ⅱ型 | 鬃毛邮报 | 洞悉三60级 | 200,000,000 | 1 |
| 信仰的移位·Ⅱ型 | 鬃毛邮报活动模式 | 洞悉三60级 | 200,000,000 | 2 |

## 简介

> 非现实属类，更加轻柔，更加粘稠，就像你梦中最渴求的归宿。是啊，你表示过拒绝，但你感受到手指探入你的眼窝、脑髓与骨节，似曾相识，而又崭新。
>
> 嘘，蓝色，新的蓝色，一个蓝色的梦。

## 技能组 1

信仰的移位·Ⅱ型・鬃毛邮报

### 被动

**众目所归**：每回合开始，赋予敌方随机单体【迷乱】状态；灵感耐受度清空后，失去2段生命，1回合后回复全部灵感耐受度

**盲目虔诚**：每回合结束时，获得8层【虔信】，自身能力获得2次提升时，额外获得2层【虔信】；【虔信】到达40层时，移除自身全部的【虔信】立刻释放【迷乱扰动】

**真诚祷告**：敌方使用减益类型咒语时，获得1层【祷言回响】，持续3回合；回合结束时，若敌方本回合使用超过5张减益咒语，自身受创减免-50%，持续1回合

**超脱**：主动行动后，观测点+1，观测点满后，释放至终的仪式

**福祉**：单次受到伤害不超过30段生命；若已损失20/40/100段生命，受到的本源创伤降低30%/60%/90%，获得20%/40%/60%最终免伤，获得0%/40%/60%最终增伤；之后每损失100段生命，获得5%最终减伤，10%最终增伤（最多获得6次）；若已损失40/100段生命，自身效果获得1次/2次提升

**再造**：回合开始时，若不处于灵感脆弱状态，获得1层【再造·新】，并同步所有本方单位；11回合及之后，自身额外获得2层【再造·威力】

**控制免疫**：不会受到【控制】的影响

### 咒语

**崇敬浪潮・1 阶**：群体攻击，对2名敌人造成200%精神创伤；攻击后获得1层【坚固】和1层【激昂】，自身能力获得至少1次提升时，额外获得1层【坚固】和1层【激昂】

**乐园裂隙・1 阶**：群体攻击，对敌方全体造成100%精神创伤；攻击后赋予目标1层【崩溃】状态，自身能力获得至少1次提升时，额外赋予1层【崩溃】

### 至终的仪式

**迷狂信仰复归**：群体攻击，对敌方全体造成160%精神创伤；攻击后获得【虔信升华】，持续3回合，【虔信升华】：回合结束时，每存在一名未处于【控制】状态的友方，获得2层【虔信】

## 技能组 2

信仰的移位·Ⅱ型・鬃毛邮报活动模式

### 被动

**众目所归**：每回合开始，赋予敌方随机单体【迷乱】状态；灵感耐受度清空后，失去2段生命，1回合后回复全部灵感耐受度

**盲目虔诚**：每回合结束时，获得8层【虔信】，自身能力获得2次提升时，额外获得2层【虔信】；【虔信】到达40层时，移除自身全部的【虔信】立刻释放【迷乱扰动】

**真诚祷告**：敌方使用减益类型咒语时，获得1层【祷言回响】，持续3回合；回合结束时，若敌方本回合使用超过5张减益咒语，自身受创减免-50%，持续1回合

**超脱**：主动行动后，观测点+1，观测点满后，释放至终的仪式

**福祉**：单次受到伤害不超过60段生命；若已损失30/60/120段生命，受到的本源创伤降低30%/60%/96%，获得20%/40%/60%最终免伤，获得0%/40%/60%最终增伤；之后每损失80段生命，获得5%最终减伤，10%最终增伤（最多获得7次）；若已损失40/100段生命，自身效果获得1次/2次提升

**再造**：回合开始时，若不处于灵感脆弱状态，获得1层【再造·新】，并同步所有本方单位；11回合及之后，自身额外获得2层【再造·威力】

**控制免疫**：不会受到【控制】的影响

### 咒语

**崇敬浪潮・1 阶**：群体攻击，对2名敌人造成200%精神创伤；攻击后获得1层【坚固】和1层【激昂】，自身能力获得至少1次提升时，额外获得1层【坚固】和1层【激昂】

**乐园裂隙・1 阶**：群体攻击，对敌方全体造成100%精神创伤；攻击后赋予目标1层【崩溃】状态，自身能力获得至少1次提升时，额外赋予1层【崩溃】

### 至终的仪式

**迷狂信仰复归**：群体攻击，对敌方全体造成160%精神创伤；攻击后获得【虔信升华】，持续3回合，【虔信升华】：回合结束时，每存在一名未处于【控制】状态的友方，获得2层【虔信】

## 状态

- **迷乱**：回合开始时，获得1张咒语【应当无言】，回合结束时，若剩余咒语中存在【应当无言】，随机冻结两张咒语
- **虔信**：到达40层时，移除自身全部的【虔信】立刻释放【迷乱扰动】
- **迷乱扰动**：群体攻击，对敌方全体造成300%精神创伤，每有1层【祷言回响】，额外减少10%精神创伤，自身能力获得2次提升时，额外造成200%的精神伤害
- **祷言回响**：受创减免-2%，可叠加10层，存在【祷言回响】时，【迷乱扰动】的伤害会被降低
- **再造·新**：术法威力+5%，仪式威力+5%，受创减免+5%（效果可叠加，不可驱散）
- **再造·威力**：术法威力+5%，仪式威力+5%（效果可叠加，不可驱散）
- **控制**：眩晕，石化，噩梦，冰冻，缴械，缄默，封印等限制角色行动的效果
- **坚固**：被攻击时，受创减免+25%（生效后减少1层）
- **激昂**：攻击时，创伤加成+50%（生效后减少1层）
- **崩溃**：暴击率-30%，暴击创伤-30%，受创减免-15%（可叠加，成为增益咒语的目标后移除1层，释放增益咒语后移除3层）
- **虔信升华**：回合结束时，每存在一名未处于【控制】状态的友方，获得2层【虔信】
- **应当无言**：减益咒语，我方随机单体获得【缴械】（2回合）
- **缴械**：无法使用攻击类普通咒语

## 名称

| 英文 | 简体中文 | 繁体中文 | 日文 | 韩文 |
| --- | --- | --- | --- | --- |
| Distortion of Faith Type II | 信仰的移位·Ⅱ型 | 信仰的移位·Ⅱ型 | 信仰の変遷・Ⅱ型 | 신앙의 이동·Ⅱ형 |
