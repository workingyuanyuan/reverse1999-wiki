---
title: "波泽蒂攻略"
description: "波泽蒂的强度与玩法，由问就是操作解决、雪霁霁_在 4.2 版评测。"
aliases:
  - "Bozzetto guide"
  - "ポツェッティ攻略"
  - "보제토 공략"
  - "波澤蒂攻略"
appliesTo: "4.2 版，国服；问就是操作解决、雪霁霁_的 2 份攻略（Bilibili，2026-12-10 至 2026-12-11 发布，2026-12-22、2026-12-23 读取）"
lastVerified: 2026-12-23
caveat: "每项数字与评价都是创作者在该列条件下、于其所玩版本与服务器的看法。"
sources:
  - title: "【重返未来1999】波泽蒂角色测评解析（Bilibili，问就是操作解决，2026-12-11）"
    url: https://www.bilibili.com/video/BV1wfCWzAEDp/
  - title: "【1999新五星】没诺蒂卡值得练吗？强度怎幺样？波泽蒂机制讲解+配队解析（Bilibili，雪霁霁_，2026-12-10）"
    url: https://www.bilibili.com/video/BV1sZCjzSEvr/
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

|  | [问就是操作解决](https://www.bilibili.com/video/BV1wfCWzAEDp/) |
| --- | --- |
| 技巧 | 考虑到她整体的塑造增幅，创作者认为强度约为 0 塑造诺谛卡的 90%。 |
| 技巧 | 创作者在回复中说明条件：满塑造的她约有 0 塑造诺谛卡 80%～90% 的强度，属于比较标准的五星输出角色。 |

|  | [雪霁霁_](https://www.bilibili.com/video/BV1sZCjzSEvr/) |
| --- | --- |
| 理由 | 她是五星薪血输出主 C，是诺谛卡的下位替代，做不到平替。 |
| 技巧 | 创作者不推荐为了她补薪血队，但推荐在已有薪血队的前提下培养她。 |
| 理由 | 她是岩属性，在焦点闪回的岩属性克制关内打群体表现很不错，所以免费角色在队友齐的情况下一定建议培养。 |
| 理由 | 她作为薪血 C，烧血能力需要队友补足；以五星定位而非六星的标准来看，有这么多自拐与循环手段，已是很不错的设计。 |
| 技巧 | 作为五星角色可以当作过渡，拿这个阵容打某些关卡完全没有问题。 |

## 心相

|  | [问就是操作解决](https://www.bilibili.com/video/BV1wfCWzAEDp/) |
| --- | --- |
| 技巧 | 可以用玛丽安娜的归乡哀悼词，或诺谛卡的心音墓志铭。 |

|  | [雪霁霁_](https://www.bilibili.com/video/BV1sZCjzSEvr/) |
| --- | --- |
| 技巧 | 心相直接选诺谛卡的专属心音墓志铭即可。 |

## 共鸣

|  | [问就是操作解决](https://www.bilibili.com/video/BV1wfCWzAEDp/) |
| --- | --- |
| 技巧 | 共鸣调频推荐恍然惊诧。 |

|  | [雪霁霁_](https://www.bilibili.com/video/BV1sZCjzSEvr/) |
| --- | --- |
| 技巧 | 共鸣走生命路线，调频选恍然惊诧。 |

## 配队

### 薪血队

|  | [问就是操作解决](https://www.bilibili.com/video/BV1wfCWzAEDp/) |
| --- | --- |
| 成员 | 波泽蒂 + [塞梅尔维斯](/zh-cn/arcanists/semmelweis/) + 爱丝琳 + [野树莓](/zh-cn/arcanists/rubuska/) |

### 薪血队

|  | [雪霁霁_](https://www.bilibili.com/video/BV1sZCjzSEvr/) |
| --- | --- |
| 成员 | 波泽蒂 + [玛丽安娜](/zh-cn/arcanists/sentinel/)或[塞梅尔维斯](/zh-cn/arcanists/semmelweis/) + 爱丝琳 + [野树莓](/zh-cn/arcanists/rubuska/) |
| 备注 | 没有诺谛卡时；野树莓为狂想。 |
| 理由 | 她的机制提供大量暴击，所以机制上更利好玛丽安娜；但阵容同时缺少诺谛卡与塞梅尔维斯时，缺乏群体烧血手段，叠薪血的效率非常低。 |
| 技巧 | 玛丽安娜适合短线：只能循环两个仪式时就打两轮大招，每轮大招伤害尽量高。 |
| 技巧 | 长线战斗上塞梅尔维斯，保证群体烧血与群体受创减免，让波泽蒂每轮稳定 3 回合开一次仪式；一个求上限，一个追稳定。 |
| 技巧 | 玛丽安娜一定要放在波泽蒂的右侧，给她挂上子弹。 |
| 技巧 | 3 回合开一次大，在短线战斗内还算稳定，但相对有点吃敌人的攻击；长线战斗确实不如上塞梅尔维斯稳定。 |

| 角色 | 心相（雪霁霁_） |
| --- | --- |
| 波泽蒂 | 心音墓志铭 |

## 出牌

|  | [问就是操作解决](https://www.bilibili.com/video/BV1wfCWzAEDp/) |
| --- | --- |
| 技巧 | 她的出牌很简单：尽量多出增益牌，最多可以叠 3 层。 |
| 技巧 | 如果野树莓开了狂想，也可以出她的攻击牌。 |
| 技巧 | 塞梅尔维斯的大招还没升出来时，可以考虑刷新手牌，尽量刷出扣血的牌。 |
| 技巧 | 野树莓的大招可以直接开，反正狂想后它的持续时间延长了。 |

|  | [雪霁霁_](https://www.bilibili.com/video/BV1sZCjzSEvr/) |
| --- | --- |
| 技巧 | 上玛丽安娜后整体出牌较紧张：传统薪血队开了增益该打就打，这套阵容则要靠手牌让全队耗血；上塞梅尔维斯就不用那么在意，她开大就让全队烧血。 |
| 技巧 | 这个阵容缺乏集体烧血手段，所以野树莓的一技能权重很高：全队烧血比只烧自己的血好很多。 |
| 技巧 | 爱丝琳前几回合尽量多开增益牌，以达到她的上限。 |
| 技巧 | 她自己的增益牌最多叠 3 层、持续 3 回合，每次获得都会刷新时间，提升很多还带一次额外攻击，所以基本上每回合有增益牌就放。 |
| 技巧 | 剩下的牌尽量出能烧血的卡，比如挂好子弹后，野树莓的攻击卡权重就非常高；这个阵容里全队烧血才是最大的关键。 |
