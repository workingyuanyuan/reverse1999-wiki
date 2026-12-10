---
title: "Stellar Probe"
description: "Stellar Probe is a Mineral boss that deals Reality DMG, met in Isle of Echoes."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "星體勘測器"
  - "星体勘测器"
  - "星体観測機"
  - "천체 탐사기"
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
| Star of Misfortune 3 | Isle of Echoes | Insight III Level 1 | 104,321 |

## Skills

### Passive

**Escape Velocity**: At the end of the round, if carrying \[Shield\] or \[Counter\], gains \[Escape Velocity\] for 1 round.

### Incantation

**The Spotted · Rank 1**: 1-target attack. Deals 160% Reality DMG. If the target's current HP is above 50%, then deals 60% more Reality DMG.

**The Spotted · Rank 2**: 1-target attack. Deals 240% Reality DMG. If the target's current HP is above 50%, then deals 90% more Reality DMG.

**No Ill Intent · Rank 1**: Self counter. Enters \[Taunt\] and DMG Taken -40% for 1 round.

**No Ill Intent · Rank 2**: Self counter. Enters \[Taunt\] and DMG Taken -40% for 2 rounds.

### Ultimate

**Future Interstellar War: Prelude**: Mass attack. Deals 200% Reality DMG to all enemies. Inflicts \[Disarm\] and \[Silence\] for 1 round on the targets hit.

## Statuses

- **Shield**: Blocks certain DMG for a certain duration.
- **Counter**: Grants continuous Counter. Effect is triggered When the caster is attacked.
- **Escape Velocity**: DMG Taken -30%. Genesis DMG Taken +60%.
- **Taunt**: Draws the enemy's attention. When taking certain attacks, becomes the priority of the attacks.
- **Disarm**: Cannot cast Attack-type incantations.
- **Silence**: Cannot cast Buff, Debuff, Heal, or Counter-type incantations.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Stellar Probe | 星体勘测器 | 星體勘測器 | 星体観測機 | 천체 탐사기 |
