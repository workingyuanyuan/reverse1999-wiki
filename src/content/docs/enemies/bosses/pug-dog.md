---
title: "Pug Dog"
description: "Pug Dog is a Mineral boss that deals Reality DMG, met in Limbo."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "癩皮狗"
  - "癞皮狗"
  - "野良犬"
  - "퍼그"
sources:
  - title: "re1999-data, mainland client 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, mainland client 113.0.1422: CharacterDataConfig.lua (the HP of an enemy)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data, mainland client 113.0.1422: WeekwalkElementInfoMO.lua (Limbo)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk/model/WeekwalkElementInfoMO.lua
  - title: "re1999-data-global, global client 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.json and the text in each language"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| Field | Value |
| --- | --- |
| Afflatus | Mineral |
| Damage | Reality |
| Met in | [Limbo](/enemies/limbo/) |

## Stages

| Stage | Mode | Level | HP |
| --- | --- | --- | --- |
| Issue 61 EX-5 · Battle 2 | Limbo | Insight III Level 10 | 68,983 |

## Description

> An experienced black market intermediary.
>
> Finding the best arcanum artifacts for buyers and securing the most generous buyers for artifacts—that's his specialty.

## Skills

### Passive

**Cornered Desperation**: After taking an action, grant 1 stack of \[Unsparing\] to self; if it's an ultimate, gain 1 additional stack of \[Unsparing\].

**Continuous Action I**: AP +1.

### Incantation

**Bloodied Ledgers · Rank 1**: 1-target attack. Deals 200% Reality DMG. Inflicts the \[Bleed\] status for 1 round on the target hit.

**Bloodied Ledgers · Rank 2**: 1-target attack. Deals 300% Reality DMG. Inflicts \[Bleed\] for 2 rounds on the target hit.

**Ruthless Survival · Rank 1**: 1-target attack. Deals 200% Reality DMG; when attacking, if the target has \[Bleed\], DMG Dealt +40%.

**Ruthless Survival · Rank 2**: 1-target attack. Deals 300% Reality DMG; when attacking, if the target has \[Bleed\], DMG Dealt +40%.

### Ultimate

**Decisive Liquidation!**: Mass attack. Deals 400% Reality DMG; when attacking, if the target is in the \[Bleed\] status, casts 1 Ruthless Survival.

## Statuses

- **Unsparing**: DMG Dealt +5% (up to 50 stacks, undispellable).
- **Bleed**: After action, takes (the caster's ATK ×100%) Genesis DMG.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Pug Dog | 癞皮狗 | 癩皮狗 | 野良犬 | 퍼그 |

## Edition differences

- In the global client, Pug Dog in Issue 61 EX-5 · Battle 2 has the Afflatus Beast.
