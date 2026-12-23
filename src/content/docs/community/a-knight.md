---
title: "A Knight guide"
description: "The strength and play of A Knight were evaluated by 春风满马 in version 1.0."
aliases:
  - "未鏽鎧攻略"
  - "ナイト攻略"
  - "A 나이트 공략"
  - "未锈铠攻略"
appliesTo: "Version 1.0, CN server; 1 guide by 春风满马 (Bilibili, published 2023-06-12; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未来1999】拒绝刮痧！未锈铠低塑造全面评测丨循环教学 定位 技能 组合搭配 实战环境 (Bilibili, 春风满马, 2023-06-12)"
    url: https://www.bilibili.com/video/BV1Yh4y1R7aN/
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

|  | [春风满马](https://www.bilibili.com/video/BV1Yh4y1R7aN/) |
| --- | --- |
| Tip | A Knight is a damage dealer who can fill either the main or the sub damage dealer slot. |
| Tip | Do not keep him as the fourth, substitute member: Insight 3 costs too much early on for a bench seat, and you cannot know whether the damage dealer or the healer will fall. |
| Reason | As a sub damage dealer in hard content, he takes the slot of a counter pick, an arcanist who answers the stage's mechanics. |
| Reason | At Insight 2 as the main damage dealer in hard content, his low multipliers cannot bring HP down, so he gets no Moxie either: a vicious circle. |
| Reason | As a sub damage dealer he mostly gives the main damage dealer no immediate boost and lacks damage of his own, so he adds little in hard content. |
| Tip | He doubles as a gauge of stage difficulty: once his kills stop flowing it is a hard fight, and if forcing it with Bkornblume fails, switch to a counter plan. |
| Reason | Tested as a sub damage dealer in Limbo, he is tough, and nothing more. |
| Reason | Whenever his level and stats far exceed the enemies', not only in resource stages, he grows stronger as the fight goes on. |
| Reason | He need not play second fiddle as a sub damage dealer: he is strong, tough and hits hard, finishing Penetration after Insight 3 is what counts, and the Insight 2 damage reduction keeps him alive longer rather than holding back his damage. |
| Tip | In hard content give him a main damage slot; he is no weaker than other damage dealers there. |
| Reason | His weaknesses: low opening damage, weak single-target burst, unremarkable finishing damage before Insight 3, and heavy investment needs. |
| Reason | Standing outside the cycle of the four Afflatus is not a flaw: in most cases he is an all-purpose damage dealer against all four, while a dealer like Lilya can be wiped out by the Afflatus that beats her. |
| Reason | He is not weak, but he consumes many resources, feels weak early, must reach Insight 3 and needs some thought in play. |
| Tip | In stages where you have a damage dealer with Afflatus advantage, pick that dealer; he is the best main damage dealer for a second team, as he can carry any stage. |
| Reason | Centurion and Lilya are already good at Insight 2 and grow fast, but his one step to Insight 3 gains more than theirs. |
| Reason | At Insight 2 Lv. 50 he tested worse than Centurion and Lilya, Centurion above all; his strong range is Insight 3, and if that does not suit you, damage dealers with Afflatus advantage such as those two are a fine choice. |

## Incantations and Insight

|  | [春风满马](https://www.bilibili.com/video/BV1Yh4y1R7aN/) |
| --- | --- |
| Reason | Justice gives up some multiplier to refill Moxie on a kill: in easy stages crowded with weak enemies it is very likely to refill, while in hard content such as Limbo the enemies do not die easily. |
| Reason | From rank 2, Glory trades some multiplier for Moxie: counting move, merge and play, most arcanists gain 3 Moxie from two actions while he gains 4, which keeps his Ultimate frequent. |
| Reason | His Ultimate and Justice both pay off most when he finishes off enemies at low HP. |
| Reason | The Rousing Morale that After AD 778 grants all allies on a kill is a plain team buff and one of the strongest damage buffs players can get. |
| Reason | Mercy at Insight 1 works like an execute, raising his damage as the enemy loses HP; it is a big boost in either damage slot and fierce with his Moxie on kills. |
| Reason | Insight 2 gives him DMG Taken reduction where dealers such as Lilya and Centurion gain Critical or ATK: double-edged, as his high stats plus the reduction keep him steady but leave him fewer damage stats. |
| Reason | Insight 3 raises his Penetration Rate as the enemy loses HP, greatly increasing his finishing power and damage. |
| Tip | Insight 3 Penetration is very strong; with the right Resonance and Psychube, getting him past his weak opening quickly is the key. |
| Tip | Raise him to Insight 3 without fail. |

## Psychubes

|  | [春风满马](https://www.bilibili.com/video/BV1Yh4y1R7aN/) |
| --- | --- |
| Tip | In easy stages crowded with weak enemies, such as resource stages, he can be the main damage dealer with Brave New World, the best Psychube for him in normal cases. |
| Reason | With it he kills fast, regains Moxie fast and casts his Ultimate fast, with a large damage boost. |
| Tip | Under heavy survival pressure, when turns go to the healer and supports, Hopscotch is the other choice and suits many situations. |
| Tip | A sub damage dealer build with Her Second Life, healing through his Ultimate to ease the team's pressure, exists but is strongly not recommended. |
| Tip | Among 5-star Psychubes, Yearning Desire raises his damage further, provided teammates apply Stats Down and Neg Status. |

## Resonance

|  | [春风满马](https://www.bilibili.com/video/BV1Yh4y1R7aN/) |
| --- | --- |
| Tip | His Resonance, at level 9 or 10, goes one of two ways: Critical Rate and Critical DMG, or as much ATK as possible. |
| Reason | Worked out from the expected damage of his skills, the Critical layout is the better of the two. |
| Tip | Adjust his Resonance to the stage, but never pick DMG Bonus for him. |
| Reason | He already gets DMG Bonus from many sources, and supports add more of it. |
| Tip | In both recommended teams, his Resonance puts Critical first and ATK second. |

## Teams

|  | [春风满马](https://www.bilibili.com/video/BV1Yh4y1R7aN/) |
| --- | --- |
| Reason | His weak point is not his damage but his teammates: his damage ramps up so slowly that they fall first. |
| Tip | Build the team to keep teammates alive while its damage keeps pace with his slow start; the bluntest fix is raising his investment as high as possible. |
| Reason | In Limbo, with investment level with the enemies, who deals the damage matters less than answering the stage's mechanics, as long as you are not at an Afflatus disadvantage, deal damage and keep the team alive. |
| Tip | Bring counter picks for the stage's mechanics and he deals heavy damage with ease; making him a sub damage dealer costs you one of those picks. |
| Reason | Rather than main and sub damage dealers, arcanists are better split into damage, utility and healing, utility meaning anything that restricts enemies, debuffs them or buffs your side. |
| Reason | Druvis III, Ms. NewBabel and, in some stages, even Eternity serve as utility, all aimed at breaking the stage's mechanics. |
| Tip | In hard content, with the healer slot fixed, fill the remaining slot with a fitting counter pick. |
| Reason | Merged Glory gives 4 Moxie the moment it is played and his Ultimates keep coming; as long as the team holds and the counters are in place, his damage pays off richly. |
| Tip | Regulus at Insight 3 is a versatile counter pick with damage and Moxie reduction who sets up his kills, an excellent partner for him. |
| Tip | In easy fights main or sub does not matter, so play whichever deals more; in hard fights give him a counter pick, and at equal Insight 3 he matches a regular damage dealer. |
| Tip | For the healer, Balloon Party is preferred over Sotheby, though this is a matter of taste. |
| Reason | Sotheby uses up too many turns and easily breaks his rhythm. |
| Reason | Counter picks matter in every team, and their worth depends on what they do, not on their rarity. |
| Reason | A team of Eternity, him and Bkornblume is fine at low investment but not advised for hard content. |
| Reason | A team of Necrologist, Tooth Fairy and him works, and Necrologist is very useful where dispelling is needed, though she is not really a healer; for more damage take Bkornblume. |
| Reason | Paired with Voyager, he cannot keep finishing enemies off and her counters alone hit too rarely, though the pair works and is fun to play. |

### Recommended team 1

|  | 春风满马 |
| --- | --- |
| Members | [A Knight](/arcanists/a-knight/) + [Bkornblume](/arcanists/bkornblume/) |
| Note | A Knight is the main damage dealer, Bkornblume adds damage and DEF Down, and the healer slot takes any healer. |
| Reason | The team holds up fairly in hard fights, with extra damage, DEF Down and a healer, and tears through resource stages. |
| Reason | He survives well on Insight 2 and his stats, but Bkornblume is fragile, so the team slows down as too many turns go to healing. |
| Tip | The slot of Bkornblume can take another counter pick, such as a dispeller where the stage calls for one. |
| Reason | With him as the main damage dealer, the team is more than enough for easy fights but short in hard ones. |
| Tip | His damage is explosive, but pair him with a teammate who deals real damage, main or sub, to set up targets for him to finish. |

### Recommended team 2

|  | 春风满马 |
| --- | --- |
| Members | [A Knight](/arcanists/a-knight/) |
| Note | A Knight is the sub damage dealer, the carry slot takes any damage dealer with Afflatus advantage for the stage, such as Centurion or Lilya, and the healer slot takes any healer. |
| Reason | Its strength in hard fights is moderate: he holds up, and at Insight 3 he crushes enemies once their HP drops a little. |
| Reason | Survival is no better than in the first team and not as high as one might expect: he lacks the Disarm or Silence cards of a usual sub damage dealer and survival-and-damage cards like the second incantation of Sonetto, so his only utility is his Ultimate. |
| Reason | Among sub damage dealers he leans toward adding damage and finishing enemies off. |

## Card play

|  | [春风满马](https://www.bilibili.com/video/BV1Yh4y1R7aN/) |
| --- | --- |
| Tip | Against low-HP enemies with his Ultimate or two Justice cards in hand: cast After AD 778 in turn 1, then in turn 2 move one Justice onto the other to merge it and play it with the second action, so the kill refills Moxie for another Ultimate next turn. |
| Reason | If that Ultimate kills and grants Rousing Morale while he carries Brave New World, the Justice hit reaches a 525% multiplier, close to some arcanists' single-target Ultimates. |
| Tip | Whether to merge Glory depends on the fight: whether you need his Ultimate now, whether team buffs will cover next turn's Ultimate, or whether a target you cannot kill needs softening first. |
| Tip | When you can, redraw at the start for two Glory cards to merge, add one Justice, and he casts his Ultimate in turn 2. |
| Tip | Merge Glory to rank 2 before playing it: 4 Moxie at once beats saving it for a 300% multiplier, and one more card of any kind fills his Moxie. |
| Tip | Merge Glory on purpose to build Moxie in turns where no kill is possible. |
| Reason | His opening hits feel weak; his real strength begins after the first Ultimate, and each hit after it hurts more. |
| Tip | Soften the enemies first with the DEF Down and first incantation of Bkornblume, so that his Ultimate is more likely to land kills. |
| Tip | His attacks need not always kill: take the kill when you can and the damage when you cannot, since his Ultimate comes so often. |
| Tip | When his Ultimate kills nothing, merge two Justice cards to finish a target and fill his Moxie again. |
| Tip | If you hold a single Justice and no Moxie, finish the target with that rank 1 Justice. |
| Tip | In hard fights his Ultimate comes slower, but play still turns on small Moxie combos: merge Justice to rank 2 when the enemy can be killed, and Glory to rank 2 when it cannot. |
