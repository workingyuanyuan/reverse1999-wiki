---
title: "Silent Pianist"
description: "Silent Pianist is a Spirit boss that deals Mental DMG, met in Limbo."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "緘默鋼琴師"
  - "缄默钢琴师"
  - "沈黙のピアニスト"
  - "침묵의 피아니스트"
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
| Issue 49 EX-5 · Battle 2 | Limbo | Insight III Level 10 | 80,683 |

## Description

> Everything in his mind converts into melody through pressing the keys. Who says music can't speak?

## Skills

### Passive

**Stubborn**: For every 10% Missing HP, DMG Taken -5%.

**Forget Me Not**: After being attacked, if HP is below 50%, recover (Missing HP x50%) HP and enter \[Vengeance Puppet\] status (triggers only 1 time).

**Continuous Action I**: AP +1.

**Pathetique Sonata II**: At the start of the round, for every \[Stats Up\] \[Pos Status\] on the caster, gains 1 stack of \[Rhythm\]. When attacked by Ultimate, dispels all \[Stats Up\] \[Pos Status\] from the caster.

**Prelude**: When there are no allies left, each action gives 3 stacks of \[Rhythm\].

### Incantation

**Abyss Movement · Rank 1**: 1-target attack. Deals 100% Mental DMG. If the caster is in at least 2 active \[Stats Up\] or \[Pos Status\] statuses, this attack also inflicts 1 round of \[Petrify\] status on the target.

**Abyss Movement · Rank 2**: 1-target attack. Deals 150% Mental DMG. If the caster is in at least 2 active \[Stats Up\] or \[Pos Status\] statuses, this attack also inflicts 1 round of \[Petrify\] status and 1 stack of \[Fragility\] status on the target.

**Void Movement · Rank 1**: Mass attack. Deals 135% Mental DMG to 2 enemies. For every \[Stats Up\] or \[Pos Status\] status the caster is in, deals 15% more Mental DMG.

**Void Movement · Rank 2**: Mass attack. Deals 200% Mental DMG to 2 enemies. For every \[Stats Up\] or \[Pos Status\] status the caster is in, deals 25% more Mental DMG.

### Ultimate

**Heavengazing from Hell**: Mass attack. Deals 240% Mental DMG to all enemies. Inflicts \[Corrode\] for 3 rounds on the targets hit: at the end of the round, takes (own Current HP x35%) Genesis DMG, up to (the user's Max HP x35%) in damage.

## Statuses

- **Vengeance Puppet**: DMG Bonus +30%, Leech Rate +30%, and HP -(current HP ×15%) after the carrier takes action. Cannot be dispelled.
- **Rhythm**: DMG Bonus increases by 2%, stackable.
- **Petrify**: Cannot act. Dispels the effect after taking Reality DMG attack.
- **Fragility**: When attacked, DMG Taken Reduction -50% (-1 stack after trigger).
- **Corrode**: When a round ends, takes Genesis DMG based on the carrier's current HP.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Silent Pianist | 缄默钢琴师 | 緘默鋼琴師 | 沈黙のピアニスト | 침묵의 피아니스트 |
