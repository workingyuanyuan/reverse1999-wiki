---
title: "红斗篷"
description: "红斗篷是 4 星岩灵感神秘学家，能同时对 2 名敌人造成现实创伤并装填银光子弹。"
appliesTo: "重返未来：1999，国际版客户端 111.0.1077（3.9 版）与中国大陆版客户端 113.0.1422（4.1 版）"
caveat: "一发银弹只对生命高于 50% 的目标追加伤害，一场挥舞只对生命低于 50% 的目标追加伤害；塑造会将这两个门槛分别调整为 40% 与 60%。"
lastVerified: 2026-11-22
aliases:
  - "Mondlicht"
  - "紅斗篷"
  - "モントリヒト"
  - "빨간 망토"
art:
  - title: "Reverse: 1999 Wiki (Fandom)，File:Mondlicht.png"
    url: https://reverse1999.fandom.com/wiki/File:Mondlicht.png
  - title: "图片档，2023-11-04 上传"
    url: https://static.wikia.nocookie.net/reverse1999/images/3/3b/Mondlicht.png/revision/latest?cb=20231104185712
sources:
  - title: "re1999-data-global，国际版客户端 111.0.1077：角色与技能资料表"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
  - title: "re1999-data-global，国际版客户端 111.0.1077：英文文字"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/7308a19ec644c60fd539034c9815cfaa23237dda/data/configs/language/language_en.json
  - title: "re1999-data，中国大陆版客户端 113.0.1422：character.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json/character.json
  - title: "re1999-data，中国大陆版客户端 113.0.1422：character_level.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json/character_level.json
  - title: "re1999-data，中国大陆版客户端 113.0.1422：character_rank.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json/character_rank.json
  - title: "re1999-data，中国大陆版客户端 113.0.1422：SkillConfig.lua（各等级与洞悉的属性）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/SkillConfig.lua
  - title: "re1999-data，中国大陆版客户端 113.0.1422：HeroMo.lua（属性画面的基础数值）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/model/HeroMo.lua
  - title: "Reverse: 1999 Wiki (Fandom)，Mondlicht，修订版 88285"
    url: https://reverse1999.fandom.com/wiki/Mondlicht?oldid=88285
---

![红斗篷全身立绘](/art/characters/mondlicht.webp)

| 项目 | 内容 |
| --- | --- |
| 稀有度 | 4 星 |
| 灵感 | 岩 |
| 创伤类型 | 现实 |
| 标签 | 输出、子弹 |
| 生日 | 1 月 1 日 |
| 共鸣调频 | [Z 形组](/zh-cn/systems/resonance/)：洞彻、赤诚、怜悯、安恬泰然、循序平衡 |
| 游戏内推荐的心相 | [大娱乐至上](/zh-cn/psychubes/luxurious-leisure/)、[必要的记录](/zh-cn/psychubes/his-bounden-duty/) |
| 中国大陆版上线 | 2023-05-31 |
| 国际版上线 | 2023-10-26 |
| 衣着 | [银枪管](/zh-cn/garments/events/) |
| 档案 | [封面、单品、文化、衣着与语音](/zh-cn/arcanists/mondlicht/profile/) |

## 属性

| 洞悉 | 等级 | 生命 | 攻击 | 现实防御 | 精神防御 | 暴击技巧 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,237 | 242 | 99 | 121 | 150 |
| 0 | 30 | 1,877 | 368 | 150 | 184 | 150 |
| 1 | 40 | 3,146 | 616 | 252 | 308 | 170 |
| 2 | 50 | 4,691 | 919 | 376 | 459 | 190 |

每次洞悉增加 1 级数值的 13.4%（向下取整），表中数值已计入。心相与共鸣在这些基础数值之上另外加成。

## 咒语

### 一发银弹

**1 阶**：群体攻击，对2名敌方造成120%现实创伤；若目标当前生命高于50%，则额外造成50%现实创伤

**2 阶**：群体攻击，对2名敌方造成180%现实创伤；若目标当前生命高于50%，则额外造成75%现实创伤

**3 阶**：群体攻击，对2名敌方造成300%现实创伤；若目标当前生命高于50%，则额外造成125%现实创伤

### 一场挥舞

**1 阶**：群体攻击，对2名敌方造成120%现实创伤；若目标当前生命低于50%，则额外造成50%现实创伤

**2 阶**：群体攻击，对2名敌方造成180%现实创伤；若目标当前生命低于50%，则额外造成75%现实创伤

**3 阶**：群体攻击，对2名敌方造成300%现实创伤；若目标当前生命低于50%，则额外造成125%现实创伤

## 至终的仪式：比大坏狼更可怕

单体攻击，造成450%现实创伤；回复本次造成伤害\*50%生命

## 传承

**洞悉 1・猎手本能**：进入战斗及之后的每3回合，装备1颗【银质子弹】

**洞悉 2・猎手本能Ⅱ**：进入战斗时，攻击提升5%

| 洞悉 | 等級上限 | 材料 |
| --- | --- | --- |
| 1 | 40 | 利齒子兒 8,000；岩中典殘篇 ×4；苦鹽簇 ×3；幸運咒語 ×2 |
| 2 | 50 | 利齒子兒 25,000；岩中典孤卷 ×8；未知種根骨 ×2；齧咬盒 ×2 |

## 塑造

**塑造 1**：**比大坏狼更可怕**造成的现实创伤提升至500%

**塑造 2**：**一发银弹**造成额外现实创伤的条件变为目标生命高于40%

**塑造 3**：**一场挥舞**造成额外现实创伤的条件变为目标生命低于60%

**塑造 4**：**比大坏狼更可怕**造成的现实创伤提升至550%

**塑造 5**：**比大坏狼更可怕**造成的现实创伤提升至600%

## 状态

- **银质子弹**：攻击后，使主目标3回合内现实防御-20%（生效后减少1层）

## 名称

| 英文 | 简体中文 | 繁体中文 | 日文 | 韩文 |
| --- | --- | --- | --- | --- |
| Mondlicht | 红斗篷 | 紅斗篷 | モントリヒト | 빨간 망토 |
