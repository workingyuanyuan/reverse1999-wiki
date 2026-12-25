---
title: "野树莓攻略"
description: "野树莓的强度与玩法，由春风满马、雪霁霁_、麒麟Kt、问就是操作解决在 4.2 版评测。"
aliases:
  - "Rubuska guide"
  - "ルブシカ攻略"
  - "루부스카 공략"
  - "野樹莓攻略"
appliesTo: "4.2 版，国服；春风满马、雪霁霁_、麒麟Kt、问就是操作解决的 4 份攻略（Bilibili、YouTube，2026-12-10 至 2026-12-11 发布，2026-12-21、2026-12-22、2026-12-25、2026-12-26 读取）"
lastVerified: 2026-12-26
caveat: "每项数字与评价都是创作者在该列条件下、于其所玩版本与服务器的看法。"
sources:
  - title: "【重返未来1999】这是狂想？明明是重做！野树莓&伽菈波那「狂想」增幅解析！角色简评 增幅效果 开启建议 心相共鸣（YouTube，春风满马，2026-12-13）"
    url: https://www.youtube.com/watch?v=afrg5-vvA-U
  - title: "【重返未来1999】这是狂想？明明是重做！野树莓&伽菈波那「狂想」增幅解析！角色简评 增幅效果 开启建议 心相共鸣（Bilibili，春风满马，2026-12-11）"
    url: https://www.bilibili.com/video/BV1EuC4zPEkp/
  - title: "【1999】狂想改命成功！野树莓最新测评（雪霁献唱版）（Bilibili，雪霁霁_，2026-12-10）"
    url: https://www.bilibili.com/video/BV1GHCLzxEPx/
  - title: "【1999角色解析】爱丝琳+狂想野树莓薪血队测评 I 配队/出牌轴/共鸣心相/技能详解/实战解析（Bilibili，麒麟Kt，2026-12-10）"
    url: https://www.bilibili.com/video/BV1CwC6zLEQD/
  - title: "【重返未来1999】野树莓狂想增幅篇（Bilibili，问就是操作解决，2026-12-10）"
    url: https://www.bilibili.com/video/BV1vfCLzcEEq/
  - title: "re1999-data-global，国际版客户端 112.0.1112：key_binding.json（默认按键）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/json/key_binding.json
  - title: "re1999-data-global，国际版客户端 112.0.1112：fight_technique.json（战斗技巧教学）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/json/fight_technique.json
  - title: "re1999-data-global，国际版客户端 112.0.1112：FightViewHandCard.lua（手牌、按键与回合开始）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/view/FightViewHandCard.lua
  - title: "re1999-data-global，国际版客户端 112.0.1112：FightOperationDataMgr.lua（行动结束的条件、敌人锁定）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/model/data/FightOperationDataMgr.lua
---

## 默认按键

| 动作 | 鼠标或触控 | 键盘（PC） |
| --- | --- | --- |
| 施放咒语或至终的仪式 | 点击该张牌 | 1 至 9，由手牌最左边数起 |
| 移动一张牌、融合两张牌 | 拖动该张牌 | 无 |
| 锁定敌人作为目标 | 点击该敌人 | Q：往左。E：往右 |
| 撤销本回合所有行动 | 点击行动区 | R |

- 同一种咒语、同一阶次的两张牌相邻时，会融合成高一阶的一张。
- 施放一张牌与移动一张牌各消耗 1 个行动点，最后一个行动点用掉后回合自动开始（[操作方法](/zh-cn/systems/controls/)）。

## 定位与评价

|  | [春风满马](https://www.youtube.com/watch?v=afrg5-vvA-U) |
| --- | --- |
| 理由 | 她的狂想提高了增益数值与至终的仪式的覆盖率，也补上了原本缺的功能：解控、免控、全队激情存储，以及薪血队友的至终的仪式不再占手牌上限。 |
| 技巧 | 要玩薪血队，就强烈推荐开启她的狂想。 |
| 理由 | 狂想后，她对单体的增益合计：60% 创伤加成、约 5,100 生命值、约 27% 术法／仪式威力、约 27% 暴击创伤。 |
| 技巧 | 以 4.2 版来说，狂想后的她是薪血队的最优生存位，在薪血队外也相当可靠：保人、激情回转与属性增益几乎不依赖薪血队友，激情存储也和佩施塔一样没有条件。 |

|  | [雪霁霁_](https://www.bilibili.com/video/BV1GHCLzxEPx/) |
| --- | --- |
| 理由 | 狂想的增幅程度非常高，但其实只是把她提升到一位新薪血奶妈应有的强度，因为之前的她太弱，要机制没机制、要数值没数值。 |
| 技巧 | 创作者的结论是：狂想后她对薪血队内的伤害提升总量大约在 40% 到 50% 之间，比之前可谓相当不小。 |

|  | [麒麟Kt](https://www.bilibili.com/video/BV1CwC6zLEQD/) |
| --- | --- |
| 理由 | 狂想 3 级起，她在场时全队每回合共有 4 次免控，每名队友最多可多储存 3 点激情，薪血角色的大招也不占手牌上限，她只少了佩施塔那样的 30% 减伤；创作者认为合理，毕竟薪血队挨打也能攒薪血。 |

## 咒语与洞悉

|  | [春风满马](https://www.youtube.com/watch?v=afrg5-vvA-U) |
| --- | --- |
| 理由 | 狂想后，她的闪念 3 让队伍每回合最多免疫 4 次控制，只要她在场就有，没有其他前提。 |
| 理由 | 狂想后，她的二技能也多了解控，薪血队碰到需要解控的环境时，不必再被迫请图图石子当外援。 |
| 理由 | 原本只能替自己存 3 点溢出激情的被动，狂想后变成替所有队友各存 3 点激情。 |
| 理由 | 她的闪念 3 让我方全体薪血角色的至终的仪式不再占手牌上限，告别了大招反复卡手牌的痛苦。 |
| 理由 | 狂想后，她的一技能从烧自己的血改为烧全队的血，原本牌效尴尬的小牌变成一张能收 4 点薪血的正常手牌，在薪血队里牌效甚至排得上前列。 |
| 理由 | 狂想后，她的影子行头改为每 200 点提供仪式威力（原本 300 点），还多给等量的术法威力，0 塑造时仪式威力从约 15% 提高到约 25%，另有等量术法威力。 |
| 理由 | 狂想后，她开大给予影子盛宴时，每 4,000 生命上限追加 12% 创伤加成，最多 60%；只要 20,000 生命上限就能给满，即使没有薪血队友加血量上限也很容易达成。 |

|  | [雪霁霁_](https://www.bilibili.com/video/BV1GHCLzxEPx/) |
| --- | --- |
| 理由 | 关键点是体系内仪式不再占用手牌上限：原本手里的增益卡开不出来，诺谛卡的反击卡也开不了，非常难受。 |
| 理由 | 狂想后，激情存储改为我方全体生效，一方面提升泛用性，另一方面让循环过快的角色（例如玛丽安娜、塞梅尔维斯）的仪式可以随便开。 |

|  | [麒麟Kt](https://www.bilibili.com/video/BV1CwC6zLEQD/) |
| --- | --- |
| 理由 | 她大招的 60% 创伤加成只给单一目标，不是全队。 |

## 塑造

|  | [雪霁霁_](https://www.bilibili.com/video/BV1GHCLzxEPx/) |
| --- | --- |
| 技巧 | 狂想直接送了一塑的部分效果，但一塑除了前两行字，后面仍能正常提升伤害；两者叠加后持续三回合。 |

## 心相

|  | [问就是操作解决](https://www.bilibili.com/video/BV1vfCLzcEEq/) |
| --- | --- |
| 技巧 | 被问到心相带什么，创作者回答她自己的专属心相流浪即兴曲。 |

## 共鸣

|  | [雪霁霁_](https://www.bilibili.com/video/BV1GHCLzxEPx/) |
| --- | --- |
| 技巧 | 非常建议提升她的共鸣并调频餍足：她所有机制都与生命值挂钩，狂想更依最大生命提升创伤加成，而共鸣管不着别人，只能提升她自己的生命。 |

|  | [麒麟Kt](https://www.bilibili.com/video/BV1CwC6zLEQD/) |
| --- | --- |
| 技巧 | 在薪血队里，她的共鸣顺位第二，仅次于诺谛卡。 |
| 技巧 | 创作者为她列的共鸣调频是餍足。 |

## 狂想

|  | [麒麟Kt](https://www.bilibili.com/video/BV1CwC6zLEQD/) |
| --- | --- |
| 理由 | 她的狂想约值 2,465 点生命（1,040 基础生命加 18%），比共鸣 10 升到 15 的 2,289 还多；她进场时自身的生命上限又会提高影子行头的上限。 |
| 理由 | 狂想 1 级起，每 200 点影子行头提供 1% 暴击创伤、术法威力与仪式威力；满塑造时每 100 点就有。 |
| 理由 | 狂想 4 级时，大招增益多持续 1 回合（0 塑造共 2 回合），并给目标最高 60% 创伤加成，开大时她有 2 万生命上限就能吃满。 |

|  | [问就是操作解决](https://www.bilibili.com/video/BV1vfCLzcEEq/) |
| --- | --- |
| 技巧 | 创作者建议薪血队玩家直接开她的狂想；非薪血队玩家可以看重她的保人能力，当通用生存位使用；除此之外不推荐开。 |
| 理由 | 创作者估计她的狂想综合提升约 40% 到 50%，仅供参考。 |

## 配队

### 薪血队

|  | [麒麟Kt](https://www.bilibili.com/video/BV1CwC6zLEQD/) |
| --- | --- |
| 成员 | [诺谛卡](/zh-cn/arcanists/nautika/) + 爱丝琳 + [野树莓](/zh-cn/arcanists/rubuska/) + [塞梅尔维斯](/zh-cn/arcanists/semmelweis/)或[小瑞安侬](/zh-cn/arcanists/rhiannon/) |
| 备注 | 诺谛卡、爱丝琳、野树莓是固定的三人；小瑞安侬仅限高塑造且有克制时。 |

| 角色 | 心相（麒麟Kt） | 备注 |
| --- | --- | --- |
| 野树莓 | 流浪即兴曲 | 专属心相。 |

## 出牌

|  | [春风满马](https://www.youtube.com/watch?v=afrg5-vvA-U) |
| --- | --- |
| 技巧 | 狂想后，她的大招增益从 1 回合延长为 2 回合；1 塑造时可达 3 回合，省下的行动点可以换成更多薪血点数。 |

|  | [雪霁霁_](https://www.bilibili.com/video/BV1GHCLzxEPx/) |
| --- | --- |
| 技巧 | 狂想后，一技能和诺谛卡一样能烧全队的血，她的是让己方全体失去 10% 当前生命；缺循环时直接放一技能，收益最大。 |

|  | [麒麟Kt](https://www.bilibili.com/video/BV1CwC6zLEQD/) |
| --- | --- |
| 技巧 | 狂想 2 级起，她的攻击牌会烧全队 10% 当前生命，能出但不必优先：诺谛卡的一阶献身于裂隙与塞梅尔维斯的大招都是当前生命的 20%，前者每人最多失去诺谛卡生命上限的 20%。 |
