---
title: "Perchta guide"
description: "The strength and play of Perchta were evaluated by 春风满马 in version 4.1."
aliases:
  - "佩施塔攻略"
  - "ペルヒタ攻略"
  - "페르히타 공략"
appliesTo: "Version 4.1, CN server; 1 guide by 春风满马 (Bilibili and YouTube, published 2026-11-05; read 2026-12-01)"
lastVerified: 2026-12-01
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未來1999】超越盾輔的一擊線！佩施塔0塑造評測 | 技能講解 配隊實戰 心相共鳴 玩法要點 (YouTube, 春风满马, 2026-11-10)"
    url: https://www.youtube.com/watch?v=L15OTUB-ytw
  - title: "【重返未来1999】超越盾辅的一击线！佩施塔0塑造评测 | 技能讲解 配队实战 心相共鸣 玩法要点 (Bilibili, 春风满马, 2026-11-05)"
    url: https://www.bilibili.com/video/BV1DL446cEmx/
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

|  | [春风满马](https://www.youtube.com/watch?v=L15OTUB-ytw) |
| --- | --- |
| Tip | Perchta is a healer and survival arcanist made for 洞知 teams. |
| Reason | With 七友人 and 七友人守护, even frail arcanists such as Huntsworn Lilya and 37 with Euphoria fall to a single hit only above about 33,000 damage. |
| Reason | She covers damage, takes hits for the team, cleanses, blocks control and raises the one-hit threshold very high, a new kind of healer. |
| Reason | Her AP Free card each turn runs her own cycle without spending AP and clears her cards from the shared hand, in effect drawing cards, which no other ordinary survival arcanist does. |
| Reason | She stores up to 3 overflowing Moxie for the whole team, which smooths the cycles of Huntsworn Lilya and 37 with Euphoria, who overflow Moxie easily. |
| Reason | Her only general buff is 圆满结局 (20% DMG Bonus and 20% Critical DMG), weak for general use, but she keeps it on the whole team throughout with ease. |
| Reason | For 洞知 teams she adds 1 洞知点 per turn, 10% DMG Bonus and 7.5% Penetration Rate, and on average about 20% or more 洞知 Might. |
| Reason | Outside 洞知 teams she brings few buffs, yet keeping allies alive, freeing the hand with AP Free cards and storing Moxie keep her strong anywhere. |

## Incantations and Insight

|  | [春风满马](https://www.youtube.com/watch?v=L15OTUB-ytw) |
| --- | --- |
| Reason | Her Insight 1 passive alone gives the whole team 30% DMG Taken Reduction while she is on the field, a large cut to enemy damage. |
| Reason | 七友人守护 is hard to come by: the one on entry comes once, the Precognition passive restores it only 3 turns after it is spent, and the Ultimate restores it only after 七友人 has fallen, which is risky. |
| Tip | Do not let 七友人守护 be spent at moments that do not matter. |
| Reason | At about 16,500 max HP her second incantation heals only about 3,500: enough for allies under the cover of 七友人, too little for 七友人 itself. |
| Tip | Count on her Ultimate, not her second incantation, to restore the HP of 七友人. |
| Reason | The Genesis DMG of 砍创 stays negligible even when raised by repeat casts and her Ultimate; its point is the 洞知点 it yields. |
| Reason | At Insight 3, the extra Moxie at battle start brings her first Ultimate when 圆满结局 has one turn left, so the buff covers every 洞知 incantation. |

## Portrait

| Item | Gain ([春风满马](https://www.youtube.com/watch?v=L15OTUB-ytw)) | Conditions |
| --- | --- | --- |
| Portrait 1 | one of the levels to choose for extra strength | — |
| Portrait 2 | one of the levels to choose for extra strength | — |
| Portrait 5 | one of the levels to choose for extra strength | — |

|  | 春风满马 |
| --- | --- |
| Tip | Her mechanics are complete at Portrait 0, and Portraits add relatively little. |

## Psychubes

|  | [春风满马](https://www.youtube.com/watch?v=L15OTUB-ytw) |
| --- | --- |
| Tip | The Coffin of Purity, her exclusive Psychube, is a first choice. |
| Reason | It gives her high HP and 18% DMG Heal, a way to heal herself that also adds to the HP sharing of her second incantation. |
| Reason | Its 20% team buff to 洞知 Might is generous, but Huntsworn Lilya already has so much Might that its overall gain falls slightly behind Aurora After Winter. |
| Tip | Aurora After Winter is an equal first choice. |
| Reason | It also gives high HP, though her HP in battle ends up slightly lower than with her exclusive. |
| Reason | Its team buff needs Eureka, which 37 with Euphoria helps stack, if somewhat slowly. |
| Reason | Its 24% Critical DMG team buff brings slightly more in real fights than The Coffin of Purity. |
| Reason | The two Psychubes end up close, and Aurora After Winter fits more teams. |
| Tip | Without either, or with neither levelled, use Melodies Old and New, Belt It Out or Cracks in the Shell when the team needs buffs. |
| Tip | When the team needs protection, use The Fighter's Best Wishes, The Wandering Improviser or almost any high-HP Psychube instead. |

## Resonance

|  | [春风满马](https://www.youtube.com/watch?v=L15OTUB-ytw) |
| --- | --- |
| Reason | Her buffs do not scale with her own stats, and her protection depends only on her HP. |
| Tip | Build Resonance on HP first and damage reduction second. |
| Tip | For the Resonance Pattern, choose Overindulgence, which adds HP. |

## Teams

|  | [春风满马](https://www.youtube.com/watch?v=L15OTUB-ytw) |
| --- | --- |
| Reason | In a poison team, her AP Free card draw gives Ramona more cards and plays, enough for one more Ultimate. |
| Reason | In a Liang Yue team, her AP Free card draw gives Liang Yue more of his own cards, for more stacked buff cards and more of his attacks. |

### 洞知 team

|  | 春风满马 |
| --- | --- |
| Members | [Perchta](/arcanists/perchta/) + [Huntsworn Lilya](/arcanists/huntsworn-lilya/) + [37](/arcanists/37/) + [Rhiannon](/arcanists/rhiannon/) or [Shamane](/arcanists/shamane/) or [Ulrich](/arcanists/ulrich/) or [Drake](/arcanists/drake/) |
| Note | Huntsworn Lilya takes every 洞知点, 37 with Euphoria and the second support back her, and Perchta heals in place of J with Euphoria. |
| Reason | 37 with Euphoria also uses up 雪恨 stacks, but the stacks run out just as the 洞知 incantation of Perchta becomes free again. |
| Reason | Her 洞知 incantation triggers the chance of free skills of 37 with Euphoria, and the extra actions raise the damage of the exclusive Psychube and the finishing attack of Huntsworn Lilya. |
| Reason | With Perchta in place of J with Euphoria, Huntsworn Lilya and 37 hit harder and play more smoothly, thanks to more 洞知点, zero AP use and Moxie storage. |
| Reason | Huntsworn Lilya gets the card plays to cast more Ultimates, and the more frequent 洞知 incantations keep all of them enhanced. |
| Reason | More frequent 洞知 incantations speed up the Moxie of 37 with Euphoria, and the overflow that Perchta stores turns into more Ultimates for 37. |
| Tip | Without Rhiannon, take Shamane or Ulrich with Euphoria as the second support: they give high damage buffs at almost no investment, and their cards rarely clog the hand. |
| Tip | Drake also gives high damage buffs at low investment in the second support slot. |
| Tip | Place Drake after every 洞知 arcanist in the line-up, so the 体系容器 slot, which holds only one, goes to 洞知眼. |
| Reason | Auto battle covers the buffs better than before and reaches about 80% of manual play or more. |
| Tip | Played by hand, the card order can be loose: just have every buff in place before the 洞知 incantations start. |
| Tip | In turn 3, with 洞知点 near the cap, hold the Ultimate of Huntsworn Lilya until the next turn's 洞知 incantations have spent the points, relying on the Moxie storage of Perchta. |
| Reason | The team is easy to play: AP is plentiful and most steps of the fixed order take any card, so keeping the buffs covered is the one thing to watch. |
| Tip | Leave every 洞知点 to Huntsworn Lilya: Perchta and 37 cast their 洞知 incantations only once these are free. |
| Tip | Make sure the buff of 37 covers the finishing attack of Huntsworn Lilya, and her enhanced attacks where possible. |
| Tip | If the Genesis settlement of 37 happens to land on the 洞知 incantation of Perchta, that is fine as long as it does not take it from the finishing attack; it adds to the action count. |
| Reason | When the last attack of 37 triggers a free action of Perchta, her attack has to come before the finishing attack and takes the Genesis buff of 37. |

## Card play

|  | [春风满马](https://www.youtube.com/watch?v=L15OTUB-ytw) |
| --- | --- |
| Tip | One cast of her first incantation is enough: 砍创 is permanent, so it yields 1 洞知点 at the end of every enemy turn until the target leaves or it is dispelled. |
| Tip | Defeating the enemy that holds 砍创 and then casting her first incantation on another enemy yields an extra 洞知点 that turn, but this only raises her best case and rarely matters in real fights. |
| Tip | Play two incantations and then her Ultimate as a 3-turn cycle: with Insight 1 and 七友人 on the field, her first card each turn is AP Free, so each such incantation brings her 2 Moxie and such an Ultimate 1, exactly 5 in 3 turns. |
