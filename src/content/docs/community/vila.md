---
title: "Vila guide"
description: "The strength and play of Vila were evaluated by 春风满马 in version 1.8."
aliases:
  - "維拉攻略"
  - "ヴィラ攻略"
  - "빌라 공략"
  - "维拉攻略"
appliesTo: "Version 1.8, CN server; 1 guide by 春风满马 (Bilibili, published 2024-04-11; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未来1999】史上最强售后？维拉0塑造全面评测丨机制详解 技能解析 出牌思路 (Bilibili, 春风满马, 2024-04-11)"
    url: https://www.bilibili.com/video/BV1uC41157Td/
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

|  | [春风满马](https://www.bilibili.com/video/BV1uC41157Td/) |
| --- | --- |
| Tip | Vila is a pure healer and buffer: she deals no damage and has no skill that targets an enemy. |
| Reason | She trades away her own damage, which hurts in stages that need repeated chip damage and makes some pairings awkward, such as with Isolde, but on the whole the trade pays off. |
| Reason | She heals strongly, but she struggles to build up her own cycle and is out of place in a team with two damage dealers; these are her two clearest weak points. |
| Reason | Rusalka drives everything she does, but in real fights it comes rarely, and at times Song of Inspiration has to go to herself at a loss of Eureka. |
| Reason | Unlike Tooth Fairy, who fits both steady and burst teams, her single-target buff suits burst teams built around one main damage dealer and is only average where two damage dealers take turns. |
| Reason | She meets the long-held wish for a support that buffs Mental DMG and gives Moxie. |

## Incantations and Insight

|  | [春风满马](https://www.bilibili.com/video/BV1uC41157Td/) |
| --- | --- |
| Reason | Her Ultimate dispels debuffs from the whole team with no condition, unlike that of Tooth Fairy, which needs a critical hit; it deals no damage, but a reliable dispel is what counts when the team is in danger. |
| Reason | Rusalka has no effect of its own: it is what enhances her two incantations and her Insight 1 and Insight 3 passives, and only her Ultimate grants it. |
| Reason | Getting no Ultimate card during Rusalka is a plus: no Ultimate card arrives while the buff still runs, sits in the hand and pushes out heal cards. |
| Reason | The rule goes too far: cards are dealt before Rusalka's duration is counted down, so even at full Moxie she cannot get her next Ultimate on the turn it ends, and there is always a gap of at least one turn. |
| Reason | Song of Generosity gives a Mental DMG arcanist 30% Critical Rate and 40% Critical DMG in all, about what Marcus has on her panel with either an ATK or a crit Resonance, so it nearly doubles those stats for her; an arcanist with very high crit stats gains less. |
| Reason | Song of Passion adds 50%, 120% or 200% damage by the rank of the incantation; on a standard 200%/300%/500% single-target incantation that is ×1.25, ×1.4 and ×1.4, which favours arcanists that rank up incantations. |
| Reason | The extra damage ignores whether the holder deals Mental or Reality DMG and works on any attack incantation with a rank: ordinary incantation cards, the incantation Kaalaa Baunaa follows up with after her Ultimate, and the first incantation Jiu Niangzi casts through Tipsy. |
| Reason | For Lilya and Jiu Niangzi, the first incantation's own hit gets the extra damage, but its follow-up attack does not. |
| Reason | On its base heal alone Wordless Song is weak, behind the similar heal card of Yenisei, but during Rusalka it also heals the ally with the lowest HP twice more. |
| Reason | During Rusalka, Wordless Song works either as one huge heal that pulls a single ally back from death or as a heal spread over two or three allies that lifts the team's HP. |
| Reason | Insight 1 gives her at most 3 Moxie at battle start; one Beating Heart still leaves her 1 short of an Ultimate the next turn, and that point is awkward to fill. |
| Reason | A second Beating Heart runs into the limit of one Song on the team, Wordless Song has no one to heal while everyone is at full HP, and moving one of her cards works but feels clumsy. |
| Reason | In long fights such as Mane's Bulletin, a slower first Ultimate matters little. |
| Reason | During Rusalka, on a turn when none of her cards is played, both Insight 3 heals trigger, together 110% of her ATK to all allies, about a usual rank 2 team heal card. |

## Psychubes

|  | [春风满马](https://www.bilibili.com/video/BV1uC41157Td/) |
| --- | --- |
| Tip | Dawn Is Coming, her exclusive Psychube, suits her best: its Healing Done stat and its passive, which heals allies when the wearer casts a single-target buff, both fit her. |
| Reason | It is too narrow: besides her, probably only 6 in a survival slot can use it, since other arcanists with single-target buffs lack healing and healers lack single-target buffs. |
| Tip | New players should not build it yet; give her Laughter and Laughter from the tutorial, which is strong and fits any healer. |
| Tip | Take the Hard Journey at high Amplify, or Her Second Life even at Amplify 0, also works for her for the time being. |

## Resonance

|  | [春风满马](https://www.bilibili.com/video/BV1uC41157Td/) |
| --- | --- |
| Reason | She uses a U-shaped Resonance, has fair Critical Technique and deals no damage, so DMG Bonus is useless to her. |
| Tip | For the most healing, build her Resonance on ATK and crit, with as much defence as fits. |
| Tip | Her HP and both DEF stats are low, so a survival layout for staying on the field also works. |
| Tip | Worked out from real figures, her highest-healing Resonance takes ATK as the main stat and crit as the second. |
| Reason | Her Insight 3 heal cannot crit, but the heal of Wordless Song can. |

## Teams

|  | [春风满马](https://www.bilibili.com/video/BV1uC41157Td/) |
| --- | --- |
| Tip | She fits any team as a healer, but for the main damage dealer prefer one with Mental DMG, a Eureka bar and a kit that rewards ranked-up incantations. |
| Tip | For the sub damage dealer or support, one that gives allies high-rank cards is best, so they get the extra damage of Song of Passion. |
| Tip | Failing that, pick buffs that do not overlap her two Songs, such as DMG Bonus; since her DEF is low, one who adds team survival is better still. |
| Tip | For a team of four, take any of the three teams above and add one general sub damage dealer or support, such as Pickles, Necrologist, Avgust, An-an Lee, Shamane, Sonetto or even Darley Clatter. |
| Tip | Avoid putting Isolde in the same team as her where you can. |
| Reason | Isolde buffs Reality DMG while Vila buffs Mental DMG, and the Intermezzo of Isolde gets no extra damage from her Song. |
| Reason | Above all, the Preignition Isolde puts on Vila never turns into Burn, as Vila never attacks, so Isolde loses part of her gain for good and her 三部曲 grows more slowly. |

### Marcus + 6 + Vila

|  | 春风满马 |
| --- | --- |
| Members | [Marcus](/arcanists/marcus/) + [Vila](/arcanists/vila/) + [6](/arcanists/6/) |
| Note | Marcus deals the damage, Vila buffs and heals, and 6 ranks up incantations and adds buffs and debuffs. |
| Reason | These three are a perfect match. |
| Reason | Vila and 6 meet the condition for Marcus to gain Perusal; Marcus ranks up her own incantations and 6 ranks them up steadily for her, so Marcus triggers Perusal and gets the extra damage of Song of Passion. |
| Reason | Song of Inspiration gives Marcus Eureka +1, which helps her reach high-rank incantations, and Moxie +1, which helps her avoid overflowing Moxie. |
| Reason | The buff and debuff sets of 6 barely overlap her crit buffs; the one that does, lowering enemy Critical DEF, makes the crits of Marcus hit harder instead of diluting them, and the sets also ease the team's HP pressure. |
| Reason | 6 also has a Eureka bar, so Song of Inspiration is not wasted once Marcus is full on Moxie or Eureka. |
| Tip | The Ultimate of 6 deals high damage, so before it, move her Song onto 6 with Beating Heart. |
| Tip | With Vila in the team, give Marcus a crit Resonance. |

### Kaalaa Baunaa + 6 + Vila

|  | 春风满马 |
| --- | --- |
| Members | [Kaalaa Baunaa](/arcanists/kaalaa-baunaa/) + [Vila](/arcanists/vila/) + [6](/arcanists/6/) |
| Note | Kaalaa Baunaa takes the place of Marcus as the damage dealer; Vila and 6 keep their roles. |
| Tip | Without Marcus, use this variant of the team above. |
| Reason | After her Ultimate, Kaalaa Baunaa follows up with an incantation, usually rank 2 or 3, which gets 120% to 200% extra damage from Song of Passion. |
| Reason | Her kit rewards rank-ups, she plays by moving and merging cards, and 6 ranks up incantations, so she gets the high extra damage often in a fight. |
| Reason | She has no Eureka bar, but her very high Critical Technique makes the 30% Critical Rate more dependable for her than for Marcus, and with a crit Psychube she nearly always crits. |

### Melania + any Mental sub damage dealer + Vila

|  | 春风满马 |
| --- | --- |
| Members | [Melania](/arcanists/melania/) or [Charlie](/arcanists/charlie/) or [37](/arcanists/37/) + [Vila](/arcanists/vila/) + [Regulus](/arcanists/regulus/) or [Pickles](/arcanists/pickles/) or [Necrologist](/arcanists/necrologist/) or [Avgust](/arcanists/avgust/) |
| Note | Melania, Charlie at Portrait 3 or above, or 37 deals the damage; Vila buffs and heals; the third slot is a Mental sub damage dealer, with Necrologist for hard stages. |
| Tip | This is for a player who has Vila but neither Marcus nor 6. |
| Reason | Melania has no Eureka bar and her Ultimate gets no extra damage, but she is a rare Ultimate-based Mental main damage dealer whose kit rewards rank-ups and who plays by moving and merging cards. |
| Tip | Any other Mental main damage dealer can take her slot, such as Charlie at Portrait 3 or above, or 37. |
| Tip | Anyone works as the Mental sub damage dealer: Regulus, who gains much from crits, Pickles, who also adds high DMG Bonus, or in hard stages Necrologist, who adds damage and saves allies from death. |
| Tip | Avgust is also worth considering for that slot. |

## Card play

|  | [春风满马](https://www.bilibili.com/video/BV1uC41157Td/) |
| --- | --- |
| Tip | In short fights such as Limbo, start from 3 Moxie, move one of her cards and cast Beating Heart on turn 1 to reach 5 Moxie, so her Ultimate comes on turn 2. |
| Tip | In long fights such as Mane's Bulletin there is no hurry: cast Beating Heart on turn 1, again on turn 3, and her Ultimate on turn 4 for Rusalka. |
| Tip | Do not force Rusalka to cover every turn. |
| Reason | This differs from the Array of Getian, which itself gives high DMG Bonus and feeds the Eureka his main attack runs on, so the Array is worth keeping up at all times. |
| Reason | The extra heals of Wordless Song and Insight 3 are not always needed, and Song of Inspiration gains less than it seems when its target has no Eureka bar, stage buffs overflow Moxie, or a boss forces idle turns. |
| Reason | What is worth chasing is the uptime of Song of Passion, with its high crit buffs and extra damage. |
| Reason | More Rusalka uptime only comes from charging her Ultimate faster, but more Song of Passion uptime has a shortcut. |
| Tip | Give the target Song of Generosity the turn before her Ultimate, so the Ultimate turns its last turn into a 2-turn Song of Passion, then renew Song of Passion in the last turn of Rusalka. |
