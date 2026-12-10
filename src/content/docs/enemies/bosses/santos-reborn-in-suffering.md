---
title: "Santos, Reborn in Suffering"
description: "Santos, Reborn in Suffering is a Plant boss that deals Reality DMG, met in 8TH."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "The HP shown is that of one HP bar; the boss has 2 bars, each with that HP."
lastVerified: 2026-12-09
aliases:
  - "苦難再造·桑托斯"
  - "苦难再造·桑托斯"
  - "苦難の再造・サントス"
  - "고난의 재구성·산토스"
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
| Afflatus | Plant |
| Damage | Reality |
| Met in | [8TH Tristes Tropiques](/enemies/8th/) |

## Stages

| Stage | Mode | Level | HP |
| --- | --- | --- | --- |
| 8TH-19 | Story Mode | Insight III Level 1 | 42,531 × 2 bars |
| 8TH-19 | Hard Mode | Insight III Level 30 | 45,365 × 2 bars |

## Description

> A body shaped by sacrifice, suffering, and flesh, bringing a moment of hope to the sufferer.
>
> The cries of mortals turn to blood rising in their throats; fate has not shown mercy, and the heavens have not seen it.

## Skills

### Passive

**False Generosity**: At the start of the first round, places 12 \[Depleted Ammunition\] into the enemy's Spellbox.

**Bloodspirit Reflux**: At the end of the round, inflicts 1 stack of \[Bloodspirit\] on the enemy in character position #1.

**Sudden Gusts**: When entering phase 2, this unit summons a Phasm of Fury and Hate, loses the \[Channel\] status, then enters the \[Uncanny Agility\] status for 2 rounds.

### Incantation

**Ill-Fated Misfortune · Rank 1**: 1-target attack. Deals 200% Reality DMG. Places 2 \[Depleted Ammunition\] into the enemy's Spellbox.

**Sadistic Brutality · Rank 1**: Self channel. Enters the \[Dancing Storms\] status.

### Ultimate

**Nefarius · Phasm's Offering**: Mass attack. Deals 350% Reality DMG. Enters the \[Uncanny Agility\] status for 1 round.

## Statuses

- **Depleted Ammunition**: An incantation with no effect (this incantation disappears after being played, but still consumes 1 AP).
- **Bloodspirit**: ATK +10%, DMG Taken Reduction -10%, Leech Rate +10%.
- **Uncanny Agility**: Dodges any non-Ultimate attacks.
- **Dancing Storms**: If this channel status is still active at the start of the round, deal 200% Reality DMG to all enemies and rewrite 1 random enemy incantation with the \[Discard\] effect.
- **Discard**: Rewrites the incantation's tag. After casting the incantation, discards 1 incantation. (Cannot discard Ultimate, does not stack with other effects that rewrite the incantation's tag.)

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Santos, Reborn in Suffering | 苦难再造·桑托斯 | 苦難再造·桑托斯 | 苦難の再造・サントス | 고난의 재구성·산토스 |
