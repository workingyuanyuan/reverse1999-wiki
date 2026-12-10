---
title: "\"Bath Invitation\""
description: "\"Bath Invitation\" is a Spirit and Star boss that deals Mental DMG, met in Isle of Echoes and Limbo."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "The skills of \"Bath Invitation\" differ from stage to stage."
lastVerified: 2026-12-09
aliases:
  - "“共浴邀約”"
  - "“共浴邀约”"
  - "「共浴の誘い」"
  - "‘목욕 초대’"
sources:
  - title: "re1999-data, mainland client 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, tower_boss.json, tower_boss_episode.json, tower_boss_time.json, weekwalk.json, weekwalk_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, mainland client 113.0.1422: CharacterDataConfig.lua (the HP of an enemy)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data, mainland client 113.0.1422: TowerConfig.lua (Isle of Echoes)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/tower/config/TowerConfig.lua
  - title: "re1999-data, mainland client 113.0.1422: TowerEpisodeMo.lua (Isle of Echoes)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/tower/model/TowerEpisodeMo.lua
  - title: "re1999-data, mainland client 113.0.1422: WeekwalkElementInfoMO.lua (Limbo)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk/model/WeekwalkElementInfoMO.lua
  - title: "re1999-data-global, global client 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, tower_boss.json, tower_boss_episode.json, tower_boss_time.json, weekwalk.json, weekwalk_scene.json and the text in each language"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| Field | Value |
| --- | --- |
| Afflatus | Spirit, Star |
| Damage | Mental |
| Met in | [Isle of Echoes](/enemies/isle-of-echoes/), [Limbo](/enemies/limbo/) |

## Stages

| Stage | Mode | Afflatus | Level | HP | Skill set |
| --- | --- | --- | --- | --- | --- |
| Harbinger of the New Era SP-1 | Isle of Echoes | Spirit | Insight III Level 45 | 902,315 | 1 |
| Issue 53 EX-7 · Battle 2 | Limbo | Star | Insight III Level 45 | 389,857 | 2 |

## Description

> Beware of sweet-scented invitations from this "beautiful lady."
>
> When the bathtub becomes a pool of blood, when fragrant shoulders turn to rotting flesh, when laughter turns to wailing—a moment of beauty comes at an eternal price.

## Skill set 1

Harbinger of the New Era SP-1 · Isle of Echoes

### Passive

**Horrifying Encounter**: After being attacked, Stress +10, and apply 1 stack of \[Dread\] to the attacker (can trigger 3 times per round). When this unit has 4 or more \[Neg Status\], this passive has no effect.

**Return of Horror Stories**: When attacking, deals an additional (own ATK x200%) Genesis DMG.

**Secretion of Goos**: At the end of the round, summons 2 Goos on the Loose.

### Incantation

**When Crimson Seeps · Rank 1**: Mass attack. Deals 100% Mental DMG to 2 enemies, then inflicts 1 stack of \[Venomous Gash\] on the targets.

**When Crimson Seeps · Rank 2**: Mass attack. Deals 100% Mental DMG to 2 enemies, then inflicts 2 stacks of \[Venomous Gash\] on the targets.

**When Stench Chokes · Rank 1**: Mass debuff. Inflicts DMG Dealt -20% on all enemies for 2 rounds.

**When Stench Chokes · Rank 2**: Mass debuff. Inflicts DMG Dealt -25% on all enemies for 2 rounds.

### Ultimate

**Drowned in Delusions**: Mass attack. Deals 200% Mental DMG to all enemies, then inflicts 3 stacks of \[Venomous Gash\] on the targets.

## Skill set 2

Issue 53 EX-7 · Battle 2 · Limbo

### Passive

**Horrifying Encounter**: After being attacked, Stress +10, and apply 1 stack of \[Dread\] to the attacker (can trigger 3 times per round). When this unit has 4 or more \[Neg Status\], this passive has no effect.

### Incantation

**When Crimson Seeps · Rank 1**: Mass attack. Deals 100% Mental DMG to 2 enemies, then inflicts 1 stack of \[Venomous Gash\] on the targets.

**When Crimson Seeps · Rank 2**: Mass attack. Deals 100% Mental DMG to 2 enemies, then inflicts 2 stacks of \[Venomous Gash\] on the targets.

**When Stench Chokes · Rank 1**: Mass debuff. Inflicts DMG Dealt -20% on all enemies for 2 rounds.

**When Stench Chokes · Rank 2**: Mass debuff. Inflicts DMG Dealt -25% on all enemies for 2 rounds.

### Ultimate

**Drowned in Delusions**: Mass attack. Deals 200% Mental DMG to all enemies, then inflicts 3 stacks of \[Venomous Gash\] on the targets.

## Statuses

- **Dread**: DMG Taken Reduction -5%; at the end of the round, deal (the holder's current HP x3%) Genesis DMG. When targeted by a healing, buff, counter, or channel incantation, dispel 1 stack of this status. At the end of the round, if this status has reached 10 stacks, additionally lose 90% of current HP (stackable up to 10 times).
- **Venomous Gash**: Genesis DMG Taken +10%. When attacked, take an additional (own ATK x20%) Genesis DMG.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| "Bath Invitation" | “共浴邀约” | “共浴邀約” | 「共浴の誘い」 | ‘목욕 초대’ |
