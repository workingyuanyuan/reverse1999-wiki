---
title: "Sleeping Beauty"
description: "Sleeping Beauty is a Plant boss that deals Mental DMG, met in Isle of Echoes."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "睡美人"
  - "眠り姫"
  - "잠자는 숲속의 공주"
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
| Afflatus | Plant |
| Damage | Mental |
| Met in | [Isle of Echoes](/enemies/isle-of-echoes/) |

## Stages

| Stage | Mode | Level | HP |
| --- | --- | --- | --- |
| Operatic Reflection 10 | Isle of Echoes | Insight III Level 40 | 403,056 |

## Description

> Plagued by nightmares, she patiently waits for the destined one to awaken her.

## Skills

### Passive

**Sleeping Beauty**: When entering battle, gain \[Dreamless Dream\]; While in the \[Dreamless Dream\] status, gain DMG Bonus +15% and DMG Taken Reduction +15% at the start of each round; when another ally dies, lose 25% max HP; if no other allies are present at the start of the round, dispel \[Dreamless Dream\].

**Dream Veil**: At the end of the round, if not in the \[Dreamless Dream\] status and not holding a \[Shield\], gain a Shield with (Missing HP x20%) HP; when the \[Shield\] disappears, lose (Max HP x10%) HP.

**Rising Day, Falling Night**: At the end of the round, all units gain \[Bright Day\]. At the start of the round, all units gain \[Dark Night\].

**Continuous Action I**: AP +1.

### Incantation

**Twirling Melody · Rank 1**: Mass attack. Deals 120% Reality DMG to 2 enemies. Inflicts 2 stacks of \[Burn\] on the targets hit.

**Twirling Melody · Rank 2**: Mass attack. Deals 150% Reality DMG to 2 enemies. Inflicts 2 stacks of \[Burn\] on the targets hit.

**Desired Freedom · Rank 1**: Mass debuff. Inflicts Critical DEF -15% and Reality DEF -15% on all enemies for 2 rounds.

**Desired Freedom · Rank 2**: Mass debuff. Inflicts Critical DEF -20% and Reality DEF -20% on all enemies for 2 rounds.

### Ultimate

**Choking on Blood**: Inflict 10 stacks of Burn on the main target and 5 stacks of Burn on all other targets. Grant 1 stack of \[Rousing Morale\] to all allies, then cast \[Intermezzo\] as a follow-up attack, which gets Incantation Might +5% for every excess stack of Burn on the main target.

## Statuses

- **Dreamless Dream**: Cannot act. Damage Taken is fixed at 1 (undispellable).
- **Shield**: Blocks certain DMG for a certain duration.
- **Bright Day**: ATK -15%, DMG Taken Reduction -15%.
- **Dark Night**: ATK +15%, DMG Taken Reduction +15%.
- **Burn**: Healing Taken -15% (unstackable). At the end of the round, takes (the holder's ATK x4%) Genesis DMG (stackable up to 30 times, multiple stacks of Burn is regarded as 1 \[Neg Status\], removes 50% of the stacks when triggered).
- **Rousing Morale**: DMG Bonus +50% when attacking (reduced by 1 stack on trigger).
- **Intermezzo**: Deals 50% Reality DMG to all enemies. For each stack of \[Burn\] on the target, this attack deals 10% additional Reality DMG.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Sleeping Beauty | 睡美人 | 睡美人 | 眠り姫 | 잠자는 숲속의 공주 |
