---
title: "乌尔里希攻略"
description: "乌尔里希的强度与玩法，由暴雨科算日记在 4.1 版评测。"
aliases:
  - "Ulrich guide"
  - "ウルリッヒ攻略"
  - "울리히 공략"
  - "烏爾里希攻略"
appliesTo: "4.1 版，国服；暴雨科算日记的 1 份攻略（Bilibili，2026-11-13 发布，2026-12-25 读取）"
lastVerified: 2026-12-25
caveat: "每项数字与评价都是创作者在该列条件下、于其所玩版本与服务器的看法。"
sources:
  - title: "【出牌手法】4.1版本 露西/组长电能队 最新养成与出牌手法 配队/共鸣/心相/调频/站位（Bilibili，暴雨科算日记，2026-11-13）"
    url: https://www.bilibili.com/video/BV16tWi6AEB3/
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

## 咒语与洞悉

|  | [暴雨科算日记](https://www.bilibili.com/video/BV16tWi6AEB3/) |
| --- | --- |
| 理由 | 狂想 4 级的他有 50 点电能、手牌留两张吟诵牌、结构分析与频率分析都在时开大，只用一个行动点就注入 55 点电能：先 30，回合结束时 15，吟诵期间自动打出这两张牌再 10。 |

## 配队

|  | [暴雨科算日记](https://www.bilibili.com/video/BV16tWi6AEB3/) |
| --- | --- |
| 技巧 | 没有哑谜的话，创作者一般不建议组他的电能队。 |

### 主输出电能队

|  | 暴雨科算日记 |
| --- | --- |
| 成员 | [哑谜](/zh-cn/arcanists/enigma/) + [卡戎](/zh-cn/arcanists/charon/) + [乌尔里希](/zh-cn/arcanists/ulrich/) + [小瑞安侬](/zh-cn/arcanists/rhiannon/) |
| 备注 | 1 至 4 号位：哑谜、卡戎、狂想乌尔里希、小瑞安侬。 |
| 技巧 | 当主 C 时，他第三回合开大，之后两回合内凑满 5 点激情，后续只在一级电场开大。 |
| 技巧 | 这队空余牌权极多，创作者建议多用未尽的调律来印他的小技能。 |

| 角色 | 心相（暴雨科算日记） | 备注 |
| --- | --- | --- |
| 哑谜 | 第三次信任或解答的边界 | 生存压力大时改带解答的边界站 4 号位。 |
| 卡戎 | 向种子呢喃 | — |
| 乌尔里希 | 秒针栖息地 | — |
| 小瑞安侬 | 昨日雨声轻 | — |

## 出牌

|  | [暴雨科算日记](https://www.bilibili.com/video/BV16tWi6AEB3/) |
| --- | --- |
| 理由 | 搭配 0 塑哑谜时，电能上限 50 让他只剩 10 点可供放牌，手上留第三张吟诵牌也不会多注入电能；1 塑哑谜才行。 |
| 技巧 | 在有小瑞安侬的露西队里，第一回合出两张吟诵牌，第三回合续上；之后大招只在一级电场开，每两次大招之间穿插一张吟诵牌。 |
