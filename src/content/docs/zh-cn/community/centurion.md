---
title: "百夫长攻略"
description: "百夫长的强度与玩法，由春风满马在 1.3 版评测。"
aliases:
  - "Centurion guide"
  - "ケントゥリオン攻略"
  - "센츄리온 공략"
  - "百夫長攻略"
appliesTo: "1.3 版，国服；春风满马的 1 份攻略（Bilibili，2023-09-18 发布，2026-12-02 读取）"
lastVerified: 2026-12-02
caveat: "每项数字与评价都是创作者在该列条件下、于其所玩版本与服务器的看法。"
sources:
  - title: "【重返未来1999】不留大招？百夫长0塑造全面评测丨共鸣 技能 组合搭配 操作教学（Bilibili，春风满马，2023-09-18）"
    url: https://www.bilibili.com/video/BV1P94y1s7w7/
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

|  | [春风满马](https://www.bilibili.com/video/BV1P94y1s7w7/) |
| --- | --- |
| 技巧 | 百夫长定位为主输出。 |
| 理由 | 她是相当凶猛的输出角色，机制与数值自开服起就属于顶尖之列。 |
| 技巧 | 不论新手老手，有她就能直接培养，输出上的回报相当可观。 |

## 咒语与洞悉

|  | [春风满马](https://www.bilibili.com/video/BV1P94y1s7w7/) |
| --- | --- |
| 理由 | 她真正强的地方集中在洞悉 1 与洞悉 2。 |
| 理由 | 对追求极限输出的角色而言，练度远胜敌人时洞悉 3 的回血用处不大，而且和洞悉 1 有些冲突。 |
| 理由 | 洞悉 1 每点激情加 6% 伤害，满激情时帐面上多 30%，也是不少人迟迟不放至终的仪式的一个理由。 |
| 技巧 | 洞悉 3 可以晚点再升：先练到洞悉 2 50 级、共鸣升到 10 级，再突破洞悉 3。 |
| 技巧 | 无论早晚，都该毫不犹豫升到洞悉 3 60 级：对主输出来说，看重的是突破带来的属性，而非被动效果。 |
| 理由 | 遇到会扣激情的敌人或关卡环境，洞悉 3 能给她不少生存力，只是适用的场合很少。 |
| 理由 | 留着至终的仪式的另一个理由，是全胜将军的倍率随激情上升：满激情时 1 阶 220%、2 阶 330%、3 阶 550%，还没算进洞悉 1 的增伤。 |
| 理由 | 激情加成再叠上洞悉 1，正是她单发伤害爆表的根源。 |
| 理由 | 户外明星是群攻，倍率不高，在循环里负责替她攒激情。 |
| 理由 | 她的至终的仪式是全体攻击，倍率偏低，因为群体虚弱分走了一部分倍率。 |

## 心相

|  | [春风满马](https://www.bilibili.com/video/BV1P94y1s7w7/) |
| --- | --- |
| 技巧 | 常规情况下最适合她的心相是跳房子游戏，列为首选。 |
| 技巧 | 备选是必要的记录，有一定续航，能应付多种场景。 |
| 技巧 | 不推荐她带掌声如雷鸣。 |
| 理由 | 她三张牌中仅一张触发得了它，手上也未必总有单体牌，限制太大。 |
| 理由 | 看她的战斗场景就知道它的长处：面对成群敌人时能叠起被动，敌人少时也稳定提供术法威力。 |
| 技巧 | 即使和鬃毛沙砾同队，她仍以跳房子游戏为最佳。 |

## 共鸣

|  | [春风满马](https://www.bilibili.com/video/BV1P94y1s7w7/) |
| --- | --- |
| 技巧 | 共鸣采用 9 级或 10 级的暴击向摆法。 |

## 配队

### 原始兽系国家队

|  | [春风满马](https://www.bilibili.com/video/BV1P94y1s7w7/) |
| --- | --- |
| 成员 | [百夫长](/zh-cn/arcanists/centurion/) + [坦南特](/zh-cn/arcanists/tennant/)或[泥鯭的士](/zh-cn/arcanists/an-an-lee/)或[十四行诗](/zh-cn/arcanists/sonetto/) + [兔毛手袋](/zh-cn/arcanists/medicine-pocket/) |
| 备注 | 百夫长输出、坦南特辅助、兔毛手袋治疗。 |
| 理由 | 坦南特能大幅降低敌方防御，明显拉高全队输出，她的强力护盾本身也能减伤。 |
| 理由 | 兔毛手袋的治疗会给坚固，配上百夫长至终的仪式施加的虚弱，这队相当耐打。 |
| 技巧 | 坦南特可换成泥鯭的士、十四行诗等其他辅助；输出、辅助、治疗这类组合，常见的替换都可以。 |

### 加入鬃毛沙砾的兽系国家队

|  | 春风满马 |
| --- | --- |
| 成员 | [百夫长](/zh-cn/arcanists/centurion/) + [鬃毛沙砾](/zh-cn/arcanists/shamane/) + [牙仙](/zh-cn/arcanists/tooth-fairy/)或[兔毛手袋](/zh-cn/arcanists/medicine-pocket/) |
| 备注 | 百夫长输出、鬃毛沙砾辅助，治疗位由牙仙担任。 |
| 理由 | 换下兔毛手袋改带牙仙，是因为她给队伍的增幅实在太大。 |
| 理由 | 追求极致火力时这队非常凶猛，但很吃牙仙的练度。 |
| 理由 | 牙仙练度不够时，容易被属性克制她的敌人打倒。 |
| 技巧 | 治疗位不打算投入太多时，这里用洞悉 2 50 级的兔毛手袋也完全可行。 |
| 理由 | 只是她的易伤增益技能会和鬃毛沙砾冲突，她也就只能专心做治疗与保护。 |
| 技巧 | 生存压力大时，可用兔毛手袋取代牙仙。 |

## 出牌

|  | [春风满马](https://www.bilibili.com/video/BV1P94y1s7w7/) |
| --- | --- |
| 技巧 | 开局拿到两张户外明星时，靠移动合成后打出（2 阶额外 +1 激情），再配一张全胜将军，第二回合就能放至终的仪式。 |
| 理由 | 激情在她行动前先结算，洞悉 1 的增伤依当下持有的激情计算。 |
| 理由 | 大家常犹豫的是：施放会让激情归零，留着又白白占掉一张牌的位置。 |
| 理由 | 至终的仪式一好就放，绝不吃亏。 |
| 技巧 | 不必刻意留至终的仪式，敌人多时尤其如此；这是在深眠域多次实战、场上最多三名敌人的条件下得出的。 |
| 技巧 | 户外明星的牌最好别主动去合。 |
| 技巧 | 场上有三名敌人时，可考虑自己合出 2 阶户外明星，加快拿到至终的仪式。 |
| 技巧 | 激情低时多用户外明星，激情高时多用全胜将军。 |
