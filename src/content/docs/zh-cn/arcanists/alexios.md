---
title: "阿利克西欧斯"
description: "阿利克西欧斯是 5 星兽灵感刺杀角色，造成现实创伤，以肾上腺素取代激情。"
appliesTo: "重返未来：1999，国际版客户端 111.0.1077（3.9 版）与中国大陆版客户端 113.0.1422（4.1 版）"
caveat: "阿利克西欧斯没有激情：回合开始时若肾上腺素达到 8 点，会自动施放至终的仪式，并将肾上腺素归 0。"
lastVerified: 2026-11-22
aliases:
  - "Alexios"
  - "亞歷克西歐斯"
  - "アレクシオス"
  - "알렉시오스"
art:
  - title: "Reverse: 1999 Wiki (Fandom)，File:Alexios.png"
    url: https://reverse1999.fandom.com/wiki/File:Alexios.png
  - title: "图片档，2025-08-08 上传"
    url: https://static.wikia.nocookie.net/reverse1999/images/b/bd/Alexios.png/revision/latest?cb=20250808061052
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
  - title: "Reverse: 1999 Wiki (Fandom)，Alexios，修订版 84947"
    url: https://reverse1999.fandom.com/wiki/Alexios?oldid=84947
---

![阿利克西欧斯全身立绘](/art/characters/alexios.webp)

| 项目 | 内容 |
| --- | --- |
| 稀有度 | 5 星 |
| 灵感 | 兽 |
| 创伤类型 | 现实 |
| 标签 | 输出、仪式、刺杀 |
| 生日 | 8 月 7 日 |
| 共鸣调频 | [十字形组](/zh-cn/systems/resonance/)：洞彻、赤诚、恍然惊诧、希冀、瞬息迷狂 |
| 游戏内推荐的心相 | [夜色亵渎者](/zh-cn/psychubes/blasphemer-of-night/) |
| 中国大陆版上线 | 2025-08-28 |
| 国际版上线 | 2025-08-28 |
| 档案 | [封面、单品、文化、衣着与语音](/zh-cn/arcanists/alexios/profile/) |

## 属性

| 洞悉 | 等级 | 生命 | 攻击 | 现实防御 | 精神防御 | 暴击技巧 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,381 | 241 | 92 | 92 | 637 |
| 0 | 30 | 2,097 | 367 | 140 | 140 | 637 |
| 1 | 40 | 3,515 | 614 | 234 | 234 | 722 |
| 2 | 50 | 5,242 | 916 | 348 | 348 | 807 |
| 3 | 60 | 6,167 | 1,077 | 410 | 410 | 892 |

每次洞悉增加 1 级数值的 13.4%（向下取整），表中数值已计入。心相与共鸣在这些基础数值之上另外加成。

## 咒语

### “强于阿瑞斯。”

**1 阶**：单体攻击，造成200%现实创伤；使自身肾上腺素+1

**2 阶**：单体攻击，造成300%现实创伤；使自身肾上腺素+2

**3 阶**：单体攻击，造成500%现实创伤；使自身肾上腺素+4

### “胜过阿波罗！”

**1 阶**：群体攻击，对2名敌人造成120%现实创伤；暴击时，使自身肾上腺素+1

**2 阶**：群体攻击，对2名敌人造成180%现实创伤；暴击时，使自身肾上腺素+2

**3 阶**：群体攻击，对2名敌人造成300%现实创伤；暴击时，使自身肾上腺素+4

## 至终的仪式：恐惧烧灼之日

群体攻击，对敌方全体造成400%现实创伤，使自身获得1层【伊述之血】，本次攻击为1次【刺杀】

## 传承

**洞悉 0・先觉**：激情点替换为肾上腺素；回合开始时：肾上腺素达到8可以释放至终的仪式，并清空肾上腺素

**洞悉 1・血，抑或哀鸣**：回合开始时，使自身肾上腺素+1

**洞悉 2・血，抑或哀鸣Ⅱ**：进入战斗时，造成伤害提升8%

**洞悉 3・血，抑或哀鸣Ⅲ**：任意己方攻击触发【刺杀】后，使自身肾上腺素+1；

任意己方攻击触发【刺杀】后，若其他友方存在【刺杀】角色，5%概率释放至终的仪式，每回合最多触发1次；若其他友方存在卡珊德拉，概率提升至10%

| 洞悉 | 等級上限 | 材料 |
| --- | --- | --- |
| 1 | 40 | 利齒子兒 12,000；獸涎典殘篇 ×6；清掃咒 ×4；不休輪 ×4 |
| 2 | 50 | 利齒子兒 30,000；獸涎典孤卷 ×8；液化戰慄 ×4；祝聖秘銀 ×3 |
| 3 | 60 | 利齒子兒 120,000；獸涎典全章 ×12；微光蛾翼燈 ×4；長青劍 ×2 |

## 塑造

**塑造 1**：“**强于阿瑞斯**。”在咒语1/2/3阶时，造成的现实创伤提升至240/360/600%

**塑造 2**：**先觉**回合开始时，获得肾上腺素提升至2

**塑造 3**：“**胜过阿波罗**！”在咒语1/2/3阶时，造成的现实创伤提升至150/225/375%

**塑造 4**：**恐惧烧灼之日**【伊述之血】额外造成现实创伤提升至100%

**塑造 5**：**恐惧烧灼之日**造成的现实创伤提升至500%

## 状态

- **伊述之血**：【恐惧烧灼之日】额外造成80%现实创伤，最多叠加5层（效果可叠加）
- **刺杀**：与攻击目标每差距100点暴击技巧，本次攻击最终造成伤害提升5%
- **恐惧烧灼之日**：群体攻击，对敌方全体造成400%现实创伤，使自身获得1层【伊述之血】，本次攻击视为【刺杀】

## 名称

| 英文 | 简体中文 | 繁体中文 | 日文 | 韩文 |
| --- | --- | --- | --- | --- |
| Alexios | 阿利克西欧斯 | 亞歷克西歐斯 | アレクシオス | 알렉시오스 |
