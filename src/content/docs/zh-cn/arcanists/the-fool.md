---
title: "弄臣"
description: "弄臣是 3 星星灵感神秘学家，造成精神创伤、削减敌人激情，并以腐蚀反制攻击。"
appliesTo: "重返未来：1999，国际版客户端 111.0.1077（3.9 版）与中国大陆版客户端 113.0.1422（4.1 版）"
caveat: "腐蚀每回合依敌人当下生命的比例造成伤害，但上限不会超过弄臣自身最大生命的相同比例。"
lastVerified: 2026-11-22
aliases:
  - "The Fool"
  - "ジェスター"
  - "광대"
art:
  - title: "Reverse: 1999 Wiki (Fandom)，File:The Fool.png"
    url: https://reverse1999.fandom.com/wiki/File:The_Fool.png
  - title: "图片档，2023-10-22 上传"
    url: https://static.wikia.nocookie.net/reverse1999/images/8/81/The_Fool.png/revision/latest?cb=20231022003331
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
  - title: "Reverse: 1999 Wiki (Fandom)，The Fool，修订版 88261"
    url: https://reverse1999.fandom.com/wiki/The_Fool?oldid=88261
---

![弄臣全身立绘](/art/characters/the-fool.webp)

| 项目 | 内容 |
| --- | --- |
| 稀有度 | 3 星 |
| 灵感 | 星 |
| 创伤类型 | 精神 |
| 标签 | 输出 |
| 生日 | 9 月 4 日 |
| 共鸣调频 | [U 形组](/zh-cn/systems/resonance/)：亢奋、餍足、沉静、节制、安恬泰然 |
| 游戏内推荐的心相 | [美丽新世界](/zh-cn/psychubes/brave-new-world/)、[跳房子游戏](/zh-cn/psychubes/hopscotch/)、[第二次生命](/zh-cn/psychubes/her-second-life/) |
| 中国大陆版上线 | 2023-05-31 |
| 国际版上线 | 2023-10-26 |
| 衣着 | [影子巧挑班](/zh-cn/garments/events/) |
| 档案 | [封面、单品、文化、衣着与语音](/zh-cn/arcanists/the-fool/profile/) |

## 属性

| 洞悉 | 等级 | 生命 | 攻击 | 现实防御 | 精神防御 | 暴击技巧 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,460 | 198 | 112 | 125 | 151 |
| 0 | 30 | 2,216 | 301 | 169 | 190 | 151 |
| 1 | 40 | 3,715 | 503 | 284 | 318 | 171 |
| 2 | 50 | 5,540 | 750 | 424 | 474 | 191 |

每次洞悉增加 1 级数值的 13.4%（向下取整），表中数值已计入。心相与共鸣在这些基础数值之上另外加成。

## 咒语

### 智者

**1 阶**：单体攻击，造成200%精神创伤

**2 阶**：单体攻击，造成250%精神创伤；命中时使其激情-1

**3 阶**：单体攻击，造成400%精神创伤；命中时使其激情-2

### 愚者

**1 阶**：自我反制，进入【嘲讽】状态1回合；当受到攻击时，使对方陷入【腐蚀】状态2回合，每回合结束时受到15%当前生命的本源创伤，最高不超过使用者最大生命的15%

**2 阶**：自我反制，进入【嘲讽】状态1回合；当受到攻击时，使对方陷入【腐蚀】状态2回合，每回合结束时受到25%当前生命的本源创伤，最高不超过使用者最大生命的25%

**3 阶**：自我反制，进入【嘲讽】状态1回合；当受到攻击时，使对方陷入【腐蚀】状态2回合，每回合结束时受到35%当前生命的本源创伤，最高不超过使用者最大生命的35%

## 至终的仪式：预告外的即兴演出

群体攻击，对敌方全体造成250%精神创伤；命中时若目标处于【腐蚀】状态中，则使其持续回合+1

## 传承

**洞悉 1・谢幕之前**：进入战斗时，进入【剧中愚者】状态,持续2回合（最多触发1次）

**洞悉 2・谢幕之前Ⅱ**：进入战斗时，现实防御、精神防御提升10%

| 洞悉 | 等級上限 | 材料 |
| --- | --- | --- |
| 1 | 40 | 利齒子兒 5,000；星升典殘篇 ×2；破碎骨片 ×2 |
| 2 | 50 | 利齒子兒 20,000；星升典孤卷 ×4；粗糙銀錠 ×2；鹽封曼德拉 ×2 |

## 塑造

**塑造 1**：**预告外的即兴演出**造成的精神创伤提升至280%

**塑造 2**：**智者**在咒语1/2/3阶时，造成的精神创伤提升至220/280/450%

**塑造 3**：**愚者**在咒语1/2阶时，【腐蚀】造成的本源创伤提升至20/30%当前生命

**塑造 4**：**预告外的即兴演出**造成的精神创伤提升至310%

**塑造 5**：**预告外的即兴演出**造成的精神创伤提升至350%

## 状态

- **嘲讽**：吸引敌人注意。受到部分攻击时，会优先成为攻击目标
- **腐蚀**：回合结束时，受到基于持有者当前生命的本源创伤
- **剧中愚者**：受创减免、抗暴率+25%

## 名称

| 英文 | 简体中文 | 繁体中文 | 日文 | 韩文 |
| --- | --- | --- | --- | --- |
| The Fool | 弄臣 | 弄臣 | ジェスター | 광대 |
