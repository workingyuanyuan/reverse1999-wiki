---
title: "Barcarola guide"
description: "The strength and play of Barcarola were evaluated by 春风满马 in version 2.4."
aliases:
  - "芭卡洛兒攻略"
  - "バルカローラ攻略"
  - "바르카롤라 공략"
  - "芭卡洛儿攻略"
appliesTo: "Version 2.4, CN server; 1 guide by 春风满马 (Bilibili, published 2024-12-12; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未来1999】全新体系！全新机制！一起来组乐队吧！芭卡洛儿0塑造全面评测 | 启示机制 即兴咒语 技能解析 出牌思路 配队组合 心相共鸣 (Bilibili, 春风满马, 2024-12-12)"
    url: https://www.bilibili.com/video/BV1Y4qbYBEQH/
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

|  | [春风满马](https://www.bilibili.com/video/BV1Y4qbYBEQH/) |
| --- | --- |
| Tip | Barcarola is a Star Mental DMG arcanist who can raise her teammates' ATK with Quartet and also deal very high damage by turning the Eureka the whole team spends into Impromptu Incantation. |
| Reason | She is a very strong piece of the Inspiration system. |
| Reason | With 20 Inspiration, Impromptu Incantation lands at least 6 hits of 500% at round end, 3,000% in a single round. |
| Reason | In an Inspiration team the main damage is the Impromptu Incantation fired automatically at the end of each round. |
| Reason | She herself is plainly a core member of the Inspiration team: she gives Impromptu Incantation crits, a DMG increase and extra hits, and her Quartet raises team stats and speeds up Inspiration. |
| Reason | An Inspiration team may not suit everyone: it is strong only when every member is well built, which is too costly for new players. |
| Tip | New players get better value from a team of three buffers around one fully built main damage dealer. |
| Tip | Impromptu Incantation is picky about teammates, so veteran players should first check their roster for buffers that fit an Inspiration team. |

## Incantations and Insight

|  | [春风满马](https://www.bilibili.com/video/BV1Y4qbYBEQH/) |
| --- | --- |
| Reason | Her Insight passive gives her a very steady Eureka supply: 4 at the start of each round, plus 1 whenever any team member, herself included, plays an attack card. |
| Reason | The more arcanists are in Quartet, the more Eureka the team spends and the faster Inspiration grows. |
| Reason | Her Ultimate gives her Moxie +1 after casting, which speeds up her cycle and fits this plan neatly. |
| Reason | Her Insight 3 raises her own DMG at each round start by 5% plus 2.5% per unassigned Inspiration; the figure is decent, but it helps only her. |
| Reason | Her Insight 1 sends Inspiration to attack cards first, which concentrates it and cuts waste a lot. |
| Reason | Her Ultimate also puts 8 Inspiration straight into that round's Impromptu Incantation, a big jump in its stacks. |
| Reason | In Quartet each attack adds 1 Inspiration to the round's Impromptu Incantation even if it is not played from the hand: the follow-up attacks of Lucy and Regards from the Sky of Flutterpage count too. |
| Reason | Impromptu Incantation starts without an Afflatus and has no advantage over anyone; her Insight 3 makes it Star, which gives it a 30% Afflatus advantage bonus against Mineral enemies. |
| Reason | Her Insight 3, Cascading Arpeggios and Music of the Heart give Impromptu Incantation crits per hit, extra hits and a DMG increase; they reinforce each other, and the amounts are generous. |
| Reason | With all four in Quartet and 20 unassigned Inspiration, the ATK from Quartet reaches 640 for her and 400 for each of the other three; that is a maximum, hard to reach in practice. |

## Psychubes

|  | [春风满马](https://www.bilibili.com/video/BV1Y4qbYBEQH/) |
| --- | --- |
| Reason | Her signature Psychube Addio Coda lets any team graft on the Inspiration system: if the team spends a lot of Eureka and builds high Inspiration, the Impromptu Incantation it makes on the side deals considerable damage. |
| Tip | For example, in a team of J, Ms. NewBabel with Euphoria, 37 and Flutterpage, giving Addio Coda to Flutterpage often yields a 20-stack Impromptu Incantation with high damage. |
| Tip | First choice is her signature Psychube Addio Coda. |
| Tip | Second choices are Stray Off the Path and For Rehabilitation at high amplification. |
| Tip | In short fights, Offbeat Strides is also an option. |
| Reason | The passive of Addio Coda raises the whole team's DMG as Eureka is spent, a buff that stat averaging cannot dilute; it matches Impromptu Incantation exactly and clearly lifts team damage. |
| Reason | When a Star arcanist wears it, Impromptu Incantation also gains an extra hit after they act, which matters for an attack that needs many hits to stack crits or split. |
| Tip | If you have the materials, raise it to full amplification: the extra hits per round go from 1 to 2, a gain in mechanics that other Psychubes can hardly replace. |
| Reason | It is not hers alone: any Star arcanist who spends Eureka often, such as 37, can wear it to unlock the Inspiration and Impromptu Incantation system. |
| Reason | The passives of Stray Off the Path and For Rehabilitation key on single-target incantations, and both of hers are single-target attacks, so they trigger easily and give decent gains. |
| Tip | The extra hits from Addio Coda matter too much to give up, so even if she wears one of those second choices, someone in the team should still carry it. |
| Reason | Offbeat Strides is for short fights because of its +1 Moxie at battle start, which brings her Ultimate sooner for fast clears; it saves only one round, so whether that is worth it is up to you. |
| Tip | In a pure Star Inspiration team, give Belt It Out to any member: its team-wide DMG buff fits very well. |

## Resonance

|  | [春风满马](https://www.bilibili.com/video/BV1Y4qbYBEQH/) |
| --- | --- |
| Tip | Two Resonance layouts are given: one mainly for Critical Rate and Critical DMG, the other mainly for DMG Bonus. |
| Reason | Because Impromptu Incantation uses the team's average stats, the two differ little; pick by taste and need. |
| Tip | Opening a Resonance Pattern for her is not really recommended. |
| Reason | For a clear boost to Impromptu Incantation it is best to open Patterns on the whole team, at a very large material cost; one on her alone gains too little. |
| Tip | If you still want one, take Genuinity or Delirament; of the two, Genuinity, which raises Incantation Might, is preferred. |
| Reason | Patterns move the team's total damage only a little, so pick either Genuinity or Delirament freely. |

## Teams

|  | [春风满马](https://www.bilibili.com/video/BV1Y4qbYBEQH/) |
| --- | --- |
| Reason | Impromptu Incantation is no arcanist's damage, so buffs that trigger when an arcanist attacks, such as Rousing Morale, Power Burst and Bullet, do not boost it. |
| Reason | Nor is it an extra action, so however many hits it makes, it builds no Eureka for 37 and gets no Force Field from Flutterpage. |
| Reason | Those hits pick random targets, so focused damage needs a teammate such as Voyager with Euphoria. |
| Tip | Look first for teammates who boost Impromptu Incantation directly, such as Voyager and Matilda with Euphoria. |
| Reason | Both have Eureka and build Inspiration, their Ultimates add stacks to Impromptu Incantation directly, and each adds effects or stats to it. |
| Reason | Voyager with Euphoria puts Where the Stars Lead on an enemy, so the normally random Impromptu Incantation hits where you aim, which makes the whole system far more stable. |
| Tip | She also gives Impromptu Incantation split attacks (split damage reduced by 70%), so bring Voyager with Euphoria whenever the Inspiration team needs AoE damage. |
| Reason | As an Inspiration-team buffer, the 5-star Matilda with Euphoria does the job: the Critical Rate and Critical DMG she gives Impromptu Incantation stack up to sizable amounts. |
| Tip | Sub-DPS and support arcanists who buff the whole team also fit, such as Mercuria, Lopera and Ezra. |
| Reason | Because Impromptu Incantation uses the team's average stats, team-wide buffers are worth far more there than single-target ones, so Vila, a usual pick elsewhere, loses value. |
| Reason | Tooth Fairy, who debuffs enemies, does work in an Inspiration team, because a debuff on enemies is in effect a buff for the whole team. |
| Reason | The same goes for Argus: Impromptu Incantation gets the full value of her Pinpointed. |
| Reason | The team would also like heavy Eureka spenders such as Flutterpage and 37, but their kits have no link with Impromptu Incantation and they already fit follow-up teams, so bringing them only to spend Eureka is a waste. |
| Tip | Tooth Fairy is a strong healer pick, ahead even of Lopera. |
| Reason | Her edge is having no attack cards: Barcarola does not route Inspiration to her first, so no Eureka goes to waste; as a team-wide buffer who needs few card plays she is on a par with Lopera. |
| Tip | Her line-up follows one pattern: Barcarola, an arcanist who spends Eureka to make Inspiration, one who boosts Impromptu Incantation, and a healer; the exact picks depend on the stage type and your roster. |

### Standard Inspiration team

|  | 春风满马 |
| --- | --- |
| Members | [Barcarola](/arcanists/barcarola/) + [Voyager](/arcanists/voyager/) + [Tooth Fairy](/arcanists/tooth-fairy/) |
| Note | Voyager with Euphoria locks the target and adds hits and AoE, Barcarola adds ATK, DMG and crits to Impromptu Incantation, and Tooth Fairy heals without attack cards. |
| Reason | It works in any kind of stage: the standard form of an Inspiration team. |
| Reason | Voyager with Euphoria has two jobs here: her incantations make Impromptu Incantation hit more often and spread to more enemies, and her opening Ultimate fixes its target. |
| Reason | With the two working together Impromptu Incantation hits many times, and every hit draws on the large crit bonus from Barcarola, who also adds ATK and DMG Bonus. |
| Reason | Tooth Fairy is an idle healer with no attack cards, so she hardly ever takes randomly assigned Inspiration, which makes her ideal here. |

### Four-member Inspiration team

|  | 春风满马 |
| --- | --- |
| Members | [Barcarola](/arcanists/barcarola/) + [Voyager](/arcanists/voyager/) + [Matilda](/arcanists/matilda/) + [Tooth Fairy](/arcanists/tooth-fairy/) |
| Note | The standard team plus Matilda with Euphoria as the crit buffer for Impromptu Incantation; Voyager also has Euphoria. |
| Reason | In this team Matilda with Euphoria is as strong as a 6-star. |
| Reason | This team can fill Impromptu Incantation to 20 stacks within one round for very high damage, provided Barcarola, Voyager and Matilda are all in Quartet. |
| Tip | Enter with the Tuning 初始调律. |
| Tip | Open by aiming for 12 Inspiration on Impromptu Incantation, with the Ultimate of Voyager, two of Barcarola's incantations and one card carrying high Inspiration. |
| Tip | Early on, play her incantations ahead of teammates' cards even when theirs carry more Inspiration: her first Ultimate matters most, and once it is out Inspiration flows freely and repays the small loss. |
| Tip | When fewer than two of her incantations are in hand, refresh with Tuning so that she still fills her Moxie that round, and move a card just for Moxie if needed. |
| Tip | Give the Quartet of her first Ultimate to Voyager and that of her second to Matilda; with that the warm-up is over and the team deals full damage. |
| Tip | Order of priority each round: bring Impromptu Incantation to 12 or 20 stacks, then build Moxie for Voyager and Barcarola, then let Matilda use what is left to stack crits. |
| Tip | Beyond that, play the cards with the most Inspiration; the one thing to secure is 4 Moxie for her every 3 rounds so that her Ultimate keeps coming. |
| Tip | After the warm-up, renew Quartet with her Ultimate every 3 rounds, fire the Ultimate of Voyager as soon as it is ready to lock the main target, let Matilda play freely, and heal as the HP bars demand. |

### Inspiration team with a 6-star support

|  | 春风满马 |
| --- | --- |
| Members | [Barcarola](/arcanists/barcarola/) + [Voyager](/arcanists/voyager/) + [Ezra](/arcanists/ezra/) or [Argus](/arcanists/argus/) or [Mercuria](/arcanists/mercuria/) or [6](/arcanists/6/) or [Flutterpage](/arcanists/flutterpage/) + [Lopera](/arcanists/lopera/) or [Tooth Fairy](/arcanists/tooth-fairy/) |
| Note | A 6-star sub-DPS or support takes the place of Matilda with Euphoria, Voyager has Euphoria, and Lopera or Tooth Fairy heals. |
| Tip | If you do not build Matilda with Euphoria, use this team instead. |

### Single-boss team

|  | 春风满马 |
| --- | --- |
| Members | [Barcarola](/arcanists/barcarola/) + [Matilda](/arcanists/matilda/) + [Argus](/arcanists/argus/) + [Lopera](/arcanists/lopera/) |
| Note | For stages with one lone boss: Matilda with Euphoria and Argus buff every hit of Impromptu Incantation, and Lopera heals. |
| Reason | In a stage with a single target, Argus and Matilda with Euphoria both come in to strengthen every hit of Impromptu Incantation, since the target guidance of Voyager has nothing to do there. |
| Reason | The crit and Incantation Might buffs that Lopera still gives here beat those of Tooth Fairy, so she can take the healer slot despite a slow warm-up and no use of Bullet in this team. |

## Card play

|  | [春风满马](https://www.bilibili.com/video/BV1Y4qbYBEQH/) |
| --- | --- |
| Tip | Have her cast her Ultimate as often as you can to hand out more Quartet; this is key. |
| Tip | Play the cards that carry Inspiration in the same round: Inspiration on a card lasts only one round and is wasted otherwise. |
| Tip | Merging two cards adds their Inspiration together, past the cap of 5 per card. |
| Tip | After a refresh with the Tuning 初始调律 the Inspiration stays on the new card in the same slot, but a card removed by Unfinished Tune loses its Inspiration. |
| Tip | Stack as much Inspiration into Impromptu Incantation as you can, since its gains grow exponentially with the stacks. |
| Tip | Warm-up is done only once Quartet covers as many teammates as possible, so play plenty of her cards to have her Ultimate ready early. |
| Reason | An Ultimate every 2 rounds keeps all 4 in Quartet but needs a card refresh every round, which wastes more Inspiration and usually does not pay; every 3 rounds covers at most 3. |
| Tip | Cast her Ultimate once every 3 rounds. |
