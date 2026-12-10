---
title: "Shiva Statue"
description: "Shiva Statue is a Star boss that deals Reality DMG, met in Limbo."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "濕婆像"
  - "湿婆像"
  - "シヴァ像"
  - "시바상"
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
| Afflatus | Star |
| Damage | Reality |
| Met in | [Limbo](/enemies/limbo/) |

## Stages

| Stage | Mode | Level | HP |
| --- | --- | --- | --- |
| Issue 25 EX-5 · Battle 2 | Limbo | Insight III Level 10 | 76,116 |
| Issue 26 EX-5 · Battle 2 | Limbo | Insight III Level 10 | 76,116 |

## Description

> A possessed statue of a deity that blurs the line between falsehood and reality.
>
> Change in the world is eternal, with death and destruction as part of the cycle.

## Skills

### Passive

**Catastrophic Loss Ⅲ**: When entering battle, gains a \[Extermination Boon\] with (the user's Max HP ×30%) HP (only triggers one time). After losing \[Extermination Boon\], enters \[Fragile\] status for 2 rounds.

**Avatar of Effigy**: When entering battle and for every 3 rounds thereafter, gain an \[Avatar of Effigy\] with (Max HP x20%) HP. When a round begins and the caster has a \[Shield\], gain \[Taunt\] for 1 round and grant other allies \[Sanctified Field\] for 1 round.

**High Spirit**: Moxie +3 when entering battle.

### Incantation

**Ascetic · Rank 1**: 1-target attack. Deals 200% Reality DMG.

**Exorcism · Rank 1**: Mass attack. Deals 120% Reality DMG to 2 enemies. Inflicts DMG Taken +10% for 1 round on the targets hit.

### Ultimate

**End of the Universe**: Mass attack. Deals 300% Reality DMG to all enemies and grants the caster Leech Rate +30%, which is removed when losing the Shield. If the caster has no Shield, then grants a \[Extermination Boon\] with (the caster's Max HP ×30%) HP for 3 rounds.

## Statuses

- **Extermination Boon**: Shield. Critical DEF +20%, DMG Bonus+20%. Immune to Fragile status.
- **Fragile**: DMG Taken Reduction -30%, Critical DEF -30%
- **Avatar of Effigy**: DMG Taken Reduction +20% and protects other allies.
- **Shield**: Blocks certain DMG for a certain duration.
- **Taunt**: Draws the enemy's attention. When taking certain attacks, becomes the priority of the attacks.
- **Sanctified Field**: DMG Taken Reduction +50%. When a round ends, gains Moxie +1.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Shiva Statue | 湿婆像 | 濕婆像 | シヴァ像 | 시바상 |
