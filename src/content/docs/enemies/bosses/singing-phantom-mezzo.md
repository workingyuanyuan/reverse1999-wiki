---
title: "Singing Phantom - Mezzo"
description: "Singing Phantom - Mezzo is a Spirit boss that deals Mental DMG, met in 6TH."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "The skills of Singing Phantom - Mezzo differ from stage to stage."
lastVerified: 2026-12-09
aliases:
  - "歌靈魅影·抒歎調"
  - "歌灵魅影·抒叹调"
  - "オペラ座の霊・高唱"
  - "오페라의 유령·탄식"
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
| Damage | Mental |
| Met in | [6TH E lucevan le stelle](/enemies/6th/) |

## Stages

| Stage | Mode | Level | HP | Skill set |
| --- | --- | --- | --- | --- |
| 6TH-24 | Story Mode | Insight III Level 1 | 53,932 | 1 |
| 6TH-24 | Hard Mode | Insight III Level 30 | 60,716 | 2 |

## Description

> The sad, miserable spirit of a person overcome with hysteria.
>
> As the final curtain approaches, sadness, grief, uncertainty, and disillusionment swirl within her, and she quietly mourns it all.

## Skill set 1

6TH-24 · Story Mode

### Passive

**Control Immunity**: Immune to \[Control\].

**Continuous Action I**: AP +1.

**Fire of Hatred**: After being attacked, gain 3 stacks of \[Burn\], and the source of damage gets 3 stacks of \[Burn\]; if the attack was a rank 2/3 incantation, gain an additional 5 stacks of \[Burn\].

**Ashes of the Soul**: When being attacked, DMG Taken -50%. At the start of the round, if holding 30 stacks of \[Burn\], enter the \[Embers\] status for 2 rounds, and dispel allied Arrays and all \[Neg Status\] from all enemies.

**Dark Aria**: After entering battle and at the start of every 4 rounds thereafter, deploy the Array \[Dark Finale\]. At the end of the round, perform a mass attack, dealing 150% Reality DMG to all enemies and inflicting 2 stacks of \[Black Flame\] on the enemy with the highest HP after attacking.

### Incantation

**Wonders Incoming · Rank 1**: 1-target attack. Deals 150% Reality DMG. After attacking, inflicts 2 stacks of \[Black Flame\] on the target.

**Butterfly Dream · Rank 1**: Mass attack. Deals 100% Reality DMG to 2 enemies. After attacking, inflicts 1 stack of \[Black Flame\] on the targets.

### Ultimate

**Withered Garden**: Mass attack. Deals 200% Reality DMG to all enemies. After attacking, inflicts 3 stacks of \[Black Flame\] on the targets.

## Skill set 2

6TH-24 · Hard Mode

### Passive

**Control Immunity**: Immune to \[Control\].

**Continuous Action I**: AP +1.

**Fire of Hatred**: After being attacked, gain 3 stacks of \[Burn\], and the source of damage gets 3 stacks of \[Burn\]; if the attack was a rank 2/3 incantation, gain an additional 5 stacks of \[Burn\].

**Ashes of the Soul**: When being attacked, DMG Taken -50%. At the start of the round, if holding 30 stacks of \[Burn\], enter the \[Embers\] status for 2 rounds, and dispel allied Arrays and all \[Neg Status\] from all enemies.

**Dark Aria**: After entering battle and at the start of every 4 rounds thereafter, deploy the Array \[Dark Finale\]. At the end of the round, perform a mass attack, dealing 150% Reality DMG to all enemies and inflicting 2 stacks of \[Black Flame\] on the enemy with the highest HP after attacking.

### Incantation

**Wonders Incoming · Rank 1**: 1-target attack. Deals 150% Reality DMG. After attacking, inflicts 2 stacks of \[Black Flame\] on the target.

**Butterfly Dream · Rank 1**: Mass attack. Deals 100% Reality DMG to 2 enemies. After attacking, inflicts 1 stack of \[Black Flame\] on the targets.

### Ultimate

**Withered Garden**: Mass attack. Deals 200% Reality DMG to all enemies. After attacking, inflicts 3 stacks of \[Black Flame\] on the targets.

## Statuses

- **Control**: Statuses that limit characters' actions: Daze, Petrify, Nightmare, Freeze, Disarm, Silence, Seal.
- **Burn**: Healing Taken -15% (unstackable). At the end of the round, takes (the holder's ATK x4%) Genesis DMG (stackable up to 30 times, multiple stacks of Burn is regarded as 1 \[Neg Status\], removes 50% of the stacks when triggered).
- **Embers**: Cannot act, DMG Taken +100%, cannot get the \[Burn\] status. At the end of the round, take (own ATK x120%) Genesis DMG.
- **Dark Finale**: At the start of the round, all enemy characters get 2 stacks of \[Black Flame\]. At the start of the round, summon a spirit (up to 2 spirits can exist on the field).
- **Black Flame**: ATK -3%, Reality DEF -6%, and Mental DEF -6%. At the end of the round, gain 1 stack of \[Burn\] (stackable).

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Singing Phantom - Mezzo | 歌灵魅影·抒叹调 | 歌靈魅影·抒歎調 | オペラ座の霊・高唱 | 오페라의 유령·탄식 |
