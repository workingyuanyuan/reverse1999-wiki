---
title: "Druvis III guide"
description: "The strength and play of Druvis III were evaluated by 春风满马 in version 1.1."
aliases:
  - "槲寄生攻略"
  - "ドルーヴィスⅢ攻略"
  - "드루비스 공략"
appliesTo: "Version 1.1, CN server; 1 guide by 春风满马 (Bilibili, published 2023-07-11; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未来1999】体系之神？槲寄生0塑造全面评测丨定位 技能 组合搭配 实战环境 (Bilibili, 春风满马, 2023-07-11)"
    url: https://www.bilibili.com/video/BV158411D7Qf/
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

|  | [春风满马](https://www.bilibili.com/video/BV158411D7Qf/) |
| --- | --- |
| Tip | Taken on her own, she is conventionally a utility support. |
| Reason | Measured as a main damage dealer, she falls short on multipliers. |
| Reason | That measure is not enough: she is the core card of a team system, not a card that stands alone. |
| Reason | Her team keeps pace on multi-enemy stages because every member can hit groups, while Centurion is the only one who can in her team. |
| Reason | On stages where every wave casts damage reduction and leaves Sturdiness on exit, control stops that reduction, and early mass attacks from An-an Lee and her clear the Sturdiness so later mass attacks deal full damage. |
| Reason | She deals less damage than Centurion, but her team handles a wider range of stages than Centurion's. |
| Tip | She also works alone, as a control support beside other arcanists. |
| Reason | Her team leans on strong control to shrug off almost any enemy mechanic, Control Immunity being the one exception; at times enemies never get to act in a fight. |
| Reason | At Portrait 0 her team's weak point is damage, above all against a single boss: it does not finish fights as fast as Lilya or Centurion, but wears enemies down slowly. |
| Reason | Her own damage is mediocre; An-an Lee carries the team. |

## Incantations and Insight

|  | [春风满马](https://www.bilibili.com/video/BV158411D7Qf/) |
| --- | --- |
| Reason | Her Insight 1, +20% DMG while she has Stats Up or Pos Status, is a very strong effect that other bonuses do not dilute. |
| Tip | Before her Insight 3, allies can trigger her Insight 1: buffs from Sonetto or An-an Lee, and heals over time, all count. |
| Reason | Her Insight 3 is very strong: Circle of Life keeps her Insight 1 bonus active, and it lets a Plant team with no healer keep running. |
| Reason | Permanent control is unrealistic, so its Leech Rate makes up the HP lost when control fails, such as to opening attacks or a bad draw. |
| Reason | Its DMG Heal can be seen as a disguised form of damage reduction for survival. |
| Tip | Raising her to Insight 3 comes first, without question. |
| Reason | Wind into the Woods is a very strong control card that costs little to obtain. |
| Reason | Early Dawn trades some multiplier for Penetration Rate, which works well against high-DEF enemies. |
| Reason | Her Ultimate hits all enemies for 400% and petrifies the main target, so together with Wind into the Woods her whole kit is control. |
| Reason | Her Insight 3 goes unnoticed in easy fights, but once HP is under some pressure, one mass attack brings it straight back. |
| Reason | In a team with no healer, the 10% DMG Heal and Leech Rate are useful: one mass attack each from An-an Lee and her restores a lot of HP, though for Satsuki it is somewhat awkward. |
| Tip | Between Eternity and her, either can reach Insight 3 first; Eternity may go first so that one team is fully built. |

## Psychubes

| Item | Gain ([春风满马](https://www.bilibili.com/video/BV158411D7Qf/)) | Conditions |
| --- | --- | --- |
| Brave New World | expected value 5,821 against three enemies, 2,719 against one | ATK Resonance; Insight 3 Lv. 1, Portrait 0, Psychube Lv. 60 at Amplification 1; enemy stats of Limbo 15–16; one random rank-2 card merged each Ultimate cycle; her Insight 1 and 2 active; each effect at its maximum; its bonus goes to rank-2 incantations |
| His Bounden Duty | expected value 5,843 against three enemies, 2,777 against one | ATK Resonance; Insight 3 Lv. 1, Portrait 0, Psychube Lv. 60 at Amplification 1; enemy stats of Limbo 15–16; one random rank-2 card merged each Ultimate cycle; her Insight 1 and 2 active; each effect at its maximum |
| Her Second Life | expected value 5,515 against three enemies, 2,621 against one | ATK Resonance; Insight 3 Lv. 1, Portrait 0, Psychube Lv. 60 at Amplification 1; enemy stats of Limbo 15–16; one random rank-2 card merged each Ultimate cycle; her Insight 1 and 2 active; each effect at its maximum |
| Hopscotch | expected value 5,769 against three enemies, 2,779 against one | ATK Resonance; Insight 3 Lv. 1, Portrait 0, Psychube Lv. 60 at Amplification 1; enemy stats of Limbo 15–16; one random rank-2 card merged each Ultimate cycle; her Insight 1 and 2 active; each effect at its maximum; a fight against 6 enemies |
| Blasphemer of Night | expected value 5,970 against three enemies, 2,922 against one | ATK Resonance; Insight 3 Lv. 1, Portrait 0, Psychube Lv. 60 at Amplification 1; enemy stats of Limbo 15–16; one random rank-2 card merged each Ultimate cycle; her Insight 1 and 2 active; each effect at its maximum; its effect always triggers |

|  | 春风满马 |
| --- | --- |
| Tip | Leaving aside situational picks such as Blasphemer of Night and Hopscotch, His Bounden Duty fits her damage best. |
| Tip | When a stage presses very hard, switch to Her Second Life, accepting less damage. |
| Tip | With none of these, she can use whatever Psychube you have. |
| Reason | Blasphemer of Night scores highest in the calculation but is not recommended: it ties up Sotheby or another debuffer, and without one it almost never triggers. |
| Reason | Hopscotch pays off well against many enemies and less as their number falls, so it serves as the backup for His Bounden Duty. |
| Reason | His Bounden Duty does very well in her usual play and suits many arcanists, so it stays useful if she is benched; its expected gain against groups is second only to Blasphemer of Night. |
| Reason | Its DMG Bonus is partly diluted by the damage buffs of An-an Lee in the team. |
| Reason | Her Second Life helps through its effect, not damage: its heal on a mass Ultimate keeps her team alive under high pressure. |
| Reason | At Amplification 1 most Psychubes give her similar gains, so any that matches her traits will do without chasing the limit. |
| Tip | Unless you are a fan, there is no need to get a Psychube specially for her. |

## Resonance

|  | [春风满马](https://www.bilibili.com/video/BV158411D7Qf/) |
| --- | --- |
| Reason | Calculated at Insight 3 Lv. 1 with Resonance 9, an ATK layout comes out only slightly ahead of a Critical layout. |
| Tip | Use an ATK-focused Resonance layout at both level 9 and level 10. |

## Teams

|  | [春风满马](https://www.bilibili.com/video/BV158411D7Qf/) |
| --- | --- |
| Reason | Diggers in place of Satsuki beside An-an Lee does not work well: the team lacks damage. |
| Reason | Without An-an Lee, she can team with Satsuki and La Source, but it is a strain: An-an Lee is hard to do without, or damage suffers. |
| Tip | With neither An-an Lee nor Satsuki, Sotheby and Bkornblume beside her can work but lack damage, so for now lend her to other teams as a support. |
| Tip | If your main damage dealer is the Mineral Eternity, build her and An-an Lee as the Plant team to cover what that team cannot. |

### An-an Lee team

|  | 春风满马 |
| --- | --- |
| Members | [Druvis III](/arcanists/druvis-iii/) + [An-an Lee](/arcanists/an-an-lee/) + [Satsuki](/arcanists/satsuki/) |
| Note | All three control and deal damage, and which of them carries the damage changes from fight to fight. |
| Reason | With her at Insight 3 Lv. 20, the other two at Insight 2 Lv. 50, Resonance 9 and Psychubes at Lv. 60, the team clears every stage at full stars, Plant-countering ones included; only enemies with Control Immunity are the exception. |
| Reason | The team has no fixed damage dealer or support: the damage role rotates with the situation. |
| Tip | Against many enemies, give cards first to An-an Lee and her equally, then to Satsuki only for extra control, so the two reach their Ultimates and clear quickly. |
| Tip | With one enemy left, give cards first to An-an Lee and Satsuki equally, and use her only for extra control. |
| Reason | Then An-an Lee's rank-3 cards come easily with good multipliers, and Satsuki's Ultimate hits hard on one target. |
| Reason | Whoever deals the damage, An-an Lee is the constant of the team. |
| Reason | Its weak point is cost: Satsuki is tied closely to her and fits few other teams, so raising Satsuki amounts to raising her. |
| Reason | The team needs real investment, unlike teams that work with lightly raised counter cards. |
| Tip | To strengthen it further, take all three to Insight 3; with tight resources, raise her first, then An-an Lee and Satsuki equally. |
| Tip | The team takes long to build up: first take all three to Insight 2 Lv. 50, then raise their Resonance to about 9. |
| Tip | Played the way shown, Satsuki acts rarely, so her Insight may be less urgent, though that is a personal way of playing. |
| Reason | The team needs no healer. |
| Reason | An-an Lee is the core of this system. |
| Tip | Replacing An-an Lee with Eagle is not recommended, since An-an Lee also gives the whole team ATK and DEF buffs and debuffs. |
| Tip | Sotheby can stand in for Satsuki, though clears may be slower; Satsuki is there mainly for single-target damage. |
| Reason | Swapping Satsuki for a healer leaves the team short of single-target damage. |
| Tip | Without Satsuki, La Source can fill the slot for a while, but do not invest much in her. |
| Tip | For the third slot, Satsuki is more comfortable and safer than Bkornblume. |
| Tip | Bkornblume can still fill the third slot beside An-an Lee; raising her is never wasted. |

| Arcanist | Psychube (春风满马) | Note |
| --- | --- | --- |
| An-an Lee | Brave New World or Hopscotch | Either works about as well. |

### Sotheby team

|  | 春风满马 |
| --- | --- |
| Members | [Druvis III](/arcanists/druvis-iii/) + [Sotheby](/arcanists/sotheby/) + [Satsuki](/arcanists/satsuki/) |
| Note | Sotheby takes the slot of An-an Lee for players who lack her. |
| Reason | It is playable, but single-target burst is weaker, and for a team this safe Sotheby's role is partly redundant. |
| Tip | It can also work for players who want to try Blasphemer of Night on her. |
| Reason | Overall damage is very weak: against high defense or heavy enemy healing, HP bars are hard to push down. |

### Diggers team

|  | 春风满马 |
| --- | --- |
| Members | [Druvis III](/arcanists/druvis-iii/) + [Diggers](/arcanists/diggers/) + [Satsuki](/arcanists/satsuki/) |
| Note | Diggers and Satsuki keep debuffs on the enemies so that her Blasphemer of Night keeps triggering. |
| Reason | While enemies stay controlled, Weakness from Diggers and Rigidity from Satsuki remain on them, so Blasphemer of Night takes effect again and again. |
| Tip | When her Petrify leaves a gap, fill it with Diggers's Ultimate, whose Nightmare lasts two rounds, time to reshuffle the cards; it also lowers DEF and Moxie. |
| Reason | Under high pressure its survival and group damage are poor: without the control and single-target damage of An-an Lee, HP bars that should fall stay up, because the cards go to control. |
| Reason | It is one route to permanent control, for one-sided stages or a heavily invested, high-Portrait Druvis III, and only under ideal conditions. |

| Arcanist | Psychube (春风满马) |
| --- | --- |
| Druvis III | Blasphemer of Night |

## Card play

|  | [春风满马](https://www.bilibili.com/video/BV158411D7Qf/) |
| --- | --- |
| Tip | Upgrade a rank-1 Wind into the Woods for free with the Timekeeper's special incantation, then hold out for the next copy to control the following round. |
| Tip | Reality DMG breaks Petrify, so when a Reality DMG ally such as An-an Lee also attacks, play Wind into the Woods last. |
| Reason | The same order applies with Sotheby: the first hit of her poison deals Reality DMG and breaks Petrify, while its end-of-round Genesis DMG does not. |
| Reason | Two stacks of Rigidity petrify a target or extend Petrify; only Satsuki applies it, and the stacks come easily at the start but are awkward to rebuild later. |
| Tip | Save Satsuki's Rigidity to re-petrify when her control slips; using it to strengthen her Petrify also works, but filling gaps is the usual choice. |
