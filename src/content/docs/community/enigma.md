---
title: "Enigma guide"
description: "The strength and play of Enigma were evaluated by 春风满马 in version 3.6."
aliases:
  - "啞謎攻略"
  - "エニグマ攻略"
  - "이니그마 공략"
  - "哑谜攻略"
appliesTo: "Version 3.6, CN server; 1 guide by 春风满马 (Bilibili, published 2026-04-09; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未来1999】新形态泛用盾辅！ 哑谜0塑造评测丨机制解析  配队建议 心相选择 共鸣摆放 (Bilibili, 春风满马, 2026-04-09)"
    url: https://www.bilibili.com/video/BV1BiDpB9EEJ/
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

|  | [春风满马](https://www.bilibili.com/video/BV1BiDpB9EEJ/) |
| --- | --- |
| Tip | Enigma is the shield support of Dynamo teams; his Bastion is one pool the whole team shares, and it cannot coexist with ordinary Shields. |
| Reason | At 2,350 ATK with Bastion at its cap of 1250% ATK, it absorbs on average about 29,000, 17,000, 14,000 and 13,000 against attacks on 1, 2, 3 and 4 or more allies, enough even against four-target attacks, its weakest case. |
| Reason | With the 30% DMG Taken Reduction he gives the team at round start while holding Bastion, his protection is no worse than that of Marsha and other shield supports, and better when enemies hit one or two allies. |
| Reason | A 1-3-3 field cycle gives the most Pulsing Field Lv.3 coverage; before him it took Dynamo Ezra, who costs card plays, or Ulrich casting his Ultimate in the Lv.1 field at a loss of damage. |
| Reason | He reaches the 1-3-3 cycle without costing card plays or damage: most of the time his passive Ciphertext alone is enough. |
| Reason | He can serve as a general survival arcanist, but not fully: outside Dynamo teams his damage buffs are badly limited, while Bastion refill, damage absorption, cleansing and Control immunity work anywhere and keep allies quite safe. |
| Reason | What stops him as a general shield support: whenever no Pulsing Field is up he deploys one, the field is an Array, and Arrays cannot coexist, so teams that rely on their own Array, such as Poison teams and Plant Inspiration teams, suffer badly with him. |
| Reason | He completes the Dynamo system: Lucy with Euphoria gets a huge lift, and Brume and Corvus also gain well. |
| Reason | He remains a survival arcanist who fits anywhere while his damage buffs do not, and overall he performs very satisfyingly. |

## Incantations and Insight

|  | [春风满马](https://www.bilibili.com/video/BV1BiDpB9EEJ/) |
| --- | --- |
| Reason | He refills Bastion quickly from three sources: entering battle, Meshing Minds, and each Closed-Loop Principle follow-up attack, which adds 280% of his ATK and is the main source. |
| Reason | His follow-up attack comes easily: every ally action, every hit taken and every round end gives a Loop Chain stack, his Ultimate gives 5, so 1.5 follow-ups per round on average is no problem, and more is possible. |
| Reason | While he holds Bastion the team shares 4 Control immunities per round, which can cover each ally once or one arcanist several times when the others do not need them. |
| Reason | He transfers at most 10 Dynamo into the Pulsing Field per round end, a small amount, but the Ciphertext he hands out lifts the charging of a Dynamo team a full step. |
| Reason | With Ulrich, a Dynamo main damage dealer, Enigma and Charon charging 15, 15, 10 and 20 base Dynamo per round, 30 Ciphertext across the team fills the field in one round; one follow-up gives 20, so one follow-up plus one first incantation, or two follow-ups, is enough. |
| Reason | In Dynamo teams, Cipher Machine from his Ultimate reliably reaches its full 60% DMG Bonus: it needs a count of 30, which the Ciphertext from his entry covers the first time and the steady Ciphertext supply covers afterwards. |
| Reason | His Ultimate comes often enough: 3 Moxie on entering battle, 1 each time Pulsing Field Lv.3 starts and 1 per follow-up attack let him start Cipher Machine in every Lv.3 field with ease. |
| Reason | Amplified Surge buffs allied attacks in Pulsing Field Lv.3 by the Dynamo each attacker holds, and his Insight 3 lifts every ally's Dynamo cap from 30 to 50 to take more of it. |

## Psychubes

|  | [春风满马](https://www.bilibili.com/video/BV1BiDpB9EEJ/) |
| --- | --- |
| Tip | His exclusive Psychube The Riddle's Limit is the first choice. |
| Reason | It gives high base ATK and, at full Amplification, 8% damage reduction for him and 12% DMG Bonus for the team. |
| Tip | His body and his Bastion are usually very tough and the team buff of the exclusive is modest, so when the Bastion cap matters less, The Third Commitment trades the spare toughness for more buffs. |
| Tip | In the rare fights with heavy survival pressure, where a high Bastion cap matters, Long Night Talk gives up buffs for ATK to raise the cap. |
| Tip | Without these, or with none levelled, give him your highest-ATK Psychube, such as Transcendent Love, Never-Ending Q&A or Her Second Life. |
| Tip | Likewise, without those Psychubes or with none levelled, a support Psychube that needs Flutterpage in the team to trigger, such as Mental Cage or In Their Figures, also works. |

## Resonance

|  | [春风满马](https://www.bilibili.com/video/BV1BiDpB9EEJ/) |
| --- | --- |
| Reason | Bastion scales with his ATK, his own damage is low, his other functions ignore his stats, and every hit he avoids leaves more of the shared Bastion for his allies. |
| Tip | Build Resonance on ATK first to secure the Bastion amount, then on damage reduction and DEF to cut the damage he takes. |
| Tip | For the Resonance Pattern, consider Hyper, which raises ATK. |

## Teams

### Lucy with Euphoria team

|  | [春风满马](https://www.bilibili.com/video/BV1BiDpB9EEJ/) |
| --- | --- |
| Members | [Ulrich](/arcanists/ulrich/) or [Flutterpage](/arcanists/flutterpage/) + [Lucy](/arcanists/lucy/) + [Enigma](/arcanists/enigma/) + [Charon](/arcanists/charon/) |
| Note | Lucy with Euphoria deals the damage, Enigma protects and buffs, Charon is the core support, and the first slot takes Ulrich or Flutterpage. |
| Reason | Lucy with Euphoria gains the most: Overcharged Ammunition keeps her Dynamo full, and her own Dynamo-based multiplier also uses the higher cap, so her multiplier roughly doubles. |
| Reason | For Lucy with Euphoria, Enigma works almost like a second Euphoria added from outside. |
| Reason | With Enigma, the skill multiplier of Lucy with Euphoria in Pulsing Field Lv.3 rises from around 500 to around 1000. |
| Tip | Charon stays the core support of the Dynamo team. |
| Tip | For the remaining slot either Ulrich or Flutterpage works, with Ulrich preferred. |
| Reason | The buff of Flutterpage covers only extra actions, and the extra actions of Lucy with Euphoria come irregularly, so Flutterpage has the edge only where Lucy gets many follow-ups; the buff of Ulrich works everywhere. |
| Reason | With an all-Dynamo line-up the 1-3-3 field cycle runs steadily, never stuck at 80 charge short of the next level. |

### Corvus Dynamo team

|  | 春风满马 |
| --- | --- |
| Members | [Flutterpage](/arcanists/flutterpage/) + [Corvus](/arcanists/corvus/) + [Enigma](/arcanists/enigma/) + [Charon](/arcanists/charon/) |
| Note | Corvus deals the damage with Flutterpage and Charon in support, and Enigma protects the team and charges the field. |
| Tip | The first follow-up of Corvus usually gets the full 50 Dynamo bonus; to get it again she must play two incantations to recharge, or later ones get only 30. |
| Reason | With Flutterpage, this team used to need an Ultimate cast in the Lv.1 field to reach a 1-1-3-3 cycle; with Enigma, Corvus holds 1-1-3-3 without spending her Ultimate on charging. |
| Tip | Without an all-Dynamo line-up, a 1-3-3 cycle still needs Corvus to charge with her Ultimate, or the field stalls at 80/90. |
| Reason | For Corvus, who warms up by stacking Electric Arc, the 1-3-3 cycle leans toward a gain: her warm-up grows linearly rather than changing mechanics at a threshold, so the stacks lost in Lv.3 are made up by higher field coverage. |

### Brume team

|  | 春风满马 |
| --- | --- |
| Members | [Flutterpage](/arcanists/flutterpage/) or [Anjo Nala](/arcanists/anjo-nala/) or [Ulrich](/arcanists/ulrich/) + [Brume](/arcanists/brume/) + [Enigma](/arcanists/enigma/) + [Charon](/arcanists/charon/) |
| Note | Brume deals the damage, Charon supports, Enigma takes the survival slot, and the first slot takes Flutterpage, Anjo Nala with Euphoria or Ulrich. |
| Reason | Not everyone gets the full 50: the core channelled follow-up attack of Brume starts only after her passive puts in 15 Dynamo, so she gets the bonus of 35, 28% Incantation Might, and her Dynamo rises only a little more during the follow-ups. |
| Reason | Alongside Anjo Nala with Euphoria, Enigma replaces Fatutu; the team deals slightly less damage than with Fatutu because his buffs cover less, but his steadier Ultimate cycle and safer protection leave him not much worse overall. |
| Reason | In the Dynamo team of Brume, his buff coverage is no problem, and he does better than the survival arcanists used before, such as Kiperina and Marsha. |

## Card play

|  | [春风满马](https://www.bilibili.com/video/BV1BiDpB9EEJ/) |
| --- | --- |
| Reason | Bastion first keeps allies from losing HP, but allies differ in DEF and damage reduction, so one ally can use it all up and leave the rest to take hits on their own HP. |
| Tip | Against attacks on the whole team, the front positions tend to draw on Bastion first, so where their mechanics allow, put frail arcanists in front and sturdy ones behind. |
