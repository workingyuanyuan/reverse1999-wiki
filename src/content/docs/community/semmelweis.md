---
title: "Semmelweis guide"
description: "The strength and play of Semmelweis were evaluated by 春风满马 in version 1.9."
aliases:
  - "塞梅爾維斯攻略"
  - "センメルワイス攻略"
  - "제멜바이스 공략"
  - "塞梅尔维斯攻略"
appliesTo: "Version 1.9, CN server; 1 guide by 春风满马 (Bilibili, published 2024-05-17; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未来1999】烧血术阵吸血鬼？——塞梅尔维斯角色评测丨 操作细节解析 机制解读 出牌思路 配队＆心相＆共鸣 (Bilibili, 春风满马, 2024-05-17)"
    url: https://www.bilibili.com/video/BV15b421B7Nc/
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

|  | [春风满马](https://www.bilibili.com/video/BV15b421B7Nc/) |
| --- | --- |
| Tip | Besides being the core of an HP Sacrifice team, she works as a general-purpose DMG buffer, thanks to Effective Means. |
| Reason | Leaving aside the survival pressure that sacrificing HP brings, all her other numbers are very good. |
| Reason | In an HP Sacrifice team she makes you juggle stacks, lowering HP for damage and shields against sudden death all at once, so a hard stage takes real effort. |
| Tip | She can also be a plain, low-effort DMG buffer: keep casting Effective Means, let her Ultimate deal its several thousand damage over three rounds, and do not worry how much array bonus the main damage dealer gets. |
| Reason | Used that way, the 40% DMG and 15% Critical Rate she gives in total already justify her slot. |
| Reason | As a support she resembles Getian, with an array, a DMG buff and an end-of-round attack; she carries more survival pressure than he does but cycles faster. |
| Tip | New players should raise her as their first sub damage dealer rather than pour all their resources into her. |
| Tip | Take on the HP Sacrifice team built around her once your roster is well developed, since that team is very hard to play. |
| Reason | She is far stronger than expected, with an excellent card that buffs both DMG and Critical Rate and a very fast Ultimate cycle. |
| Reason | After her Ultimate she turns into the core of an HP Sacrifice team, which greatly strengthens arcanists whose skills sacrifice HP. |
| Reason | Her strength is on a par with many established teams. |
| Reason | All of it is paid for in HP, and the higher survival pressure she puts on the whole team is a real problem. |

## Incantations and Insight

|  | [春风满马](https://www.bilibili.com/video/BV15b421B7Nc/) |
| --- | --- |
| Tip | She must cast her Ultimate before she can drive an HP Sacrifice team; Insight 1 trades 20% of her own HP for 3 Moxie at the start of battle, so she casts it reliably in round two and her cycle runs smoothly. |
| Reason | Insight 3 speeds up her cycle further, so her Ultimate's effects are easy to keep up without a gap. |
| Reason | Signature Floppy's trade of HP for multiplier is not generous: it falls short of main damage dealers who earn extra multipliers by meeting conditions, though it is a little better than Eternity paying HP for nothing but Nasty Wound. |
| Reason | Effective Means alone is an excellent buff: 25% DMG Dealt and 15% Critical Rate on the main target plus 15% DMG Dealt for the whole team, enough to earn her a place. |
| Reason | Through Fresh Blood, Effective Means lets any damage dealer sacrifice HP, so they work together with her more fully. |
| Reason | Her Ultimate is remarkably strong, with three rounds of a damage-boosting array and three rounds of heavy AoE, but the price is that the whole team loses 20% of current HP, about as much as an enemy's Ultimate takes. |
| Tip | Her main damage is the Truth Revealed she casts at the end of each round while in Feral Instinct. |

## Psychubes

|  | [春风满马](https://www.bilibili.com/video/BV15b421B7Nc/) |
| --- | --- |
| Tip | For the most damage, give her Long Night Talk. |
| Tip | In the Shadow gives her damage plus a guard against sudden death. |
| Tip | Otherwise, pick a well-built Psychube that boosts Incantation Might, such as Knock on the Door. |
| Tip | Or give her Her Second Life and play her as a pure support. |
| Reason | All her damage comes from incantations, so Psychubes that boost Incantation Might come first. |
| Reason | In the Shadow, her signature 5-star Psychube, has stats at a 6-star level, and she meets its conditions with ease. |
| Reason | Its key stat is the 10% damage reduction in total, which lets you push her HP another 10% lower in an HP Sacrifice team. |
| Reason | The 6-star Long Night Talk is also a very good choice: her Ultimate and Effective Means are buff incantations, so its stacks fill quickly. |
| Reason | Feral Instinct counts as one Pos Status, so a single more from a teammate, such as Ezra's blue mushroom or Kakania's Solace, easily triggers its 8% DMG bonus. |
| Tip | When you want her damage at its peak, Long Night Talk at full Amplification is the best choice. |
| Tip | A well-built Knock on the Door you already own can go to her, since Truth Revealed benefits from its Incantation Might for mass attacks that are Extra Actions. |
| Reason | With Isolde in the team it gives its whole bonus, but then Isolde is left without it, a slight conflict, so decide by your own roster. |
| Tip | If you give up her own damage and use her only to apply buffs, Her Second Life is a good choice, as it lets her heal back the HP she spends. |

## Resonance

|  | [春风满马](https://www.bilibili.com/video/BV15b421B7Nc/) |
| --- | --- |
| Tip | For Resonance at levels 9 and 10, use a layout that leans toward Critical stats. |
| Reason | Teammates such as Ezra buff Critical DMG, so extra Critical stats pay off very well. |

## Teams

|  | [春风满马](https://www.bilibili.com/video/BV15b421B7Nc/) |
| --- | --- |
| Tip | Ezra and Eternity, who sacrifice HP on their own, are indispensable teammates when you build an HP Sacrifice team around her. |
| Tip | Shield arcanists pair well with her, but all her HP costs go straight through shields, so a shield keeps her alive at low HP rather than saving the HP she spends. |
| Reason | Damage that a shield absorbs during your own side's actions still adds stacks to her Truth Revealed. |
| Tip | To heal without hurting her damage, bring an automatic healer such as Tooth Fairy or Vila. |
| Tip | Give her large shields: she keeps the low-HP bonus while her actual HP stays safe. |
| Reason | Ezra is the best shield provider for her: his one-round shields are very large, and his cards add stacks to her Truth Revealed. |
| Reason | Shields last one round, so renewing them every round costs card slots that could deal damage; since Ezra also plants mushrooms with his shield, it is not a total loss. |
| Reason | Shields from other arcanists are too thin for her. |
| Reason | A taunting tank does not protect her reliably: the Taunt arcanists who can tank are mostly 3- or 4-star, and enemy AoE skills can still hit the allies behind them. |
| Reason | Kakania cannot taunt, but she takes part of the damage for allies with Empathy and heals during the enemy's actions, which makes an HP Sacrifice team feel safe. |
| Tip | Choose by the stage: where survival pressure is extreme, do not force an HP Sacrifice team, since losing to one boss hit after a long build-up is maddening. |
| Tip | In stages with a mild boss where you just need to pound a training dummy, bring the HP Sacrifice team she leads and keep everyone at 20% HP. |
| Tip | She also fits well as the buffer of charge-and-burst play, such as that of Windsong or of Kaalaa Baunaa, a standard approach in Mane's Bulletin. |
| Reason | Those teams charge for over twenty rounds and release everything at once; holding HP low only for that burst round is easy, so her high ceiling as a DMG buffer shows in full. |
| Tip | Build her teams one of two ways: as a sub damage dealer who buffs damage, or as the core of an HP Sacrifice team; each has problems the line-up must solve. |
| Reason | Her HP Sacrifice teams are all built around one goal: keeping her from dying at low HP. |
| Tip | Adjust the line-up and the way you play to each stage's survival pressure, and do not force HP down until the team dies. |
| Tip | Where you have the choice, replace Avgust with another healer: Tooth Fairy or Vila among 6-star arcanists, or Balloon Party or Yenisei among 5-star ones. |

### Three-arcanist team with Semmelweis as DMG buffer

|  | 春风满马 |
| --- | --- |
| Members | [Windsong](/arcanists/windsong/) or [Marcus](/arcanists/marcus/) or [Jiu Niangzi](/arcanists/jiu-niangzi/) + [Semmelweis](/arcanists/semmelweis/) + [Vila](/arcanists/vila/) |
| Note | Windsong is the main damage dealer, Semmelweis buffs damage as the sub damage dealer, and Vila heals. |
| Tip | The main damage dealer can be any damage dealer short on DMG bonus, such as Marcus or Jiu Niangzi. |
| Reason | She supplies the damage bonus and Critical Rate they lack, quickly and cheaply. |
| Reason | Compared with other general DMG buffers, she starts fast, cycles her Moxie fast and gives very high numbers, so she does this job perfectly. |
| Reason | In this team do not expect much of her own damage; the three rounds of AoE after her Ultimate are only a bonus. |

### Eternity and Ezra three-arcanist team

|  | 春风满马 |
| --- | --- |
| Members | [Semmelweis](/arcanists/semmelweis/) + [Eternity](/arcanists/eternity/) + [Ezra](/arcanists/ezra/) |
| Note | All three sacrifice HP through their skills; Semmelweis deals damage with Truth Revealed, and Ezra shields the team. |
| Tip | This team is built for short fights. |
| Reason | With no true healer her HP only goes down, so the fight must end before she burns herself out. |
| Reason | All three sacrifice HP through their own skills, which builds a high-multiplier Truth Revealed as the team's damage. |
| Tip | Ezra raises a shield every round to keep the team alive. |
| Reason | She and Ezra give the team very high DMG buffs plus Critical Rate and Critical DMG buffs. |
| Tip | The team survives by wiping out every enemy as fast as it can. |

### Four-arcanist team with Kakania

|  | 春风满马 |
| --- | --- |
| Members | [Semmelweis](/arcanists/semmelweis/) + [Eternity](/arcanists/eternity/) + [Ezra](/arcanists/ezra/) + [Kakania](/arcanists/kakania/) |
| Note | The three-arcanist team plus Kakania as a healer; Ezra and Kakania keep the team alive. |
| Reason | Kakania fills the healer slot in a way that suits an HP Sacrifice team very well. |
| Reason | It looks like the HP Sacrifice team that these arcanists were designed to form, as all four have skills that sacrifice HP. |
| Reason | Ezra and Kakania keep the team alive and can hold everyone's HP line, so all members get the most out of Blood Domain. |
| Reason | Whether this team holds up in hard fights is still to be tested in real play. |

### Four-arcanist team with Isolde and Balloon Party

|  | 春风满马 |
| --- | --- |
| Members | [Semmelweis](/arcanists/semmelweis/) + [Eternity](/arcanists/eternity/) + [Isolde](/arcanists/isolde/) or [Ezra](/arcanists/ezra/) + [Balloon Party](/arcanists/balloon-party/) |
| Note | Isolde is the buffer who adds Critical DMG, and Balloon Party keeps the team's HP from falling too low, so the team gives up knife-edge play. |
| Reason | It may not get the full array bonus, but it forgives more mistakes. |
| Reason | Isolde, a strong buffer for Reality teams, adds the Critical DMG that she is relatively short of. |
| Tip | If survival pressure is still too high, swapping Isolde back for Ezra is a good option. |

## Card play

|  | [春风满马](https://www.bilibili.com/video/BV15b421B7Nc/) |
| --- | --- |
| Tip | Fresh Blood triggers only on incantations cast directly, so giving it to arcanists who rely on Extra Actions, such as Lilya, Jiu Niangzi or 37, will not stack Truth Revealed quickly. |
| Tip | Truth Revealed resolves before Vila's end-of-round healing, so she can attack at low HP for the most array bonus and be healed afterwards instead of dying suddenly. |
| Tip | In practice you need not play it to the limit: give Fresh Blood to the damage dealer with the most cards in hand and play as many of that arcanist's cards as you can for a high-multiplier Truth Revealed. |
| Reason | Getting the full Blood Domain bonus means holding HP below 20%, where a single touch from a boss can finish an arcanist off. |
| Tip | The simplest and fairly safe method is to play attack cards first and a healing card last, so the team's HP is back up when the enemy acts. |
| Reason | Its drawback is that her main damage comes at the end of the round, after the healing card has raised HP and cut her array bonus. |
| Tip | Stack DMG Taken Reduction so the team stays sturdy at low HP. |
| Reason | The 20% DMG Taken Reduction from Blood Domain is easy to overlook, and it stacks with Sturdiness and other damage-reduction buffs. |
| Reason | Adding the 10% from her signature Psychube In the Shadow, a team can bring her to 70% damage reduction, enough to play boldly at low HP. |
| Reason | Keeping enemies under Control would be the ideal answer, but with bosses carrying Control Immunity, locking a boss down for good is wishful thinking. |
