---
title: "Getian (Boss)"
description: "Getian (Boss) is a Star boss that deals Reality DMG, met in Isle of Echoes."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "葛天（首領）"
  - "葛天（首领）"
  - "葛天（ボス）"
  - "갈천 (보스)"
  - "Getian"
  - "葛天"
  - "갈천"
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
| Afflatus | Star |
| Damage | Reality |
| Met in | [Isle of Echoes](/enemies/isle-of-echoes/) |

## Stages

| Stage | Mode | Level | HP |
| --- | --- | --- | --- |
| Mountain Ghost SP-1 | Isle of Echoes | Insight III Level 45 | 285,600 |

## Description

> The elusive feather man.
>
> He's an expert on bones, birds, and the tree of longevity, but that's about all he knows.

## Skills

### Passive

**Physiognomy**: At the start of the round, inflict \[Saw Through\] on a random enemy.

**Commanding Confidence**: After being attacked by a non-rank 2/3 incantation, gains Moxie +1 for self, and the attacker gets \[Saw Through\].

**Aura of Superiority**: AP +2. When attacked by a non-rank 2/3 incantation, DMG Taken Reduction +30%.

**Instant Payback**: When attacked by a non-rank 2/3 incantation, if Moxie is at 5, immediately casts an ultimate.

**Flickering Assault**: Extra actions gain DMG Dealt +30%.

### Incantation

**Bone's Legacy · Rank 1**: Mass attack. Deals 120% Reality DMG to 2 enemies. Deals Reality DMG +30% if a target is in \[Saw Through\] status.

**Bone's Legacy · Rank 2**: Mass attack. Deals 140% Reality DMG to 2 enemies. Deals Reality DMG +30% if a target is in \[Saw Through\] status.

**Flute of Yesteryear · Rank 1**: Mass attack. Deals 120% Reality DMG to 2 enemies. Casts rank 1 Bone's Legacy as the follow-up attack if a target is in \[Saw Through\] status.

**Flute of Yesteryear · Rank 2**: Mass attack. Deals 140% Reality DMG to 2 enemies. Casts rank 1 Bone's Legacy as the follow-up attack if a target is in \[Saw Through\] status.

### Ultimate

**Above the Branches**: Mass attack. Deals 350% Reality DMG to all enemies. Inflicts \[Saw Through\] on the targets hit.

## Statuses

- **Saw Through**: Debuff mark. Removed after actively casting an incantation. If not removed, triggers additional effects when receiving certain attacks.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Getian | 葛天 | 葛天 | 葛天 | 갈천 |
