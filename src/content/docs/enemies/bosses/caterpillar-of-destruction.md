---
title: "Caterpillar of Destruction"
description: "Caterpillar of Destruction is a Star boss that deals Reality DMG, met in Mane's Bulletin."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "毀滅的履帶"
  - "毁灭的履带"
  - "破滅の履帯"
  - "괴멸의 궤도"
sources:
  - title: "re1999-data, mainland client 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, activity.json, activity128_stage.json, activity128_episode.json, activity128_countboss.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, mainland client 113.0.1422: CharacterDataConfig.lua (the HP of an enemy)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data, mainland client 113.0.1422: BossRushController.lua (Mane's Bulletin)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/bossrush/controller/BossRushController.lua
  - title: "re1999-data, mainland client 113.0.1422: Activity128Config.lua (Mane's Bulletin)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/versionactivity1_4/act128/config/Activity128Config.lua
  - title: "re1999-data-global, global client 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, activity.json, activity128_stage.json, activity128_episode.json, activity128_countboss.json and the text in each language"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| Field | Value |
| --- | --- |
| Afflatus | Star |
| Damage | Reality |
| Met in | [Mane's Bulletin](/enemies/manes-bulletin/) |

## Stages

| Stage | Mode | Level | HP |
| --- | --- | --- | --- |
| Caterpillar of Destruction | Mane's Bulletin | Insight III Level 60 | 100,000,000 |

## Skills

### Passive

**Transcendence**: After actively taking an action, Observation Point +1. When Observation Points are full, cast Ultimate.

**Blessing**: When attacked by a non-Stronger Afflatus, gains Critical DEF +100%. Any single instance of damage taken will not exceed 30 HP segments. After losing 20/40/100 HP segments, gains Genesis DMG Taken -30%/60%/90%, Final DMG Reduction +20%/40%/60%, and Final DMG Bonus +0%/40%/60%. For every additional 100 HP segments lost, gains Final DMG Reduction +5% and Final DMG Bonus +10% (up to 6 times). Upon losing 40/100 HP segments, abilities are strengthened 1/2 times.

**Reconstruction**: At the start of each round, if not in \[Witness Round\], all enemies gain 1 stack of \[Reconstruction · New\]. Starting from round 11, this unit additionally gains 2 stacks of \[Reconstruction · Verve\].

**Gunpowder Rain**: After being attacked, Obscurity -2 (up to 5 times per round). After being attacked by a Stronger Afflatus, Obscurity -3 (up to 2 times per round). Immune to Control effects, which decrease Obscurity by 10 instead. When attacked by a stronger Afflatus mass attack, Obscurity -2 (up to 6 times per round). When Obscurity reaches 0, the allied side gains \[Witness Round\] and scores additional points (up to 4 times). Obscurity fully restores after \[Witness Round\] ends.

**Reinforcement**: At the start of the round, summons 2 Believers of Destruction. When abilities have been strengthened at least 1 time, summons 1 Believer of Destruction and 1 Hound of Destruction instead. When an ally dies, gains \[Resentful Roar\]. After reaching 8 stacks of \[Resentful Roar\], inflicts \[Revealed\] on self and removes the highest level of \[Enhanced Rounds\].

**Trench Cover**: When attacked by a non-stronger Afflatus 1-target attack, DMG Taken Reduction +25%. At the start of the round, gains 1 stack of \[Deceptive Facade\]. When abilities have been strengthened at least 2 times, gains 1 additional stack of \[Deceptive Facade\].

### Incantation

**Full Artillery · Rank 1**: Mass attack. Deals 200% Reality DMG to all enemies.

When abilities have been strengthened at least 1 time, deals an additional 80% Reality DMG.

When abilities have been strengthened at least 2 times, gains 1 stack of \[Swift Load\].

**Endless Ammo · Rank 1**: Self channel. Enters Channel status and loads the next highest level of \[Enhanced Rounds\].

When abilities have been strengthened at least 1 time, grants 1 stack of \[Deceptive Facade\] to all allies.

### Ultimate

**Symphony of War**: Mass attack. Deals 450% Reality DMG to 2 enemies. If the targets are in \[Neg Status\] or \[Control\] statuses, this attack deals an additional (the target's Max HP x20%) Genesis DMG.

When abilities have been strengthened at least 1 time, deals an additional 150% Reality DMG and removes \[Deceptive Facade\] from the target.

When abilities have been strengthened at least 2 times, this attack gains DMG Bonus +50%.

## Statuses

- **Witness Round**: During \[Witness Round\], enemies cannot take active actions. Upon entering \[Witness Round\], the battle round limit increases accordingly.
- **Reconstruction · New**: Incantation Might +5%, Ultimate Might +5%, DMG Taken Reduction +5% (stackable; undispellable).
- **Reconstruction · Verve**: Incantation Might +5%, Ultimate Might +5% (stackable; undispellable).
- **Resentful Roar**: After reaching 8 stacks, inflicts \[Revealed\] on self and removes the highest level of \[Enhanced Rounds\].
- **Revealed**: When acquiring this status, dispels \[Deceptive Facade\] from self. DMG Taken Reduction -70%.
- **Enhanced Rounds**: There are four types: \[Enhanced Rounds I\], \[Enhanced Rounds II\], \[Enhanced Rounds III\], and \[Enhanced Rounds IV\]. Lower-level rounds are prioritized when loading; higher-level rounds are prioritized when removing.
- **Deceptive Facade**: When acquiring this status, dispels \[Revealed\] from self. Each stack grants DMG Taken Reduction +30%, up to 3 stacks. Removes 1 stack after being attacked.
- **Swift Load**: At the end of the round, casts \[Endless Ammo\] 1 time (stackable up to 2 times, undispellable).
- **Control**: Statuses that limit characters' actions: Daze, Petrify, Nightmare, Freeze, Disarm, Silence, Seal.
- **Enhanced Rounds I**: After attacking, inflicts DMG Taken Reduction -20% on the target for 2 rounds. Removed after casting an Ultimate.
- **Enhanced Rounds II**: After attacking, inflicts 1 stack of \[Weakness\] on the target. Removed after casting an Ultimate.
- **Enhanced Rounds III**: After attacking, inflicts 1 stack of \[Paralyze\] on the target. Removed after casting an Ultimate.
- **Enhanced Rounds IV**: Penetration Rate +30% when attacking. Removed after casting an Ultimate.
- **Endless Ammo**: Self channel. Enters Channel status and loads the next highest level of \[Enhanced Rounds\].

  When abilities have been strengthened 1 time, grants 1 stack of \[Deceptive Facade\] to all allies.
- **Weakness**: DMG Bonus -25% when attacking (reduced by 1 stack on trigger).
- **Paralyze**: When there are 2 stacks, turns into Daze status or extends the duration of existing Daze status for 1 round.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Caterpillar of Destruction | 毁灭的履带 | 毀滅的履帶 | 破滅の履帯 | 괴멸의 궤도 |
