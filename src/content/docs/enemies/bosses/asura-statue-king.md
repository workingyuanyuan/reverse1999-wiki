---
title: "Asura Statue (King)"
description: "Asura Statue (King) is a Mineral boss that deals Reality DMG, met in Isle of Echoes."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "阿修羅王像"
  - "阿修罗王像"
  - "アシュラ王像"
  - "아수라대왕상"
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
| Star of Misfortune 6 | Isle of Echoes | Insight III Level 15 | 85,476 |

## Description

> An Asura statue in the stone cellar, large and intimidating.
>
> Its hand blots out the sun and moon, its roar thunderous.

## Skills

### Passive

**Catastrophic Loss Ⅲ**: When entering battle, gains a \[Extermination Boon\] with (the user's Max HP ×30%) HP (only triggers one time). After losing \[Extermination Boon\], enters \[Fragile\] status for 2 rounds.

**Continuous Action I**: AP +1.

### Incantation

**Solar Devourer · Rank 1**: Mass attack. Deals 120% Reality DMG to 2 enemies. Inflicts Critical DMG -30% for 1 round on the targets hit.

**Solar Devourer · Rank 2**: Mass attack. Deals 150% Reality DMG to 2 enemies. Inflicts Critical DMG -30% for 2 rounds on the targets hit.

**Thunderbolt · Rank 1**: Self counter. Enters the \[Reflect\] status for 1 round; when being attacked, reflects (own ATK x100%) Genesis DMG.

**Thunderbolt · Rank 2**: Self counter. Purifies the caster's \[Neg Status\] statuses and grants 1 round of \[Reflect\] status: when attacked, reflects (the caster's ATK ×100%) Genesis DMG.

### Ultimate

**Worldly Destruction**: Mass attack. Deals 300% Reality DMG to all enemies. If the caster has no \[Shield\], gains \[Extermination Boon\] with (the caster's Max HP ×30%) HP for 3 rounds.

## Statuses

- **Extermination Boon**: Shield. Critical DEF +20%, DMG Bonus+20%. Immune to Fragile status.
- **Fragile**: DMG Taken Reduction -30%, Critical DEF -30%
- **Reflect**: Deals Genesis DMG to the enemy when the caster is attacked.
- **Shield**: Blocks certain DMG for a certain duration.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Asura Statue (King) | 阿修罗王像 | 阿修羅王像 | アシュラ王像 | 아수라대왕상 |
