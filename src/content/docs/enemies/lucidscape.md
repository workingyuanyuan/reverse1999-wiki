---
title: "Lucidscape issues"
description: "Lucidscape issues 1 to 22 have 88 layers of two battles each, with 80 bosses."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Issues 20, 21 and 22 are in the mainland China client only."
lastVerified: 2026-12-09
aliases:
  - "醒夢域各期"
  - "醒梦域各期"
  - "明晰域の各期"
  - "각성 영역 회차"
  - "Lucidscape"
  - "醒夢域"
  - "醒梦域"
  - "明晰域"
  - "각성 영역"
sources:
  - title: "re1999-data, mainland client 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk_ver2.json, weekwalk_ver2_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, mainland client 113.0.1422: CharacterDataConfig.lua (the HP of an enemy)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data, mainland client 113.0.1422: WeekWalk_2HeartResultView.lua (Lucidscape)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk_2/view/WeekWalk_2HeartResultView.lua
  - title: "re1999-data-global, global client 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk_ver2.json, weekwalk_ver2_scene.json and the text in each language"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
tableOfContents: false
---
## Issue 1

| Layer | Battle | Boss | Afflatus | Damage | Level | HP |
| --- | --- | --- | --- | --- | --- | --- |
| EX-1 | 1 | [Jackalope](/enemies/bosses/jackalope/) | Star | Mental | Insight II Level 35 | 49,664 |
| EX-1 | 1 | [Winged Cat](/enemies/bosses/winged-cat/) | Star | Mental | Insight II Level 35 | 55,183 |
| EX-1 | 2 | [Groupbuncle](/enemies/bosses/groupbuncle/) | Mineral | Mental | Insight II Level 35 | 50,049 |
| EX-1 | 2 | [Lordbuncle](/enemies/bosses/lordbuncle/) | Mineral | Mental | Insight II Level 35 | 55,610 |
| EX-2 | 1 | [Concierge](/enemies/bosses/concierge/) | Mineral | Reality | Insight III Level 1 | 78,248 |
| EX-2 | 1 | [One of Etiquette](/enemies/bosses/one-of-etiquette/) | Beast | Mental | Insight III Level 1 | 80,425 |
| EX-2 | 2 | [Sweet Alliance](/enemies/bosses/sweet-alliance/) | Mineral | Mental | Insight III Level 1 | 75,063 |
| EX-2 | 2 | [Thorny Alliance](/enemies/bosses/thorny-alliance/) | Mineral | Reality | Insight III Level 1 | 79,284 |
| EX-3 | 1 | [Twinjavelin Etiquette](/enemies/bosses/twinjavelin-etiquette/) | Star | Reality | Insight III Level 20 | 81,018 |
| EX-3 | 1 | [Shamirs](/enemies/bosses/shamirs/) | Star | Reality | Insight III Level 20 | 85,451 |
| EX-3 | 1 | [Primitive Olitiau](/enemies/bosses/primitive-olitiau/) | Beast | Reality | Insight III Level 20 | 214,490 |
| EX-3 | 2 | [Groupbunclew](/enemies/bosses/groupbunclew/) | Mineral | Mental | Insight III Level 20 | 79,031 |
| EX-3 | 2 | [Wand Lady](/enemies/bosses/wand-lady/) | Mineral | Mental | Insight III Level 20 | 87,136 |
| EX-3 | 2 | ["The Brain" Security Robot](/enemies/bosses/the-brain-security-robot/) | Beast | Reality | Insight III Level 20 | 214,490 |
| EX-4 | 1 | [Condolencing Concierge](/enemies/bosses/condolencing-concierge/) | Beast | Mental | Insight III Level 45 | 105,855 |
| EX-4 | 1 | [Lordbuncoal](/enemies/bosses/lordbuncoal/) | Mineral | Mental | Insight III Level 45 | 303,222 |
| EX-4 | 1 | [Ptolemy, Sentinel Officer](/enemies/bosses/ptolemy-sentinel-officer/) | Beast | Reality | Insight III Level 45 | 499,872 |
| EX-4 | 2 | [Grouptoncle](/enemies/bosses/grouptoncle/) | Mineral | Mental | Insight III Level 45 | 106,675 |
| EX-4 | 2 | ["Someone's Reflection"](/enemies/bosses/someones-reflection/) | Spirit | Mental | Insight III Level 45 | 295,470 |
| EX-4 | 2 | [Legers the Dead](/enemies/bosses/legers-the-dead/) | Mineral | Reality | Insight III Level 45 | 514,574 |

## Issue 2

| Layer | Battle | Boss | Afflatus | Damage | Level | HP |
| --- | --- | --- | --- | --- | --- | --- |
| EX-1 | 1 | [Rock City Sweeper](/enemies/bosses/rock-city-sweeper/) | Mineral | Reality | Insight II Level 35 | 50,049 |
| EX-1 | 1 | [Rock City Archer](/enemies/bosses/rock-city-archer/) | Mineral | Reality | Insight II Level 35 | 55,777 |
| EX-1 | 2 | [Ziro Lizard](/enemies/bosses/ziro-lizard/) | Star | Reality | Insight II Level 35 | 51,596 |
| EX-1 | 2 | [Drunkard](/enemies/bosses/drunkard/) | Star | Reality | Insight II Level 35 | 55,348 |
| EX-2 | 1 | [Riverbank Thug](/enemies/bosses/riverbank-thug/) | Mineral | Reality | Insight III Level 1 | 79,179 |
| EX-2 | 1 | [Vigilant Guard](/enemies/bosses/vigilant-guard/) | Beast | Reality | Insight III Level 1 | 79,793 |
| EX-2 | 2 | [Engraver Shamirs](/enemies/bosses/engraver-shamirs/) | Star | Reality | Insight III Level 1 | 79,284 |
| EX-2 | 2 | [Green Lake Groupbuncle](/enemies/bosses/green-lake-groupbuncle/) | Plant | Mental | Insight III Level 1 | 78,854 |
| EX-3 | 1 | [Order of Enlightenment · Apprentice](/enemies/bosses/order-of-enlightenment-apprentice/) | Mineral | Reality | Insight III Level 20 | 85,451 |
| EX-3 | 1 | [Order of Enlightenment · Elite](/enemies/bosses/order-of-enlightenment-elite/) | Mineral | Reality | Insight III Level 20 | 87,916 |
| EX-3 | 1 | [Ragged Groom](/enemies/bosses/ragged-groom/) | Star | Reality | Insight III Level 20 | 218,855 |
| EX-3 | 2 | [Green Lake Lindwurm](/enemies/bosses/green-lake-lindwurm/) | Star | Reality | Insight III Level 20 | 74,066 |
| EX-3 | 2 | [Green Lake Winged Cat](/enemies/bosses/green-lake-winged-cat/) | Star | Mental | Insight III Level 20 | 92,572 |
| EX-3 | 2 | [Ferocious Wolf](/enemies/bosses/ferocious-wolf/) | Mineral | Reality | Insight III Level 20 | 227,870 |
| EX-4 | 1 | [Rock City Sniper](/enemies/bosses/rock-city-sniper/) | Mineral | Reality | Insight III Level 45 | 100,749 |
| EX-4 | 1 | [Rock City Punisher](/enemies/bosses/rock-city-punisher/) | Beast | Reality | Insight III Level 45 | 293,358 |
| EX-4 | 1 | [PigFace Jack](/enemies/bosses/pigface-jack/) | Mineral | Reality | Insight III Level 45 | 503,747 |
| EX-4 | 2 | [Swift Abraxas](/enemies/bosses/swift-abraxas/) | Star | Reality | Insight III Level 45 | 117,823 |
| EX-4 | 2 | [Leader of Abraxases](/enemies/bosses/leader-of-abraxases/) | Plant | Reality | Insight III Level 45 | 294,559 |
| EX-4 | 2 | [Tooth Fairy Queen](/enemies/bosses/tooth-fairy-queen/) | Star | Mental | Insight III Level 45 | 519,810 |

## Issue 3

| Layer | Battle | Boss | Afflatus | Damage | Level | HP |
| --- | --- | --- | --- | --- | --- | --- |
| EX-1 | 1 | [Groupbuncle](/enemies/bosses/groupbuncle/) | Mineral | Mental | Insight II Level 35 | 50,049 |
| EX-1 | 1 | [Lordbuncle](/enemies/bosses/lordbuncle/) | Mineral | Mental | Insight II Level 35 | 65,620 |
| EX-1 | 2 | [Concierge](/enemies/bosses/concierge/) | Intellect | Reality | Insight II Level 35 | 54,631 |
| EX-1 | 2 | [One of Etiquette](/enemies/bosses/one-of-etiquette/) | Intellect | Mental | Insight II Level 35 | 56,219 |
| EX-2 | 1 | [Shamirs](/enemies/bosses/shamirs/) | Star | Reality | Insight III Level 1 | 99,105 |
| EX-2 | 1 | [Primitive Olitiau](/enemies/bosses/primitive-olitiau/) | Star | Reality | Insight III Level 1 | 93,152 |
| EX-2 | 2 | [Thorny Alliance](/enemies/bosses/thorny-alliance/) | Spirit | Reality | Insight III Level 1 | 79,284 |
| EX-2 | 2 | Shielded Security | Spirit | Reality | Insight III Level 1 | 92,498 |
| EX-3 | 1 | [Order of Enlightenment · Apprentice](/enemies/bosses/order-of-enlightenment-apprentice/) | Star | Reality | Insight III Level 20 | 85,451 |
| EX-3 | 1 | [Order of Enlightenment · Elite](/enemies/bosses/order-of-enlightenment-elite/) | Mineral | Reality | Insight III Level 20 | 98,905 |
| EX-3 | 1 | [Leader of Abraxases](/enemies/bosses/leader-of-abraxases/) | Mineral | Reality | Insight III Level 20 | 284,838 |
| EX-3 | 2 | [Tripodero](/enemies/bosses/tripodero/) | Beast | Reality | Insight III Level 20 | 91,158 |
| EX-3 | 2 | [Ziro Lizard](/enemies/bosses/ziro-lizard/) | Beast | Reality | Insight III Level 20 | 91,158 |
| EX-3 | 2 | [Extermination-type Robot](/enemies/bosses/extermination-type-robot/) | Intellect | Reality | Insight III Level 20 | 257,202 |
| EX-4 | 1 | [Rock City Sniper](/enemies/bosses/rock-city-sniper/) | Spirit | Reality | Insight III Level 45 | 151,124 |
| EX-4 | 1 | [Rock City Punisher](/enemies/bosses/rock-city-punisher/) | Mineral | Reality | Insight III Level 45 | 333,362 |
| EX-4 | 1 | [Sootikiki](/enemies/bosses/sootikiki/) | Mineral | Mental | Insight III Level 45 | 529,276 |
| EX-4 | 2 | [Order of Enlightenment · Elderly Woman](/enemies/bosses/order-of-enlightenment-elderly-woman/) | Intellect | Reality | Insight III Level 45 | 155,943 |
| EX-4 | 2 | [Leader of Abraxases](/enemies/bosses/leader-of-abraxases/) | Spirit | Reality | Insight III Level 45 | 329,213 |
| EX-4 | 2 | [Tripodero](/enemies/bosses/tripodero/) | Intellect | Reality | Insight III Level 45 | 524,866 |

## Issue 4

| Layer | Battle | Boss | Afflatus | Damage | Level | HP |
| --- | --- | --- | --- | --- | --- | --- |
| EX-1 | 1 | [Ziro Lizard](/enemies/bosses/ziro-lizard/) | Intellect | Reality | Insight II Level 35 | 56,286 |
| EX-1 | 1 | [Thorny Alliance](/enemies/bosses/thorny-alliance/) | Intellect | Reality | Insight II Level 35 | 58,752 |
| EX-1 | 2 | [Drummer](/enemies/bosses/drummer/) | Plant | Reality | Insight II Level 35 | 56,286 |
| EX-1 | 2 | [One of Etiquette](/enemies/bosses/one-of-etiquette/) | Plant | Mental | Insight II Level 35 | 56,219 |
| EX-2 | 1 | [Vigilant Guard](/enemies/bosses/vigilant-guard/) | Spirit | Reality | Insight III Level 1 | 79,793 |
| EX-2 | 1 | [Riverbank Thug](/enemies/bosses/riverbank-thug/) | Intellect | Reality | Insight III Level 1 | 79,179 |
| EX-2 | 2 | [Engraver Shamirs](/enemies/bosses/engraver-shamirs/) | Plant | Reality | Insight III Level 1 | 79,284 |
| EX-2 | 2 | [Oak Processionary Moth](/enemies/bosses/oak-processionary-moth/) | Beast | Reality | Insight III Level 1 | 79,793 |
| EX-3 | 1 | [Mutant Rats](/enemies/bosses/mutant-rats/) | Intellect | Reality | Insight III Level 20 | 121,056 |
| EX-3 | 1 | [Extermination-type Robot](/enemies/bosses/extermination-type-robot/) | Spirit | Reality | Insight III Level 20 | 122,170 |
| EX-3 | 1 | [Comala Prisoner](/enemies/bosses/comala-prisoner/) | Spirit | Reality | Insight III Level 20 | 316,124 |
| EX-3 | 2 | [Ushuaia Gendarme](/enemies/bosses/ushuaia-gendarme/) | Plant | Reality | Insight III Level 20 | 158,062 |
| EX-3 | 2 | [Ushuaia Gendarme](/enemies/bosses/ushuaia-gendarme/) | Beast | Reality | Insight III Level 20 | 148,132 |
| EX-3 | 2 | [Order of Enlightenment · Elite](/enemies/bosses/order-of-enlightenment-elite/) | Plant | Reality | Insight III Level 20 | 329,686 |
| EX-4 | 1 | [The Unknown Beyond](/enemies/bosses/the-unknown-beyond/) | Spirit | Mental | Insight III Level 45 | 213,351 |
| EX-4 | 1 | [Regular Space Force](/enemies/bosses/regular-space-force/) | Intellect | Reality | Insight III Level 45 | 410,189 |
| EX-4 | 1 | [Ferocious Wolf](/enemies/bosses/ferocious-wolf/) | Intellect | Reality | Insight III Level 45 | 623,772 |
| EX-4 | 2 | [Mirny Garrison Sentry](/enemies/bosses/mirny-garrison-sentry/) | Plant | Reality | Insight III Level 45 | 235,647 |
| EX-4 | 2 | [Rock City Sniper](/enemies/bosses/rock-city-sniper/) | Beast | Reality | Insight III Level 45 | 415,591 |
| EX-4 | 2 | [Comala Jailer](/enemies/bosses/comala-jailer/) | Plant | Reality | Insight III Level 45 | 615,438 |

## Issue 5

| Layer | Battle | Boss | Afflatus | Damage | Level | HP |
| --- | --- | --- | --- | --- | --- | --- |
| EX-1 | 1 | [Shamirs](/enemies/bosses/shamirs/) | Plant | Reality | Insight II Level 35 | 58,752 |
| EX-1 | 1 | [Thorny Alliance](/enemies/bosses/thorny-alliance/) | Plant | Reality | Insight II Level 35 | 58,752 |
| EX-1 | 2 | [Groupbuncle](/enemies/bosses/groupbuncle/) | Spirit | Mental | Insight II Level 35 | 50,049 |
| EX-1 | 2 | [Lordbuncle](/enemies/bosses/lordbuncle/) | Intellect | Mental | Insight II Level 35 | 55,610 |
| EX-2 | 1 | [Rock City Sweeper](/enemies/bosses/rock-city-sweeper/) | Plant | Reality | Insight III Level 1 | 78,854 |
| EX-2 | 1 | [Dependable Defender](/enemies/bosses/dependable-defender/) | Beast | Reality | Insight III Level 1 | 84,487 |
| EX-2 | 2 | [Sweet Alliance](/enemies/bosses/sweet-alliance/) | Intellect | Mental | Insight III Level 1 | 75,063 |
| EX-2 | 2 | [Lordbuncoal](/enemies/bosses/lordbuncoal/) | Spirit | Mental | Insight III Level 1 | 88,093 |
| EX-3 | 1 | [Order of Enlightenment · Elite](/enemies/bosses/order-of-enlightenment-elite/) | Intellect | Reality | Insight III Level 20 | 153,853 |
| EX-3 | 1 | [Ragged Groom](/enemies/bosses/ragged-groom/) | Plant | Reality | Insight III Level 20 | 194,538 |
| EX-3 | 1 | [Bride of May](/enemies/bosses/bride-of-may/) | Beast | Mental | Insight III Level 20 | 351,249 |
| EX-3 | 2 | [Extermination-type Robot](/enemies/bosses/extermination-type-robot/) | Plant | Reality | Insight III Level 20 | 154,321 |
| EX-3 | 2 | [Regular Space Force](/enemies/bosses/regular-space-force/) | Spirit | Reality | Insight III Level 20 | 205,106 |
| EX-3 | 2 | ["The Brain" Security Robot](/enemies/bosses/the-brain-security-robot/) | Intellect | Reality | Insight III Level 20 | 348,547 |
| EX-4 | 1 | [Slime Trianglist](/enemies/bosses/slime-trianglist/) | Intellect | Mental | Insight III Level 45 | 249,508 |
| EX-4 | 1 | [Divination Sprite](/enemies/bosses/divination-sprite/) | Plant | Mental | Insight III Level 45 | 455,766 |
| EX-4 | 1 | [Sootikiki](/enemies/bosses/sootikiki/) | Beast | Mental | Insight III Level 45 | 661,595 |
| EX-4 | 2 | [Grouptoncle](/enemies/bosses/grouptoncle/) | Plant | Mental | Insight III Level 45 | 213,351 |
| EX-4 | 2 | [Leader of Abraxases](/enemies/bosses/leader-of-abraxases/) | Spirit | Reality | Insight III Level 45 | 450,502 |
| EX-4 | 2 | [PigFace Jack](/enemies/bosses/pigface-jack/) | Intellect | Reality | Insight III Level 45 | 666,724 |

## Issue 6

| Layer | Battle | Boss | Afflatus | Damage | Level | HP |
| --- | --- | --- | --- | --- | --- | --- |
| EX-1 | 1 | [Ragged Groom](/enemies/bosses/ragged-groom/) | Intellect | Reality | Insight II Level 35 | 50,049 |
| EX-1 | 1 | [Sweet Alliance](/enemies/bosses/sweet-alliance/) | Intellect | Mental | Insight II Level 35 | 57,172 |
| EX-1 | 2 | [Order of Enlightenment · Apprentice](/enemies/bosses/order-of-enlightenment-apprentice/) | Beast | Reality | Insight II Level 35 | 58,752 |
| EX-1 | 2 | [Rock City Sweeper](/enemies/bosses/rock-city-sweeper/) | Mineral | Reality | Insight II Level 35 | 60,059 |
| EX-2 | 1 | [Groupbuncoal](/enemies/bosses/groupbuncoal/) | Spirit | Mental | Insight III Level 1 | 79,284 |
| EX-2 | 1 | [Green Lake Kingbuncle](/enemies/bosses/green-lake-kingbuncle/) | Intellect | Mental | Insight III Level 1 | 81,358 |
| EX-2 | 2 | [Dependable Defender](/enemies/bosses/dependable-defender/) | Beast | Reality | Insight III Level 1 | 78,854 |
| EX-2 | 2 | [Rock City Punisher](/enemies/bosses/rock-city-punisher/) | Mineral | Reality | Insight III Level 1 | 78,854 |
| EX-3 | 1 | [Concierge](/enemies/bosses/concierge/) | Intellect | Reality | Insight III Level 20 | 156,846 |
| EX-3 | 1 | [One of Etiquette](/enemies/bosses/one-of-etiquette/) | Beast | Mental | Insight III Level 20 | 208,333 |
| EX-3 | 1 | [Sootikiki](/enemies/bosses/sootikiki/) | Mineral | Mental | Insight III Level 20 | 348,547 |
| EX-3 | 2 | [Green Lake Lindwurm](/enemies/bosses/green-lake-lindwurm/) | Mineral | Reality | Insight III Level 20 | 148,132 |
| EX-3 | 2 | [Green Lake Winged Cat](/enemies/bosses/green-lake-winged-cat/) | Spirit | Mental | Insight III Level 20 | 199,386 |
| EX-3 | 2 | [Ferocious Wolf](/enemies/bosses/ferocious-wolf/) | Intellect | Reality | Insight III Level 20 | 356,047 |
| EX-4 | 1 | [Slime Trianglist](/enemies/bosses/slime-trianglist/) | Intellect | Mental | Insight III Level 45 | 233,914 |
| EX-4 | 1 | [Primitive Olitiau](/enemies/bosses/primitive-olitiau/) | Beast | Reality | Insight III Level 45 | 514,574 |
| EX-4 | 1 | [A Weird Garbage Bag](/enemies/bosses/a-weird-garbage-bag/) | Mineral | Mental | Insight III Level 45 | 711,172 |
| EX-4 | 2 | [Swift Abraxas](/enemies/bosses/swift-abraxas/) | Mineral | Reality | Insight III Level 45 | 220,919 |
| EX-4 | 2 | [Leader of Abraxases](/enemies/bosses/leader-of-abraxases/) | Intellect | Reality | Insight III Level 45 | 519,810 |
| EX-4 | 2 | [Tooth Fairy Queen](/enemies/bosses/tooth-fairy-queen/) | Beast | Mental | Insight III Level 45 | 710,407 |

## Issue 7

| Layer | Battle | Boss | Afflatus | Damage | Level | HP |
| --- | --- | --- | --- | --- | --- | --- |
| EX-1 | 1 | [Drummer](/enemies/bosses/drummer/) | Mineral | Reality | Insight II Level 35 | 56,286 |
| EX-1 | 1 | [One of Etiquette](/enemies/bosses/one-of-etiquette/) | Mineral | Mental | Insight II Level 35 | 58,752 |
| EX-1 | 2 | [Tramp](/enemies/bosses/tramp/) | Star | Reality | Insight II Level 35 | 56,286 |
| EX-1 | 2 | [Rock City Sniper](/enemies/bosses/rock-city-sniper/) | Star | Reality | Insight II Level 35 | 56,219 |
| EX-2 | 1 | Shielded Security | Beast | Reality | Insight III Level 1 | 79,793 |
| EX-2 | 1 | [Leader of Abraxases](/enemies/bosses/leader-of-abraxases/) | Beast | Reality | Insight III Level 1 | 79,179 |
| EX-2 | 2 | [One of Etiquette](/enemies/bosses/one-of-etiquette/) | Star | Mental | Insight III Level 1 | 79,284 |
| EX-2 | 2 | [Order of Enlightenment · Elite](/enemies/bosses/order-of-enlightenment-elite/) | Star | Reality | Insight III Level 1 | 79,793 |
| EX-3 | 1 | [Vigilant Guard](/enemies/bosses/vigilant-guard/) | Mineral | Reality | Insight III Level 20 | 121,056 |
| EX-3 | 1 | [Riverbank Thug](/enemies/bosses/riverbank-thug/) | Mineral | Reality | Insight III Level 20 | 122,170 |
| EX-3 | 1 | [Extermination-type Robot](/enemies/bosses/extermination-type-robot/) | Mineral | Reality | Insight III Level 20 | 316,124 |
| EX-3 | 2 | Shielded Security | Star | Reality | Insight III Level 20 | 158,062 |
| EX-3 | 2 | [Order of Enlightenment · Apprentice](/enemies/bosses/order-of-enlightenment-apprentice/) | Star | Reality | Insight III Level 20 | 148,132 |
| EX-3 | 2 | [Order of Enlightenment · Elite](/enemies/bosses/order-of-enlightenment-elite/) | Star | Reality | Insight III Level 20 | 329,686 |
| EX-4 | 1 | [Templar Axeman](/enemies/bosses/templar-axeman/) | Mineral | Reality | Insight III Level 45 | 192,015 |
| EX-4 | 1 | [Templar Commander](/enemies/bosses/templar-commander/) | Mineral | Reality | Insight III Level 45 | 369,170 |
| EX-4 | 1 | [Cult Soldier](/enemies/bosses/cult-soldier/) | Mineral | Reality | Insight III Level 45 | 530,206 |
| EX-4 | 2 | ["Athenian"](/enemies/bosses/athenian/) | Star | Reality | Insight III Level 45 | 212,082 |
| EX-4 | 2 | ["Craftsman"](/enemies/bosses/craftsman/) | Star | Reality | Insight III Level 45 | 374,031 |
| EX-4 | 2 | [Templar Axeman](/enemies/bosses/templar-axeman/) | Star | Reality | Insight III Level 45 | 523,122 |

## Issue 8

| Layer | Battle | Boss | Afflatus | Damage | Level | HP |
| --- | --- | --- | --- | --- | --- | --- |
| EX-1 | 1 | [Drummer](/enemies/bosses/drummer/) | Beast | Reality | Insight II Level 35 | 49,664 |
| EX-1 | 1 | [One of Etiquette](/enemies/bosses/one-of-etiquette/) | Beast | Mental | Insight II Level 35 | 55,183 |
| EX-1 | 2 | [Sweet Alliance](/enemies/bosses/sweet-alliance/) | Spirit | Mental | Insight II Level 35 | 50,049 |
| EX-1 | 2 | [Thorny Alliance](/enemies/bosses/thorny-alliance/) | Spirit | Reality | Insight II Level 35 | 55,610 |
| EX-2 | 1 | [Jackalope](/enemies/bosses/jackalope/) | Beast | Mental | Insight III Level 1 | 78,248 |
| EX-2 | 1 | [Winged Cat](/enemies/bosses/winged-cat/) | Beast | Mental | Insight III Level 1 | 80,425 |
| EX-2 | 2 | [Riverbank Thug](/enemies/bosses/riverbank-thug/) | Spirit | Reality | Insight III Level 1 | 79,284 |
| EX-2 | 2 | [Leader of Abraxases](/enemies/bosses/leader-of-abraxases/) | Spirit | Reality | Insight III Level 1 | 75,063 |
| EX-3 | 1 | [Drunkard](/enemies/bosses/drunkard/) | Beast | Reality | Insight III Level 20 | 150,018 |
| EX-3 | 1 | [Robot Type I](/enemies/bosses/robot-type-i/) | Beast | Reality | Insight III Level 20 | 250,451 |
| EX-3 | 1 | [Extermination-type Robot](/enemies/bosses/extermination-type-robot/) | Beast | Reality | Insight III Level 20 | 454,490 |
| EX-3 | 2 | [Order of Enlightenment · Elite](/enemies/bosses/order-of-enlightenment-elite/) | Spirit | Reality | Insight III Level 20 | 150,018 |
| EX-3 | 2 | [Premonition of Falling](/enemies/bosses/premonition-of-falling/) | Spirit | Mental | Insight III Level 20 | 257,136 |
| EX-3 | 2 | [Comala Prisoner](/enemies/bosses/comala-prisoner/) | Spirit | Reality | Insight III Level 20 | 454,490 |
| EX-4 | 1 | [Rock City Sniper](/enemies/bosses/rock-city-sniper/) | Beast | Reality | Insight III Level 45 | 305,855 |
| EX-4 | 1 | [Rock City Sweeper](/enemies/bosses/rock-city-sweeper/) | Beast | Reality | Insight III Level 45 | 603,222 |
| EX-4 | 1 | [Tripodero](/enemies/bosses/tripodero/) | Beast | Reality | Insight III Level 45 | 859,872 |
| EX-4 | 2 | [Manus Vindictae - Scout​](/enemies/bosses/manus-vindictae-scout/) | Spirit | Reality | Insight III Level 45 | 306,675 |
| EX-4 | 2 | [Manus Vindictae - Scout​](/enemies/bosses/manus-vindictae-scout/) | Spirit | Reality | Insight III Level 45 | 605,470 |
| EX-4 | 2 | ["The Crusher"](/enemies/bosses/the-crusher/) | Spirit | Reality | Insight III Level 45 | 854,574 |

## Issue 9

| Layer | Battle | Boss | Afflatus | Damage | Level | HP |
| --- | --- | --- | --- | --- | --- | --- |
| EX-1 | 1 | [Groupbuncle](/enemies/bosses/groupbuncle/) | Spirit | Mental | Insight II Level 35 | 55,054 |
| EX-1 | 1 | [Engraver Shamirs](/enemies/bosses/engraver-shamirs/) | Spirit | Reality | Insight II Level 35 | 58,752 |
| EX-1 | 2 | [Sweet Alliance](/enemies/bosses/sweet-alliance/) | Plant | Mental | Insight II Level 35 | 52,407 |
| EX-1 | 2 | [Thorny Alliance](/enemies/bosses/thorny-alliance/) | Plant | Reality | Insight II Level 35 | 55,227 |
| EX-2 | 1 | Shielded Security | Spirit | Reality | Insight III Level 1 | 79,284 |
| EX-2 | 1 | [Extermination-type Robot](/enemies/bosses/extermination-type-robot/) | Intellect | Reality | Insight III Level 1 | 79,829 |
| EX-2 | 2 | [Tooth Fairy Queen](/enemies/bosses/tooth-fairy-queen/) | Plant | Mental | Insight III Level 1 | 80,484 |
| EX-2 | 2 | [Etiquette](/enemies/bosses/etiquette/) | Plant | Mental | Insight III Level 1 | 80,425 |
| EX-3 | 1 | [Qi Xing](/enemies/bosses/qi-xing/) | Spirit | Reality | Insight III Level 20 | 140,759 |
| EX-3 | 1 | [Primitive Olitiau](/enemies/bosses/primitive-olitiau/) | Intellect | Reality | Insight III Level 20 | 241,302 |
| EX-3 | 1 | [Leader of Abraxases](/enemies/bosses/leader-of-abraxases/) | Plant | Reality | Insight III Level 20 | 506,378 |
| EX-3 | 2 | [Order of Enlightenment · Elite](/enemies/bosses/order-of-enlightenment-elite/) | Plant | Reality | Insight III Level 20 | 144,781 |
| EX-3 | 2 | [PigFace Jack](/enemies/bosses/pigface-jack/) | Spirit | Reality | Insight III Level 20 | 243,172 |
| EX-3 | 2 | ["Mountain"](/enemies/bosses/mountain/) | Intellect | Reality | Insight III Level 20 | 506,734 |
| EX-4 | 1 | [Sootikiki](/enemies/bosses/sootikiki/) | Spirit | Mental | Insight III Level 45 | 304,334 |
| EX-4 | 1 | [Lordbuncoal](/enemies/bosses/lordbuncoal/) | Intellect | Mental | Insight III Level 45 | 608,668 |
| EX-4 | 1 | [Deputy Chief Elden](/enemies/bosses/deputy-chief-elden/) | Plant | Reality | Insight III Level 45 | 952,698 |
| EX-4 | 2 | [Comala Jailer](/enemies/bosses/comala-jailer/) | Plant | Reality | Insight III Level 45 | 304,334 |
| EX-4 | 2 | [Regular Space Force](/enemies/bosses/regular-space-force/) | Spirit | Reality | Insight III Level 45 | 39,695 |
| EX-4 | 2 | [Ushuaia Gendarme](/enemies/bosses/ushuaia-gendarme/) | Intellect | Reality | Insight III Level 45 | 952,698 |

## Issue 10

| Layer | Battle | Boss | Afflatus | Damage | Level | HP |
| --- | --- | --- | --- | --- | --- | --- |
| EX-1 | 1 | [Ziro Lizard](/enemies/bosses/ziro-lizard/) | Plant | Reality | Insight II Level 35 | 56,286 |
| EX-1 | 1 | [Drunkard](/enemies/bosses/drunkard/) | Plant | Reality | Insight II Level 35 | 56,286 |
| EX-1 | 2 | [Rock City Sweeper](/enemies/bosses/rock-city-sweeper/) | Spirit | Reality | Insight II Level 35 | 56,055 |
| EX-1 | 2 | [Rock City Archer](/enemies/bosses/rock-city-archer/) | Intellect | Reality | Insight II Level 35 | 56,723 |
| EX-2 | 1 | [Groupbuncle](/enemies/bosses/groupbuncle/) | Plant | Mental | Insight III Level 1 | 79,981 |
| EX-2 | 1 | [Lordbuncle](/enemies/bosses/lordbuncle/) | Plant | Mental | Insight III Level 1 | 80,106 |
| EX-2 | 2 | [Jackalope](/enemies/bosses/jackalope/) | Star | Mental | Insight III Level 1 | 79,366 |
| EX-2 | 2 | [Green Lake Winged Cat](/enemies/bosses/green-lake-winged-cat/) | Intellect | Mental | Insight III Level 1 | 80,605 |
| EX-3 | 1 | [Tripodero](/enemies/bosses/tripodero/) | Plant | Reality | Insight III Level 20 | 153,830 |
| EX-3 | 1 | [Leader of Abraxases](/enemies/bosses/leader-of-abraxases/) | Plant | Reality | Insight III Level 20 | 253,189 |
| EX-3 | 1 | [Extermination-type Robot](/enemies/bosses/extermination-type-robot/) | Spirit | Reality | Insight III Level 20 | 501,543 |
| EX-3 | 2 | [Grouptoncle](/enemies/bosses/grouptoncle/) | Star | Mental | Insight III Level 20 | 158,062 |
| EX-3 | 2 | [Divination Sprite](/enemies/bosses/divination-sprite/) | Intellect | Mental | Insight III Level 20 | 254,707 |
| EX-3 | 2 | [Lordbuncoal](/enemies/bosses/lordbuncoal/) | Intellect | Mental | Insight III Level 20 | 506,734 |
| EX-4 | 1 | [One of Etiquette](/enemies/bosses/one-of-etiquette/) | Plant | Mental | Insight III Level 45 | 304,641 |
| EX-4 | 1 | [Rock City Sniper](/enemies/bosses/rock-city-sniper/) | Plant | Reality | Insight III Level 45 | 604,496 |
| EX-4 | 1 | [Comala Prisoner](/enemies/bosses/comala-prisoner/) | Intellect | Reality | Insight III Level 45 | 952,698 |
| EX-4 | 2 | [Ushuaia Gendarme](/enemies/bosses/ushuaia-gendarme/) | Plant | Reality | Insight III Level 45 | 304,334 |
| EX-4 | 2 | [Ushuaia Gendarme](/enemies/bosses/ushuaia-gendarme/) | Star | Reality | Insight III Level 45 | 608,668 |
| EX-4 | 2 | ["The Crusher"](/enemies/bosses/the-crusher/) | Spirit | Reality | Insight III Level 45 | 952,698 |

## Issue 11

| Layer | Battle | Boss | Afflatus | Damage | Level | HP |
| --- | --- | --- | --- | --- | --- | --- |
| EX-1 | 1 | [Sweet Alliance](/enemies/bosses/sweet-alliance/) | Plant | Mental | Insight II Level 35 | 47,643 |
| EX-1 | 1 | [Thorny Alliance](/enemies/bosses/thorny-alliance/) | Plant | Reality | Insight II Level 35 | 58,752 |
| EX-1 | 2 | [Concierge](/enemies/bosses/concierge/) | Star | Reality | Insight II Level 35 | 49,664 |
| EX-1 | 2 | [Etiquette](/enemies/bosses/etiquette/) | Star | Mental | Insight II Level 35 | 47,643 |
| EX-2 | 1 | [Rock City Sweeper](/enemies/bosses/rock-city-sweeper/) | Plant | Reality | Insight III Level 1 | 78,854 |
| EX-2 | 1 | [Rock City Archer](/enemies/bosses/rock-city-archer/) | Plant | Reality | Insight III Level 1 | 74,474 |
| EX-2 | 2 | [Tooth Fairy Queen](/enemies/bosses/tooth-fairy-queen/) | Star | Mental | Insight III Level 1 | 74,522 |
| EX-2 | 2 | Shielded Security | Star | Reality | Insight III Level 1 | 71,489 |
| EX-3 | 1 | [Grouptoncle](/enemies/bosses/grouptoncle/) | Plant | Mental | Insight III Level 20 | 158,062 |
| EX-3 | 1 | [Lordbuncoal](/enemies/bosses/lordbuncoal/) | Plant | Mental | Insight III Level 20 | 253,189 |
| EX-3 | 1 | [Divination Sprite](/enemies/bosses/divination-sprite/) | Plant | Mental | Insight III Level 20 | 469,198 |
| EX-3 | 2 | [Green Lake Lindwurm](/enemies/bosses/green-lake-lindwurm/) | Star | Reality | Insight III Level 20 | 148,132 |
| EX-3 | 2 | [Green Lake Winged Cat](/enemies/bosses/green-lake-winged-cat/) | Star | Mental | Insight III Level 20 | 256,354 |
| EX-3 | 2 | [Ferocious Wolf](/enemies/bosses/ferocious-wolf/) | Star | Reality | Insight III Level 20 | 455,740 |
| EX-4 | 1 | [Wand Lady](/enemies/bosses/wand-lady/) | Plant | Mental | Insight III Level 45 | 367,553 |
| EX-4 | 1 | [Twinjavelin Etiquette](/enemies/bosses/twinjavelin-etiquette/) | Plant | Reality | Insight III Level 45 | 596,590 |
| EX-4 | 1 | [Ptolemy, Sentinel Officer](/enemies/bosses/ptolemy-sentinel-officer/) | Plant | Reality | Insight III Level 45 | 888,538 |
| EX-4 | 2 | [Comala Jailer](/enemies/bosses/comala-jailer/) | Star | Reality | Insight III Level 45 | 304,334 |
| EX-4 | 2 | [Legers the Dead](/enemies/bosses/legers-the-dead/) | Star | Reality | Insight III Level 45 | 606,445 |
| EX-4 | 2 | [PigFace Jack](/enemies/bosses/pigface-jack/) | Star | Reality | Insight III Level 45 | 860,074 |

## Issue 12

| Layer | Battle | Boss | Afflatus | Damage | Level | HP |
| --- | --- | --- | --- | --- | --- | --- |
| EX-1 | 1 | [Jackalope](/enemies/bosses/jackalope/) | Star | Mental | Insight II Level 35 | 54,631 |
| EX-1 | 1 | [Winged Cat](/enemies/bosses/winged-cat/) | Star | Mental | Insight II Level 35 | 55,183 |
| EX-1 | 2 | [Concierge](/enemies/bosses/concierge/) | Mineral | Reality | Insight II Level 35 | 55,624 |
| EX-1 | 2 | [Etiquette](/enemies/bosses/etiquette/) | Mineral | Mental | Insight II Level 35 | 55,266 |
| EX-2 | 1 | [Rock City Sweeper](/enemies/bosses/rock-city-sweeper/) | Star | Reality | Insight III Level 1 | 78,854 |
| EX-2 | 1 | [Rock City Archer](/enemies/bosses/rock-city-archer/) | Star | Reality | Insight III Level 1 | 74,474 |
| EX-2 | 2 | [Riverbank Thug](/enemies/bosses/riverbank-thug/) | Mineral | Reality | Insight III Level 1 | 78,733 |
| EX-2 | 2 | [Vigilant Guard](/enemies/bosses/vigilant-guard/) | Mineral | Reality | Insight III Level 1 | 76,601 |
| EX-3 | 1 | [Order of Enlightenment · Apprentice](/enemies/bosses/order-of-enlightenment-apprentice/) | Star | Reality | Insight III Level 20 | 154,682 |
| EX-3 | 1 | [Order of Enlightenment · Elite](/enemies/bosses/order-of-enlightenment-elite/) | Mineral | Reality | Insight III Level 20 | 253,367 |
| EX-3 | 1 | [Leader of Abraxases](/enemies/bosses/leader-of-abraxases/) | Star | Reality | Insight III Level 20 | 506,378 |
| EX-3 | 2 | [Shielded Security](/enemies/bosses/shielded-security/) | Mineral | Reality | Insight III Level 20 | 158,062 |
| EX-3 | 2 | [Police Officer](/enemies/bosses/police-officer/) | Beast | Reality | Insight III Level 20 | 253,367 |
| EX-3 | 2 | [Order of Enlightenment · Senile Fool](/enemies/bosses/order-of-enlightenment-senile-fool/) | Mineral | Reality | Insight III Level 20 | 506,406 |
| EX-4 | 1 | [Order of Enlightenment · Elderly Woman](/enemies/bosses/order-of-enlightenment-elderly-woman/) | Star | Reality | Insight III Level 45 | 309,286 |
| EX-4 | 1 | [Rock City Punisher](/enemies/bosses/rock-city-punisher/) | Mineral | Reality | Insight III Level 45 | 613,386 |
| EX-4 | 1 | [Sootikiki](/enemies/bosses/sootikiki/) | Star | Mental | Insight III Level 45 | 951,252 |
| EX-4 | 2 | [The Unknown Beyond](/enemies/bosses/the-unknown-beyond/) | Mineral | Mental | Insight III Level 45 | 306,693 |
| EX-4 | 2 | [Regular Space Force](/enemies/bosses/regular-space-force/) | Beast | Reality | Insight III Level 45 | 608,668 |
| EX-4 | 2 | [Ferocious Wolf](/enemies/bosses/ferocious-wolf/) | Mineral | Reality | Insight III Level 45 | 966,846 |

## Issue 13

| Layer | Battle | Boss | Afflatus | Damage | Level | HP |
| --- | --- | --- | --- | --- | --- | --- |
| EX-1 | 1 | [Rock City Sweeper](/enemies/bosses/rock-city-sweeper/) | Mineral | Reality | Insight II Level 35 | 55,054 |
| EX-1 | 1 | [Rock City Archer](/enemies/bosses/rock-city-archer/) | Mineral | Reality | Insight II Level 35 | 55,777 |
| EX-1 | 2 | [Shamirs](/enemies/bosses/shamirs/) | Spirit | Reality | Insight II Level 35 | 56,402 |
| EX-1 | 2 | [Primitive Olitiau](/enemies/bosses/primitive-olitiau/) | Spirit | Reality | Insight II Level 35 | 55,183 |
| EX-2 | 1 | [Vigilant Guard](/enemies/bosses/vigilant-guard/) | Mineral | Reality | Insight III Level 1 | 78,729 |
| EX-2 | 1 | [Riverbank Thug](/enemies/bosses/riverbank-thug/) | Mineral | Reality | Insight III Level 1 | 78,733 |
| EX-2 | 2 | [Concierge](/enemies/bosses/concierge/) | Spirit | Reality | Insight III Level 1 | 78,248 |
| EX-2 | 2 | [Twinjavelin Etiquette](/enemies/bosses/twinjavelin-etiquette/) | Spirit | Reality | Insight III Level 1 | 78,280 |
| EX-3 | 1 | [Green Lake Lindwurm](/enemies/bosses/green-lake-lindwurm/) | Mineral | Reality | Insight III Level 20 | 157,248 |
| EX-3 | 1 | [Green Lake Winged Cat](/enemies/bosses/green-lake-winged-cat/) | Beast | Mental | Insight III Level 20 | 256,354 |
| EX-3 | 1 | [Ferocious Wolf](/enemies/bosses/ferocious-wolf/) | Mineral | Reality | Insight III Level 20 | 505,587 |
| EX-3 | 2 | [Tripodero](/enemies/bosses/tripodero/) | Spirit | Reality | Insight III Level 20 | 159,527 |
| EX-3 | 2 | [Divination Sprite](/enemies/bosses/divination-sprite/) | Intellect | Mental | Insight III Level 20 | 254,707 |
| EX-3 | 2 | [Lordbuncoal](/enemies/bosses/lordbuncoal/) | Spirit | Mental | Insight III Level 20 | 506,378 |
| EX-4 | 1 | [Swift Abraxas](/enemies/bosses/swift-abraxas/) | Mineral | Reality | Insight III Level 45 | 309,286 |
| EX-4 | 1 | [Leader of Abraxases](/enemies/bosses/leader-of-abraxases/) | Beast | Reality | Insight III Level 45 | 606,445 |
| EX-4 | 1 | [Tooth Fairy Queen](/enemies/bosses/tooth-fairy-queen/) | Mineral | Mental | Insight III Level 45 | 952,985 |
| EX-4 | 2 | [Mirny Garrison Sentry](/enemies/bosses/mirny-garrison-sentry/) | Spirit | Reality | Insight III Level 45 | 309,286 |
| EX-4 | 2 | [Rock City Sniper](/enemies/bosses/rock-city-sniper/) | Intellect | Reality | Insight III Level 45 | 604,496 |
| EX-4 | 2 | [Deputy Chief Elden](/enemies/bosses/deputy-chief-elden/) | Spirit | Reality | Insight III Level 45 | 952,005 |

## Issue 14

| Layer | Battle | Boss | Afflatus | Damage | Level | HP |
| --- | --- | --- | --- | --- | --- | --- |
| EX-1 | 1 | [Vigilant Guard](/enemies/bosses/vigilant-guard/) | Star | Reality | Insight II Level 35 | 56,723 |
| EX-1 | 1 | [Riverbank Thug](/enemies/bosses/riverbank-thug/) | Star | Reality | Insight II Level 35 | 54,631 |
| EX-1 | 2 | [Groupbuncle](/enemies/bosses/groupbuncle/) | Spirit | Mental | Insight II Level 35 | 55,054 |
| EX-1 | 2 | [Lordbuncle](/enemies/bosses/lordbuncle/) | Spirit | Mental | Insight II Level 35 | 55,610 |
| EX-2 | 1 | [Rock City Sweeper](/enemies/bosses/rock-city-sweeper/) | Star | Reality | Insight III Level 1 | 78,854 |
| EX-2 | 1 | [Rock City Archer](/enemies/bosses/rock-city-archer/) | Star | Reality | Insight III Level 1 | 79,793 |
| EX-2 | 2 | [Drummer](/enemies/bosses/drummer/) | Spirit | Reality | Insight III Level 1 | 79,179 |
| EX-2 | 2 | [One of Etiquette](/enemies/bosses/one-of-etiquette/) | Spirit | Mental | Insight III Level 1 | 75,063 |
| EX-3 | 1 | [Green Lake Lindwurm](/enemies/bosses/green-lake-lindwurm/) | Star | Reality | Insight III Level 20 | 159,527 |
| EX-3 | 1 | [Green Lake Winged Cat](/enemies/bosses/green-lake-winged-cat/) | Mineral | Mental | Insight III Level 20 | 256,354 |
| EX-3 | 1 | [Ferocious Wolf](/enemies/bosses/ferocious-wolf/) | Star | Reality | Insight III Level 20 | 512,708 |
| EX-3 | 2 | [Mutant Rats](/enemies/bosses/mutant-rats/) | Spirit | Reality | Insight III Level 20 | 154,682 |
| EX-3 | 2 | [Extermination-type Robot](/enemies/bosses/extermination-type-robot/) | Intellect | Reality | Insight III Level 20 | 231,481 |
| EX-3 | 2 | [Comala Prisoner](/enemies/bosses/comala-prisoner/) | Spirit | Reality | Insight III Level 20 | 506,734 |
| EX-4 | 1 | [Swift Abraxas](/enemies/bosses/swift-abraxas/) | Star | Reality | Insight III Level 45 | 324,014 |
| EX-4 | 1 | [Leader of Abraxases](/enemies/bosses/leader-of-abraxases/) | Mineral | Reality | Insight III Level 45 | 606,445 |
| EX-4 | 1 | [Tooth Fairy Queen](/enemies/bosses/tooth-fairy-queen/) | Star | Mental | Insight III Level 45 | 952,985 |
| EX-4 | 2 | [The Unknown Beyond](/enemies/bosses/the-unknown-beyond/) | Spirit | Mental | Insight III Level 45 | 306,693 |
| EX-4 | 2 | [Regular Space Force](/enemies/bosses/regular-space-force/) | Intellect | Reality | Insight III Level 45 | 661,595 |
| EX-4 | 2 | [Ferocious Wolf](/enemies/bosses/ferocious-wolf/) | Spirit | Reality | Insight III Level 45 | 935,658 |

## Issue 15

| Layer | Battle | Boss | Afflatus | Damage | Level | HP |
| --- | --- | --- | --- | --- | --- | --- |
| EX-1 | 1 | [Drummer](/enemies/bosses/drummer/) | Plant | Reality | Insight II Level 35 | 56,286 |
| EX-1 | 1 | [One of Etiquette](/enemies/bosses/one-of-etiquette/) | Plant | Mental | Insight II Level 35 | 58,752 |
| EX-1 | 2 | [Tramp](/enemies/bosses/tramp/) | Beast | Reality | Insight II Level 35 | 56,286 |
| EX-1 | 2 | [Rock City Sniper](/enemies/bosses/rock-city-sniper/) | Beast | Reality | Insight II Level 35 | 56,219 |
| EX-2 | 1 | Shielded Security | Plant | Reality | Insight III Level 1 | 79,284 |
| EX-2 | 1 | [Extermination-type Robot](/enemies/bosses/extermination-type-robot/) | Plant | Reality | Insight III Level 1 | 79,829 |
| EX-2 | 2 | [Tooth Fairy Queen](/enemies/bosses/tooth-fairy-queen/) | Beast | Mental | Insight III Level 1 | 80,484 |
| EX-2 | 2 | [Etiquette](/enemies/bosses/etiquette/) | Beast | Mental | Insight III Level 1 | 80,425 |
| EX-3 | 1 | [Tripodero](/enemies/bosses/tripodero/) | Plant | Reality | Insight III Level 20 | 153,830 |
| EX-3 | 1 | [Leader of Abraxases](/enemies/bosses/leader-of-abraxases/) | Star | Reality | Insight III Level 20 | 253,189 |
| EX-3 | 1 | [Extermination-type Robot](/enemies/bosses/extermination-type-robot/) | Plant | Reality | Insight III Level 20 | 501,543 |
| EX-3 | 2 | [Grouptoncle](/enemies/bosses/grouptoncle/) | Beast | Mental | Insight III Level 20 | 158,062 |
| EX-3 | 2 | [Divination Sprite](/enemies/bosses/divination-sprite/) | Plant | Mental | Insight III Level 20 | 254,707 |
| EX-3 | 2 | [Lordbuncoal](/enemies/bosses/lordbuncoal/) | Beast | Mental | Insight III Level 20 | 506,734 |
| EX-4 | 1 | [Rock City Sniper](/enemies/bosses/rock-city-sniper/) | Plant | Reality | Insight III Level 45 | 305,855 |
| EX-4 | 1 | [Rock City Sweeper](/enemies/bosses/rock-city-sweeper/) | Star | Reality | Insight III Level 45 | 603,222 |
| EX-4 | 1 | [Tripodero](/enemies/bosses/tripodero/) | Plant | Reality | Insight III Level 45 | 859,872 |
| EX-4 | 2 | [Manus Vindictae - Scout​](/enemies/bosses/manus-vindictae-scout/) | Beast | Reality | Insight III Level 45 | 306,675 |
| EX-4 | 2 | [Manus Vindictae - Scout​](/enemies/bosses/manus-vindictae-scout/) | Plant | Reality | Insight III Level 45 | 605,470 |
| EX-4 | 2 | ["The Crusher"](/enemies/bosses/the-crusher/) | Beast | Reality | Insight III Level 45 | 854,574 |

## Issue 16

| Layer | Battle | Boss | Afflatus | Damage | Level | HP |
| --- | --- | --- | --- | --- | --- | --- |
| EX-1 | 1 | [Shamirs](/enemies/bosses/shamirs/) | Mineral | Reality | Insight II Level 35 | 58,752 |
| EX-1 | 1 | [Thorny Alliance](/enemies/bosses/thorny-alliance/) | Mineral | Reality | Insight II Level 35 | 58,752 |
| EX-1 | 2 | [Groupbuncle](/enemies/bosses/groupbuncle/) | Beast | Mental | Insight II Level 35 | 50,049 |
| EX-1 | 2 | [Lordbuncle](/enemies/bosses/lordbuncle/) | Beast | Mental | Insight II Level 35 | 55,610 |
| EX-2 | 1 | [Ragged Groom](/enemies/bosses/ragged-groom/) | Mineral | Reality | Insight III Level 1 | 75,073 |
| EX-2 | 1 | [Sweet Alliance](/enemies/bosses/sweet-alliance/) | Mineral | Mental | Insight III Level 1 | 85,758 |
| EX-2 | 2 | [Order of Enlightenment · Apprentice](/enemies/bosses/order-of-enlightenment-apprentice/) | Beast | Reality | Insight III Level 1 | 88,128 |
| EX-2 | 2 | [Rock City Sweeper](/enemies/bosses/rock-city-sweeper/) | Beast | Reality | Insight III Level 1 | 90,088 |
| EX-3 | 1 | [Concierge](/enemies/bosses/concierge/) | Mineral | Reality | Insight III Level 20 | 156,846 |
| EX-3 | 1 | [One of Etiquette](/enemies/bosses/one-of-etiquette/) | Beast | Mental | Insight III Level 20 | 208,333 |
| EX-3 | 1 | [Sootikiki](/enemies/bosses/sootikiki/) | Mineral | Mental | Insight III Level 20 | 522,820 |
| EX-3 | 2 | [Green Lake Lindwurm](/enemies/bosses/green-lake-lindwurm/) | Beast | Reality | Insight III Level 20 | 148,132 |
| EX-3 | 2 | [Green Lake Winged Cat](/enemies/bosses/green-lake-winged-cat/) | Plant | Mental | Insight III Level 20 | 199,386 |
| EX-3 | 2 | [Ferocious Wolf](/enemies/bosses/ferocious-wolf/) | Beast | Reality | Insight III Level 20 | 534,070 |
| EX-4 | 1 | [Sootikiki](/enemies/bosses/sootikiki/) | Mineral | Mental | Insight III Level 45 | 304,334 |
| EX-4 | 1 | [Lordbuncoal](/enemies/bosses/lordbuncoal/) | Beast | Mental | Insight III Level 45 | 608,668 |
| EX-4 | 1 | [Deputy Chief Elden](/enemies/bosses/deputy-chief-elden/) | Mineral | Reality | Insight III Level 45 | 952,698 |
| EX-4 | 2 | [Comala Jailer](/enemies/bosses/comala-jailer/) | Beast | Reality | Insight III Level 45 | 304,334 |
| EX-4 | 2 | [Regular Space Force](/enemies/bosses/regular-space-force/) | Plant | Reality | Insight III Level 45 | 595,425 |
| EX-4 | 2 | [Ushuaia Gendarme](/enemies/bosses/ushuaia-gendarme/) | Beast | Reality | Insight III Level 45 | 952,698 |

## Issue 17

| Layer | Battle | Boss | Afflatus | Damage | Level | HP |
| --- | --- | --- | --- | --- | --- | --- |
| EX-1 | 1 | [Drummer](/enemies/bosses/drummer/) | Plant | Reality | Insight II Level 35 | 56,286 |
| EX-1 | 1 | [One of Etiquette](/enemies/bosses/one-of-etiquette/) | Plant | Mental | Insight II Level 35 | 56,219 |
| EX-1 | 2 | [Rock City Sweeper](/enemies/bosses/rock-city-sweeper/) | Mineral | Reality | Insight II Level 35 | 50,049 |
| EX-1 | 2 | [Rock City Archer](/enemies/bosses/rock-city-archer/) | Mineral | Reality | Insight II Level 35 | 55,777 |
| EX-2 | 1 | [Shamirs](/enemies/bosses/shamirs/) | Plant | Reality | Insight III Level 1 | 78,752 |
| EX-2 | 1 | [Thorny Alliance](/enemies/bosses/thorny-alliance/) | Plant | Reality | Insight III Level 1 | 78,752 |
| EX-2 | 2 | [Dependable Defender](/enemies/bosses/dependable-defender/) | Mineral | Reality | Insight III Level 1 | 78,854 |
| EX-2 | 2 | [Rock City Punisher](/enemies/bosses/rock-city-punisher/) | Mineral | Reality | Insight III Level 1 | 78,854 |
| EX-3 | 1 | [Sootikiki](/enemies/bosses/sootikiki/) | Plant | Mental | Insight III Level 20 | 154,334 |
| EX-3 | 1 | [Lordbuncoal](/enemies/bosses/lordbuncoal/) | Intellect | Mental | Insight III Level 20 | 258,668 |
| EX-3 | 1 | [Deputy Chief Elden](/enemies/bosses/deputy-chief-elden/) | Plant | Reality | Insight III Level 20 | 502,698 |
| EX-3 | 2 | [Order of Enlightenment · Apprentice](/enemies/bosses/order-of-enlightenment-apprentice/) | Mineral | Reality | Insight III Level 20 | 155,451 |
| EX-3 | 2 | [Order of Enlightenment · Elite](/enemies/bosses/order-of-enlightenment-elite/) | Beast | Reality | Insight III Level 20 | 258,905 |
| EX-3 | 2 | [Leader of Abraxases](/enemies/bosses/leader-of-abraxases/) | Mineral | Reality | Insight III Level 20 | 504,838 |
| EX-4 | 1 | [Grouptoncle](/enemies/bosses/grouptoncle/) | Plant | Mental | Insight III Level 45 | 303,351 |
| EX-4 | 1 | [Leader of Abraxases](/enemies/bosses/leader-of-abraxases/) | Intellect | Reality | Insight III Level 45 | 600,502 |
| EX-4 | 1 | [PigFace Jack](/enemies/bosses/pigface-jack/) | Plant | Reality | Insight III Level 45 | 906,724 |
| EX-4 | 2 | [Slime Trianglist](/enemies/bosses/slime-trianglist/) | Mineral | Mental | Insight III Level 45 | 303,914 |
| EX-4 | 2 | [Primitive Olitiau](/enemies/bosses/primitive-olitiau/) | Beast | Reality | Insight III Level 45 | 604,574 |
| EX-4 | 2 | [A Weird Garbage Bag](/enemies/bosses/a-weird-garbage-bag/) | Mineral | Mental | Insight III Level 45 | 901,172 |

## Issue 18

| Layer | Battle | Boss | Afflatus | Damage | Level | HP |
| --- | --- | --- | --- | --- | --- | --- |
| EX-1 | 1 | [Rock City Sweeper](/enemies/bosses/rock-city-sweeper/) | Mineral | Reality | Insight II Level 35 | 56,286 |
| EX-1 | 1 | [Dependable Defender](/enemies/bosses/dependable-defender/) | Mineral | Reality | Insight II Level 35 | 58,752 |
| EX-1 | 2 | [Groupbuncle](/enemies/bosses/groupbuncle/) | Beast | Mental | Insight II Level 35 | 50,049 |
| EX-1 | 2 | [Lordbuncle](/enemies/bosses/lordbuncle/) | Beast | Mental | Insight II Level 35 | 65,620 |
| EX-2 | 1 | [Engraver Shamirs](/enemies/bosses/engraver-shamirs/) | Mineral | Reality | Insight III Level 1 | 79,284 |
| EX-2 | 1 | [Green Lake Groupbuncle](/enemies/bosses/green-lake-groupbuncle/) | Mineral | Mental | Insight III Level 1 | 78,854 |
| EX-2 | 2 | [Ziro Lizard](/enemies/bosses/ziro-lizard/) | Beast | Reality | Insight III Level 1 | 78,854 |
| EX-2 | 2 | [Thorny Alliance](/enemies/bosses/thorny-alliance/) | Beast | Reality | Insight III Level 1 | 78,752 |
| EX-3 | 1 | [Slime Trianglist](/enemies/bosses/slime-trianglist/) | Mineral | Mental | Insight III Level 20 | 153,914 |
| EX-3 | 1 | [Primitive Olitiau](/enemies/bosses/primitive-olitiau/) | Beast | Reality | Insight III Level 20 | 254,574 |
| EX-3 | 1 | [A Weird Garbage Bag](/enemies/bosses/a-weird-garbage-bag/) | Mineral | Mental | Insight III Level 20 | 501,172 |
| EX-3 | 2 | [Green Lake Lindwurm](/enemies/bosses/green-lake-lindwurm/) | Beast | Reality | Insight III Level 20 | 154,066 |
| EX-3 | 2 | [Green Lake Winged Cat](/enemies/bosses/green-lake-winged-cat/) | Spirit | Mental | Insight III Level 20 | 252,572 |
| EX-3 | 2 | [Ferocious Wolf](/enemies/bosses/ferocious-wolf/) | Beast | Reality | Insight III Level 20 | 507,870 |
| EX-4 | 1 | [Order of Enlightenment · Elite](/enemies/bosses/order-of-enlightenment-elite/) | Mineral | Reality | Insight III Level 45 | 303,853 |
| EX-4 | 1 | [Ragged Groom](/enemies/bosses/ragged-groom/) | Beast | Reality | Insight III Level 45 | 504,538 |
| EX-4 | 1 | [Bride of May](/enemies/bosses/bride-of-may/) | Mineral | Mental | Insight III Level 45 | 901,249 |
| EX-4 | 2 | [Rock City Sniper](/enemies/bosses/rock-city-sniper/) | Beast | Reality | Insight III Level 45 | 301,124 |
| EX-4 | 2 | [Rock City Punisher](/enemies/bosses/rock-city-punisher/) | Spirit | Reality | Insight III Level 45 | 603,362 |
| EX-4 | 2 | [Sootikiki](/enemies/bosses/sootikiki/) | Beast | Mental | Insight III Level 45 | 929,276 |

## Issue 19

| Layer | Battle | Boss | Afflatus | Damage | Level | HP |
| --- | --- | --- | --- | --- | --- | --- |
| EX-1 | 1 | [Shamirs](/enemies/bosses/shamirs/) | Beast | Reality | Insight II Level 35 | 58,752 |
| EX-1 | 1 | [Thorny Alliance](/enemies/bosses/thorny-alliance/) | Beast | Reality | Insight II Level 35 | 58,752 |
| EX-1 | 2 | [Drummer](/enemies/bosses/drummer/) | Plant | Reality | Insight II Level 35 | 56,286 |
| EX-1 | 2 | [One of Etiquette](/enemies/bosses/one-of-etiquette/) | Plant | Mental | Insight II Level 35 | 56,219 |
| EX-2 | 1 | [Rock City Sweeper](/enemies/bosses/rock-city-sweeper/) | Beast | Reality | Insight III Level 1 | 78,854 |
| EX-2 | 1 | [Dependable Defender](/enemies/bosses/dependable-defender/) | Beast | Reality | Insight III Level 1 | 84,487 |
| EX-2 | 2 | [Groupbuncoal](/enemies/bosses/groupbuncoal/) | Plant | Mental | Insight III Level 1 | 79,284 |
| EX-2 | 2 | [Green Lake Kingbuncle](/enemies/bosses/green-lake-kingbuncle/) | Plant | Mental | Insight III Level 1 | 81,358 |
| EX-3 | 1 | [Vigilant Guard](/enemies/bosses/vigilant-guard/) | Beast | Reality | Insight III Level 20 | 121,056 |
| EX-3 | 1 | [Riverbank Thug](/enemies/bosses/riverbank-thug/) | Intellect | Reality | Insight III Level 20 | 122,170 |
| EX-3 | 1 | [Extermination-type Robot](/enemies/bosses/extermination-type-robot/) | Beast | Reality | Insight III Level 20 | 316,124 |
| EX-3 | 2 | [Order of Enlightenment · Elite](/enemies/bosses/order-of-enlightenment-elite/) | Plant | Reality | Insight III Level 20 | 150,018 |
| EX-3 | 2 | [Premonition of Falling](/enemies/bosses/premonition-of-falling/) | Spirit | Mental | Insight III Level 20 | 257,136 |
| EX-3 | 2 | [Comala Prisoner](/enemies/bosses/comala-prisoner/) | Plant | Reality | Insight III Level 20 | 454,490 |
| EX-4 | 1 | [Manus Vindictae - Scout​](/enemies/bosses/manus-vindictae-scout/) | Beast | Reality | Insight III Level 45 | 306,675 |
| EX-4 | 1 | [Manus Vindictae - Scout​](/enemies/bosses/manus-vindictae-scout/) | Intellect | Reality | Insight III Level 45 | 605,470 |
| EX-4 | 1 | ["The Crusher"](/enemies/bosses/the-crusher/) | Beast | Reality | Insight III Level 45 | 854,574 |
| EX-4 | 2 | [Sootikiki](/enemies/bosses/sootikiki/) | Plant | Mental | Insight III Level 45 | 304,334 |
| EX-4 | 2 | [Lordbuncoal](/enemies/bosses/lordbuncoal/) | Spirit | Mental | Insight III Level 45 | 608,668 |
| EX-4 | 2 | [Deputy Chief Elden](/enemies/bosses/deputy-chief-elden/) | Plant | Reality | Insight III Level 45 | 952,698 |

## Issue 20 (Mainland China client only)

| Layer | Battle | Boss | Afflatus | Damage | Level | HP |
| --- | --- | --- | --- | --- | --- | --- |
| EX-1 | 1 | [褴褛新郎](/enemies/bosses/ragged-groom/) | Mineral | Reality | Insight II Level 35 | 50,049 |
| EX-1 | 1 | 柑橘魔精群 | Mineral | Mental | Insight II Level 35 | 57,172 |
| EX-1 | 2 | [启明会·见习者](/enemies/bosses/order-of-enlightenment-apprentice/) | Plant | Reality | Insight II Level 35 | 58,752 |
| EX-1 | 2 | [岩城扫除人](/enemies/bosses/rock-city-sweeper/) | Plant | Reality | Insight II Level 35 | 60,059 |
| EX-2 | 1 | 防暴警卫 | Mineral | Reality | Insight III Level 1 | 79,793 |
| EX-2 | 1 | [阿其翁头领](/enemies/bosses/leader-of-abraxases/) | Mineral | Reality | Insight III Level 1 | 79,179 |
| EX-2 | 2 | [礼乐者](/enemies/bosses/one-of-etiquette/) | Plant | Mental | Insight III Level 1 | 79,284 |
| EX-2 | 2 | [启明会·精英主义者](/enemies/bosses/order-of-enlightenment-elite/) | Plant | Reality | Insight III Level 1 | 79,793 |
| EX-3 | 1 | [奇星](/enemies/bosses/qi-xing/) | Mineral | Reality | Insight III Level 20 | 140,759 |
| EX-3 | 1 | [原生奥利图欧](/enemies/bosses/primitive-olitiau/) | Intellect | Reality | Insight III Level 20 | 241,302 |
| EX-3 | 1 | [阿其翁头领](/enemies/bosses/leader-of-abraxases/) | Mineral | Reality | Insight III Level 20 | 506,378 |
| EX-3 | 2 | [启明会·精英主义者](/enemies/bosses/order-of-enlightenment-elite/) | Plant | Reality | Insight III Level 20 | 144,781 |
| EX-3 | 2 | [猪脸杰克](/enemies/bosses/pigface-jack/) | Spirit | Reality | Insight III Level 20 | 243,172 |
| EX-3 | 2 | [“不可撼动者”](/enemies/bosses/mountain/) | Plant | Reality | Insight III Level 20 | 506,734 |
| EX-4 | 1 | [岩城狙击手](/enemies/bosses/rock-city-sniper/) | Mineral | Reality | Insight III Level 45 | 305,855 |
| EX-4 | 1 | [岩城扫除人](/enemies/bosses/rock-city-sweeper/) | Intellect | Reality | Insight III Level 45 | 603,222 |
| EX-4 | 1 | [特里波德罗](/enemies/bosses/tripodero/) | Mineral | Reality | Insight III Level 45 | 909,872 |
| EX-4 | 2 | [重塑之手·侦察兵](/enemies/bosses/manus-vindictae-scout/) | Plant | Reality | Insight III Level 45 | 306,675 |
| EX-4 | 2 | [重塑之手·侦察兵](/enemies/bosses/manus-vindictae-scout/) | Spirit | Reality | Insight III Level 45 | 605,470 |
| EX-4 | 2 | [“碾轧者”](/enemies/bosses/the-crusher/) | Plant | Reality | Insight III Level 45 | 904,574 |

## Issue 21 (Mainland China client only)

| Layer | Battle | Boss | Afflatus | Damage | Level | HP |
| --- | --- | --- | --- | --- | --- | --- |
| EX-1 | 1 | [沙米尔蠕虫](/enemies/bosses/shamirs/) | Plant | Reality | Insight II Level 35 | 58,752 |
| EX-1 | 1 | 仙人掌魔精群 | Plant | Reality | Insight II Level 35 | 58,752 |
| EX-1 | 2 | [卡邦克鲁群](/enemies/bosses/groupbuncle/) | Mineral | Mental | Insight II Level 35 | 50,049 |
| EX-1 | 2 | [卡邦克鲁之主](/enemies/bosses/lordbuncle/) | Mineral | Mental | Insight II Level 35 | 55,610 |
| EX-2 | 1 | [煤烟卡邦克鲁群](/enemies/bosses/groupbuncoal/) | Plant | Mental | Insight III Level 1 | 79,284 |
| EX-2 | 1 | [绿湖卡邦克鲁之主](/enemies/bosses/green-lake-kingbuncle/) | Plant | Mental | Insight III Level 1 | 81,358 |
| EX-2 | 2 | [踏实的防卫者](/enemies/bosses/dependable-defender/) | Mineral | Reality | Insight III Level 1 | 78,854 |
| EX-2 | 2 | [岩城圣裁人](/enemies/bosses/rock-city-punisher/) | Mineral | Reality | Insight III Level 1 | 78,854 |
| EX-3 | 1 | [警惕的卫兵](/enemies/bosses/vigilant-guard/) | Plant | Reality | Insight III Level 20 | 151,056 |
| EX-3 | 1 | [河岸暴徒](/enemies/bosses/riverbank-thug/) | Intellect | Reality | Insight III Level 20 | 252,170 |
| EX-3 | 1 | [清剿型机器人](/enemies/bosses/extermination-type-robot/) | Plant | Reality | Insight III Level 20 | 506,124 |
| EX-3 | 2 | 防暴警卫 | Mineral | Reality | Insight III Level 20 | 158,062 |
| EX-3 | 2 | [启明会·见习者](/enemies/bosses/order-of-enlightenment-apprentice/) | Spirit | Reality | Insight III Level 20 | 258,132 |
| EX-3 | 2 | [启明会·精英主义者](/enemies/bosses/order-of-enlightenment-elite/) | Mineral | Reality | Insight III Level 20 | 509,686 |
| EX-4 | 1 | [奇奇比翁](/enemies/bosses/sootikiki/) | Plant | Mental | Insight III Level 45 | 304,334 |
| EX-4 | 1 | [煤烟卡邦克鲁之主](/enemies/bosses/lordbuncoal/) | Intellect | Mental | Insight III Level 45 | 608,668 |
| EX-4 | 1 | [埃尔登警长](/enemies/bosses/deputy-chief-elden/) | Plant | Reality | Insight III Level 45 | 952,698 |
| EX-4 | 2 | [迅捷阿其翁](/enemies/bosses/swift-abraxas/) | Mineral | Reality | Insight III Level 45 | 304,334 |
| EX-4 | 2 | [正规宇宙军](/enemies/bosses/regular-space-force/) | Spirit | Reality | Insight III Level 45 | 609,695 |
| EX-4 | 2 | [特里波德罗](/enemies/bosses/tripodero/) | Mineral | Reality | Insight III Level 45 | 952,698 |

## Issue 22 (Mainland China client only)

| Layer | Battle | Boss | Afflatus | Damage | Level | HP |
| --- | --- | --- | --- | --- | --- | --- |
| EX-1 | 1 | [奇罗谷怪蜥](/enemies/bosses/ziro-lizard/) | Plant | Reality | Insight II Level 35 | 51,596 |
| EX-1 | 1 | [醉汉](/enemies/bosses/drunkard/) | Plant | Reality | Insight II Level 35 | 55,348 |
| EX-1 | 2 | [岩城扫除人](/enemies/bosses/rock-city-sweeper/) | Mineral | Reality | Insight II Level 35 | 50,049 |
| EX-1 | 2 | [岩城弓箭手](/enemies/bosses/rock-city-archer/) | Mineral | Reality | Insight II Level 35 | 55,777 |
| EX-2 | 1 | 仙人掌魔精群 | Plant | Reality | Insight III Level 1 | 100,284 |
| EX-2 | 1 | 防暴警卫 | Plant | Reality | Insight III Level 1 | 102,498 |
| EX-2 | 2 | [沙米尔蠕虫](/enemies/bosses/shamirs/) | Mineral | Reality | Insight III Level 1 | 109,105 |
| EX-2 | 2 | [原生奥利图欧](/enemies/bosses/primitive-olitiau/) | Mineral | Reality | Insight III Level 1 | 103,152 |
| EX-3 | 1 | [变异鼠群](/enemies/bosses/mutant-rats/) | Plant | Reality | Insight III Level 20 | 181,056 |
| EX-3 | 1 | [清剿型机器人](/enemies/bosses/extermination-type-robot/) | Intellect | Reality | Insight III Level 20 | 302,170 |
| EX-3 | 1 | [科马拉囚犯](/enemies/bosses/comala-prisoner/) | Plant | Reality | Insight III Level 20 | 606,124 |
| EX-3 | 2 | [乌斯怀亚宪兵](/enemies/bosses/ushuaia-gendarme/) | Mineral | Reality | Insight III Level 20 | 188,062 |
| EX-3 | 2 | [乌斯怀亚宪兵](/enemies/bosses/ushuaia-gendarme/) | Spirit | Reality | Insight III Level 20 | 308,132 |
| EX-3 | 2 | [启明会·精英主义者](/enemies/bosses/order-of-enlightenment-elite/) | Mineral | Reality | Insight III Level 20 | 609,686 |
| EX-4 | 1 | [黑脓敲击手](/enemies/bosses/slime-trianglist/) | Plant | Mental | Insight III Level 45 | 309,508 |
| EX-4 | 1 | [占卜妖精](/enemies/bosses/divination-sprite/) | Intellect | Mental | Insight III Level 45 | 605,766 |
| EX-4 | 1 | [奇奇比翁](/enemies/bosses/sootikiki/) | Plant | Mental | Insight III Level 45 | 1,001,595 |
| EX-4 | 2 | [纸箱卡邦克鲁群](/enemies/bosses/grouptoncle/) | Mineral | Mental | Insight III Level 45 | 303,351 |
| EX-4 | 2 | [阿其翁头领](/enemies/bosses/leader-of-abraxases/) | Spirit | Reality | Insight III Level 45 | 600,502 |
| EX-4 | 2 | [猪脸杰克](/enemies/bosses/pigface-jack/) | Mineral | Reality | Insight III Level 45 | 1,006,724 |
