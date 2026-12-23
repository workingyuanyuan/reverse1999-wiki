---
title: "嚼嚼松果攻略"
description: "嚼嚼松果的强度与玩法，由春风满马在 2.8 版评测。"
aliases:
  - "Buddy Fairchild guide"
  - "もぐナッツ攻略"
  - "버디 페어차일드 공략"
appliesTo: "2.8 版，国服；春风满马的 1 份攻略（Bilibili，2025-05-20 发布，2026-12-02 读取）"
lastVerified: 2026-12-02
caveat: "每项数字与评价都是创作者在该列条件下、于其所玩版本与服务器的看法。"
sources:
  - title: "【重返未来1999】一个大招！上千倍率！嚼嚼松果全面评测丨机制详解 出牌思路 配队方案 心相＆共鸣（Bilibili，春风满马，2025-05-20）"
    url: https://www.bilibili.com/video/BV1X9JbzqE7P/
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

|  | [春风满马](https://www.bilibili.com/video/BV1X9JbzqE7P/) |
| --- | --- |
| 技巧 | 嚼嚼松果靠倍率很高的至终的仪式爆发，打完还替全队增伤 3 回合。 |
| 理由 | 新手可拿他推进前期内容；老玩家要不要练，视各自的情况而定。 |
| 技巧 | 队伍平均洞悉 1 的新手，可先靠洞悉 1、40 级的莉拉妮与乌尔里希打到主线第三章，再以童话模式直攻第十章，过了 10-12 就能拿到他。 |
| 技巧 | 人工梦游的第二队缺主输出时，可先拿他顶上。 |
| 技巧 | 完全缺木属主输出的老玩家，可以练他补上这个位置。 |
| 技巧 | 手上已有堪用木属主输出、资源又不宽裕的老玩家，不必急着养他。 |
| 理由 | 在 5 星之中他属于上乘，一人就同时带来伤害与全队增益。 |
| 理由 | 他这种靠至终的仪式出伤的木属主力，往后打迷思海一类关卡仍用得上。 |
| 理由 | 不少 6 星角色其实并不比他强。 |

## 咒语与洞悉

|  | [春风满马](https://www.bilibili.com/video/BV1X9JbzqE7P/) |
| --- | --- |
| 理由 | 洞悉 3 被动在回合开始时若已满 10 层就给激情，但当回合的牌早已发好，要到下回合才换得到至终的仪式；队上若没人能保存多出的激情，这个被动就有些可惜。 |
| 理由 | 第一个咒语大自然馈赠给的友谊徽标少、倍率也低，实战里很少打它。 |
| 理由 | 第二个咒语小动物楷模给层慷慨得多，1 阶就有 5 层，让他更容易凑到 10 层、打出最高伤害的至终的仪式。 |

## 塑造

| 项目 | 收益（[春风满马](https://www.bilibili.com/video/BV1X9JbzqE7P/)） | 条件 |
| --- | --- | --- |
| 塑造 5 | 至终的仪式倍率上限 1,500%（消耗 10 层友谊徽标时）；命中后给全队 3 回合 45% 增伤 | — |

|  | 春风满马 |
| --- | --- |
| 理由 | 就算 0 塑造，他在主线推进期的伤害也非常惊人。 |

## 心相

|  | [春风满马](https://www.bilibili.com/video/BV1X9JbzqE7P/) |
| --- | --- |
| 技巧 | 冷周六的专属心相双焦点问答与绘声绘色都是好选择。 |
| 理由 | 两者都会在他施放至终的仪式之后，替他自己多加一层伤害乘区。 |
| 技巧 | 请保持平衡或美丽新世界也行，两者的主属性都是仪式威力 18%。 |
| 技巧 | 他有增益牌，所以手上若有满增幅的漫长悄悄话，可以先给他用。 |
| 技巧 | 若他在队中主要负责增伤辅助，带镜头注脚也可以。 |

## 共鸣

|  | [春风满马](https://www.bilibili.com/video/BV1X9JbzqE7P/) |
| --- | --- |
| 技巧 | 共鸣优先放创伤加成与攻防类模组。 |
| 理由 | 他满层的至终的仪式必定暴击，用不着堆暴击模组。 |
| 技巧 | 调频可选提高仪式威力的洞彻。 |

## 配队

|  | [春风满马](https://www.bilibili.com/video/BV1X9JbzqE7P/) |
| --- | --- |
| 技巧 | 也可以让他独挑输出，其余配两名辅助和一名生存角色。 |
| 技巧 | 激情萃取与激情储存两项机制来自原始欢乐，搭上它能再提高他放至终的仪式的频率。 |
| 理由 | 迷思海前 300M 用这套就够了。 |

### 冷周六推荐队

|  | 春风满马 |
| --- | --- |
| 成员 | [冷周六](/zh-cn/arcanists/hissabeth/) + [嚼嚼松果](/zh-cn/arcanists/buddy-fairchild/) + [梅兰妮](/zh-cn/arcanists/melania/) + [兔毛手袋](/zh-cn/arcanists/medicine-pocket/)或[苏芙比](/zh-cn/arcanists/sotheby/)或[维拉](/zh-cn/arcanists/vila/) |
| 备注 | 冷周六与狂想梅兰妮让嚼嚼松果更常放至终的仪式，第四位放治疗。 |
| 理由 | 狂想梅兰妮能替他保存多出的激情，让他更常放至终的仪式。 |
| 理由 | 冷周六放至终的仪式很频繁，能加快他累积友谊徽标。 |
| 理由 | 等冷周六的嘶嘶！与至终的仪式、狂想梅兰妮的既定计划、他的友谊徽标都就位，他就能两回合放一次至终的仪式，甚至每回合一次。 |
| 技巧 | 治疗最好挑不太抢牌权的，例如狂想兔毛手袋；没有的话可用狂想苏芙比、维拉或其他生存角色。 |

### 虚构集队

|  | 春风满马 |
| --- | --- |
| 成员 | [虚构集](/zh-cn/arcanists/recoleta/) + [嚼嚼松果](/zh-cn/arcanists/buddy-fairchild/) + [梅兰妮](/zh-cn/arcanists/melania/) |
| 备注 | 嚼嚼松果在虚构集与狂想梅兰妮身旁担任增伤辅助，第四位放治疗。 |
| 理由 | 他的至终的仪式增伤不错，缺狂想皮克勒斯或命名日时，也能进虚构集队当增伤辅助。 |
| 理由 | 他放至终的仪式的时机对不上虚构集第一轮的至终的仪式，因此这队只算替代，不是值得刻意凑的组合。 |

## 出牌

|  | [春风满马](https://www.bilibili.com/video/BV1X9JbzqE7P/) |
| --- | --- |
| 技巧 | 友谊徽标主要靠第二个咒语来叠，叠到溢出还能多换激情。 |
| 技巧 | 条件允许时让队友放至终的仪式帮忙加层，满 10 层就换他放，接着重复这个循环。 |
| 技巧 | 每轮循环打 1 张第一个咒语、2 张第二个咒语拿到 4 点激情，第 5 点由洞悉被动补上，然后放至终的仪式。 |
| 理由 | 他的至终的仪式先造成伤害、之后才给增伤，所以要每两回合放一次，自己的下一发才能吃到。 |
