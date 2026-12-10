---
title: "Félicienne"
description: "Félicienne is a Spirit boss that deals Mental DMG, met in Limbo."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "費利西安"
  - "费利西安"
  - "フェリシエンヌ"
  - "펠리시엔느"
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
| Afflatus | Spirit |
| Damage | Mental |
| Met in | [Limbo](/enemies/limbo/) |

## Stages

| Stage | Mode | Level | HP |
| --- | --- | --- | --- |
| Issue 55 EX-6 · Battle 1 | Limbo | Insight III Level 20 | 183,159 |

## Description

> A soul named "Félicienne."
>
> Unable to fashion a body for herself, she sometimes struggles to prove her own existence.

## Skills

### Passive

**Glory through Theft**: At the start of the round, if holding 5 stacks of \[Burn\], loses 20% Max HP.

### Incantation

**Essence of the Vault · Rank 1**: 1-target attack. Deals 200% Mental DMG. After attacking, gains 1 stack of \[Unsparing\].

**Essence of the Vault · Rank 2**: 1-target attack. Deals 300% Mental DMG. After attacking, gains 1 stack of \[Unsparing\].

## Statuses

- **Burn**: Healing Taken -15% (unstackable). At the end of the round, takes (the holder's ATK x4%) Genesis DMG (stackable up to 30 times, multiple stacks of Burn is regarded as 1 \[Neg Status\], removes 50% of the stacks when triggered).
- **Unsparing**: DMG Dealt +5% (up to 50 stacks, undispellable).

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Félicienne | 费利西安 | 費利西安 | フェリシエンヌ | 펠리시엔느 |
