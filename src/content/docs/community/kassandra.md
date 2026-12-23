---
title: "Kassandra guide"
description: "The strength and play of Kassandra were evaluated by 春风满马 in version S01."
aliases:
  - "卡珊卓攻略"
  - "カサンドラ攻略"
  - "카산드라 공략"
  - "卡珊德拉攻略"
appliesTo: "Version S01, CN server; 1 guide by 春风满马 (Bilibili, published 2025-08-28; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未来1999】战猎刺三位一体！辅控C十项全能！卡珊德拉0塑造全面评测丨机制详解 加点建议 配队思路 心相选择 觉察摆放 (Bilibili, 春风满马, 2025-08-28)"
    url: https://www.bilibili.com/video/BV1JoeXzXEJ5/
  - title: "re1999-data-global, global client 112.0.1112: key_binding.json (default keys)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/json/key_binding.json
  - title: "re1999-data-global, global client 112.0.1112: fight_technique.json (Battle Technique tutorial)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/json/fight_technique.json
  - title: "re1999-data-global, global client 112.0.1112: FightViewHandCard.lua (hand, keys and round start)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/view/FightViewHandCard.lua
  - title: "re1999-data-global, global client 112.0.1112: FightOperationDataMgr.lua (end of the actions, enemy lock)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/model/data/FightOperationDataMgr.lua
---

## Default keys

| Action | Mouse or touch | Keyboard (PC) |
| --- | --- | --- |
| Cast an incantation or the Ultimate | Click the card | 1 to 9, counted from the left end of the hand |
| Move a card, merge two cards | Drag the card | None |
| Lock an enemy as the target | Click the enemy | Q: to the left. E: to the right |
| Take back all of the round's actions | Click the action area | R |

- Two cards of the same incantation and rank merge into one of the next rank once they stand next to each other.
- Casting a card and moving one spend 1 AP each, and the round starts by itself when the last AP is spent ([Controls](/systems/controls/)).

## Role and rating

|  | [春风满马](https://www.bilibili.com/video/BV1JoeXzXEJ5/) |
| --- | --- |
| Tip | Kassandra is a Mineral support whose Force Field gives the team strong buffs. |
| Reason | She pairs best with arcanists who have Assassination, which makes her an excellent partner for Ezio Auditore. |
| Reason | Her Ability Points let you switch her between crit, DMG and ATK buffs and add control, damage or multiplier buffs, so she is a very flexible all-round support. |
| Reason | Her base multipliers alone cannot carry the role of a modern main damage dealer; Ability Points fill that gap. |
| Reason | As a Hunter she gives high crit just by being on the field, so she has a wide range of teams: any team that takes Flutterpage can take her too, with a sizeable gain. |
| Reason | On the Warrior path her DMG buffs and support are weak, so she appears mostly as a control pick against specific stages. |
| Reason | She is not tightly bound to Assassination teams: even on her own she is a strong buffer who works just by being on the field. |
| Reason | Next to each archetype's dedicated support, her buffs still come up short. |

## Incantations and Insight

|  | [春风满马](https://www.bilibili.com/video/BV1JoeXzXEJ5/) |
| --- | --- |
| Reason | Fury of Ares is a plain AoE card with modest multipliers, but it is her key way of gaining Adrenaline by herself. |
| Reason | Lethal Injury lets any teammate's hit become an Assassination, but the gain is large only with Critical Technique far above the enemy's: most arcanists have 300 to 500, Lucy 800 or more, while Ezio Auditore and she pass 1,000. |
| Reason | Sparta Kick's multiplier is low by the standards of the time, but its Daze is valuable against enemies that are not immune to control. |
| Reason | She gets only one Sparta Kick per Adrenaline cycle, so the next one usually takes 4 to 5 rounds. |
| Reason | Rain of Destruction's 500% to all enemies is not high, yet it catches up with an older arcanist's AoE Ultimate, and since it costs no action it is a decent damage card; like Sparta Kick, it comes only every 4 to 5 rounds. |
| Reason | Rush Assassination's single 750% hit is acceptable for a single-target Ultimate, but far from enough to carry damage alone. |
| Tip | Her three Ability paths: Hunter for support, with crit and multiplier buffs; Warrior for control, with DMG Bonus and Incantation Might buffs and a steady single-target Daze; Assassin for damage, with ATK and Penetration Rate buffs and frequent Ultimates. |
| Reason | With 5 Guidance of Three Gods, the Hunter field gives ordinary teammates 15% Critical Rate and 54% Critical DMG, and Assassination teammates 25%, 81% and a 125% extra multiplier: a very large total buff. |
| Reason | The Hunter path makes Lethal Injury come faster: her Fury of Ares, Advent of Artemis and Rain of Destruction all apply it. |
| Reason | Its drawback: her own cards spend a second stack on a hit for only 1% more Assassination conversion, wasting stacks that would each give a non-Assassination hit 5% conversion and the multiplier buff. |
| Reason | With 5 stacks, the Warrior field gives ordinary teammates 28% DMG Bonus and 18% Incantation Might, and Assassination teammates 42% and 30%, far weaker than the Hunter path. |
| Reason | On the Warrior path the Gashes' own 10% Genesis DMG is a small extra; their worth is the extra Sparta Kicks they bring, which give her a single-target Daze on demand instead of waiting for a Kick card. |
| Reason | The Assassin field gives ordinary teammates 14% ATK and Assassination teammates 21% at 5 stacks; the total is low, but ATK buffs are rare, so it is still decent. |
| Reason | The Assassin path pushes her own damage to the limit: with Assassin 3 her Ultimate damage doubles to 1,500% in total, a leap in her damage. |
| Reason | The price of two Ultimates a round: on the Assassin path she no longer gets Sparta Kick or Rain of Destruction from Adrenaline, so her control and AoE drop sharply. |
| Tip | For the Hunter support build, put 3 points in Hunter and 2 in Assassin: her first two incantations then count as Assassinations and spend fewer Lethal Injury stacks. |
| Reason | Assassin 2 takes away her Sparta Kick and Rain of Destruction, which does not matter for a Hunter support who does not deal the damage herself. |
| Tip | For the Warrior build, put 2 points in Hunter and 3 in Warrior, to keep Lethal Injury on as many targets as possible while she controls. |
| Tip | For the Assassin build, put 2 points in Hunter and 3 in Assassin, which adds a 50% multiplier buff on top of her damage. |

## Psychubes

|  | [春风满马](https://www.bilibili.com/video/BV1JoeXzXEJ5/) |
| --- | --- |
| Tip | As a Hunter support, her first choice is her exclusive An Epic's End. |
| Reason | At Amplification 5 it fills its stacks easily and gives the whole team a 12% damage buff. |
| Tip | As an Assassin main damage dealer, she can take As the Bell Tolls for extra Assassination conversion and higher self-buffs. |
| Tip | A well-built Psychube with Ultimate Might also works, such as Luxurious Leisure or Never-Ending Q&A. |

## Resonance

|  | [春风满马](https://www.bilibili.com/video/BV1JoeXzXEJ5/) |
| --- | --- |
| Tip | Resonance is not worth agonizing over: team and Ability build shift the ideal layout only slightly, so copying the layout shown is fine. |
| Tip | Two layouts work: one that does not hold down crit and one that does. |
| Tip | As a support she needs no Resonance Pattern: her own damage does not matter, only that she survives. |
| Tip | As a main damage dealer she relies on her Ultimates, so tune Elucidation. |

## Teams

|  | [春风满马](https://www.bilibili.com/video/BV1JoeXzXEJ5/) |
| --- | --- |
| Reason | Flutterpage's Adieu, Mother Earth counts the crit stats from her field, so with Flutterpage the two supports lift each other to a very high buff and the team's damage explodes. |
| Tip | Every Assassination and Ultimate by the team refills her Adrenaline as an Assassin, so her team should include Getian with Euphoria. |
| Tip | Bringing Ezio Auditore in his Ultimate build alongside her is optional. |

### Hunter follow-up team

|  | 春风满马 |
| --- | --- |
| Members | [Ezio Auditore](/arcanists/ezio-auditore/) + [Kassandra](/arcanists/kassandra/) + [Flutterpage](/arcanists/flutterpage/) + [Lopera](/arcanists/lopera/) or [Fatutu](/arcanists/fatutu/) or [Kiperina](/arcanists/kiperina/) |
| Note | Ezio Auditore in his follow-up build, Kassandra on the Hunter path, and Flutterpage boosting his Extra Actions with Adieu, Mother Earth. |
| Reason | This is the only team that takes her Hunter buffs in full. |
| Reason | Only Assassination teammates receive the full buff of her field. |
| Reason | With two Assassination arcanists, she fills Guidance of Three Gods quickly. |
| Reason | With two Assassination arcanists, Ezio Auditore shares Master Assassin with the whole team. |
| Reason | Flutterpage's Adieu, Mother Earth gives the follow-up Ezio Auditore over 200% DMG or Genesis bonus, and since most of his attacks are Extra Actions he takes nearly all of it, so his riposte damage soars. |

### Warrior triple-kick team

|  | 春风满马 |
| --- | --- |
| Members | [Kassandra](/arcanists/kassandra/) + [Liang Yue](/arcanists/liang-yue/) + [Flutterpage](/arcanists/flutterpage/) + [Vila](/arcanists/vila/) or [Fatutu](/arcanists/fatutu/) |
| Note | Kassandra on the Warrior path with Liang Yue, who keeps her Gashes up and upgrades Fury of Ares; Vila is listed with Euphoria. |
| Reason | Liang Yue is what makes the triple kick work: she lengthens the Gashes and ranks up Fury of Ares for faster Adrenaline, which brings Rain of Destruction and Rush Assassination sooner and keeps all three Gashes on the main target. |

### Ultimate team with Ezio

|  | 春风满马 |
| --- | --- |
| Members | [Ezio Auditore](/arcanists/ezio-auditore/) + [Kassandra](/arcanists/kassandra/) + [Getian](/arcanists/getian/) + [Melania](/arcanists/melania/) |
| Note | Ezio Auditore in his Ultimate build and Kassandra on the Assassin path; Getian and Melania are listed with Euphoria, and a survival arcanist can take the last slot instead. |
| Reason | Here her Adrenaline and his Synchronization feed each other: the many Assassinations and Ultimates of Ezio Auditore and Getian fill her 10 points each round, and her two Rush Assassination cards push his Synchronization up in turn. |
| Reason | With the frequent Ultimates of Getian plus a few Ultimates from a Depths of Myth 背后灵, Ezio Auditore can even fill 100% Synchronization in one round, and once he casts a multi-hit Ultimate her Adrenaline fills at once. |
| Reason | In practice the loop is fragile: falling one Adrenaline point or 10% Synchronization short is common, and when either Ultimate rhythm breaks the whole team loses much of its damage. |
| Reason | Ezio Auditore is Star and she is Mineral, so one of the two always misses the Afflatus advantage bonus. |
| Reason | Tight cycles, the split Afflatus and the lack of a top damage support like Flutterpage add up, so this team deals far less damage than the Hunter follow-up team. |
| Tip | It is recommended only for players who want an Ultimate team and enjoy watching the Ultimates. |

### Ultimate team with her as main damage dealer

|  | 春风满马 |
| --- | --- |
| Members | [Kassandra](/arcanists/kassandra/) + [Pickles](/arcanists/pickles/) or [Melania](/arcanists/melania/) + [Getian](/arcanists/getian/) + [Ms. NewBabel](/arcanists/ms-newbabel/) |
| Note | Kassandra on the Assassin path deals the damage; Pickles, Melania, Getian and Ms. NewBabel are listed with Euphoria. |
| Reason | Here she is the sole carry and takes every top Ultimate-team buff; two Ultimates a round worth 1,500% in total let her shine as an Assassin when she has the Afflatus advantage. |
| Tip | Keep Lethal Injury on enemies as much as possible so she reaches 10 Adrenaline every round. |
| Reason | One break is costly: the damage of that turn is gone and the cycles after it tend to fall apart in a chain. |

## Card play

|  | [春风满马](https://www.bilibili.com/video/BV1JoeXzXEJ5/) |
| --- | --- |
| Tip | If you mean to keep Rush Assassination in hand, bear in mind that any Adrenaline she fills meanwhile will not turn into a second card. |
| Tip | As an Assassin, make sure she reaches 10 Adrenaline every round so both of her Ultimates come reliably. |
