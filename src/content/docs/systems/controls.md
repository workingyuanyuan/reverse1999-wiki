---
title: "Controls"
description: "Reverse: 1999 controls: click a card to cast it, drag it to move or merge; on PC, keys 1 to 9 cast cards."
appliesTo: "Reverse: 1999, global client 112.0.1112 and mainland China client 113.0.1455; keys of the PC client"
caveat: "The round starts by itself when the last action point is spent, and nothing can be taken back after that; there is no key that ends it. The keys are the defaults of the PC client, and players can change most of them."
lastVerified: 2026-12-23
aliases:
  - "操作方法"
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
  - title: "re1999-data-global, global client 112.0.1112: key_binding.json (default keys)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/json/key_binding.json
  - title: "re1999-data, mainland client 113.0.1455: key_binding.json (default keys)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/4ebd80c77aa9a039c66af13dfede16aba3404620/data/json/key_binding.json
  - title: "re1999-data-global, global client 112.0.1112: key_block.json (keys that cannot be assigned)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/json/key_block.json
  - title: "re1999-data-global, global client 112.0.1112: fight_technique.json (Battle Technique tutorial)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/json/fight_technique.json
  - title: "re1999-data-global, global client 112.0.1112: guide_step.json (tutorial steps)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/json/guide_step.json
  - title: "re1999-data-global, global client 112.0.1112: loading_text.json (Field Manual tips)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/json/loading_text.json
  - title: "re1999-data-global, global client 112.0.1112: open.json (stage that unlocks each function)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/json/open.json
  - title: "re1999-data-global, global client 112.0.1112: language_prefab.json (labels on the screens)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/json/language_prefab.json
  - title: "re1999-data-global, global client 112.0.1112: FightViewHandCard.lua (hand, keys and round start)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/view/FightViewHandCard.lua
  - title: "re1999-data-global, global client 112.0.1112: FightViewHandCardItem.lua (click, drag and hold of a card)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/view/FightViewHandCardItem.lua
  - title: "re1999-data-global, global client 112.0.1112: FightViewPlayCardItem.lua (taking back actions)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/view/FightViewPlayCardItem.lua
  - title: "re1999-data-global, global client 112.0.1112: FightSkillSelectView.lua (locking an enemy)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/view/FightSkillSelectView.lua
  - title: "re1999-data-global, global client 112.0.1112: FightViewClothSkill.lua (Tuning)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/view/FightViewClothSkill.lua
  - title: "re1999-data-global, global client 112.0.1112: FightQuitTipView.lua (pause menu)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/view/FightQuitTipView.lua
  - title: "re1999-data-global, global client 112.0.1112: FightAutoBtnView.lua (Auto Combat)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/view/FightAutoBtnView.lua
  - title: "re1999-data-global, global client 112.0.1112: FightModel.lua (battle speeds)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/model/FightModel.lua
  - title: "re1999-data-global, global client 112.0.1112: FightOperationDataMgr.lua (end of the actions, enemy lock)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/model/data/FightOperationDataMgr.lua
  - title: "re1999-data-global, global client 112.0.1112: FightOperationItemData.lua (target of a card)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/model/data/FightOperationItemData.lua
  - title: "re1999-data-global, global client 112.0.1112: FightCardDataHelper.lua (action cost and merging)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/model/datahelper/FightCardDataHelper.lua
  - title: "re1999-data-global, global client 112.0.1112: FightEntityMO.lua (Moxie per action)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/model/mo/FightEntityMO.lua
  - title: "re1999-data-global, global client 112.0.1112: StoryDialogAdapter.lua (keys in story scenes)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/pcInput/activityAdapter/StoryDialogAdapter.lua
  - title: "re1999-data-global, global client 112.0.1112: KeyMapAlertView.lua (changing a key)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/settings/view/KeyMapAlertView.lua
  - title: "【重返未来1999】放弃燃烧？可燃点0塑造全面评测丨机制详解 技能解析 循环建议 (Bilibili, 春风满马, 2023-11-30)"
    url: https://www.bilibili.com/video/BV1pb4y1M7Mp/
---
## Battle keys

| Action | Mouse or touch | Keyboard (PC) |
| --- | --- | --- |
| Cast an incantation or an Ultimate | Click the card | 1 to 9: the place of the card, counted from the left end of the hand |
| Highlight a card and read its details | Hold the card; right-click in the global client | A: one card to the left. D: one card to the right |
| Cast the highlighted card | Click the card | Space |
| Move a card, merge two cards | Drag the card to its new place | None |
| Take back all actions of the round | Click the action area | R |
| Lock an enemy as the target | Click the enemy | Q: the next enemy to the left. E: the next to the right |
| Read an enemy's details | Hold the enemy; right-click in the global client | Tab (Battle Intel) |
| Open or close Tuning | Click its icon | Left Ctrl |
| With Tuning open, cast Tuning Incantation 1, 2 | Click it | W, S |
| Auto Combat on or off | Click its button | F2 |
| Battle speed | Click its button | F1 |
| Open the pause menu (Continue, Restart, Exit, Tutorial) | Click its button | G (Prompt Window) or Esc |
| Confirm or cancel in a confirmation window | Click the button | Enter, Esc |

- A number belongs to the place, not to the card: when a card leaves the hand, the rest are counted anew from the left.
- With no card highlighted, A starts at the left end of the hand and D at the right end.
- Card keys do nothing while the round plays out, during Auto Combat or in a Replay. No battle key works while another window is open or a tutorial step is running.
- An incantation cast on one ally opens a window with the allies: click the one who should receive it.
- Tuning spends the Timekeeper's Moxie, which grows when the team casts, moves or merges cards and at each round. It can be cast only while the round has no action yet; after one, take the actions back first (R).
- With the pause menu open, Enter leaves the battle at once, without asking again. Esc closes the menu and the battle goes on.

## A round, step by step

1. Count the empty slots in the action area: each is 1 action point (AP) for this round.
2. Lock an enemy. Cards whose Afflatus is strong against it show the sign "Stronger". A card goes to the enemy that was locked when the card was cast, so the cards of one round can hit different enemies. The lock stays until that enemy falls or another one is clicked.
3. Cast, move and merge cards until the slots are full. While at least 1 AP is left, a click on the action area takes back every action of the round, not only the last.
4. When the last AP is spent, or no card left in the hand can be cast, the round starts by itself. To pass without casting, move cards: moving uses up AP and gives Moxie.

## AP and Moxie of each action

| Action | AP spent | Moxie of the card's arcanist |
| --- | --- | --- |
| Cast an incantation | 1 | +1 |
| Cast an Ultimate | 1 | spends it |
| Move a card | 1 | +1 |
| Two cards merge | 0 | +1 |

Some kits change these amounts, and eight arcanists fill another resource instead of Moxie ([Combat basics](/systems/combat/)).

## Merging cards

- Two cards merge when they are the same incantation of the same arcanist at the same rank and stand next to each other. The result is one card one rank higher, up to rank 3.
- To bring them together, drag one next to the other, or cast the card that stands between them: the gap closes and they merge at no further AP.
- Ultimates do not merge.

## When the Ultimate can be cast

- Once an arcanist's Moxie is full, the Ultimate card is added to the hand at the start of the next round. It is cast like any other card.
- If the arcanist loses Moxie before the card is cast, the card leaves the hand.

## Auto Combat, Replay and speed

| Function | How to use it | What it does | Opens after |
| --- | --- | --- | --- |
| Auto Combat | F2 or its button in battle; the same again turns it off | Spends the AP left in the round and plays the next rounds. Cards cannot be cast by hand. Click an enemy to make it the target, click it again to release it. Some stages do not allow it | 1ST-11 |
| Replay | Its button on the Lineup screen of a cleared stage | Repeats the last clear with the same lineup and the same orders, which cannot be changed. A record is saved when a stage is cleared with every objective met, but not at the first clear of a story stage. A multiplier raises the drops and the Activity spent by the same factor. Some stages do not allow it | 1ST-11 |
| Battle speed | F1 or its button in battle | Switches between X1 and X2; a few modes also have X3 | 1ST-01 |

## Keys outside battle

| Screen | Keys |
| --- | --- |
| Home page | F1: Roar Jukebox; F2: Event Center; Backquote: Profile Page; E: Mail; Q: Tasks; B: Warehouse; R: Bank; Tab: Settings; Left Ctrl: Hide UI; I: Event Entry; H: Event Homepage; Enter: Story; W: Wilderness; C: Character; S: Summon |
| The Three Doors | W, A, S, D: move; M: Open/Close Map; B: Open/Close Item Bar; 1 to 9: items 1 to 9; G: Prompt Window; Tab: Traces of the Past |
| Wilderness | G: Prompt Window; F1: Claim Sharpodonty; F2: Claim Dust; F3: Gain Character Bond; Left Ctrl: Hide UI; Space: Display Paleohall; R: Buy; Tab: Layout Plan; C: Place Characters; Enter: Edit Wilderness; W, A, S, D: move the camera; Q: Turn Camera Clockwise; E: Turn Camera Counterclockwise |
| Story scenes | F1: auto-play; F2: skip; 1 to 3: choose a reply |

## Changing the keys

- On the PC client, press Tab on the home page and open Key Settings, the first tab. The tab groups the keys by screen: Home page, The Three Doors, Battle, Wilderness.
- Click a key, press the new one and confirm. If another action of the same screen has that key, the two actions swap keys.
- Esc on every screen, and 1 to 9 in battle and in The Three Doors, can neither be changed nor given to another action. The keys of story scenes and confirmation windows are fixed too and do not appear in the tab.
- The switch Key Prompt in the same tab shows each key on the screen. It is off at first.

## Players' shorthand for playing cards

| Shorthand | Meaning | What to do |
| --- | --- | --- |
| 小技能, 小牌 (small skill, small card) | an incantation, as opposed to the Ultimate | Click the card |
| 大招, 开大 (big move) | the Ultimate | Click its card once it is in the hand |
| 1阶, 2阶, 3阶 (rank) | the rank of the card | Merge two cards of rank 1 for rank 2, two of rank 2 for rank 3 |
| 合牌, 合成, 升阶 (merge) | make two cards into one of a higher rank | Drag a card next to its match, or cast the card between them |
| 攒牌, 扣 (hold) | keep a card for a later round | Spend the AP on other cards |
| 过牌 (cycle cards) | make room for new cards | Cast or merge the cards in the hand |
| 牌权 (card plays) | the AP the team can spend in a round | Count the empty slots |
| 21112, 21212 | the order of one arcanist's two incantations; for [Spathodea](/arcanists/spathodea/), 1 is Little Boxer and 2 is Ignition Point, and the Ultimate follows the last number[^1] | Cast the cards from the first number to the last, over as many rounds as it takes |

[^1]: [【重返未来1999】放弃燃烧？可燃点0塑造全面评测丨机制详解 技能解析 循环建议 (Bilibili, 春风满马, 2023-11-30)](https://www.bilibili.com/video/BV1pb4y1M7Mp/)
