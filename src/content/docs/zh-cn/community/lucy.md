---
title: "露西攻略"
description: "露西的强度与玩法，由暴雨科算日记在 4.1 版评测。"
aliases:
  - "Lucy guide"
  - "ルーシー攻略"
  - "루시 공략"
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

## 定位与评价

|  | [暴雨科算日记](https://www.bilibili.com/video/BV16tWi6AEB3/) |
| --- | --- |
| 理由 | 她的电能队手动、自动强度都高，但手动的高收益伴随高门槛。 |
| 技巧 | 搭配小瑞安侬与乌尔里希的队伍，自动强度就够高；觉得手动太复杂，直接开自动也可以。 |

## 咒语与洞悉

|  | [暴雨科算日记](https://www.bilibili.com/video/BV16tWi6AEB3/) |
| --- | --- |
| 理由 | 她每释放一次升华咒语就注入 10 点电能；一次大招、它触发的追击加两张小技能共释放四次，也就是 40 点。 |
| 技巧 | 升华顺序：电荷制导、质量加速、动能守恒。 |

## 塑造

|  | [暴雨科算日记](https://www.bilibili.com/video/BV16tWi6AEB3/) |
| --- | --- |
| 理由 | 一回合三个大招齐放、注入 125 点电能的出牌，适合 2 塑露西配 1 塑哑谜；0～1 塑露西配 0 塑哑谜时，大招增益只有 2 回合，会漏掉三级电场的最后一回合。 |

## 配队

|  | [暴雨科算日记](https://www.bilibili.com/video/BV16tWi6AEB3/) |
| --- | --- |
| 技巧 | 没有哑谜的话，创作者一般不建议组这些电能队。 |

### 搭配小瑞安侬的电能队

|  | 暴雨科算日记 |
| --- | --- |
| 成员 | [露西](/zh-cn/arcanists/lucy/) + [乌尔里希](/zh-cn/arcanists/ulrich/) + [哑谜](/zh-cn/arcanists/enigma/) + [小瑞安侬](/zh-cn/arcanists/rhiannon/) |
| 备注 | 露西、乌尔里希为狂想；哑谜站 1 号位，小瑞安侬站 4 号位。 |
| 理由 | 小瑞安侬第一回合趁伤害还低先打攻击牌，第二回合起加攻就能叠满。 |
| 技巧 | 0 塑哑谜每两回合开一次大；1 塑每三回合一次、只在一级电场开，空出不少牌权。 |
| 技巧 | 有观众以 3 塑露西提问，创作者选 0 塑小瑞安侬，而不是 1 塑卡戎。 |

| 角色 | 心相（暴雨科算日记） | 备注 |
| --- | --- | --- |
| 露西 | 思维一激灵或行进的步音 | 长线用思维一激灵，短线用行进的步音。 |
| 乌尔里希 | 秒针栖息地或向种子呢喃 | 输出用秒针栖息地，辅助用向种子呢喃。 |
| 哑谜 | 第三次信任或解答的边界 | 生存压力大时改带解答的边界站 4 号位。 |
| 小瑞安侬 | 昨日雨声轻 | — |

### 搭配卡戎的电能队

|  | 暴雨科算日记 |
| --- | --- |
| 成员 | [哑谜](/zh-cn/arcanists/enigma/) + [卡戎](/zh-cn/arcanists/charon/) + [露西](/zh-cn/arcanists/lucy/) + [乌尔里希](/zh-cn/arcanists/ulrich/) |
| 备注 | 站位依此顺序，1 至 4 号位；露西、乌尔里希为狂想。 |
| 技巧 | 这队较好上手：一回合只需注入 90 点电能，哑谜与露西各两回合一大。 |

| 角色 | 心相（暴雨科算日记） | 备注 |
| --- | --- | --- |
| 哑谜 | 第三次信任或解答的边界 | 生存压力大时改带解答的边界站 4 号位。 |
| 卡戎 | 向种子呢喃 | 站在哑谜身后。 |
| 露西 | 漫长悄悄话 | — |
| 乌尔里希 | 秒针栖息地 | — |

## 出牌

|  | [暴雨科算日记](https://www.bilibili.com/video/BV16tWi6AEB3/) |
| --- | --- |
| 技巧 | 目标是在涌动电场lv1的回合用 4 个行动点注满 120 点电能：她用两个，乌尔里希一个，剩下一个随机应变。 |
| 技巧 | 必定达标的出牌可到 125 点：哑谜、乌尔里希、露西三个大招加一张露西小技能，手牌留两张乌尔里希的吟诵牌。 |
| 技巧 | 留存密文的手法：三级电场第二回合让她早点出牌，赶在哑谜追击之前；到一级电场再用电荷制导把 5 层密文注入，别太早也别太晚，以免超过 10 层上限。 |
| 技巧 | 没有哑谜大招时，先判断能否追击第二次：哑谜与乌尔里希都已有 5 层密文，或循环链层数加这个一级电场回合的出牌数达到 10，就可以。 |
| 技巧 | 若追不出第二次，就在乌尔里希开大前先出一张吟诵牌，手上仍留两张，再加上露西留存的 5 层密文，刚好 120 点。 |
| 技巧 | 露西与乌尔里希的电能队都推荐用未尽的调律。 |
| 技巧 | 开局：第一回合出升华的电荷制导，第二回合移动合牌凑满 5 点激情，第三回合开大。 |
| 技巧 | 两次大招之间穿插四次小技能；一级电场期间别出太多她的牌，没什么伤害。 |
