---
title: "Jiu Niangzi (Boss)"
description: "Jiu Niangzi (Boss) is a Mineral boss that deals Reality DMG, met in Isle of Echoes."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "曲娘（首領）"
  - "曲娘（首领）"
  - "曲娘（ボス）"
  - "곡랑 (보스)"
  - "Jiu Niangzi"
  - "曲娘"
  - "곡랑"
sources:
  - title: "re1999-data, mainland client 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, tower_boss.json, tower_boss_episode.json, tower_boss_time.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, mainland client 113.0.1422: CharacterDataConfig.lua (the HP of an enemy)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data, mainland client 113.0.1422: TowerConfig.lua (Isle of Echoes)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/tower/config/TowerConfig.lua
  - title: "re1999-data, mainland client 113.0.1422: TowerEpisodeMo.lua (Isle of Echoes)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/tower/model/TowerEpisodeMo.lua
  - title: "re1999-data-global, global client 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, tower_boss.json, tower_boss_episode.json, tower_boss_time.json and the text in each language"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| Field | Value |
| --- | --- |
| Afflatus | Mineral |
| Damage | Reality |
| Met in | [Isle of Echoes](/enemies/isle-of-echoes/) |

## Stages

| Stage | Mode | Level | HP |
| --- | --- | --- | --- |
| Star of Misfortune SP-1 | Isle of Echoes | Insight III Level 45 | 336,000 |

## Skills

### Passive

**Contemplation**: When entering battle, gain 3 stacks of \[Liquor\]. At the end of the round, gain \[Liquor\] based on the number of \[Stats Up\], \[Pos Status\], \[Counter\], \[Shield\], and \[Channel\] statuses on all allies (gain 1 stack of \[Liquor\] for every 4 different types of these statuses, up to a maximum of 3 stacks; round down if there are not enough statuses present).

**Cheers**: After being attacked or healed, grant 1 stack of \[Liquor\] to self. At the start of the round, if holding 10 or more stacks of \[Liquor\], enter the \[Inebriated\] status for 1 round.

**Melting Snow Dance**: At the start of the round, if holding \[Fermented Essence\], gain 3 stacks of \[Fermented Essence\]; otherwise, gain 5 stacks of \[Fermented Essence\].

**Shaman's Rhythm**: After being attacked, lose 1 stack of \[Fermented Essence\]. At the end of the round, if holding \[Fermented Essence\], casts an ultimate.

**Feint and Strike**: Extra actions gain DMG Dealt +30%.

**Harmonic Movement**: AP +1. After the casting an ultimate, Moxie +2.

### Incantation

**Bottoms Up · Rank 1**: 1-target attack. Deals 160% Reality DMG. While in \[Liquor\] status, randomly consumes 1-3 stacks of \[Liquor\] for a follow-up attack. Deals Reality DMG +60% for each stack of \[Liquor\] consumed (Chance to consume 1/2/3 \[Liquor\]: 20%/40%/40%).

**Bottoms Up · Rank 2**: 1-target attack. Deals 240% Reality DMG. While in \[Liquor\] status, randomly consumes 1-3 stacks of \[Liquor\] for a follow-up attack. Deals Reality DMG +60% for each stack of \[Liquor\] consumed (Chance to consume 1/2/3 \[Liquor\]: 20%/40%/40%).

**Baijiu Ladle · Rank 1**: Self channel. Gains 3 stacks of \[Liquor\] and 1 stack of \[Cheers\]. Enters \[Tipsy\] for 1 round.

**Baijiu Ladle · Rank 2**: Self channel. Gains 6 stacks of \[Liquor\] and 1 stack of \[Cheers\]. Enters \[Tipsy\] for 1 round.

### Ultimate

**Baijiu and Mayhem**: Mass attack. Deals 350% Reality DMG. If less than 3 enemies are present, adds Reality DMG +100% for each missing enemy (up to +200%). If holding 6 or more \[Liquor\] before casting, spend 6 stacks of \[Liquor\] to grant Penetration Rate +100% to this attack. If holding less than 6 stacks of \[Liquor\] before casting, gain 6 stacks of \[Liquor\] and 2 stacks of \[Cheers\].

## Statuses

- **Liquor**: Jiu Niangzi's next damage incantation is enhanced (stackable, undispellable).
- **Counter**: Grants continuous Counter. Effect is triggered When the caster is attacked.
- **Shield**: Blocks certain DMG for a certain duration.
- **Inebriated**: After taking an action, cast a rank 1 incantation Bottoms Up as a follow-up attack on a random enemy.
- **Fermented Essence**: DMG Taken Reduction +5%, DMG Bonus +5% (undispellable, stackable).
- **Cheers**: When casting \[Bottoms Up\], increase both the minimum and maximum number of \[Liquor\] consumed by 1 stack. Consume all \[Liquor\] if there are not enough stacks (-1 stack after trigger).
- **Tipsy**: When this Channel status is active at the start of the round, cast rank 1 \[Bottoms Up\] on the enemy with the lowest HP percentage (when channeling, cannot act. Removed after being attacked by an Ultimate).

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Jiu Niangzi | 曲娘 | 曲娘 | 曲娘 | 곡랑 |
