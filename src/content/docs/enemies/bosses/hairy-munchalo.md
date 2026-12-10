---
title: "Hairy Munchalo"
description: "Hairy Munchalo is a Spirit boss that deals Reality DMG, met in Limbo."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "多毛的慢慢吞"
  - "毛の多いノロリン"
  - "털복숭이 느림보"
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
| Damage | Reality |
| Met in | [Limbo](/enemies/limbo/) |

## Stages

| Stage | Mode | Level | HP |
| --- | --- | --- | --- |
| Issue 51 EX-7 · Battle 1 | Limbo | Insight III Level 45 | 367,553 |

## Description

> A Critter that never stops munching, chewing, and chomping.
>
> Its hearty appetite and remarkable metabolism give it fur so soft that a single touch is pure delight.

## Skills

### Passive

**Gluttonous Appetite**: Immune to all \[Stats Down\] effects. After taking each action, gain 2 stacks of \[Grow Big\]. At the end of the round, all enemies lose (Munchalo's Max HP x0.5%) HP.

**"Gobbalo"**: At the start of the round, gains 1 stack of \[Grow Big\].

**Fluffy Animals**: When entering battle and at the start of the round, gains 10 stacks of \[Fluffy Animals\]. At the end of the round, for every stack of Burn, loses 1 stack of \[Fluffy Animals\].

### Incantation

**Great Appetite · Rank 1**: Self heal. Recovers (ATK x200%) HP.

**Insulating Layer · Rank 1**: Self buff. Gains 3 stacks of \[Sturdiness\].

### Ultimate

**Always Eating**: Self heal. Recovers 20% of Missing HP, gains 10 stacks of \[Grow Big\].

## Statuses

- **Grow Big**: Max HP +1% (stackable).
- **Fluffy Animals**: DMG Taken Reduction +5%, Critical Resist Rate +10%, Critical DEF +10% (stacks up to 10 times, undispellable).
- **Sturdiness**: When attacked, DMG Taken Reduction +25% (-1 stack after trigger).

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Hairy Munchalo | 多毛的慢慢吞 | 多毛的慢慢吞 | 毛の多いノロリン | 털복숭이 느림보 |
