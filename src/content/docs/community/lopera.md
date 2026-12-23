---
title: "Lopera guide"
description: "The strength and play of Lopera were evaluated by 春风满马 in version 2.2."
aliases:
  - "洛佩拉攻略"
  - "ロペラ攻略"
  - "로페라 공략"
appliesTo: "Version 2.2, CN server; 1 guide by 春风满马 (Bilibili, published 2024-10-10; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未来1999】全民「溢出暴转爆」时代来临？洛佩拉0塑造全面评测！丨机制解析 角色定位 适配队友 心相＆共鸣 (Bilibili, 春风满马, 2024-10-10)"
    url: https://www.bilibili.com/video/BV1ER2TYGEP3/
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

|  | [春风满马](https://www.bilibili.com/video/BV1ER2TYGEP3/) |
| --- | --- |
| Reason | For an Array arcanist she turns Moxie over very fast, and while doing so gives a large heal to an ally close to falling. |
| Tip | Lopera is a Beast Bullet support whose whole kit is built around Bullets. |
| Reason | A Burn team is only one of her many options; she should also do well in a two-damage-dealer team. |
| Reason | What earns her a slot: the Array's high Critical Rate with overflow conversion and the Might-raising Bullets lift team damage, while the targeted Insight 1 heal can free up the healer slot. |
| Reason | Against top team-wide supports such as Mercuria and Argus her advantage stays unclear, because no arcanist fills the conversion rate. |
| Reason | Like Kakania, Lopera is half healer and half buffer and fits most teams; on strength, versatility and her value to Bullet teams, placing her in the same tier as Kakania should be no problem. |
| Reason | Against bosses with heavy DMG Taken Reduction, which demand high DMG numbers, Mercuria and Argus keep their own edge through DMG Bonus and their unique mechanics; Lopera competes on another axis, with crit conversion, big single-target heals and Bullet Might. |

## Incantations and Insight

|  | [春风满马](https://www.bilibili.com/video/BV1ER2TYGEP3/) |
| --- | --- |
| Reason | The Array of her Ultimate gives the whole team 40% Critical Rate, far above the 20–30% for 2 rounds from the incantation of Mercuria, and as an Array effect it does not overwrite other Critical Rate buffs. |
| Reason | Even for arcanists whose Critical Rate is already high the 40% is not wasted, because the Array turns overflow Critical Rate into Critical DMG when a Bullet triggers. |
| Reason | The conversion is weaker than it first seemed: it runs at 1:0.4 rather than 1:1, so 20% overflow Critical Rate becomes only 8% Critical DMG. |
| Reason | The full 1:0.9 rate needs five Bullet types on one arcanist, which no team reaches, as she gives each ally only one type. |
| Reason | A basic 50% conversion is easy to keep: while the Array lasts, every Bullet type on an ally stays at one or more, so allies keep their Bullets for all 3 rounds. |
| Reason | Her second incantation, Winning Chips, is better than the second incantation of Getian: each cast gives her at least 5 Flaming Bullets and a follow-up spends just 1, where Getian gets at most 5 Eureka and spends 2 per follow-up, and her follow-up counts as an extra action while his does not. |
| Reason | Her follow-up deals far less damage than that of Getian, but afterwards it buffs the whole team. |
| Reason | With 180% Critical DMG, her follow-up gives the whole team 18% Critical DMG for 2 rounds, or 36% when the target has 20 or more Burn stacks: a decent figure. |
| Tip | Right on Target takes her Critical DMG at the moment of the follow-up, so Critical DMG buffs she receives beforehand, such as from Vila, Mercuria or Lorelei, raise what the team gets. |
| Reason | Lowering the enemy's Critical DEF, as Tooth Fairy or Argus do, does not count toward Right on Target; only Critical DMG given to her directly does. |
| Reason | Her first incantation, Double Backups, is her only way to give allies Bullets: it spends one Flaming Bullet, then turns the rest into Incantation Bullets for allies in front of her and Ritual Bullets for those behind, one each. |
| Reason | Each Bullet she gives raises the matching Might by 25% on attack, but it is a single Bullet and easily spent. |
| Reason | Her Insight 1 triggers on both her follow-up and her first incantation, so she needs few card plays and leaves more of them to teammates. |
| Tip | The Afflatus condition of her Insight 3 matters little given her fast Moxie: one Beast, Spirit or Intellect teammate is enough. |

## Psychubes

| Item | Gain ([春风满马](https://www.bilibili.com/video/BV1ER2TYGEP3/)) | Conditions |
| --- | --- | --- |
| The Third Commitment | 6% more Might buff for the whole team from Amplification 1 to 5 | — |

|  | 春风满马 |
| --- | --- |
| Reason | Psychubes are not ranked by her own damage, since she is not brought for her damage. |
| Tip | First choice: her signature Psychube The Third Commitment. |
| Reason | No other Psychube passes Incantation and Ultimate Might to teammates; many arcanists gain from it, most of all those whose kit and Psychube give them no Might at all. |
| Reason | It also gives her a 2-round Critical DMG buff after a Bullet triggers, which raises the Right on Target buff for the team. |
| Tip | Take it if resources allow. |
| Tip | Second choices: Outside the City and Stray Off the Path, with no real difference in rank between them. |
| Reason | Her incantations, follow-up and Ultimate are all single-target, so both suit her, and their passives raise her Critical DMG and with it Right on Target. |
| Tip | Without the signature, take Outside the City for long fights and Stray Off the Path for short ones. |
| Reason | Transcendent Love ranks third: it raises her Critical DMG by less, and Anjo Nala, who often shares her team, needs it. |
| Tip | If none of these is at hand, fall back on His Bounden Duty, which fits any arcanist and brings the DMG Bonus multiplier she otherwise lacks; her most-leveled Psychube also does for now. |
| Tip | The Third Commitment is worth amplifying. |

## Resonance

|  | [春风满马](https://www.bilibili.com/video/BV1ER2TYGEP3/) |
| --- | --- |
| Tip | Build her Resonance mainly for Critical DMG, as her Critical DMG sets the Critical DMG buff she gives the team. |
| Tip | A Resonance Pattern is not really recommended for her, since she is not there for damage; giving one to the main and sub damage dealers first may be the better choice. |
| Tip | Hyperphrenia is the Pattern for those who want one anyway: it raises her stats across the board, making her sturdier so that falling does not take her Array with her. |

## Teams

|  | [春风满马](https://www.bilibili.com/video/BV1ER2TYGEP3/) |
| --- | --- |
| Tip | There is no need to add a teammate who spreads Burn to steer her follow-up: in testing it always hits the enemy with the most Burn stacks. |
| Tip | Mind where teammates stand: she hands out Bullets from front to back, and allies at the back get none if they run out. |
| Reason | With Anjo Nala in the team, her Insight 1 heal eases the large HP cost that each Ultimate of Anjo Nala puts on her bound ally. |
| Reason | Her Insight 1 heal restores 50% of lost HP to the ally lowest in HP percentage: with Kakania, even a team of four can try going without a dedicated healer and take another damage dealer or support. |
| Reason | She can join a Burn team, but whether it is worth it is doubtful. |
| Reason | In a Spathodea team she cannot take the place of Isolde, because Flaming Bullets apply Burn less efficiently than Preignition. |
| Tip | Her only route into a Spathodea team is the survival slot through her Insight 1 heal: healer in a team of three, sharing the pressure with Kakania in a team of four; workable, but the gain over the usual line-ups is unclear. |
| Reason | She fits J reasonably well, but with Isolde in hand there seems little reason to field her. |
| Reason | Lopera pairs very well with Anjo Nala. |
| Tip | Do not have Anjo Nala bind Lopera: Anjo Nala needs a bound ally who plays many cards, and Lopera plays few. |
| Reason | Her low card needs leave most of the team's actions to Anjo Nala and her bound ally. |
| Reason | Anjo Nala teams lean to two damage dealers and want a support who buffs the whole team; she gives Critical Rate and Critical DMG and raises the matching Might by position. |
| Reason | When Anjo Nala binds a Spirit, Intellect, Star or Mineral arcanist other than Windsong in a two-damage-dealer team, the healer is mostly Tooth Fairy rather than Vila; her Critical Rate and Critical DMG make up for Tooth Fairy's weaker single-target buffs, and her Insight 1 heal for Tooth Fairy's lack of quick single-target healing. |
| Reason | In a team of three she comes mainly as a support who also heals, and can fill the healer slot for a while. |

### Lucy team of three

|  | 春风满马 |
| --- | --- |
| Members | [Lucy](/arcanists/lucy/) + [Argus](/arcanists/argus/) or [Anjo Nala](/arcanists/anjo-nala/) + [Lopera](/arcanists/lopera/) |
| Note | Lucy is the main damage dealer, Argus adds the DMG Bonus the team lacks, and Lopera buffs and heals. |
| Reason | Lucy is likely the main damage dealer that suits her best: pure incantation damage, high Critical Rate and a Bullet of her own all match her kit. |
| Reason | Her fast Moxie cycle also speeds up Lucy's Dynamo gain. |
| Tip | For short fights, Anjo Nala or another main damage dealer may fit better than Argus. |

### Lucy team of four

|  | 春风满马 |
| --- | --- |
| Members | [Kakania](/arcanists/kakania/) + [Lucy](/arcanists/lucy/) + [Mercuria](/arcanists/mercuria/) or [Argus](/arcanists/argus/) + [Lopera](/arcanists/lopera/) |
| Note | Kakania shares the survival load with Lopera, Lucy deals the damage, Mercuria buffs, and Lopera buffs and heals. |
| Reason | Swapping Argus for Mercuria may be the better choice: Mercuria gives Critical Rate and Critical DMG that suit her kit, and Incantation Might for Lucy. |

### 37 team of three

|  | 春风满马 |
| --- | --- |
| Members | [Anjo Nala](/arcanists/anjo-nala/) + [37](/arcanists/37/) + [Lopera](/arcanists/lopera/) |
| Note | Anjo Nala binds 37, 37 deals the damage, and Lopera buffs, heals and helps 37 gain Eureka. |
| Reason | Once Anjo Nala binds 37, every card 37 plays triggers a follow-up from Anjo Nala's Insight 3, so one action earns 37 2 Eureka, and Lopera's channel follow-ups earn her Eureka too. |
| Reason | Her Critical Rate and Critical DMG are the damage buff this team lacks, and one of the few things that affect the “真伤” damage of 37. |

### 37 team of four

|  | 春风满马 |
| --- | --- |
| Members | [Kakania](/arcanists/kakania/) or [Tooth Fairy](/arcanists/tooth-fairy/) or [Vila](/arcanists/vila/) + [Anjo Nala](/arcanists/anjo-nala/) + [37](/arcanists/37/) + [Lopera](/arcanists/lopera/) |
| Note | Kakania keeps 37 alive and raises ATK, Anjo Nala binds 37, 37 deals the damage, and Lopera buffs and heals. |
| Tip | In a team of four, bring Kakania: Anjo Nala's Ultimate takes a lot of 37's HP, more than Lopera alone can cover. |
| Tip | 37 is the usual target of Kakania's ATK buff; Anjo Nala can have one too when the turn allows. |
| Tip | Without Kakania, Tooth Fairy or Vila also works. |

### Jiu Niangzi team of three

|  | 春风满马 |
| --- | --- |
| Members | [Jiu Niangzi](/arcanists/jiu-niangzi/) + [Anjo Nala](/arcanists/anjo-nala/) + [Lopera](/arcanists/lopera/) |
| Note | Jiu Niangzi deals single-target damage, Anjo Nala clears minor enemies with frequent AoE follow-ups, and Lopera buffs and heals. |
| Reason | Jiu Niangzi has high Critical Rate and deals mostly incantation damage, and Lopera alone brings her one channel, one stat buff and three Bullets, which help her build Liquor. |
| Reason | Minor enemies fall quickly to the frequent AoE follow-ups of Anjo Nala, so no follow-up is wasted on them, which suits Jiu Niangzi as a single-target specialist. |

### Jiu Niangzi team of four

|  | 春风满马 |
| --- | --- |
| Members | [Jiu Niangzi](/arcanists/jiu-niangzi/) + [Anjo Nala](/arcanists/anjo-nala/) + [Lopera](/arcanists/lopera/) + [Tooth Fairy](/arcanists/tooth-fairy/) |
| Note | The Jiu Niangzi team of three with Tooth Fairy as healer. |
| Tip | The fourth slot goes to Tooth Fairy, who takes survival pressure off the team and whose Critical Rate and Critical DMG buffs mesh with Lopera. |
| Tip | Without Tooth Fairy, another healer will do. |

### Spathodea team of three

|  | 春风满马 |
| --- | --- |
| Members | [Isolde](/arcanists/isolde/) + [Lopera](/arcanists/lopera/) + [Spathodea](/arcanists/spathodea/) |
| Note | Isolde supports the Burn, Lopera buffs and heals, and Spathodea deals the damage. |
| Reason | A Spathodea team is not her best choice, yet she is far from useless there. |
| Reason | She solves Spathodea's Critical Rate balancing: with the overflow conversion as a safety net, Spathodea can simply stack Critical Rate. |

### Spathodea team of four

|  | 春风满马 |
| --- | --- |
| Members | [Kakania](/arcanists/kakania/) or [Tooth Fairy](/arcanists/tooth-fairy/) + [Spathodea](/arcanists/spathodea/) + [Isolde](/arcanists/isolde/) + [Lopera](/arcanists/lopera/) |
| Note | The Spathodea team of three with Kakania added for survival. |
| Tip | For the survival slot, Tooth Fairy and Kakania both work, with Kakania preferred. |

### Mr. Duncan team of three

|  | 春风满马 |
| --- | --- |
| Members | [Mr. Duncan](/arcanists/mr-duncan/) + [Lopera](/arcanists/lopera/) + [Mercuria](/arcanists/mercuria/) |
| Note | Mr. Duncan supplies Bullets and damage, Lopera keeps the Bullets and buffs, and Mercuria adds DMG Bonus, Critical Rate and Critical DMG. |
| Reason | This is a team for players set on Bullets, and its strength is only middling. |
| Reason | Mr. Duncan falls short in numbers but his kit works with hers: her Array keeps his Bullets, and his Bullets let the team get more of the overflow conversion. |
| Reason | Mercuria takes the third slot to lift the team's DMG Bonus along with both crit stats. |

### Mr. Duncan team of four

|  | 春风满马 |
| --- | --- |
| Members | [Mr. Duncan](/arcanists/mr-duncan/) + [Mercuria](/arcanists/mercuria/) + [Lopera](/arcanists/lopera/) + [Tooth Fairy](/arcanists/tooth-fairy/) |
| Note | The Mr. Duncan team of three with Tooth Fairy as the fourth member. |
| Reason | The team needs a lot of Critical Rate: Mr. Duncan needs crits to load Bullets and gain Moxie, and with several Bullet types more Critical Rate means more overflow and more Critical DMG for Lopera and Mercuria. |

### Windsong team of three

|  | 春风满马 |
| --- | --- |
| Members | [Windsong](/arcanists/windsong/) + [Lopera](/arcanists/lopera/) + [Vila](/arcanists/vila/) |
| Note | Windsong deals the damage, Lopera supports her, and Vila heals and adds Critical Rate. |
| Reason | Her Array's overflow conversion stacks with the similar effect of Windsong's first incantation, though this may be a bug that could end as no stacking with only the highest value counting; she also gives Windsong Incantation Bullets, so she makes a good support here. |
| Reason | As long as the two conversions stack, extra Critical Rate pays off for Windsong, and Vila, who adds still more of it, is enough as healer. |
| Reason | The team has no source of DMG Bonus, a gap that a team of three can live with. |

### Windsong team of four

|  | 春风满马 |
| --- | --- |
| Members | [Kakania](/arcanists/kakania/) or [Vila](/arcanists/vila/) + [Windsong](/arcanists/windsong/) + [Lopera](/arcanists/lopera/) + [Mercuria](/arcanists/mercuria/) or [Argus](/arcanists/argus/) |
| Note | Kakania heals, Windsong deals the damage, Lopera supports, and Mercuria adds Critical Rate, DMG Bonus and Incantation buffs. |
| Tip | In a team of four, add Mercuria for team Critical Rate, DMG Bonus and occasional Incantation buffs; without her, Argus or another DMG Bonus support. |
| Tip | The healer depends on Mercuria: with her supplying Critical Rate, take Kakania; without her, Vila. |
| Reason | Worth a try, but its ceiling sits below the strongest Windsong line-up. |

## Card play

|  | [春风满马](https://www.bilibili.com/video/BV1ER2TYGEP3/) |
| --- | --- |
| Tip | Cast her first incantation after her Ultimate: Double Backups needs Flaming Bullets that Winning Chips also needs for follow-ups, and under the Array the Bullets she gives last 3 rounds and let allies use the overflow conversion. |
| Reason | In testing, while the Array lasts she gives Bullets to every ally even with a single Flaming Bullet left. |
| Tip | Even with no Beast, Spirit or Intellect teammate, open with her second incantation, then her first, and let the follow-up supply the last point of Moxie: she can cast her Ultimate in round 2. |
| Tip | From then on each cycle needs only one incantation after the Ultimate; follow-ups triggering Insight 1 supply the rest of the Moxie. |
