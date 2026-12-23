---
title: "Aisling guide"
description: "The strength and play of Aisling were evaluated by 春风满马, 叫我棉被, 雪霁霁_ and 问就是操作解决 in version 4.2."
aliases:
  - "愛絲琳攻略"
  - "アシュリン攻略"
  - "애슐링 공략"
  - "爱丝琳攻略"
appliesTo: "Version 4.2, CN server; 4 guides by 春风满马, 叫我棉被, 雪霁霁_, 问就是操作解决 (Bilibili and YouTube, published 2026-12-10; read 2026-12-22, 2026-12-23, 2026-12-24)"
lastVerified: 2026-12-24
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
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
| Reason | The creator's example of how strong her buff is: with 150,000 HP in the whole team, two stacks of 饱餐致意 doubled by 小零食 come to 4% of it, 6,000 more ATK. |
| Reason | 小零食 comes from the Ultimate of an enemy carrying the mark, so whether she gets it depends mainly on whether that enemy casts it. |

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
| Tip | The creator recommends Portrait 1 first, for its very large gain, then 2 and 5. |
| Reason | Portrait 5 makes her far easier to play: with two marks out at once, there is no more need to watch who carries the mark. |

## Psychubes

|  | [春风满马](https://www.youtube.com/watch?v=c6mQ_AmqBNA) |
| --- | --- |
| Tip | Her own Psychube is the strong first choice, for its HP and a Critical DMG bonus that costs almost nothing in a Bloodtithe team; the only next best seems to be Melodies Old and New, but her own one is already strong at Amplification 0, so using it un-amplified beats looking for a replacement. |

|  | [叫我棉被](https://www.bilibili.com/video/BV188C7zZEDL/) |
| --- | --- |
| Reason | From the creator's expected-damage calculation for every 6-star damage Psychube, 食梦者之梦, new in version 4.2's event shop, is in theory the best choice: both its Max HP boost for Spirit arcanists and its Critical DMG stacks each time an ally takes damage suit her. |
| Tip | The amplification gains of 食梦者之梦 are modest: from no amplification to full it adds only about 5%. |

|  | [雪霁霁_](https://www.bilibili.com/video/BV1pyCLz6Eg1/) |
| --- | --- |
| Tip | The creator gives her her own Psychube, with HP as the main aim. |

|  | [问就是操作解决](https://www.bilibili.com/video/BV1wyCLz6EyV/) |
| --- | --- |
| Tip | Her own Psychube, 食梦者之梦, is the creator's pick; until a player has it, Fatutu's Cracks in the Shell can fill in. |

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

## Teams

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
| Tip | The creator recommends her strongly to players who want to strengthen Nautika. |
| Reason | Nautika is the teammate the creator calls essential for her: Nautika's Ultimate comes in two parts, so one cast under the mark (共食) gives Aisling both stacks of 饱餐致意. |

### Bloodtithe team

|  | 问就是操作解决 |
| --- | --- |
| Members | Aisling + [Nautika](/arcanists/nautika/) + [Semmelweis](/arcanists/semmelweis/) or [Sentinel](/arcanists/sentinel/) + [Rubuska](/arcanists/rubuska/) |
| Note | The creator brings in Sentinel for Semmelweis only at high Portraits. |
| Reason | Of the other two slots Rubuska comes before Semmelweis, because a Bloodtithe team relies on having a healer. |
| Reason | What Sentinel brings is the conversion of excess Critical Rate into Critical DMG, which is hard to come by. |
| Reason | The creator sees Rhiannon's kit as clashing with hers, so the two together are better from Aisling's Portrait 2 on; the point of the pair is what Rhiannon's extra round brings in certain fights. |

## Card play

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
| Tip | If Rubuska has Euphoria, her attack card can be played to drain the team's HP; Nautika's own cards are fine too. |
| Tip | Her buff card is worth playing as often as possible, since its effect stacks up to 4 times. |
| Tip | The creator's preferred opening: the mark on Semmelweis first, for her Ultimate in round 2, with one more marking card saved to put it on Nautika in round 3. |
