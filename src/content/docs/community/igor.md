---
title: "Igor guide"
description: "The strength and play of Igor were evaluated by 春风满马 in version 3.3."
aliases:
  - "伊戈爾攻略"
  - "イゴール攻略"
  - "이고르 공략"
  - "伊戈尔攻略"
appliesTo: "Version 3.3, CN server; 1 guide by 春风满马 (Bilibili and YouTube, published 2026-01-01; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未來1999】子彈儀式？冷飯熱炒，儀式隊重回賽場！伊戈爾0塑造評測 丨機制解析 體系分析 配隊思路 心相選擇 共鳴擺放 (YouTube, 春风满马, 2026-01-11)"
    url: https://www.youtube.com/watch?v=MFUkjAZQsv4
  - title: "【重返未来1999】子弹仪式？冷饭热炒，仪式队重回赛场！伊戈尔0塑造评测 丨机制解析 体系分析 配队思路 心相选择 共鸣摆放 (Bilibili, 春风满马, 2026-01-01)"
    url: https://www.bilibili.com/video/BV1NKiGBeEPe/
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

|  | [春风满马](https://www.youtube.com/watch?v=MFUkjAZQsv4) |
| --- | --- |
| Tip | Igor is a Beast main damage dealer built on his Ultimate and on Bullets, with extra effects for Lopera and Moldir when they share his team. |
| Reason | He is tied to Lopera and Moldir in team building, but not locked to them. |
| Reason | He brings the long-dormant Ultimate team back into play, gives Lopera and Moldir a use at last, and lets an Ultimate team he leads close in on the four main team types. |
| Reason | His Ultimate team keeps the old Ultimate-team hand trouble in a worse form: the incantations he needs run short while Ultimate cards of Moldir sit in the hand. |

## Incantations and Insight

|  | [春风满马](https://www.youtube.com/watch?v=MFUkjAZQsv4) |
| --- | --- |
| Reason | With Lopera on the team, the extra Critical DMG his Insight 1 gives her becomes a team-wide Critical DMG buff through her Right on Target, and the extra Burn helps the target reach the 20 stacks that double that buff. |
| Reason | Because Lopera hands out Bullets with her Ultimate, her Bullet buffs no longer depend on where allies stand, and Igor gains one more Bullet type. |
| Reason | These extras matter to him: beyond stats and faster Moxie, the extra Bullet type from Lopera and the Shrapnel from Moldir raise his Ultimate damage. |
| Reason | He gets no Ultimate card and casts his Ultimate by himself at round end, so he needs neither of the things other Ultimate arcanists want: Ultimates that do not count toward the hand limit, and Simplified Ritual. |
| Reason | His Ultimate cannot be stopped by Control, ignores Dodge and has a huge multiplier: with 100 Shrapnel on the main target it reaches 4300% on that target alone, before the Ultimate Might from his Bullet types. |
| Reason | The Bullets from Night's Command do more than raise his Ultimate Might: their own effects buff him, and with all 6 types his attacks gain ATK, Critical Rate, Critical DMG and Penetration Rate and lower the target's Critical DEF by 20% and Reality DEF by 25%. |
| Reason | Unlike the similar passive of Recoleta, his Insight 1 also counts his own Ultimate, so from his second Ultimate on he needs only 7 more Moxie. |
| Tip | Since the default main target of his Ultimate is usually the enemy you want, use Undying Light mainly for Moxie and Shrapnel rather than for its Lock On. |
| Reason | In real fights, with his Ultimate firing on its own, Undying Light, his Insight 1 and Moldir together average only about 40 Shrapnel per Ultimate cycle. |
| Reason | With Lopera he can hold 8 Bullet types, so one Night's Command gives 8 War Simulation stacks, and his next Ultimate first adds 64% of all enemies' Shrapnel to the main target. |
| Reason | With War Simulation the main target's Shrapnel can climb to 80 or even 100 stacks. |

## Psychubes

|  | [春风满马](https://www.youtube.com/watch?v=MFUkjAZQsv4) |
| --- | --- |
| Tip | Across the Acheron, his exclusive Psychube, is the first choice. |
| Reason | At Amplification 5 it gives him up to 36% DMG Bonus and 32% Ultimate Might, a generous gain. |
| Reason | The full DMG Bonus needs 6 Bullet types on him, and the full Ultimate Might needs 4 Beast arcanists on the team. |
| Tip | Full stacks are not needed: with the two Beast teammates his passive wants, it already gives 24% Ultimate Might, and a fourth member who is not Beast brings more than the missing 8%. |
| Tip | Never-Ending Q&A and Spinning Yarns are alternatives. |
| Reason | The Final Roll, the exclusive of Recoleta, is not recommended: he spends Moxie before his Ultimate rather than after, so almost no Moxie is left to trigger it, and it is close to a Psychube with no effect. |

## Resonance

|  | [春风满马](https://www.youtube.com/watch?v=MFUkjAZQsv4) |
| --- | --- |
| Tip | With Flutterpage on the team, stack Critical Rate and Critical DMG to get the most from Adieu, Mother Earth. |
| Tip | Without Flutterpage, build Resonance on ATK first. |
| Tip | For the Resonance Pattern, choose Elucidation, which adds Ultimate Might. |

## Teams

|  | [春风满马](https://www.youtube.com/watch?v=MFUkjAZQsv4) |
| --- | --- |
| Reason | With Moldir the shortage of incantation cards gets worse, since she also depends heavily on The Future Reclaimed. |
| Reason | Of the Tuning options, First Melody can refresh enough incantations for both but is hampered by the Ultimates of Moldir that keep showing up in the hand, and Unfinished Tune does not mind those Ultimates but its card generation covers only one arcanist per round, so neither solves the shortage well. |

### Moldir and Lopera team

|  | 春风满马 |
| --- | --- |
| Members | [Igor](/arcanists/igor/) + [Moldir](/arcanists/moldir/) + [Lopera](/arcanists/lopera/) + [Marsha](/arcanists/marsha/) or [Fatutu](/arcanists/fatutu/) |
| Note | Igor deals the damage, Moldir feeds him Moxie and Shrapnel, Lopera buffs, and the last slot is Marsha, Fatutu or any survival arcanist. |
| Reason | His special effects finally let the Right on Target buffs of Lopera work in full. |
| Reason | With her exclusive Psychube The Third Commitment, Lopera gives 37% Incantation and Ultimate Might, 40% Critical Rate, nearly 60% Critical DMG, Bullet retention and up to 90% conversion of excess Critical Rate into Critical DMG. |
| Tip | Lopera is better seen as a buffer here, even though she heals one ally strongly. |
| Reason | With his help Moldir reaches 50 Readiness with ease and unlocks all of her buffs. |
| Reason | Moldir triggers her Ultimate as a riposte with The Future Reclaimed every 2 rounds, and with her Insight 3, his Moxie bonus and Passion Drain from The Past Shattered she also casts it often herself, feeding him Moxie and laying Shrapnel on all enemies. |
| Reason | In this team he keeps a steady cycle of one Ultimate per round, each cast landing on a target with many Shrapnel stacks. |
| Tip | For the last slot take Marsha when survival pressure is very high, or Fatutu when the team needs more buffs. |
| Reason | The single-target follow-up attacks of Fatutu also lay Shrapnel, and since his Ultimate is an extra action, it gets the large buffs of Fatutu. |

### Flutterpage team

|  | 春风满马 |
| --- | --- |
| Members | [Igor](/arcanists/igor/) + [Flutterpage](/arcanists/flutterpage/) + [Lopera](/arcanists/lopera/) + [Marsha](/arcanists/marsha/) |
| Note | Flutterpage takes the place of Moldir and turns the Critical stats from Lopera into DMG Bonus for Igor, and Marsha protects the team. |
| Reason | With Flutterpage his Ultimate cycle and Shrapnel stacking slow down. |
| Reason | Both the Critical Rate and the Critical DMG from Lopera count toward Adieu, Mother Earth of Flutterpage, so he gets a very large DMG Bonus from it and still deals strong damage. |
| Tip | Marsha is the best pick for the survival slot here. |
| Reason | Flutterpage is not Beast, so a Beast survival arcanist is preferred to keep his Insight 1 passive whole. |
| Reason | Against Plant enemies, which he has the advantage over, Flutterpage is at a disadvantage herself and needs the strong protection of Marsha. |

### Getian team

|  | 春风满马 |
| --- | --- |
| Members | [Igor](/arcanists/igor/) + [Moldir](/arcanists/moldir/) or [Melania](/arcanists/melania/) + [Getian](/arcanists/getian/) + [Fatutu](/arcanists/fatutu/) or [Marsha](/arcanists/marsha/) |
| Note | The narration offers this team to players without Moldir and without Lopera, while the card still lists Moldir first in slot 2; Melania and Getian, both with Euphoria, back Igor, with Fatutu or Marsha in the last slot. |
| Reason | Without the Bullet retention of Lopera, Night's Command does not give him enough Bullet stacks, so this team does worse in real fights than the teams with Lopera. |
| Tip | Here play Undying Light at most once every 3 rounds rather than every round, so his attacks do not use up too many Bullets. |

## Card play

|  | [春风满马](https://www.youtube.com/watch?v=MFUkjAZQsv4) |
| --- | --- |
| Reason | In any of these teams he leans hard on his incantation cards, because Night's Command adds so much Shrapnel through War Simulation and he cannot stack enough without it. |
| Reason | An Ultimate cast without War Simulation from Night's Command loses about 30% of its damage. |
