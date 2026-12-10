---
title: "Queen of Tides"
description: "Queen of Tides is a Mineral boss that deals Reality DMG, met in Isle of Echoes."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "潮汐女王"
  - "潮汐の女王"
  - "조석의 여왕"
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
| Star of Misfortune SP-2 | Isle of Echoes | Insight III Level 50 | 574,101 |

## Description

> An immortal with blue blood flowing through her veins.
>
> It is said she once made a pact with a mysterious spirit of the ocean, gaining eternal life. As for the price paid—no one knows, and no one cares.

## Skills

### Passive

**Solitude for 100 Years**: Immune to \[Bleed\], \[Corrode\], and \[Poison\]. At the start of each round, gains 1 stack of \[Blood of Longevity\]: Deals 3% increased damage and damage recovery increases by 3% (cannot be dispelled, and the effect is stackable up to 5 times).

**Ebb and Flow**: When HP is above 50%, when attacking, Penetration Rate +25%. When HP is below 50%, when attacking, Leech Rate +25%. When casting an ultimate, the Penetration Rate/Leech Rate bonus is doubled.

**Ocean's Vitality**: After taking each action, gain 2 stacks of \[Ocean's Vitality\]. At the end of the round, for every 15% Missing Max HP, gain 1 stack of \[Ocean's Vitality\]. After receiving a critical hit, consume 1 stack of \[Ocean's Vitality\] and grant Moxie +1 to self.

**Continuous Action I**: AP +1.

### Incantation

**Vigor Handbag · Rank 1**: 1-target attack. Deals 200% Reality DMG plus (own ATK x50%) Genesis DMG.

**Vintage Handfan · Rank 1**: Mass attack. Deals 150% Reality DMG plus (own ATK x30%) Genesis DMG to 2 enemies.

### Ultimate

**Anecdotes in Exeter**: Mass attack. Deals 300% Reality DMG to all enemies. This attack gains Leech Rate +30%.

## Statuses

- **Bleed**: After action, takes (the caster's ATK ×100%) Genesis DMG.
- **Corrode**: When a round ends, takes Genesis DMG based on the carrier's current HP.
- **Poison**: At the end of the round, takes Genesis DMG based on the user's ATK (stackable).
- **Blood of Longevity**: Minor increase to DMG Bonus and DMG Heal.
- **Ocean's Vitality**: Genesis DMG Bonus +10%, DMG Taken Reduction +10%. Dispels and grants immunity to \[Control\] statuses (stacks up to 8 times, undispellable).
- **Control**: Statuses that limit characters' actions: Daze, Petrify, Nightmare, Freeze, Disarm, Silence, Seal.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Queen of Tides | 潮汐女王 | 潮汐女王 | 潮汐の女王 | 조석의 여왕 |
