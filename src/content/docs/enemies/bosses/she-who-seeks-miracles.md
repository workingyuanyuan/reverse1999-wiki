---
title: "She Who Seeks Miracles"
description: "She Who Seeks Miracles is a Beast and Plant boss that deals Mental DMG, met in Limbo."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "The skills of She Who Seeks Miracles differ from stage to stage."
lastVerified: 2026-12-09
aliases:
  - "追尋神跡的少女"
  - "追寻神迹的少女"
  - "神跡を追い求める少女"
  - "기적을 쫓는 소녀"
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
| Afflatus | Beast, Plant |
| Damage | Mental |
| Met in | [Limbo](/enemies/limbo/) |

## Stages

| Stage | Mode | Afflatus | Level | HP | Skill set |
| --- | --- | --- | --- | --- | --- |
| Issue 48 EX-7 · Battle 2 | Limbo | Beast | Insight III Level 45 | 264,638 | 1 |
| Issue 60 EX-7 · Battle 2 | Limbo | Plant | Insight III Level 45 | 304,638 | 2 |

## Description

> In her dreams, she still sees herself as powerless, watching as her companions vanish into nothingness.
>
> When she wakes, her steps become ever more resolute.

## Skill set 1

Issue 48 EX-7 · Battle 2 · Limbo

### Passive

**Seeking Miracles**: When entering battle, gain 10 stacks of \[Grand Miracle\]. At the start of the round, if this unit is not in the \[Seeking Miracles\] status, cast an ultimate. When in the \[Seeking Miracles\] status, after being attacked by 3 ultimates, remove the \[Seeking Miracles\] status and enter the \[Weight of Stagnation\] status for 1 round.

### Incantation

**Outside the Truth · Rank 1**: 1-target attack. Deals 100% Mental DMG plus (the target's ATK x50%) Genesis DMG.

**Call of Fate · Rank 1**: Mass attack. Deals 100% Mental DMG plus (the target's Current HP x10%) Genesis DMG to 2 enemies.

### Ultimate

**Clearer and Brighter**: Self buff. Enters the \[Seeking Miracles\] status.

## Skill set 2

Issue 60 EX-7 · Battle 2 · Limbo

### Passive

**Seeking Miracles**: When entering battle, gain 10 stacks of \[Grand Miracle\]. At the start of the round, if this unit is not in the \[Seeking Miracles\] status, cast an ultimate. When in the \[Seeking Miracles\] status, after being attacked by 3 ultimates, remove the \[Seeking Miracles\] status and enter the \[Weight of Stagnation\] status for 1 round.

### Incantation

**Outside the Truth · Rank 1**: 1-target attack. Deals 100% Mental DMG plus (the target's ATK x50%) Genesis DMG.

**Call of Fate · Rank 1**: Mass attack. Deals 100% Mental DMG plus (the target's Current HP x10%) Genesis DMG to 2 enemies.

### Ultimate

**Clearer and Brighter**: Self buff. Enters the \[Seeking Miracles\] status.

## Statuses

- **Grand Miracle**: After reaching 10/20/30 stacks, gain \[Depart\]/\[Journey\]/\[Authority\] (undispellable).
- **Seeking Miracles**: DMG Taken -30%. At the start of the round, gain 5 stacks of \[Grand Miracle\]. At the end of the round, cast the incantation \[Path of Thorns and Devotion\].
- **Weight of Stagnation**: Cannot act. Cannot gain Moxie.
- **Journey**: When being attacked, for each stack of \[Grand Miracle\], gain DMG Taken Reduction +2%.
- **Authority**: At the start of the round, consume 5 stacks of \[Grand Miracle\], dispel all buffs from all enemies, and cause the targets to lose 30% Max HP.
- **Path of Thorns and Devotion**: Mass attack. Deals 100% Mental DMG plus (the target's ATK x25% + Current HP x5%) Genesis DMG to all enemies.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| She Who Seeks Miracles | 追寻神迹的少女 | 追尋神跡的少女 | 神跡を追い求める少女 | 기적을 쫓는 소녀 |
