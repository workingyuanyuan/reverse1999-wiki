---
title: "Evelyn guide"
description: "The strength and play of Evelyn were evaluated by 6 creators in version 4.1."
aliases:
  - "伊芙琳攻略"
  - "エヴリン攻略"
  - "에블린 공략"
appliesTo: "Version 4.1, CN server; 6 guides by 春风满马, 叫我棉被, 问就是操作解决, 雪霁霁_, 暴雨科算日记, 元气少年老约翰 (Bilibili and YouTube, published 2026-11-26; read 2026-12-02, 2026-12-23, 2026-12-24, 2026-12-26, 2026-12-29)"
lastVerified: 2026-12-29
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未来1999】我闪转腾挪，你转瞬即死！伊芙琳0塑造评测 | 技能讲解 配队实战 心相共鸣 玩法要点 (Bilibili, 春风满马, 2026-11-26)"
    url: https://www.bilibili.com/video/BV1bjySzDEXC/
  - title: "【1999】伊芙琳攻略 位移体系全新主C 何移位组合再升级？！技能机制/心相共鸣/配队养成 (Bilibili, 叫我棉被, 2026-11-26)"
    url: https://www.bilibili.com/video/BV1RxyUzREyk/
  - title: "【重返未来1999】伊芙琳角色测评 (Bilibili, 问就是操作解决, 2026-11-26)"
    url: https://www.bilibili.com/video/BV1Nny1zaE8s/
  - title: "【1999】伊芙琳测评 | 她值得抽吗？一个视频教你玩懂位移队 (Bilibili, 雪霁霁_, 2026-11-26)"
    url: https://www.bilibili.com/video/BV1m8yyziEoK/
  - title: "【伊芙琳测评】高倍率位移输出！0塑数值优异！配队/塑造提升/共鸣/心相/手法 (Bilibili, 暴雨科算日记, 2026-11-26)"
    url: https://www.bilibili.com/video/BV1B7yUzcE6W/
  - title: "【1999】伊芙琳評測：值得抽嗎？位移強嗎？帶百夫長和鬃毛嗎 (YouTube, 元气少年老约翰, 2026-11-26)"
    url: https://www.youtube.com/watch?v=fSD1pko0frY
  - title: "【1999】伊芙琳评测：值得抽吗？位移强吗？必须带百夫长和鬃毛吗？ (Bilibili, 元气少年老约翰, 2026-11-26)"
    url: https://www.bilibili.com/video/BV1fvymzfEoh/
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

|  | [春风满马](https://www.bilibili.com/video/BV1bjySzDEXC/) |
| --- | --- |
| Reason | She is a mechanic-heavy arcanist who takes a lot of thought to play well. |
| Tip | With very high stats, she is the main damage dealer of the Shift team. |
| Reason | She makes the Shift team clearly better to play, though it takes more thought; planned well, her chained first incantations and Ultimate repay the effort with both fun and strength. |

|  | [叫我棉被](https://www.bilibili.com/video/BV1RxyUzREyk/) |
| --- | --- |
| Tip | She is a high-quality burst damage dealer of the Shift team, who keeps moving and swapping places with teammates to collect the resources her burst needs. |
| Tip | She fills the damage slot the Shift team lacked. |

|  | [问就是操作解决](https://www.bilibili.com/video/BV1Nny1zaE8s/) |
| --- | --- |
| Tip | Her strength rests on having two teammates of her team, Shamane and Centurion, both with their second Epiphany; with them the creator puts her at the upper end of T1, and without them both her damage and how often her kit triggers drop sharply. |
| Tip | On Auto Combat the team reaches only about 50% to 60% of manual play, by the creator's rough figure, as auto results vary a lot. |

|  | [雪霁霁_](https://www.bilibili.com/video/BV1m8yyziEoK/) |
| --- | --- |
| Reason | The creator finds the team great fun: attention shifts from Moxie and incantation cycles to where each arcanist's Nexus Points are. |
| Reason | The team depends somewhat on luck: Nexus Points that appear close by are collected sooner and charge the arcanists faster. |
| Tip | In version 4.1 the creator finds the Shift team still short of many teammates, and expects more of it once all four members are Shift arcanists with a dedicated support among them. |

|  | [暴雨科算日记](https://www.bilibili.com/video/BV1B7yUzcE6W/) |
| --- | --- |
| Reason | With every member at Portrait 0, the Shift team is first by the creator's composite score for 10 rounds of manual play against a single target, which assumes Afflatus advantage for the main damage dealer, fully amplified Psychubes and Resonance 10 with a Pattern. Its damage varies a lot, and the list takes one of the better runs. |
| Reason | In 暴雨科算日记’s 15-round single-target Auto Combat ranking, the team placed fourth and had the most variable damage. Each team ran five times without Afflatus advantage, at Portrait 0 with fully amplified Psychubes and Resonance 10 with a Pattern. |

|  | [元气少年老约翰](https://www.youtube.com/watch?v=fSD1pko0frY) |
| --- | --- |
| Tip | The creator puts the Shift team in the middle of T0: Lingering Glow and Lucy's Dynamo team are ahead of it, the Conduit team of The Twins and the follow-up attack teams of Liang Yue and Windsong behind. |
| Tip | Auto Combat is not recommended: the team asks for a lot of on-the-spot decisions that it handles poorly, and its strength drops sharply. For Auto Combat the creator prefers 洞知 and Conduit teams. |

## Incantations and Insight

|  | [春风满马](https://www.bilibili.com/video/BV1bjySzDEXC/) |
| --- | --- |
| Reason | Unlike those of Shift Centurion and Shift Shamane, her Nexus Points are not simply a variant of Moxie for casting her Ultimate: each one gives her a 怪味糖球 incantation. |
| Tip | 怪味糖球 incantations take no AP and do not count toward the hand limit, so she can hoard them and then play them all in one turn. |
| Reason | Played in bulk, her first incantation deals huge damage: every card gains 500% for each cast that turn, itself included (up to 8), so the first is already at 700%; eight in one turn total 19,600%, and each attack can spend 2 推演 for 80% more Incantation Might. |
| Tip | The per-cast bonus is not tied to the 怪味糖球 rewrite, and those cards take no AP, so add a normal first incantation at the end: at 4,200% it lifts the total to 23,800%. |
| Tip | Dumping first incantations also casts her Ultimate: play at least 5 怪味糖球 incantations in one turn and it fires by itself at the end of that turn. |
| Reason | Her Ultimate has a far lower multiplier than the pile of first incantations, but its self-buffs are better and broader, so it still makes up about 40% of her damage and cannot be left out. |
| Reason | In the Shift team an arcanist one tile from a Nexus Point with no movement card wastes a turn; the free team rearrangement (思绪重整) after her Ultimate fixes exactly that, so it comes at just the right time. |
| Reason | Her second incantation serves mostly as a movement card and a way to top up 推演. |
| Reason | Most of her 推演 comes from her Insight, which gives 1 stack each time your side gains a Nexus Point and usually covers about 85% to 100% of her supply. |

|  | [叫我棉被](https://www.bilibili.com/video/BV1RxyUzREyk/) |
| --- | --- |
| Reason | The rearrangement after her Ultimate hands her one more special first incantation if it collects a Nexus Point, so 4 Nexus Points are then enough for the next Ultimate. |
| Reason | Her cap is 6 Nexus Points, and 8 with the passive of Shift Shamane (Insight 3, second Epiphany level 3) when she stands in slot 1; with a full stock she can play up to 9 rewritten cards in one round. |
| Reason | Her Ultimate is an AoE burst whose multiplier also grows with the first incantations played that round, and from 6 of them on it gains DMG Bonus and Critical DMG too, so the kit rewards hoarding first incantations for one round. |

|  | [雪霁霁_](https://www.bilibili.com/video/BV1m8yyziEoK/) |
| --- | --- |
| Reason | To the creator she handles somewhat like The Twins, while her mechanics resemble Recoleta. |

|  | [暴雨科算日记](https://www.bilibili.com/video/BV1B7yUzcE6W/) |
| --- | --- |
| Reason | About 60% of her damage comes from incantations and 40% from her Ultimate. With Euphoria J warmed up, the combined damage of Evelyn, Shamane and Centurion is 50.8% Ultimates and 49.2% incantations. |

## Portrait

| Item | Gain ([春风满马](https://www.bilibili.com/video/BV1bjySzDEXC/)) | Conditions |
| --- | --- | --- |
| Portrait 1 | recommended, alongside Portrait 0 | — |
| Portrait 5 | recommended, alongside Portrait 0 | — |

|  | 春风满马 |
| --- | --- |
| Tip | Portrait 0 is already her complete form. |

| Item | Gain ([叫我棉被](https://www.bilibili.com/video/BV1RxyUzREyk/)) | Conditions |
| --- | --- | --- |
| Portrait 1 | about 38% | on the creator's chart |
| Portrait 2 | about 10% | on the creator's chart |
| Portrait 3 | about 6% | on the creator's chart |
| Portrait 4 | about 5% | on the creator's chart |
| Portrait 5 | about 31% | on the creator's chart |

|  | 叫我棉被 |
| --- | --- |
| Tip | The Portraits the creator counts for her strength are 1, 2 and 5, in that order. |

|  | [问就是操作解决](https://www.bilibili.com/video/BV1Nny1zaE8s/) |
| --- | --- |
| Reason | At Portrait 0 the team already has a very high ceiling, provided both of those teammates are there with their second Epiphany. |
| Tip | The creator rates Portraits 1, 2 and 5 highest; Portrait 1 helps her get started faster. |

|  | [雪霁霁_](https://www.bilibili.com/video/BV1m8yyziEoK/) |
| --- | --- |
| Tip | Portrait 1 smooths her cycle and Portrait 2 adds damage; Portrait 1 makes the larger difference in version 4.1, while her team still lacks teammates. |

| Item | Gain ([暴雨科算日记](https://www.bilibili.com/video/BV1B7yUzcE6W/)) | Conditions |
| --- | --- | --- |
| Portrait 1 | First incantation enhanced | — |
| Portrait 2 | Ultimate enhanced | — |
| Portrait 3 | First incantation enhanced | — |
| Portrait 4 | Ultimate enhanced | — |
| Portrait 5 | First incantation enhanced | — |

|  | 暴雨科算日记 |
| --- | --- |
| Reason | Her key Portraits are 1 and 5: both greatly raise her first incantation and add one more rank 3 copy of it after her Ultimate, and Portrait 1 also speeds up her start. |
| Reason | The higher the Portraits, the less the pure Shift team stands out: only hers add much, while those of Centurion, Shamane and the survival slot add almost nothing. At Portrait 5 the creator would pair her with Lorentz Butterfly at Portrait 5. |

|  | [元气少年老约翰](https://www.youtube.com/watch?v=fSD1pko0frY) |
| --- | --- |
| Tip | The creator sees no need to raise her Portraits. For those who want to, 1 and 5 come first, then 2. |
| Reason | Portraits 1 and 5 do much the same: each raises her first incantation and adds to the rewritten rank 3 cards from her Ultimate. Portrait 2 strengthens the Ultimate, which is about 40% of her damage against 60% for the first incantation (rewritten cards included), so it comes after them. |

## Psychubes

|  | [春风满马](https://www.bilibili.com/video/BV1bjySzDEXC/) |
| --- | --- |
| Tip | Her best Psychube is An Edible Puzzle, her exclusive one. |
| Reason | Fully amplified, An Edible Puzzle gives her high ATK, 24% Critical DMG and, once she has been moved 3 times, 24% DMG Bonus, at almost no cost. |
| Tip | Without the resources to get and raise An Edible Puzzle, use Never-Ending Q&A, Spinning Yarns or Across the Acheron as a stand-in. |

|  | [叫我棉被](https://www.bilibili.com/video/BV1RxyUzREyk/) |
| --- | --- |
| Reason | From the creator's expected-damage calculation for every 6-star damage Psychube, An Edible Puzzle from version 4.1's event shop is in theory the best: both its Critical DMG for Beast arcanists and its DMG Bonus after a shift suit her. |
| Tip | Amplifying An Edible Puzzle pays little: from no amplification to full it adds about 5% damage. |

|  | [问就是操作解决](https://www.bilibili.com/video/BV1Nny1zaE8s/) |
| --- | --- |
| Tip | Her own Psychube, An Edible Puzzle, is enough; without it, Across the Acheron or Never-Ending Q&A can fill in for the time being. |

|  | [雪霁霁_](https://www.bilibili.com/video/BV1m8yyziEoK/) |
| --- | --- |
| Tip | The creator gives her her own Psychube, An Edible Puzzle, from the shop: Critical DMG for a Beast wearer like her, and DMG Bonus after she has been moved. For players of the Shift team the creator finds it worth amplifying. |

|  | [暴雨科算日记](https://www.bilibili.com/video/BV1B7yUzcE6W/) |
| --- | --- |
| Tip | An Edible Puzzle is the first choice, and the creator rather recommends amplifying it, for 7%; Never-Ending Q&A can fill in. |

|  | [元气少年老约翰](https://www.youtube.com/watch?v=fSD1pko0frY) |
| --- | --- |
| Tip | The creator recommends only her own Psychube, An Edible Puzzle; without it, Never-Ending Q&A or Across the Acheron can fill in. Amplifying it is not really advised, as few others can use it, though anyone who plays Shift has to raise it. |

## Resonance

|  | [春风满马](https://www.bilibili.com/video/BV1bjySzDEXC/) |
| --- | --- |
| Tip | Her Resonance is simple: stack mainly Critical Rate, Critical DMG and ATK, with one layout for levels 10 to 12 and one for 13 to 15. |
| Tip | For the Resonance Pattern take Aspirational, which raises Critical DMG, since her Critical DMG is comparatively thin. |

|  | [叫我棉被](https://www.bilibili.com/video/BV1RxyUzREyk/) |
| --- | --- |
| Tip | The creator first stacks the three blocks that raise Critical Rate and Critical DMG, then fills in more crit and ATK blocks. |
| Reason | For the Resonance Pattern the creator recommends Aspirational, the strongest offensive choice, which strengthens her incantations and her Ultimate alike; its weak side is survival. |

|  | [问就是操作解决](https://www.bilibili.com/video/BV1Nny1zaE8s/) |
| --- | --- |
| Tip | The creator recommends Aspirational as the Resonance Pattern. |

|  | [雪霁霁_](https://www.bilibili.com/video/BV1m8yyziEoK/) |
| --- | --- |
| Reason | The creator recommends Resonance level 10 or higher with the Pattern Aspirational: at level 4 of his second Epiphany Shamane, a fixture of the team, gives everyone 沃土 for 3 rounds before his Ultimate, and 沃土 turns excess Critical Rate into Critical DMG. |

|  | [暴雨科算日记](https://www.bilibili.com/video/BV1B7yUzcE6W/) |
| --- | --- |
| Tip | The creator recommends Aspirational as the Resonance Pattern. |

|  | [元气少年老约翰](https://www.youtube.com/watch?v=fSD1pko0frY) |
| --- | --- |
| Tip | Stack mainly Critical Rate and Critical DMG. She needs at least 42.5% Critical Rate from Resonance to reach 100%, and level 10 without a Pattern gives only 41%, so raise the level or turn on a Pattern; the creator recommends Aspirational. |

## Teams

|  | [春风满马](https://www.bilibili.com/video/BV1bjySzDEXC/) |
| --- | --- |
| Reason | At Portrait 0 she does not really work outside the Shift team: her 怪味糖球 incantations come far fewer and slower there, because without Shift teammates she reaches Nexus Points much less well and the base Nexus Point output is weak. |

### Shift team

|  | 春风满马 |
| --- | --- |
| Members | Evelyn + [Centurion](/arcanists/centurion/) + [Shamane](/arcanists/shamane/) + [J](/arcanists/j/) or [Perchta](/arcanists/perchta/) or [Kiperina](/arcanists/kiperina/) |
| Note | At Portrait 0 this is her best team: Shift Centurion and Shift Shamane supply Nexus Points and movement, and J with Euphoria or another survival arcanist that needs few card plays keeps it alive. |
| Reason | From level 4 of her second Epiphany, Shift Centurion gives 3 stacks of 鸿运 with each 6-point Ultimate, and they all end up as Nexus Points for the Shift arcanists, making her the strongest Nexus Point producer in the team. |
| Reason | Shift Shamane adds strong DMG buffs. From level 3 of his second Epiphany he also raises her Nexus Point cap in slot 1, so she can hold more cards, and his Ultimate gives the vital step back that sweeps up Nexus Points on the ground. |
| Reason | Without Shift Centurion and Shift Shamane, the Shift team falls apart. |
| Tip | For the survival slot, take a general-purpose survival arcanist that uses few card plays, such as J with Euphoria, Perchta or Kiperina. |
| Tip | Bring the reshuffle option of the Tuning: one arcanist's step forward is another's step back, so teammates' cards matter, and the reshuffle keeps them coming steadily. |
| Tip | The full Shift team runs about a 2-turn cycle; when Shift Shamane is about to cast his Ultimate, get Evelyn to slot 1 where possible so she can step back over the Nexus Points on the ground. |
| Tip | Next, let Shift Centurion pick up her Nexus Points: her 6-point Ultimate yields many Nexus Points, and the payoff is not bad either. |
| Reason | The cycle is only roughly 2 turns, since movement is limited and not every Nexus Point can be picked up within 2 turns. |
| Tip | The order of the same cards decides who ends up where: her second incantation before or after the first incantation of Shift Shamane moves a different one of them 2 slots. |
| Reason | With the reshuffle Tuning each arcanist steadily gets one forward and one backward card, so being pushed by a teammate is a very common way to move. |
| Tip | To move her forward, if the arcanist in front of her is a Shift teammate, have that teammate play a backward card to push her up; if it is one that does not move, such as J with Euphoria, she uses her own forward card. |
| Reason | If she walks forward herself when a Shift teammate could have pushed her, that teammate's movement goes to waste, and she uses up her own movement card early and gets stuck. |
| Reason | In the example line-up Shift Centurion, J with Euphoria, Shift Shamane, Evelyn in slots 1 to 4, playing this way takes her from slot 4 to slot 1 in three actions, each move bringing her closer and none wasted. |
| Reason | The Soft Rain of Yesterday fits because card plays in the Shift team are in effect shared among the Shift arcanists, and Shift Centurion and Shift Shamane are both Beast with frequent Ultimates, so either can carry it. |
| Reason | The Fluttering Moment fits because her rewritten cards trigger its Rewrite bonus, for 12% DMG Bonus. |
| Reason | The Fluttering Moment goes to Shift Shamane because his Critical Rate at Portrait 0 is worryingly low. |
| Tip | If Shift Shamane is Portrait 2 or above, give The Fluttering Moment to Shift Centurion and The Soft Rain of Yesterday to Shift Shamane, since a spare card play usually goes to his first incantation. |
| Reason | Mental Cage goes to J with Euphoria because her all-out 怪味糖球 turn makes a very long run of cards, so her later, harder-hitting first incantations get its full 18% DMG Bonus. |

| Arcanist | Psychube (春风满马) | Note |
| --- | --- | --- |
| Evelyn | — | An Edible Puzzle, her exclusive Psychube |
| Centurion | The Soft Rain of Yesterday | Shift Centurion; The Fluttering Moment once Shift Shamane is Portrait 2 or above |
| Shamane | The Fluttering Moment | Shift Shamane; The Soft Rain of Yesterday at his Portrait 2 or above |
| J | Mental Cage | J with Euphoria |

### Shift team

|  | [叫我棉被](https://www.bilibili.com/video/BV1RxyUzREyk/) |
| --- | --- |
| Members | Evelyn + [Centurion](/arcanists/centurion/) + [Shamane](/arcanists/shamane/) + [J](/arcanists/j/) or [Narcissus](/arcanists/narcissus/) or [Perchta](/arcanists/perchta/) |
| Note | Centurion and Shamane with their second Epiphany, J with Euphoria. |
| Tip | With Euphoria, J gives large shields and some support, while Centurion and Shamane with their second Epiphany give strong support and extra Nexus Points; she, the main damage dealer, deals a very high burst every 3 rounds. |
| Tip | The creator puts her in slot 1, so that the opening buff of Shamane (Insight 3, second Epiphany level 3) raises her Nexus Point cap by 2 and with it the damage of her burst round. |
| Tip | In ordinary fights the survival slot can also go to Narcissus or Perchta, who need few card plays and still give decent support. |

| Arcanist | Psychube (叫我棉被) | Note |
| --- | --- | --- |
| Evelyn | — | An Edible Puzzle, from the event shop |
| Centurion | The Soft Rain of Yesterday or Mental Cage or Parting's Quiet Lament | First choice: The Soft Rain of Yesterday. |
| Shamane | The Fluttering Moment or Mental Cage or Parting's Quiet Lament | First choice: The Fluttering Moment. |
| J | Mental Cage or To Choose Against Fate or Family Mentor | First choice: Mental Cage. |
| Narcissus | Tides Held Within | — |
| Perchta | The Coffin of Purity or Aurora After Winter | First choice: The Coffin of Purity. |

### Shift team

|  | [问就是操作解决](https://www.bilibili.com/video/BV1Nny1zaE8s/) |
| --- | --- |
| Members | Evelyn + [Centurion](/arcanists/centurion/) + [Shamane](/arcanists/shamane/) + [J](/arcanists/j/) |
| Note | For survival the creator recommends an arcanist who takes no card plays, and uses J; Centurion and Shamane have their second Epiphany. |
| Tip | On Centurion's Ultimate, the creator replies: at 6 Nexus Points for the opening one, and earlier later on, when the points come back fast enough to overflow. |

| Arcanist | Psychube (问就是操作解决) | Note |
| --- | --- | --- |
| Evelyn | — | An Edible Puzzle, her own Psychube |
| Centurion | Parting's Quiet Lament or Across the Acheron or Never-Ending Q&A | Parting's Quiet Lament as a support; Across the Acheron or Never-Ending Q&A for her own damage. |
| Shamane | Across the Acheron or The Soft Rain of Yesterday | Across the Acheron for his own damage, The Soft Rain of Yesterday otherwise. |

### Shift team

|  | [雪霁霁_](https://www.bilibili.com/video/BV1m8yyziEoK/) |
| --- | --- |
| Members | Evelyn + [Shamane](/arcanists/shamane/) + [Centurion](/arcanists/centurion/) or [Rhiannon](/arcanists/rhiannon/) + [J](/arcanists/j/) or [Marsha](/arcanists/marsha/) |
| Note | Shamane and Centurion with their second Epiphany. |
| Reason | The creator counts only Shamane as a dedicated support of the team; Centurion is a damage dealer given some Shift support, whose buffs and Nexus Points are needed but whom the creator expects to be a stopgap. |

### Shift team

|  | [暴雨科算日记](https://www.bilibili.com/video/BV1B7yUzcE6W/) |
| --- | --- |
| Members | Evelyn + [Centurion](/arcanists/centurion/) + [Shamane](/arcanists/shamane/) + [J](/arcanists/j/) or [Narcissus](/arcanists/narcissus/) or [Perchta](/arcanists/perchta/) |
| Note | Centurion and Shamane with their second Epiphany, J with Euphoria. |
| Tip | Evelyn must occupy slot 1. The first three slots go to her, Centurion and Shamane, with J last. |
| Reason | Team damage by survival pick, once set up: 39.15 million with J, 38.92 million with Narcissus kept at 60% Ultimate Might, 36.03 million with her at 30%, 33.51 million with Perchta. |

| Arcanist | Psychube (暴雨科算日记) | Note |
| --- | --- | --- |
| Evelyn | — | An Edible Puzzle |
| Centurion | The Soft Rain of Yesterday | — |
| Shamane | Mental Cage or The Fluttering Moment | Mental Cage when J has To Choose Against Fate; The Fluttering Moment when J has Mental Cage. The two sets are almost equal: use the one with the higher Amplification. |
| J | To Choose Against Fate or Mental Cage | — |

### Shift team

|  | [元气少年老约翰](https://www.youtube.com/watch?v=fSD1pko0frY) |
| --- | --- |
| Members | Evelyn + [Centurion](/arcanists/centurion/) + [Shamane](/arcanists/shamane/) + [J](/arcanists/j/) or [Perchta](/arcanists/perchta/) or [Enigma](/arcanists/enigma/) or [Marsha](/arcanists/marsha/) or [Kiperina](/arcanists/kiperina/) |
| Note | Centurion and Shamane with their second Epiphany, J with Euphoria. Any survival arcanist will do in the last slot. |
| Reason | The creator counts all three Shift arcanists as indispensable: Centurion supplies the Nexus Points, Evelyn deals most of the damage and Shamane raises it. So both of the others' second Epiphanies have to be unlocked. |
| Tip | Only with Evelyn at Portrait 5 does the creator consider dropping one Shift arcanist, for Lorentz Butterfly. |
| Tip | The survival slot takes Mental Cage. |

| Arcanist | Psychube (元气少年老约翰) | Note |
| --- | --- | --- |
| Evelyn | — | An Edible Puzzle |
| Centurion | The Soft Rain of Yesterday | — |
| Shamane | The Fluttering Moment | — |

## Card play

|  | [春风满马](https://www.bilibili.com/video/BV1bjySzDEXC/) |
| --- | --- |
| Tip | Use the rearrangement both to put arcanists where you need them now and to set up positions for the next one or two turns. |
| Tip | The rearrangement lifts everyone up and sets them down in new places, so Nexus Points on the tiles they pass during it are not picked up. |
| Tip | Collect first incantations while the team moves around for Nexus Points, keep them in hand through the rewrite, and once you have 8 or more, play them all for a burst when the situation suits. |
| Reason | Auto play is middling: its movement is poor and gathers Nexus Points far less efficiently than manual play, but it knows her payoffs and still builds up enough to deal damage. |
| Tip | If you are not yet used to the movement, let Nexus Points pile up and walk over to them slowly: they stay on the ground until picked up, and an arcanist entering a tile takes as many of its own as it can. |
| Tip | Keep the buffs up and keep storing her first incantations, and you get a strong burst. |

|  | [叫我棉被](https://www.bilibili.com/video/BV1RxyUzREyk/) |
| --- | --- |
| Tip | The creator hoards normal first incantations as well and plays 5 to 9 special ones with 1 or 2 normal ones in the same round, so that more of them get the full bonus of 4,000% (at Portrait 0). |
| Tip | Her second incantation once or twice every 3 rounds, together with the Nexus Points her Shift teammates pick up, is enough 推演 for her first incantations. |

|  | [问就是操作解决](https://www.bilibili.com/video/BV1Nny1zaE8s/) |
| --- | --- |
| Tip | Nexus Points appear in random places, so there is no fixed order of cards; the creator adapts to where they are. |
| Tip | Early on the creator holds her rewritten first incantations and moves the team with the other cards, each toward its own Nexus Points. |
| Tip | For Tuning the creator rates highest the option that generates a Precast Incantation. |
| Tip | Cards the creator plays often: her second incantation, for 推演, and the attack card of Shamane, so that he collects Nexus Points and casts his Ultimate more often. |
| Tip | For the most damage all rewritten cards can go in one round; the creator plays just the 5 her Ultimate needs and keeps the rest for the next cycle. |

|  | [雪霁霁_](https://www.bilibili.com/video/BV1m8yyziEoK/) |
| --- | --- |
| Tip | For full damage the creator aims for 8 first incantations in the same round before each Ultimate; with Nexus Points not plentiful, that is the goal in long fights, and at least 6 in short ones. |
| Tip | In the rearrangement at the start of the round after her Ultimate (思绪重整), the creator moves everyone to where most of their own Nexus Points lie. If that move collects a Nexus Point, she also gets one rank 3 rewritten card at Portrait 0, which helps the next cycle. |
| Tip | Accepting a viewer's correction, the creator adds that first incantations without the rewrite, played in the same round, count toward the full bonus of her Ultimate too; only casting it takes 5 rewritten ones. |
| Tip | In practice the creator thinks at most one such card would probably be added in a round. |

|  | [暴雨科算日记](https://www.bilibili.com/video/BV1B7yUzcE6W/) |
| --- | --- |
| Tip | With Centurion at Epiphany 2, level 4, 暴雨科算日记 recommends using her Ultimate often and waiting for 6 Nexus Points each time to give all allies 3 stacks of Hot Hand. |
| Reason | The Ultimate of Shamane gains nothing when no Nexus Points lie on the field, so cast that of Centurion first or wait until many are out; in round 1 he should hold his unless she can cast hers too. |
| Tip | When unsure what to play, use the single-target attack of Shamane, which gets his Ultimate up more often. |
| Tip | When you need the Mass Attack of Centurion, merging it to rank 2 first yields one more Nexus Point; do it only if enough will be left to pay for the reshuffle next round. |
| Tip | In the rearrangement after her Ultimate, send the others to where the most Nexus Points lie and place her further back. She is then moved up to slot 1 step by step and back again by the Ultimate of Shamane, so she crosses the points twice; placed in slot 1 at once, she crosses them only once and may miss some. |

|  | [元气少年老约翰](https://www.youtube.com/watch?v=fSD1pko0frY) |
| --- | --- |
| Tip | The creator follows no fixed rotation but a rule for bringing her from slot 4 to slot 1, applied slot by slot: a Shift arcanist right in front of her steps back and pushes her forward; behind any other ally she advances with her own card. |
| Tip | The creator starts her in slot 1 for the higher Nexus Point cap from Shamane, with the others anywhere, and brings her back to slot 1 before he casts his Ultimate, so that she gets its full step back. |
| Tip | The creator picks a Tuning with a reshuffle, to refresh the incantations of the three Shift arcanists. |
| Tip | The creator holds as many of her rewritten cards as possible and plays them together for a burst once there are 6 to 8. |
