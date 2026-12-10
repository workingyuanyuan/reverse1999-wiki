---
title: "启明会·痴人老者"
description: "启明会·痴人老者是岩灵感首领，造成现实创伤，出现于醒梦域。"
appliesTo: "重返未来：1999，国际版客户端 111.0.1077（3.9 版）与中国大陆版客户端 113.0.1422（4.1 版）"
caveat: "等级与生命依关卡而定：同一首领在其他关卡或模式的数值不同。"
lastVerified: 2026-12-09
aliases:
  - "Order of Enlightenment · Senile Fool"
  - "啟明會·癡人老者"
  - "イルミナシオン・愚か者の老人"
  - "계명회·어리석은 노인"
sources:
  - title: "re1999-data，中国大陆版客户端 113.0.1422：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk_ver2.json, weekwalk_ver2_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data，中国大陆版客户端 113.0.1422：CharacterDataConfig.lua（敌人的生命）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data，中国大陆版客户端 113.0.1422：WeekWalk_2HeartResultView.lua（醒梦域）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk_2/view/WeekWalk_2HeartResultView.lua
  - title: "re1999-data-global，国际版客户端 111.0.1077：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk_ver2.json, weekwalk_ver2_scene.json与各语言的文字"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| 项目 | 内容 |
| --- | --- |
| 灵感 | 岩 |
| 创伤类型 | 现实 |
| 出现章节 | [醒梦域](/zh-cn/enemies/lucidscape/) |

## 关卡

| 关卡 | 模式 | 等级 | 生命 |
| --- | --- | --- | --- |
| 第 12 期 EX-3・战斗 2 | 醒梦域 | 洞悉三20级 | 506,406 |

## 简介

> 启明会的信徒，痴迷神秘术的危险老者。
>
> 对于禁忌的执念支撑着他残存的人生，而信仰令那具老迈之躯再次活力充盈。

## 技能

### 被动

**所哀恸者**：若攻击时任意目标处于【状态异常】，攻击后使自身获得1层【坚固】，最多触发5次

**所敬献者**：攻击命中时随机赋予目标【减益集合】中的1种，持续2回合

### 咒语

**一场告解・1 阶**：自我反制，进入【嘲讽】状态，且受到伤害降低40%；持续1回合

**一场告解・2 阶**：自我反制，进入【嘲讽】状态，且受到伤害降低40%；持续2回合

**一句劝诫・1 阶**：单体攻击，造成180%现实创伤，命中时目标携带3个及以上【状态异常】则额外赋予其1层【虚弱】

**一句劝诫・2 阶**：单体攻击，造成220%现实创伤，命中时目标携带3个及以上【状态异常】则额外赋予其1层【虚弱】

### 至终的仪式

**虔诚熊熊燃烧**：群体攻击，对敌方全体造成150%现实创伤，命中时赋予目标2层【虚弱】；攻击后若任意目标生命低于80%，则额外释放1次

## 状态

- **坚固**：被攻击时，受创减免+25%（生效后减少1层）
- **减益集合**：共有6种效果：暴击防御-30%，现实防御-20%，精神防御-20%，【致盲】，【失准】，【裂伤Ⅰ】（优先赋予未拥有的效果）
- **嘲讽**：吸引敌人注意。受到部分攻击时，会优先成为攻击目标
- **虚弱**：攻击时，创伤加成-25%（生效后减少1层）
- **致盲**：单体攻击时，创伤加成-30%
- **失准**：群体攻击时，创伤加成-30%
- **裂伤Ⅰ**：被攻击时，额外受到使用者攻击\*20%的本源创伤

## 名称

| 英文 | 简体中文 | 繁体中文 | 日文 | 韩文 |
| --- | --- | --- | --- | --- |
| Order of Enlightenment · Senile Fool | 启明会·痴人老者 | 啟明會·癡人老者 | イルミナシオン・愚か者の老人 | 계명회·어리석은 노인 |
