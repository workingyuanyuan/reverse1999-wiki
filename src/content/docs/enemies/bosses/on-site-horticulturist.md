---
title: "On-Site Horticulturist"
description: "On-Site Horticulturist is a Spirit boss that deals Mental DMG, met in Limbo."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "場內園藝師"
  - "场内园艺师"
  - "会場の園芸師"
  - "장내 원예사"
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
| Issue 56 EX-7 · Battle 1 | Limbo | Insight III Level 45 | 588,085 |

## Description

> A woman in charge of beautifying the grounds and facilities of the stadium.
>
> After noticing a correlation between athlete injuries and the condition of the stadium grounds, she decides to work from the medical tent to improve efficiency.

## Skills

### Passive

**Among the Woods**: When the caster is in \[Stats Up\] or \[Pos Status\] statuses, DMG Dealt +20%.

**Restless Moxie**: Moxie required to gain Ultimates -2.

**Continuous Action I**: AP +1.

### Incantation

**Wind into the Woods · Rank 1**: 1-target attack. Deals 200% Mental DMG.

**Wind into the Woods · Rank 2**: 1-target attack. Deals 200% Mental DMG. Inflicts \[Petrify\] for 1 round on the target hit.

**Early Dawn · Rank 1**: Mass attack. Deals 120% Mental DMG to 2 enemies. This attack enjoys Penetration Rate +30%.

**Early Dawn · Rank 2**: Mass attack. Deals 180% Mental DMG to 2 enemies. This attack enjoys Penetration Rate +30%.

### Ultimate

**Silence in the Woods**: Mass attack. Deals 400% Mental DMG to all enemies. On hitting the main target, inflicts \[Petrify\] on the main target for 1 round.

## Statuses

- **Petrify**: Cannot act. Dispels the effect after taking Reality DMG attack.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| On-Site Horticulturist | 场内园艺师 | 場內園藝師 | 会場の園芸師 | 장내 원예사 |
