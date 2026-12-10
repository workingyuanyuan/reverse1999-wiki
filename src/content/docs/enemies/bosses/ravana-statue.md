---
title: "Ravana Statue"
description: "Ravana Statue is a Mineral boss that deals Reality DMG, met in Isle of Echoes."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "羅波那像"
  - "罗波那像"
  - "ラーヴァナ像"
  - "라바나상"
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
  - title: "Reverse: 1999 Wiki (Fandom), Ravana Statue (Enemy), revision 109680"
    url: https://reverse1999.fandom.com/wiki/Ravana_Statue_(Enemy)?oldid=109680
---
| Field | Value |
| --- | --- |
| Afflatus | Mineral |
| Damage | Reality |
| Met in | [Isle of Echoes](/enemies/isle-of-echoes/) |

## Stages

| Stage | Mode | Level | HP |
| --- | --- | --- | --- |
| Star of Misfortune 5 | Isle of Echoes | Insight III Level 10 | 125,874 |

## Description

> A possessed statue of a rakshasa that blurs the line between falsehood and reality.
>
> It brings violence and anguished howling without the slightest remorse.

## Skills

### Passive

**Catastrophic Loss**: When entering battle, gains a \[Vajra's Boon\] with (the user's Max HP ×30%) HP (only triggers 1 time). After losing \[Vajra's Boon\], enters \[Fragile\] status for 2 rounds.

**Continuous Action I**: AP +1.

**Orbiting Object**: When entering battle, gain 15 stacks of \[Orbiting Object\]. After being attacked, lose 1 stack of \[Orbiting Object\].

### Incantation

**Inviting Trouble · Rank 1**: 1-target attack. Deals 160% Reality DMG. Inflicts DMG Dealt -15% for 1 round on the target hit.

**Spite · Rank 1**: Mass attack. Deals 120% Reality DMG to 2 enemies. Inflicts Critical DMG -30% for 1 round on the targets hit.

### Ultimate

**World Must Die Once**: Mass attack. Deals 300% Reality DMG to all enemies. DMG Heal +30% for the caster, which is removed when losing the Shield. If the caster has no Shield, then gains a \[Vajra's Boon\] with (the caster's Max HP ×30%) HP for 3 rounds.

## Statuses

- **Vajra's Boon**: Shield. Critical DEF +20%. DMG Taken Reduction +20%. Immune to Fragile status.
- **Fragile**: DMG Taken Reduction -30%, Critical DEF -30%
- **Orbiting Object**: DMG Taken Reduction +70% (-1 stack after being attacked).

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Ravana Statue | 罗波那像 | 羅波那像 | ラーヴァナ像 | 라바나상 |
