---
title: "珐琅眼攻略"
description: "珐琅眼的强度与玩法，由春风满马在 3.7 版评测。"
aliases:
  - "Coppélia guide"
  - "コッペリア攻略"
  - "코펠리아 공략"
  - "琺瑯眼攻略"
appliesTo: "3.7 版，国服；春风满马的 1 份攻略（Bilibili，2026-04-30 发布，2026-12-02 读取）"
lastVerified: 2026-12-02
caveat: "每项数字与评价都是创作者在该列条件下、于其所玩版本与服务器的看法。"
sources:
  - title: "【重返未来1999】全新术具体系怎幺玩？ 珐琅眼0塑造评测丨术具机制解析 配队建议 心相选择 共鸣摆放（Bilibili，春风满马，2026-04-30）"
    url: https://www.bilibili.com/video/BV1yA9hBFEXp/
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

|  | [春风满马](https://www.bilibili.com/video/BV1yA9hBFEXp/) |
| --- | --- |
| 技巧 | 珐琅眼是术具体系的辅助角色。 |
| 理由 | 不过她的理论上限颇高。 |
| 理由 | 术具玩法让人重新尝到新鲜感，可选的策略也更多。 |
| 理由 | 她机制不错，可惜同体系队友稀少；全队能量想盘活，得等后续能共用能量或共享术具增益的队友。 |

## 咒语与洞悉

|  | [春风满马](https://www.bilibili.com/video/BV1yA9hBFEXp/) |
| --- | --- |
| 理由 | 至终的仪式的回合就是她的爆发回合：放完自动转入指法深造，术具耗能多了 4 级、术具调谐Ⅰ又减少耗能，起始倍率更高，还能多放几次。 |

## 心相

|  | [春风满马](https://www.bilibili.com/video/BV1yA9hBFEXp/) |
| --- | --- |
| 技巧 | 她当主输出时，首选专属心相圣歌应缄默。 |
| 理由 | 它提供她需要的暴击创伤与术具威力。 |
| 技巧 | 次选生者的苦旅；缺点是她每放一次至终的仪式，这件心相的创伤加成就得从头叠起。 |
| 技巧 | 再退一步，就只能用单纯加暴击创伤的心相，例如秒针栖息地。 |
| 技巧 | 她当辅助时，还可以考虑惶然的贝壳或天地一悠游。 |
| 理由 | 惶然的贝壳让她和队友各多约 10% 暴击创伤；天地一悠游则让全队创伤加成最多提高 12%。 |

## 共鸣

|  | [春风满马](https://www.bilibili.com/video/BV1yA9hBFEXp/) |
| --- | --- |
| 技巧 | 共鸣（10 至 15 级）以暴击创伤为主，因为齐奏给的加成取决于她自己的暴击创伤。 |
| 技巧 | 她强度有限，共鸣调频开不开看个人喜好；要开就选希冀，再拉高暴击创伤。 |

## 配队

|  | [春风满马](https://www.bilibili.com/video/BV1yA9hBFEXp/) |
| --- | --- |
| 理由 | 术具体系不够完整，纯术具队的表现远不如主流队伍。 |
| 理由 | 症结在于术具角色彼此帮不上忙：珐琅眼与星锑的能量、术具增益都不共用，出牌绑手绑脚，星锑也不带别种增益，火力自然不够。 |
| 理由 | 补上小瑞安侬也无济于事：百灵百验让她能以术具队员身分入队，可是她不带能量卡，术具转不快，伤害依旧不高。 |
| 技巧 | 真心喜欢她、或想尝鲜术具新玩法的玩家，可以让她当主输出，也可以让她当辅助。 |

### 珐琅眼主输出队

|  | 春风满马 |
| --- | --- |
| 成员 | [珐琅眼](/zh-cn/arcanists/coppelia/) + [卡戎](/zh-cn/arcanists/charon/) + [乌尔里希](/zh-cn/arcanists/ulrich/) + [哑谜](/zh-cn/arcanists/enigma/) |
| 备注 | 珐琅眼担任主输出，乌尔里希与卡戎维持增益，队中三名电能角色撑起涌动电场的循环。 |
| 理由 | 这队能给她大量仪式威力，外加一些术法威力。 |
| 理由 | 三名电能角色同队，涌动电场 1、3、3 级的循环很好维持。 |
| 技巧 | 她的至终的仪式三回合一轮，刚好落在 3 级电场；在那之前能量卡先扣着，同调值靠不耗能量的增益咒语与每回合开头的效果攒起来。 |
| 技巧 | 她的至终的仪式就绪那回合，尽量多打能量卡，一口气爆发。 |
| 技巧 | 乌尔里希和卡戎要让增益不断档；乌尔里希的至终的仪式可考虑在 1 级电场时放，以保住 1、3、3 的循环。 |
| 技巧 | 位置依序为乌尔里希、卡戎、珐琅眼、哑谜（一至四号位）。 |

| 角色 | 心相（春风满马） |
| --- | --- |
| 乌尔里希 | 第三次信任 |

### 珐琅眼辅助队

|  | 春风满马 |
| --- | --- |
| 成员 | [梁月](/zh-cn/arcanists/liang-yue/)或[天使娜娜](/zh-cn/arcanists/anjo-nala/) + [纸信圈儿](/zh-cn/arcanists/flutterpage/) + [珐琅眼](/zh-cn/arcanists/coppelia/) + [玛尔纱](/zh-cn/arcanists/marsha/) |
| 备注 | 第一格放任一额外行动主输出，例如梁月或天使娜娜；这队看中的是珐琅眼的齐奏，暴击率与暴击创伤都加得不少，叠上纸信圈儿的告别大地。 |
| 理由 | 推荐梁月和天使娜娜：两人都是比较强力的额外行动主输出，又和纸信圈儿绑得很紧。 |
| 理由 | 实战手感普通：她大致只负责加双暴，能量卡还可能塞住手牌。 |
| 技巧 | 用天使娜娜时，缔约对象选纸信圈儿，不要选珐琅眼。 |
| 理由 | 缔约珐琅眼，天使娜娜什么也拿不到：珐琅眼根本没有激情，出能量卡时天使娜娜得不到激情，额外行动的追击同样不会发动。 |
| 理由 | 测试中天使娜娜的至终的仪式带不出珐琅眼的至终的仪式；缔约纸信圈儿更能省下行动点。 |

## 出牌

|  | [春风满马](https://www.bilibili.com/video/BV1yA9hBFEXp/) |
| --- | --- |
| 技巧 | 无调性序列给的混沌交感能量可当任何一种能量用；手动调整术具顺序（不耗行动点），让当回合伤害较高的角色拿去用。 |
| 技巧 | 要放元音启蒙的回合别打她的能量卡：这招不耗能量、放完当回合就停用，打出的能量会白白浪费。 |
