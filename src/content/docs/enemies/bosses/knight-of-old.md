---
title: "Knight of Old"
description: "Knight of Old is a Spirit boss that deals Reality DMG, met in Isle of Echoes."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "舊日騎士"
  - "旧日骑士"
  - "在りし日の騎士"
  - "지난 날의 기사"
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
| Afflatus | Spirit |
| Damage | Reality |
| Met in | [Isle of Echoes](/enemies/isle-of-echoes/) |

## Stages

| Stage | Mode | Level | HP |
| --- | --- | --- | --- |
| Harbinger of the New Era SP-2 | Isle of Echoes | Insight III Level 50 | 814,320 |

## Skills

### Passive

**Smite**: When the enemy is in \[Stats Down\], \[Neg Status\], or \[Control\] statuses, DMG Dealt +50%.

**Bludgeon**: When attacking, loses (Current HP x10%) HP, gains 1 stack of \[Echo of the Past\], and deals an additional (target's Max HP x10%) Genesis DMG. If the main target has a Shield, this attack's DMG Dealt -50%.

**Call for Aid**: At the start of the round, if HP is below 50%, summons a Knight Servant (up to 2 can exist on the field).

### Incantation

**Justice · Rank 1**: 1-target attack. Deals 180% Reality DMG. If the target is defeated, Moxie +1 for self.

**Justice · Rank 2**: 1-target attack. Deals 250% Reality DMG. If the target is defeated, Moxie +2 for self.

**Glory · Rank 1**: Mass attack. Deals 150% Reality DMG to 2 enemies.

**Glory · Rank 2**: Mass attack. Deals 150% Reality DMG to 2 enemies. Gains Moxie +1.

### Ultimate

**After AD 778**: Mass attack. Deals 600% Reality DMG to all enemies. If any target is defeated, grants 1 stack of \[Rousing Morale\] to all allies and 1 extra stack to self.

## Statuses

- **Control**: Statuses that limit characters' actions: Daze, Petrify, Nightmare, Freeze, Disarm, Silence, Seal.
- **Echo of the Past**: DMG Bonus +10%, DMG Taken Reduction +5% (stackable).
- **Rousing Morale**: DMG Bonus +50% when attacking (reduced by 1 stack on trigger).

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Knight of Old | 旧日骑士 | 舊日騎士 | 在りし日の騎士 | 지난 날의 기사 |
