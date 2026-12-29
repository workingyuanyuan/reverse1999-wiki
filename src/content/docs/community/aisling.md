---
title: "Aisling guide"
description: "The strength and play of Aisling were evaluated by 7 creators in version 4.2."
aliases:
  - "愛絲琳攻略"
  - "アシュリン攻略"
  - "애슐링 공략"
  - "爱丝琳攻略"
appliesTo: "Version 4.2, CN server; 8 guides by 雪霁霁_, 春风满马, 叫我棉被, 问就是操作解决, 麒麟Kt, 暴雨科算日记, 元气少年老约翰 (Bilibili and YouTube, published 2026-12-10 to 2026-12-11; read 2026-12-22, 2026-12-23, 2026-12-24, 2026-12-25, 2026-12-29)"
lastVerified: 2026-12-29
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【1999】薪血出牌大变样！分享最简单好懂的手法教学 爱丝琳实战全程循环教学+出牌机制讲解 (YouTube, 雪霁霁_, 2026-12-11)"
    url: https://www.youtube.com/watch?v=Woy87_0-JzU
  - title: "【1999】薪血出牌大变样！分享最简单好懂的手法教学 爱丝琳实战全程循环教学+出牌机制讲解 (Bilibili, 雪霁霁_, 2026-12-11)"
    url: https://www.bilibili.com/video/BV1EbCxzhEgS/
  - title: "【重返未來1999】薪血大補強！不能近戰的法師不是好老師  愛絲琳0塑造評測 | 技能講解 配隊實戰 心相共鳴 玩法要點 (YouTube, 春风满马, 2026-12-12)"
    url: https://www.youtube.com/watch?v=c6mQ_AmqBNA
  - title: "【重返未来1999】薪血大补强！不能近战的法师不是好老师  爱丝琳0塑造评测 | 技能讲解 配队实战 心相共鸣 玩法要点 (Bilibili, 春风满马, 2026-12-10)"
    url: https://www.bilibili.com/video/BV1KXC5zjE9M/
  - title: "【1999】爱丝琳攻略 薪血体系强力新拐 诺谛卡输出再创新高 技能机制/心相共鸣/配队养成 (Bilibili, 叫我棉被, 2026-12-10)"
    url: https://www.bilibili.com/video/BV188C7zZEDL/
  - title: "【1999】挽狂澜于既倒 爱丝琳救了薪血！薪血超强售后爱丝琳 角色测评 (Bilibili, 雪霁霁_, 2026-12-10)"
    url: https://www.bilibili.com/video/BV1pyCLz6Eg1/
  - title: "【重返未来1999】爱丝琳角色测评解析 (Bilibili, 问就是操作解决, 2026-12-10)"
    url: https://www.bilibili.com/video/BV1wyCLz6EyV/
  - title: "【1999角色解析】爱丝琳+狂想野树莓薪血队测评 I 配队/出牌轴/共鸣心相/技能详解/实战解析 (Bilibili, 麒麟Kt, 2026-12-10)"
    url: https://www.bilibili.com/video/BV1CwC6zLEQD/
  - title: "【爱丝琳测评】大补强！薪血重回王座！到底踢谁？1塑不重要？配队/塑造/心相/共鸣 (Bilibili, 暴雨科算日记, 2026-12-10)"
    url: https://www.bilibili.com/video/BV1djC7zqEoV/
  - title: "【1999】爱丝琳评测：助力薪血重回T0！0塑够用吗？泛用性高吗？ (Bilibili, 元气少年老约翰, 2026-12-10)"
    url: https://www.bilibili.com/video/BV17GCLzaEAG/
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

|  | [雪霁霁_](https://www.youtube.com/watch?v=Woy87_0-JzU) |
| --- | --- |
| Tip | The creator finds the new Bloodtithe team harder to play than the old one but with a much higher ceiling, and not very good on Auto Combat. |

|  | [春风满马](https://www.youtube.com/watch?v=c6mQ_AmqBNA) |
| --- | --- |
| Tip | She joins the Bloodtithe team as a support and has what it takes to bring that team back to the top. |
| Reason | With a whole team's HP above 120,000, her fully powered Ultimate buff adds more than 4,800 ATK to HP-based attacks, close to a 50% gain even for Nautika. |
| Reason | Her place is in Nautika's team, whose Ultimate damage her extra ATK alone raises to 1.4 or even 1.5 times; with her other gains she is the core support of the Bloodtithe team in version 4.2. |

|  | [叫我棉被](https://www.bilibili.com/video/BV188C7zZEDL/) |
| --- | --- |
| Reason | She is a strong support of the Bloodtithe team, added in version 4.2: she raises her own and the whole team's HP, which speeds up Bloodtithe gain, and her Ultimate gives allies Ultimate Might, Incantation Might and Critical Rate. |

|  | [雪霁霁_](https://www.bilibili.com/video/BV1pyCLz6Eg1/) |
| --- | --- |
| Reason | At Portrait 0 her kit is already complete, and her buffs and her weakening of enemies are fully sufficient. |
| Tip | She is a support made for the Bloodtithe team; outside that team the creator recommends skipping her, since general supports are plentiful in version 4.2. |

|  | [问就是操作解决](https://www.bilibili.com/video/BV1wyCLz6EyV/) |
| --- | --- |
| Tip | She is a support for the Bloodtithe team who restores some Bloodtithe herself, buffs very strongly, and also gains a lot from her Portraits. |
| Reason | The creator recommends playing her by hand and finds her a poor fit for Auto Combat, because her buffs depend on particular actions by both sides and so on how the fight goes. |

|  | [麒麟Kt](https://www.bilibili.com/video/BV1CwC6zLEQD/) |
| --- | --- |
| Reason | The ATK her Ultimate adds raises Nautika's Ultimate by about 50% and Mouth of the Mother by about 80%. |
| Tip | After the reinforcement of version 4.2 (her arrival and Rubuska's Euphoria), a Bloodtithe team at Portrait 0 throughout is on about the same level as the Shift and Pursuit teams. |

|  | [暴雨科算日记](https://www.bilibili.com/video/BV1djC7zqEoV/) |
| --- | --- |
| Reason | With all of its members at Portrait 0, this team is first on the creator's list for 10 rounds of manual play against a single target. |
| Reason | On Auto Combat over 15 rounds the team at Portrait 0 goes from 58 points (35th) to 119 (14th) when she replaces Rhiannon and Rubuska has Euphoria. |
| Tip | The creator sees her as a worthwhile reinforcement for a Bloodtithe team, with or without Auto Combat. |

|  | [元气少年老约翰](https://www.bilibili.com/video/BV17GCLzaEAG/) |
| --- | --- |
| Reason | With her and Rubuska's Euphoria, the creator sees the Bloodtithe team's damage double and puts it back in T0; of the two, she contributes more. |
| Reason | Under low to medium pressure the creator rates the team level with Pursuit and Lingering Glow teams; under high pressure it pulls clearly ahead, because heavier hits bring in Bloodtithe faster and raise the damage of Nautika's Ultimate. |
| Reason | Without her the creator sees no need to play Bloodtithe in this version: its damage falls too far behind Pursuit, Lingering Glow and Conduit teams. |
| Tip | Bloodtithe is not among the creator's first picks for Auto Combat, which go to Pursuit and Conduit teams and to Paper Heron's Plant Inspiration team, due to be strengthened in the version after 4.2. A Bloodtithe team already used on Auto Combat does get stronger with her: with some luck, about two thirds of its manual strength. |

## Incantations and Insight

|  | [春风满马](https://www.youtube.com/watch?v=c6mQ_AmqBNA) |
| --- | --- |
| Reason | Her most important support tool is the buff of her Ultimate, which grows much stronger once she has gathered both kinds of material it consumes. |
| Reason | Gathering the material from allies' Ultimates is no trouble, since Semmelweis with Euphoria, Rubuska with Euphoria and above all Nautika cast Ultimates readily; the material from enemies depends on how often the enemy casts its Ultimate. |
| Reason | The Max HP that her second incantation gives herself and her allies matters a great deal to a Bloodtithe team, which runs on HP. |

|  | [雪霁霁_](https://www.bilibili.com/video/BV1pyCLz6Eg1/) |
| --- | --- |
| Reason | With her mark (共食) on an ally, that ally deals more damage, and their Ultimate gives her a stack that lets her own Ultimate add ATK from the whole team's Max HP, which is vital in a Bloodtithe team. |
| Reason | On an enemy, the mark lowers its DMG Taken Reduction, and the enemy's Ultimate also charges her and gives the stack that doubles what her own Ultimate raises. |
| Reason | She also has an edge in short fights such as Focused Flashback, because she starts the battle with one stack of each kind. |

|  | [问就是操作解决](https://www.bilibili.com/video/BV1wyCLz6EyV/) |
| --- | --- |
| Reason | The creator's example of how strong her buff is at Portrait 0: if the team's Max HP adds up to 150,000 when she casts her Ultimate, two stacks of 饱餐致意 doubled by 小零食 come to 4% of it, 6,000 more ATK for HP-based attacks. |
| Reason | At Insight 3 she enters battle with one 小零食. After that it comes from the Ultimate of an enemy carrying the mark, so getting more depends mainly on whether that enemy casts it. |

|  | [麒麟Kt](https://www.bilibili.com/video/BV1CwC6zLEQD/) |
| --- | --- |
| Reason | At Portrait 0 or 1 her mark (共食) gives an ally 30% DMG Bonus or takes 30% DMG Taken Reduction from an enemy, which the creator counts as an equivalent gain; damage alone would favor the enemy against one target and the main damage dealer against several, but the creator does not place it by that alone. |
| Reason | In the creator's example at Portrait 0, with the team's Max HP adding up to 130,000, two stacks of 饱餐致意 doubled by 小零食 turn 4% of it into 5,200 ATK for the HP-based attacks her Ultimate buffs. |

|  | [暴雨科算日记](https://www.bilibili.com/video/BV1djC7zqEoV/) |
| --- | --- |
| Reason | Her added ATK, close to 5,000, alone raises total damage by 66% in the creator's calculation. |
| Reason | With her in the team Critical Rate overflows by nearly 40%, which is wasted without a way to convert it. |

## Portrait

| Item | Gain ([春风满马](https://www.youtube.com/watch?v=c6mQ_AmqBNA)) | Conditions |
| --- | --- | --- |
| Portrait 1 | Portrait 0 is enough; one of the levels to add with resources to spare | — |
| Portrait 2 | Portrait 0 is enough; one of the levels to add with resources to spare | — |
| Portrait 5 | Portrait 0 is enough; one of the levels to add with resources to spare | — |

| Item | Gain ([叫我棉被](https://www.bilibili.com/video/BV188C7zZEDL/)) | Conditions |
| --- | --- | --- |
| Portrait 1 | about 18% | single target, on the creator's chart |
| Portrait 2 | about 10% | single target, on the creator's chart |
| Portrait 3 | a gain in fights where Afflatus Guard can be broken | single target, on the creator's chart |
| Portrait 4 | about 3% | single target, on the creator's chart |
| Portrait 5 | about 30% | single target, on the creator's chart |

|  | 叫我棉被 |
| --- | --- |
| Tip | To strengthen her further, the creator considers Portrait 1, then 2, then 5. |

|  | [雪霁霁_](https://www.bilibili.com/video/BV1pyCLz6Eg1/) |
| --- | --- |
| Reason | At Portrait 1 her extra actions last one more round, a small leap in any team, but a Bloodtithe team needs it less, since actions are not so scarce there. |
| Tip | No Portrait level is a must; for a low Portrait the creator recommends 2. |
| Reason | At full Portrait two marks can be out at once. The creator expects Sentinel to receive Euphoria, and foresees marking her and Nautika together: in the long run a very large gain for Aisling's own damage, her cycle and the team's total damage. |

|  | [问就是操作解决](https://www.bilibili.com/video/BV1wyCLz6EyV/) |
| --- | --- |
| Tip | The creator rates Portrait 1 highest, for its very large gain, then 2 and 5. |
| Reason | Portrait 5 makes her far easier to play: with two marks out at once, there is no more need to watch who carries the mark. |

| Item | Gain ([麒麟Kt](https://www.bilibili.com/video/BV1CwC6zLEQD/)) | Conditions |
| --- | --- | --- |
| Portrait 1 | 19% | less with Nautika's Portraits |
| Portrait 2 | 13% | — |
| Portrait 3 | 0%; about 3% where Afflatus Guard can be broken | — |
| Portrait 4 | about 3% | — |
| Portrait 5 | about 30% | also frees card plays |

|  | 麒麟Kt |
| --- | --- |
| Reason | Her added ATK dilutes Nautika's high Portraits, which mostly raise the same ATK part of the damage formula, through Max HP and the rate at which it counts as ATK. |
| Tip | Full Portrait comes to nearly 80% over Portrait 0; the creator counts 1, 2 and 5 as the larger steps, and says the gain of Portrait 1 and those of Nautika's Portraits dilute each other. |

| Item | Gain ([暴雨科算日记](https://www.bilibili.com/video/BV1djC7zqEoV/)) | Conditions |
| --- | --- | --- |
| Portrait 1 | 18.8% | team damage over 10 rounds |
| Portrait 2 | 12.5% | team damage over 10 rounds |
| Portrait 3 | very little; not counted | — |
| Portrait 4 | 4.2% | team damage over 10 rounds |
| Portrait 5 | 28.9% | team damage over 10 rounds |

|  | 暴雨科算日记 |
| --- | --- |
| Reason | The longer Continuous Action of Portrait 1 is practically useless, as the team already keeps 5 AP at Portrait 0. |
| Reason | Portrait 5 lets two marks stand at once, so 45% DMG Bonus on an ally and 45% less DMG Taken Reduction on an enemy apply together, which the creator counts as 45% more DMG Bonus. It also cuts her card plays from five in four rounds to one in four after three opening cards. |
| Tip | Key Portraits of her teammates: 1, 2 and 5 for Nautika, 1 and 5 for Sentinel and Rubuska, none for Semmelweis. |

| Item | Gain ([元气少年老约翰](https://www.bilibili.com/video/BV17GCLzaEAG/)) | Conditions |
| --- | --- | --- |
| Portrait 1 | about 20% | — |
| Portrait 2 | about 30% | — |
| Portrait 5 | largest gain of all | two 共食 marks at once: DMG buff from 45% to 90% in total |

|  | 元气少年老约翰 |
| --- | --- |
| Tip | For those who really want her Portraits, the creator would consider 1, 2 and 5. Portrait 5 also lets her stand by at ease. |
| Reason | The longer Continuous Action of Portrait 1 matters little, since moving the 共食 mark back and forth between enemy and ally already keeps the extra AP permanent. Its gain lies mainly in the stronger buffs. |

## Psychubes

|  | [春风满马](https://www.youtube.com/watch?v=c6mQ_AmqBNA) |
| --- | --- |
| Tip | Her own Psychube is the strong first choice, for its HP and a Critical DMG bonus that costs almost nothing in a Bloodtithe team; the only next best seems to be Melodies Old and New, but her own one is already strong at Amplification 0, so using it un-amplified beats looking for a replacement. |

|  | [叫我棉被](https://www.bilibili.com/video/BV188C7zZEDL/) |
| --- | --- |
| Reason | From the creator's expected-damage calculation for every 6-star damage Psychube, The Dream-Eater's Dream, new in version 4.2's event shop, is in theory the best choice: both its Max HP boost for Spirit arcanists and its Critical DMG stacks each time an ally takes damage suit her. |
| Tip | The amplification gains of The Dream-Eater's Dream are modest: from no amplification to full it adds only about 5%. |

|  | [雪霁霁_](https://www.bilibili.com/video/BV1pyCLz6Eg1/) |
| --- | --- |
| Tip | The creator gives her her own Psychube, with HP as the main aim. |

|  | [问就是操作解决](https://www.bilibili.com/video/BV1wyCLz6EyV/) |
| --- | --- |
| Tip | Her own Psychube, The Dream-Eater's Dream, is the creator's pick; until a player has it, Fatutu's Cracks in the Shell can fill in. |

|  | [暴雨科算日记](https://www.bilibili.com/video/BV1djC7zqEoV/) |
| --- | --- |
| Tip | Her own Psychube (The Dream-Eater's Dream) is the first choice, but Amplification adds only 4.3%, so in this team it comes last: Embrace the Past, The Wandering Improviser, The Third Commitment, then hers. |

|  | [元气少年老约翰](https://www.bilibili.com/video/BV17GCLzaEAG/) |
| --- | --- |
| Tip | The only Psychube the creator recommends is her own, The Dream-Eater's Dream. Amplifying it is not advised: its base stats are already high, the gain is small, and in this team it ranks behind the own Psychubes of Nautika and Rubuska. |

## Resonance

|  | [春风满马](https://www.youtube.com/watch?v=c6mQ_AmqBNA) |
| --- | --- |
| Tip | Her Resonance stacks HP as far as it goes, since everything she does runs on HP. |
| Tip | As the Resonance Pattern, the creator recommends Equanimity, which raises HP. |

|  | [叫我棉被](https://www.bilibili.com/video/BV188C7zZEDL/) |
| --- | --- |
| Reason | The creator fills her Resonance with the two kinds of HP blocks first, then adds some more HP blocks and blocks with both Critical Rate and Critical DMG, because her damage and her support both depend on her own HP: the higher it is, the more HP her teammates gain and the more Bloodtithe the team gets. |
| Tip | As the Resonance Pattern, the creator recommends Equanimity, which raises her HP the most, raising both her support and the team's Bloodtithe gain. |

|  | [雪霁霁_](https://www.bilibili.com/video/BV1pyCLz6Eg1/) |
| --- | --- |
| Tip | The creator's Resonance Pattern for her is Equanimity. |

|  | [问就是操作解决](https://www.bilibili.com/video/BV1wyCLz6EyV/) |
| --- | --- |
| Tip | The creator recommends Equanimity as the Resonance Pattern. |

|  | [麒麟Kt](https://www.bilibili.com/video/BV1CwC6zLEQD/) |
| --- | --- |
| Tip | From a team at Resonance 10, the creator raises Nautika to 15 first, then Rubuska, Aisling and Semmelweis. |
| Tip | Resonance Patterns: Equanimity for Aisling and Semmelweis, Overindulgence for Rubuska, Stupefaction for Nautika. |

|  | [暴雨科算日记](https://www.bilibili.com/video/BV1djC7zqEoV/) |
| --- | --- |
| Tip | The Resonance Pattern is Equanimity. |

|  | [元气少年老约翰](https://www.bilibili.com/video/BV17GCLzaEAG/) |
| --- | --- |
| Tip | The creator puts everything into HP, with Equanimity as the Resonance Pattern; Semmelweis uses the same set-up. Bozzetto and Nautika also share one, with Stupefaction. |

## Teams

### Bloodtithe team

|  | [雪霁霁_](https://www.youtube.com/watch?v=Woy87_0-JzU) |
| --- | --- |
| Members | [Nautika](/arcanists/nautika/) + Aisling + [Semmelweis](/arcanists/semmelweis/) + [Rubuska](/arcanists/rubuska/) |
| Reason | Semmelweis is preferred to Sentinel, who cannot burn the whole team's HP and whose Portraits 2 to 4 add little support. |
| Reason | Bozzetto in Nautika's place builds too little Bloodtithe, lacking the frequent HP burning. |

### Bloodtithe team

|  | [春风满马](https://www.youtube.com/watch?v=c6mQ_AmqBNA) |
| --- | --- |
| Members | [Nautika](/arcanists/nautika/) or Bozzetto + [Semmelweis](/arcanists/semmelweis/) or [Rhiannon](/arcanists/rhiannon/) + Aisling + [Rubuska](/arcanists/rubuska/) |
| Note | Nautika, Semmelweis and Rubuska with Euphoria; Bozzetto is the 5-star Bloodtithe main damage dealer for newer players. |
| Tip | With every member at Portrait 0, Semmelweis with Euphoria has the edge: steady almost everywhere, and best in low- to mid-pressure fights with no Afflatus advantage. |
| Tip | Rhiannon suits high-pressure fights, where enemy attacks build Bloodtithe, and fights where Nautika has the Afflatus advantage. |

### Bloodtithe team

|  | [叫我棉被](https://www.bilibili.com/video/BV188C7zZEDL/) |
| --- | --- |
| Members | [Nautika](/arcanists/nautika/) + [Semmelweis](/arcanists/semmelweis/) or [Sentinel](/arcanists/sentinel/) or [Rhiannon](/arcanists/rhiannon/) + Aisling + [Rubuska](/arcanists/rubuska/) or [Fatutu](/arcanists/fatutu/) or [Narcissus](/arcanists/narcissus/) |
| Note | Nautika, Semmelweis and Rubuska with Euphoria. |
| Tip | Rubuska gives large heals that keep the team alive along with some support, Aisling and Semmelweis give buffs and a good amount of Bloodtithe, and Nautika carries most of the damage. |
| Tip | Without Semmelweis with Euphoria, Sentinel or Rhiannon can take her place: the team gains less Bloodtithe, but their support is still decent; without Rubuska, Fatutu or Narcissus are lesser substitutes in the survival slot. |

| Arcanist | Psychube (叫我棉被) | Note |
| --- | --- | --- |
| Nautika | Embrace the Past | — |
| Semmelweis | The Third Commitment or From the Depths or In the Shadow | First choice: The Third Commitment. |
| Rhiannon | The Soft Rain of Yesterday | — |
| Rubuska | The Wandering Improviser | — |
| Fatutu | Cracks in the Shell | — |

### Bloodtithe team

|  | [雪霁霁_](https://www.bilibili.com/video/BV1pyCLz6Eg1/) |
| --- | --- |
| Members | [Nautika](/arcanists/nautika/) or Bozzetto + Aisling + [Semmelweis](/arcanists/semmelweis/) or [Rhiannon](/arcanists/rhiannon/) or [Sentinel](/arcanists/sentinel/) + [Rubuska](/arcanists/rubuska/) |
| Note | Semmelweis with Euphoria is the pick at low Portraits; Rhiannon or Sentinel at high ones. |
| Reason | From the creator's own fights: at low Portraits in version 4.2, what Semmelweis with Euphoria adds to the Bloodtithe team beats both Rhiannon and Sentinel, so there is no need to go out of the way for Sentinel. |
| Tip | Semmelweis can stand anywhere in this team, but need not take slot 1, as she is its only Array arcanist. |
| Tip | Bozzetto as the main damage dealer is weaker than Nautika, but gives newer players and those still waiting for Nautika an important stopgap. |

| Arcanist | Psychube (雪霁霁_) | Note |
| --- | --- | --- |
| Nautika | Embrace the Past | Her own Psychube. |
| Aisling | — | Her own Psychube. |
| Semmelweis | The Third Commitment | — |
| Rubuska | The Wandering Improviser | Her own Psychube. |

|  | [问就是操作解决](https://www.bilibili.com/video/BV1wyCLz6EyV/) |
| --- | --- |
| Tip | The creator rates her highly as a way to strengthen Nautika. |
| Reason | Nautika is the teammate the creator calls essential for her: Nautika's Ultimate comes in two parts, so one cast under the mark (共食) gives Aisling both stacks of 饱餐致意. |

### Bloodtithe team

|  | 问就是操作解决 |
| --- | --- |
| Members | Aisling + [Nautika](/arcanists/nautika/) + [Semmelweis](/arcanists/semmelweis/) or [Sentinel](/arcanists/sentinel/) + [Rubuska](/arcanists/rubuska/) |
| Note | The creator brings in Sentinel for Semmelweis only at high Portraits. |
| Reason | Of the other two slots Rubuska comes before Semmelweis, because a Bloodtithe team relies on having a healer. |
| Reason | What Sentinel brings is the conversion of excess Critical Rate into Critical DMG, which is hard to come by. |
| Reason | The creator sees Rhiannon's kit as clashing with hers, so the two together are better from Aisling's Portrait 2 on; the point of the pair is what Rhiannon's extra round brings in certain fights. |

### Bloodtithe team

|  | [麒麟Kt](https://www.bilibili.com/video/BV1CwC6zLEQD/) |
| --- | --- |
| Members | [Nautika](/arcanists/nautika/) + Aisling + [Rubuska](/arcanists/rubuska/) + [Semmelweis](/arcanists/semmelweis/) or [Rhiannon](/arcanists/rhiannon/) |
| Note | Rhiannon only with high Portraits and Afflatus advantage. |
| Reason | The creator finds Semmelweis with Euphoria the best fit: she raises Nautika's DMG Bonus and HP, adds 20% Critical Rate and Critical DMG while Nautika holds Fresh Blood (Euphoria level 2), and burns HP across the whole team. From Euphoria level 3, each round that ends in Feral Instinct also gives 2 more Bloodtithe. |
| Reason | Next to Semmelweis, Sentinel is passed over: her gains are Critical Rate conversion and bullets, she has no large HP buff, loading a bullet for the ally ahead costs 1 Bloodtithe, and she is fragile herself. |
| Reason | Rhiannon matches Semmelweis only with Afflatus advantage; she burns little HP, and her extra round takes away enemy hits and shifts the enemy's Ultimate. |

| Arcanist | Psychube (麒麟Kt) | Note |
| --- | --- | --- |
| Nautika | Embrace the Past | — |
| Aisling | — | Her own Psychube. |
| Rubuska | The Wandering Improviser | — |
| Semmelweis | The Third Commitment | — |

### Bloodtithe team

|  | [暴雨科算日记](https://www.bilibili.com/video/BV1djC7zqEoV/) |
| --- | --- |
| Members | [Nautika](/arcanists/nautika/) + Aisling + [Rubuska](/arcanists/rubuska/) + [Semmelweis](/arcanists/semmelweis/) or [Rhiannon](/arcanists/rhiannon/) or [Sentinel](/arcanists/sentinel/) |
| Note | The fourth slot depends on Portraits; at low Portraits it is Semmelweis with Euphoria. |
| Tip | Without Afflatus advantage the creator ranks the fourth slot: Rhiannon at Portrait 5, Semmelweis at 1, Semmelweis at 0, Rhiannon at 2, Sentinel at 2. |
| Reason | Rhiannon and Sentinel fall short of Semmelweis with Euphoria because a Bloodtithe support is judged by Bloodtithe gained as well as by buffs; only Portraits can close the gap. |
| Tip | Asked to choose between Semmelweis at Portrait 0 and Rhiannon at Portrait 2, the creator finds it hard to say with Afflatus advantage: probably Semmelweis under low enemy pressure, Rhiannon under high pressure, which gives more Bloodtithe. |
| Tip | Rubuska is 20% stronger than Fatutu here even without Euphoria, and further ahead with it. |

| Arcanist | Psychube (暴雨科算日记) | Note |
| --- | --- | --- |
| Nautika | Embrace the Past | — |
| Aisling | — | Her own Psychube. |
| Rubuska | The Wandering Improviser | — |
| Semmelweis | The Third Commitment | — |

|  | [元气少年老约翰](https://www.bilibili.com/video/BV17GCLzaEAG/) |
| --- | --- |
| Reason | She can join teams outside Bloodtithe but competes poorly there: her core buff, the stronger HP-based attacks from her Ultimate, works only for Bloodtithe teams, and her ordinary buffs are middling. |

### Bloodtithe team

|  | 元气少年老约翰 |
| --- | --- |
| Members | [Nautika](/arcanists/nautika/) or Bozzetto + Aisling + [Semmelweis](/arcanists/semmelweis/) or [Rhiannon](/arcanists/rhiannon/) or [Sentinel](/arcanists/sentinel/) or [Flutterpage](/arcanists/flutterpage/) or [Ulrich](/arcanists/ulrich/) or [Shamane](/arcanists/shamane/) + [Rubuska](/arcanists/rubuska/) or [Narcissus](/arcanists/narcissus/) or [Fatutu](/arcanists/fatutu/) |
| Note | Rubuska and Ulrich with Euphoria, Shamane with his second Epiphany. After the first two, the third slot is in order of preference. |
| Reason | With Aisling and Rubuska in the team, Bozzetto at full Portrait is worth about 0.8 of Nautika at Portrait 0, roughly the level of the Ultimate teams of Igor, Ms. Stranger and Recoleta. Without Aisling she is not worth considering. |
| Tip | By the numbers, take Rhiannon with Afflatus advantage and either her or Semmelweis without it. By feel, the creator advises Semmelweis in every case, as the team plays more smoothly with her. |
| Reason | Sentinel also benefits from Aisling's HP-based attack buff and turns the surplus Critical Rate into Critical DMG, but her own strength leaves her behind Rhiannon and Semmelweis. |

| Arcanist | Psychube (元气少年老约翰) | Note |
| --- | --- | --- |
| Nautika | — | Her own Psychube. |
| Bozzetto | — | Sentinel's own Psychube. |
| Aisling | — | Her own Psychube. |
| Semmelweis | The Third Commitment | — |
| Rhiannon | — | Her own Psychube. |
| Sentinel | Cracks in the Shell or Melodies Old and New | — |
| Rubuska | — | Her own Psychube. |

## Card play

|  | [雪霁霁_](https://www.youtube.com/watch?v=Woy87_0-JzU) |
| --- | --- |
| Tip | At Portraits 0 to 3, her second incantation is played once in each of the first four rounds to reach its 4 stacks. |
| Tip | The mark goes on whoever casts an Ultimate this round; if several do and Nautika is one of them, it goes on Nautika. |
| Tip | A coming enemy Ultimate overrides that: her attack card moves the mark to the enemy to collect 小零食. |
| Tip | Heal with Rubuska first, then burn; the most efficient burning cards are Semmelweis's Ultimate, Nautika's Martyr of the Abyss and, from Euphoria level 2, Rubuska's attack card. |
| Tip | Semmelweis's Ultimate is held for the gaps between Nautika's Ultimates, so that the later ones also have enough Bloodtithe. |
| Tip | The creator avoids merging cards and redraws often, keeping points of the Timekeeper's skill for that. |
| Tip | The rotation charges in rounds 1 to 3, then casts Nautika's Ultimate three times in rounds 4 to 6 under one Ultimate buff of Aisling, which 小零食 extends to 3 rounds at Portrait 0 or 1, and charges again; the creator calls it the easy version, not the ceiling. |
| Tip | Against groups the creator marks an ally. |
| Tip | Against a single enemy, marking either side is about equal. |

|  | [春风满马](https://www.youtube.com/watch?v=c6mQ_AmqBNA) |
| --- | --- |
| Tip | Early in a fight, the creator has her play her second incantation every round where possible to stack the Max HP bonus quickly: one on Semmelweis for a stack of material from her Ultimate, most of the rest on Nautika. |
| Tip | In that rotation, rounds 7 and 8 are buffer rounds: a gap in her Ultimate there is no worry, as resources are saved for the 3-round burst. |
| Tip | Where enemies cast Ultimates rarely, the creator's rotation has Nautika save Bloodtithe in advance and cast her Ultimate in each of 3 rounds inside one Ultimate buff of Aisling, with the Ultimate buff of Rubuska with Euphoria also covering that window. |

|  | [叫我棉被](https://www.bilibili.com/video/BV188C7zZEDL/) |
| --- | --- |
| Tip | In the first four rounds, her second incantation usually comes first: on another teammate in rounds 1 and 3, and on Nautika in rounds 2 and 4, so that Nautika has the damage bonus when she casts her Ultimate in round 4. |
| Tip | In most Mane's Bulletin and ordinary stages the boss casts its Ultimate in round 5, so the creator plays her first incantation on the enemy in round 5 to gain both kinds of material, then casts her Ultimate in round 6. |
| Tip | Since she starts with one stack of each material, giving the mark to Rubuska with her second incantation in round 3 and letting Rubuska cast her Ultimate brings the ally-side material to two stacks, and her Ultimate then gives the full buff for three rounds. |
| Tip | In Mane's Bulletin the boss usually casts its Ultimate in round 5 and, past 10 million points, once every three rounds, so she casts her Ultimate on rounds 3, 6 and 9, multiples of 3, keeping her buff up the whole time. |
| Tip | The creator plays her second incantation once in each of rounds 1 to 4 where possible, which fills her Max HP stacks early. |
| Tip | Her two materials together make her Ultimate's support considerable, so in real fights it is best to collect both before casting it. |

|  | [雪霁霁_](https://www.bilibili.com/video/BV1pyCLz6Eg1/) |
| --- | --- |
| Tip | The creator sums up her play in one line: stand in the middle of the Bloodtithe team and thread both sides, ally and enemy, since she gains a buff whichever side she marks. |
| Reason | In a Bloodtithe team she takes a fair share of the card plays, because the mark has to be put on the enemy again every 2 rounds; her teammates use very few. |
| Reason | With each side marked in turn and both kinds of stack collected, her Ultimate's effect grows and reaches 3 rounds, so it covers the whole cycle. |
| Tip | The creator uses both halves: her buff card on the team's main damage dealer, and her attack card on the enemy. |

|  | [问就是操作解决](https://www.bilibili.com/video/BV1wyCLz6EyV/) |
| --- | --- |
| Tip | Below full Portrait only one mark can be out, so the creator moves it: onto an ally about to cast an Ultimate, then, with her attack card, onto the enemy before the enemy casts its own. |
| Tip | If Rubuska has Euphoria level 2 or higher, her attack card can be played to drain the team's HP; Nautika's own cards are fine too. |
| Tip | At Portraits 0 to 3, her buff card is worth playing as often as possible, since its effect stacks up to 4 times. |
| Tip | The creator's preferred opening: the mark on Semmelweis first, for her Ultimate in round 2, with one more marking card saved to put it on Nautika in round 3. |

|  | [麒麟Kt](https://www.bilibili.com/video/BV1CwC6zLEQD/) |
| --- | --- |
| Tip | The creator casts her Ultimate only once she has 小零食 and both stacks of 饱餐致意. |
| Reason | In version 4.2's Mane's Bulletin the enemy casts its Ultimate every 5 rounds up to 10 million points and every 3 rounds after that, the stage that matches her 3-round loop. |
| Tip | At Portrait 0 the creator rotates the mark over three targets, main damage dealer, enemy and a secondary ally; simply alternating between ally and enemy drifts away from the rounds of the enemy's Ultimate. |
| Tip | In the round the mark sits on the secondary ally, Nautika's Ultimate is held back for the other two. |
| Tip | At Portraits 0 to 3, until the four stacks of her second incantation are full, the creator plays it before other cards: it raises her own HP first, and then her allies' HP on the basis of hers. |
| Tip | The ATK her Ultimate gives is fixed at the moment of casting, so the creator avoids casting it right after Rubuska's Ultimate has cleared the Shadow Cloaks of everyone but its target. |
| Tip | In the creator's rotation chart for a team entirely at Portrait 0, her second incantation goes on Nautika, Semmelweis and Nautika in rounds 1 to 3, with her Ultimate in round 3; from round 4 a 3-round loop repeats: buff on Rubuska, attack card, by default in the round of the enemy's Ultimate, then buff on Nautika with her Ultimate. The Tuning is First Melody. |

|  | [暴雨科算日记](https://www.bilibili.com/video/BV1djC7zqEoV/) |
| --- | --- |
| Reason | The creator puts the weaker Auto Combat result mainly down to her not switching the mark back and forth. |
| Tip | With Rubuska at Portrait 0 and Euphoria level 4, a 3-round loop puts both of Nautika's Ultimates inside the 2-round buff of her Ultimate: Nautika saves in the first round, Rubuska casts hers on Nautika before Nautika's in the second, and Nautika casts again in the third. |

|  | [元气少年老约翰](https://www.bilibili.com/video/BV17GCLzaEAG/) |
| --- | --- |
| Tip | Bring a Tuning with a reshuffle. The team has no special demands on positions. |
| Tip | In the creator's chart for a team with Nautika, Semmelweis and Rubuska, her second incantation goes on Nautika in round 1, Semmelweis in round 2, herself in round 3 and Nautika in round 4. Ultimates: Semmelweis in round 2, hers in round 3, Rubuska, Semmelweis and Nautika in that order in round 4, Nautika again in round 5. |
| Tip | The same chart then repeats rounds 6 to 10. Her second incantation goes on Nautika in rounds 6, 8 and 10. Ultimates: Rubuska's (on Nautika), then Semmelweis's, in round 7; hers first and Nautika's last in round 8; Rubuska, Semmelweis, Nautika in round 9; Nautika in round 10. |
