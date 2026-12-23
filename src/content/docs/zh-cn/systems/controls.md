---
title: "操作方法"
description: "《重返未来：1999》的操作：点击咒语牌施放，拖动来移动或融合；PC 上数字键 1 至 9 施放手牌。"
appliesTo: "重返未来：1999，国际版客户端 112.0.1112 与中国大陆版客户端 113.0.1455；按键为 PC 客户端"
caveat: "最后一个行动点用掉时回合会自动开始，之后无法撤销；没有结束回合的按键。按键是 PC 客户端的默认按键，大部分可以由玩家更改。"
lastVerified: 2026-12-23
aliases:
  - "Controls"
  - "조작법"
  - "Keybinds"
  - "Hotkeys"
  - "按鍵"
  - "快速鍵"
  - "按键"
  - "快捷键"
  - "キー設定"
  - "단축키"
  - "End turn"
sources:
  - title: "re1999-data-global，国际版客户端 112.0.1112：key_binding.json（默认按键）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/json/key_binding.json
  - title: "re1999-data，中国大陆版客户端 113.0.1455：key_binding.json（默认按键）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/4ebd80c77aa9a039c66af13dfede16aba3404620/data/json/key_binding.json
  - title: "re1999-data-global，国际版客户端 112.0.1112：key_block.json（不能设定的按键）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/json/key_block.json
  - title: "re1999-data-global，国际版客户端 112.0.1112：fight_technique.json（战斗技巧教学）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/json/fight_technique.json
  - title: "re1999-data-global，国际版客户端 112.0.1112：guide_step.json（新手教学步骤）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/json/guide_step.json
  - title: "re1999-data-global，国际版客户端 112.0.1112：loading_text.json（作战手册提示）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/json/loading_text.json
  - title: "re1999-data-global，国际版客户端 112.0.1112：open.json（各功能的解锁关卡）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/json/open.json
  - title: "re1999-data-global，国际版客户端 112.0.1112：language_prefab.json（画面上的文字）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/json/language_prefab.json
  - title: "re1999-data-global，国际版客户端 112.0.1112：FightViewHandCard.lua（手牌、按键与回合开始）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/view/FightViewHandCard.lua
  - title: "re1999-data-global，国际版客户端 112.0.1112：FightViewHandCardItem.lua（咒语牌的点击、拖动与长按）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/view/FightViewHandCardItem.lua
  - title: "re1999-data-global，国际版客户端 112.0.1112：FightViewPlayCardItem.lua（撤销行动）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/view/FightViewPlayCardItem.lua
  - title: "re1999-data-global，国际版客户端 112.0.1112：FightSkillSelectView.lua（锁定敌人）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/view/FightSkillSelectView.lua
  - title: "re1999-data-global，国际版客户端 112.0.1112：FightViewClothSkill.lua（律的调校）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/view/FightViewClothSkill.lua
  - title: "re1999-data-global，国际版客户端 112.0.1112：FightQuitTipView.lua（暂停菜单）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/view/FightQuitTipView.lua
  - title: "re1999-data-global，国际版客户端 112.0.1112：FightAutoBtnView.lua（自动战斗）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/view/FightAutoBtnView.lua
  - title: "re1999-data-global，国际版客户端 112.0.1112：FightModel.lua（战斗倍速）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/model/FightModel.lua
  - title: "re1999-data-global，国际版客户端 112.0.1112：FightOperationDataMgr.lua（行动结束的条件、敌人锁定）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/model/data/FightOperationDataMgr.lua
  - title: "re1999-data-global，国际版客户端 112.0.1112：FightOperationItemData.lua（咒语牌的目标）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/model/data/FightOperationItemData.lua
  - title: "re1999-data-global，国际版客户端 112.0.1112：FightCardDataHelper.lua（行动点消耗与融合条件）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/model/datahelper/FightCardDataHelper.lua
  - title: "re1999-data-global，国际版客户端 112.0.1112：FightEntityMO.lua（每次行动的激情）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/model/mo/FightEntityMO.lua
  - title: "re1999-data-global，国际版客户端 112.0.1112：StoryDialogAdapter.lua（剧情中的按键）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/pcInput/activityAdapter/StoryDialogAdapter.lua
  - title: "re1999-data-global，国际版客户端 112.0.1112：KeyMapAlertView.lua（更改按键）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/settings/view/KeyMapAlertView.lua
  - title: "【重返未来1999】放弃燃烧？可燃点0塑造全面评测丨机制详解 技能解析 循环建议（Bilibili，春风满马，2023-11-30）"
    url: https://www.bilibili.com/video/BV1pb4y1M7Mp/
---
## 战斗按键

| 动作 | 鼠标或触控 | 键盘（PC） |
| --- | --- | --- |
| 施放咒语或至终的仪式 | 点击该张牌 | 1 至 9：该张牌在手牌中从左数起的位置 |
| 选中一张牌并查看详情 | 长按该张牌；国际版也可按鼠标右键 | A：往左一张。D：往右一张 |
| 施放选中的牌 | 点击该张牌 | 空格键 |
| 移动一张牌、融合两张牌 | 把牌拖动到新位置 | 无 |
| 撤销本回合所有行动 | 点击行动区 | R |
| 锁定敌人作为目标 | 点击该敌人 | Q：左侧的下一名敌人。E：右侧的下一名敌人 |
| 查看敌人详情 | 长按该敌人；国际版也可按鼠标右键 | Tab（敌我情报） |
| 打开或关闭律的调校 | 点击它的图标 | 左 Ctrl |
| 律的调校打开后，使用 1、2 技能 | 点击该技能 | W、S |
| 开启或关闭自动战斗 | 点击它的按钮 | F2 |
| 战斗倍速 | 点击它的按钮 | F1 |
| 打开暂停菜单（继续战斗、重新开始、退出战斗、教学指引） | 点击它的按钮 | G（提示界面）或 Esc |
| 在确认窗口中确认或取消 | 点击按钮 | Enter、Esc |

- 数字代表位置，不代表某一张牌：有牌离开手牌后，其余的牌会从左重新数起。
- 没有选中任何牌时，A 从手牌最左边开始选，D 从最右边开始选。
- 回合结算时、自动战斗时与行为复现时，咒语牌的按键没有作用。有其他窗口打开或正在进行教学步骤时，所有战斗按键都没有作用。
- 对单一队友施放的咒语会打开队友窗口：点击要接受效果的角色。
- 律的调校消耗司辰的激情；队伍施放、移动、融合咒语时以及每回合都会累积司辰的激情。本回合还没有任何行动时才能使用；已经行动过就要先撤销（R）。
- 暂停菜单打开时，按 Enter 会直接退出战斗，不再询问；按 Esc 会继续战斗。

## 一个回合的步骤

1. 数行动区的空位：每个空位是本回合的 1 个行动点。
2. 锁定一名敌人。灵感克制该敌人的牌会显示「克制」标识。每张牌打向施放时锁定的敌人，所以同一回合的牌可以打不同的敌人。锁定会维持到该敌人倒下，或改点另一名敌人为止。
3. 施放、移动、融合咒语，直到空位填满。只要还剩至少 1 个行动点，点击行动区就会撤销本回合的所有行动，不只是最后一个。
4. 最后一个行动点用掉后，或手牌中没有能施放的牌时，回合自动开始。不想施放咒语时可以移动牌：移动会用掉行动点，并获得激情。

## 各种行动的行动点与激情

| 行动 | 消耗行动点 | 该张牌所属角色的激情 |
| --- | --- | --- |
| 施放咒语 | 1 | +1 |
| 施放至终的仪式 | 1 | 消耗激情 |
| 移动一张牌 | 1 | +1 |
| 两张牌融合 | 0 | +1 |

部分角色的能力会改变这些数值；另有八名角色累积的是其他资源而不是激情（[战斗基础](/zh-cn/systems/combat/)）。

## 融合咒语

- 同一名角色的同一种咒语、阶次相同且彼此相邻，两张就会融合成高一阶的一张，最高 3 阶。
- 让它们相邻的做法有两种：把一张拖到另一张旁边，或施放夹在中间的那张牌。中间的牌离开后两张会靠拢并融合，不再消耗行动点。
- 至终的仪式不能融合。

## 什么时候能施放至终的仪式

- 角色的激情满了以后，至终的仪式牌会在下一回合开始时加入手牌，施放方式与其他牌相同。
- 在施放之前激情被扣除，这张牌会从手牌消失。

## 自动战斗、行为复现与倍速

| 功能 | 使用方式 | 作用 | 解锁关卡 |
| --- | --- | --- | --- |
| 自动战斗 | 战斗中按 F2 或它的按钮；再按一次关闭 | 用掉本回合剩下的行动点，并接着打之后的回合。期间不能手动施放咒语。点击敌人可指定目标，再点一次取消。部分关卡不能使用 | 1ST-11 |
| 行为复现 | 已通关关卡的编队画面上的按钮 | 以上一次通关的阵容重复同样的指示，两者都不能更改。达成所有目标通关时会保存记录，剧情关卡的首次通关除外。调高倍率时，掉落与消耗的活性以相同倍数增加。部分关卡不能使用 | 1ST-11 |
| 战斗倍速 | 战斗中按 F1 或它的按钮 | 在 X1 与 X2 之间切换；少数模式另有 X3 | 1ST-01 |

## 战斗以外的按键

| 画面 | 按键 |
| --- | --- |
| 主界面 | F1：吼吼点唱机；F2：活动中心；反引号键：个人主页；E：邮件；Q：任务；B：仓库；R：银行；Tab：设置中心；左 Ctrl：隐藏UI界面；I：活动入口；H：活动主页；Enter：故事；W：不休荒原；C：角色；S：征集 |
| 第三扇门 | W、A、S、D：移动；M：打开/关闭地图；B：打开/关闭道具栏；1 至 9：第 1 至第 9 个道具；G：提示界面；Tab：往日隐迹 |
| 不休荒原 | G：提示界面；F1：收取利齿子儿；F2：收取微尘；F3：增加角色信任；左 Ctrl：隐藏UI界面；空格键：古厅定位；R：购入；Tab：布局方案；C：放置角色；Enter：荒原编辑；W、A、S、D：移动镜头；Q：镜头顺时针旋转；E：镜头逆时针旋转 |
| 剧情 | F1：自动播放；F2：跳过；1 至 3：选择回答 |

## 更改按键

- 在 PC 客户端的主界面按 Tab，打开第一个标签页「键位设置」。标签页里的按键按画面分组：主界面、第三扇门、战斗界面、不休荒原。
- 点击一个按键，按下新的键并确认。同一画面的另一个动作已经使用该键时，两个动作的按键会互换。
- 所有画面的 Esc，以及战斗与第三扇门中的 1 至 9，既不能更改，也不能指定给其他动作。剧情与确认窗口的按键同样固定，不会出现在这个标签页里。
- 同一标签页的「键位提示」开关会在画面上显示各个按键，默认关闭。

## 玩家的出牌用语

| 写法 | 意思 | 做法 |
| --- | --- | --- |
| 小技能、小牌 | 咒语，与至终的仪式相对 | 点击该张牌 |
| 大招、开大 | 至终的仪式 | 牌进入手牌后点击它 |
| 1 阶、2 阶、3 阶 | 牌的阶次 | 两张 1 阶融合成 2 阶，两张 2 阶融合成 3 阶 |
| 合牌、合成、升阶 | 把两张牌变成高一阶的一张 | 把牌拖到相同的牌旁边，或施放夹在中间的牌 |
| 攒牌、扣 | 把牌留到之后的回合 | 把行动点用在其他牌上 |
| 过牌 | 替新的牌腾出位置 | 施放或融合手牌 |
| 牌权 | 队伍一回合能用的行动点 | 数行动区的空位 |
| 21112、21212 | 同一名角色两种咒语的施放顺序；对[可燃点](/zh-cn/arcanists/spathodea/)来说，1 是小拳击手，2 是「可燃点」，最后一个数字之后接至终的仪式[^1] | 从第一个数字到最后一个依次施放，需要几个回合就用几个回合 |

[^1]: [【重返未来1999】放弃燃烧？可燃点0塑造全面评测丨机制详解 技能解析 循环建议（Bilibili，春风满马，2023-11-30）](https://www.bilibili.com/video/BV1pb4y1M7Mp/)
