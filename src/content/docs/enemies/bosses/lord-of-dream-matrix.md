---
title: "Lord of Dream (Matrix)"
description: "Lord of Dream (Matrix) is a Spirit boss that deals Reality DMG, met in 4TH."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "夢境之主(母體)"
  - "梦境之主(母体)"
  - "夢境のヌシ（母体）"
  - "꿈속의 왕(모체)"
sources:
  - title: "re1999-data, mainland client 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, mainland client 113.0.1422: CharacterDataConfig.lua (the HP of an enemy)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data-global, global client 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json and the text in each language"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
  - title: "Reverse: 1999 Story Compendium, commit 32bb097: the order of the main-story stages (stage codes)"
    url: https://github.com/VioletWilde/Reverse1999-Story-Compendium/tree/32bb0978c14b933df871cfc60f745fd2b5af9d6c
---
| Field | Value |
| --- | --- |
| Afflatus | Spirit |
| Damage | Reality |
| Met in | [4TH El Oro de los Tigres](/enemies/4th/) |

## Stages

| Stage | Mode | Level | HP |
| --- | --- | --- | --- |
| 4TH-21 | Story Mode | Insight II Level 20 | 20,971 |
| 4TH-21 | Hard Mode | Insight II Level 45 | 32,773 |

## Description

> The illusion created by the Artificial Somnambulism machine.
>
> The creation imitates its creator. It won't wake up, neither will the the will of this place.

## Skills

### Passive

**Imprint Unleashed**: When a round starts: if there are 8 stacks of Malice, spends them to perform the Ultimate \[Fount of Malice\]; if there are 8 stacks of Regret, spends them to cast the Ultimate \[Split Thought\].

**Oblivion Epilogue**: When a round ends and no other allies are present, casts the Ultimate \[Fount of Malice\] or \[Split Thought\] statuses at half damage.

**Price of Immortality**: When the caster takes lethal DMG and other allies are present, completely destroys the other parts and HP +(Max HP ×100%) (only triggers 1 time).

### Ultimate

**Fount of Malice**: 1-target attack. Deals 500% Reality DMG to the enemy with the highest HP. Inflicts 1 stack of \[Vile Intent\] on the target hit.

**Split Thought**: Mass attack. Deals 300% Reality DMG to all enemies. Inflicts 1 stack of \[Negative Intent\] on the targets hit.

## Statuses

- **Fount of Malice**: Performs a powerful 1-target attack.
- **Split Thought**: Performs a powerful mass attack.
- **Vile Intent**: DMG Taken Reduction -5% (stacks up to 5 times).
- **Negative Intent**: DMG Bonus -5% (stacks up to 5 times).

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Lord of Dream (Matrix) | 梦境之主(母体) | 夢境之主(母體) | 夢境のヌシ（母体） | 꿈속의 왕(모체) |
