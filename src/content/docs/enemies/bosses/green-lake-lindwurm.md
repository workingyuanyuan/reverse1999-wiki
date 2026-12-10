---
title: "Green Lake Lindwurm"
description: "Green Lake Lindwurm is a boss that deals Reality DMG, met in Lucidscape."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "The skills of Green Lake Lindwurm differ from stage to stage."
lastVerified: 2026-12-09
aliases:
  - "綠湖林德蟲"
  - "绿湖林德虫"
  - "レイクミドロリンドワーム"
  - "그린 레이크 린드웜"
sources:
  - title: "re1999-data, mainland client 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk_ver2.json, weekwalk_ver2_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, mainland client 113.0.1422: CharacterDataConfig.lua (the HP of an enemy)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data, mainland client 113.0.1422: WeekWalk_2HeartResultView.lua (Lucidscape)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk_2/view/WeekWalk_2HeartResultView.lua
  - title: "re1999-data-global, global client 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk_ver2.json, weekwalk_ver2_scene.json and the text in each language"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| Field | Value |
| --- | --- |
| Afflatus | Star, Mineral, Beast |
| Damage | Reality |
| Met in | [Lucidscape](/enemies/lucidscape/) |

## Stages

| Stage | Mode | Afflatus | Level | HP | Skill set |
| --- | --- | --- | --- | --- | --- |
| Issue 2 EX-3 · Battle 2 | Lucidscape | Star | Insight III Level 20 | 74,066 | 1 |
| Issue 6 EX-3 · Battle 2 | Lucidscape | Mineral | Insight III Level 20 | 148,132 | 2 |
| Issue 11 EX-3 · Battle 2 | Lucidscape | Star | Insight III Level 20 | 148,132 | 3 |
| Issue 13 EX-3 · Battle 1 | Lucidscape | Mineral | Insight III Level 20 | 157,248 | 4 |
| Issue 14 EX-3 · Battle 1 | Lucidscape | Star | Insight III Level 20 | 159,527 | 5 |
| Issue 16 EX-3 · Battle 2 | Lucidscape | Beast | Insight III Level 20 | 148,132 | 6 |
| Issue 18 EX-3 · Battle 2 | Lucidscape | Beast | Insight III Level 20 | 154,066 | 7 |

## Description

> A Lindwurm mutated by Green Lake.
>
> Rather than pet its head, it would prefer that people reach into its gaping mouth.

## Skill set 1

Issue 2 EX-3 · Battle 2 · Lucidscape

### Passive

**Corrupted Gift III**: When attacking, if the caster's HP is higher than 80%, additionally inflicts 1 stack of \[Pollution\]. Lasts 1 round.

### Incantation

**Deranged Intimidation · Rank 1**: 1-target attack. Deals 175% Reality DMG. Inflicts 1 stack of \[Pollution\] for 1 round on the target hit.

**Deranged Intimidation · Rank 2**: 1-target attack. Deals 225% Reality DMG. Inflicts 1 stack of \[Pollution\] for 1 round on the target hit.

**Terrifying Roll · Rank 1**: Mass attack. Deals 120% Reality DMG to 2 enemies. Targets afflicted with \[Pollution\] take an additional 50% Reality DMG.

**Terrifying Roll · Rank 2**: Mass attack. Deals 150% Reality DMG to 2 enemies. Targets afflicted with \[Pollution\] take an additional 50% Reality DMG.

### Ultimate

**Suffocating Mist**: 1-target attack. Deals 500% Reality DMG. Inflicts 2 stacks of \[Pollution\] for 1 round on the target hit.

## Skill set 2

Issue 6 EX-3 · Battle 2 · Lucidscape

### Passive

**Control Resistance**: When a round ends, if the caster is in \[Control\], the caster gains 1 stack of \[Control Resistance\].

**Noxious**: After attacking, inflicts 1 stack of \[Pollution\] on the target for 1 round. When defeated, dispels \[Pollution\] from all enemies.

### Incantation

**Deranged Intimidation · Rank 1**: 1-target attack. Deals 175% Reality DMG. Inflicts 1 stack of \[Pollution\] for 1 round on the target hit.

**Deranged Intimidation · Rank 2**: 1-target attack. Deals 225% Reality DMG. Inflicts 1 stack of \[Pollution\] for 1 round on the target hit.

**Terrifying Roll · Rank 1**: Mass attack. Deals 120% Reality DMG to 2 enemies. Targets afflicted with \[Pollution\] take an additional 50% Reality DMG.

**Terrifying Roll · Rank 2**: Mass attack. Deals 150% Reality DMG to 2 enemies. Targets afflicted with \[Pollution\] take an additional 50% Reality DMG.

### Ultimate

**Suffocating Mist**: 1-target attack. Deals 500% Reality DMG. Inflicts 2 stacks of \[Pollution\] for 1 round on the target hit.

## Skill set 3

Issue 11 EX-3 · Battle 2 · Lucidscape

### Passive

**Intense Vendetta**: When taking fatal damage for the first time, purifies \[Stats Down\], \[Neg Status\], and \[Control\] from self, and gains \[Immunity\] this round, recovering 100% of Max HP, then attacks a random enemy target 1 time.

**Corrupted Gift III**: When attacking, if the caster's HP is higher than 80%, additionally inflicts 1 stack of \[Pollution\]. Lasts 1 round.

### Incantation

**Deranged Intimidation · Rank 1**: 1-target attack. Deals 175% Reality DMG. Inflicts 1 stack of \[Pollution\] for 1 round on the target hit.

**Deranged Intimidation · Rank 2**: 1-target attack. Deals 225% Reality DMG. Inflicts 1 stack of \[Pollution\] for 1 round on the target hit.

**Terrifying Roll · Rank 1**: Mass attack. Deals 120% Reality DMG to 2 enemies. Targets afflicted with \[Pollution\] take an additional 50% Reality DMG.

**Terrifying Roll · Rank 2**: Mass attack. Deals 150% Reality DMG to 2 enemies. Targets afflicted with \[Pollution\] take an additional 50% Reality DMG.

### Ultimate

**Suffocating Mist**: 1-target attack. Deals 500% Reality DMG. Inflicts 2 stacks of \[Pollution\] for 1 round on the target hit.

## Skill set 4

Issue 13 EX-3 · Battle 1 · Lucidscape

### Passive

**Intense Vendetta**: When taking fatal damage for the first time, purifies \[Stats Down\], \[Neg Status\], and \[Control\] from self, and gains \[Immunity\] this round, recovering 100% of Max HP, then attacks a random enemy target 1 time.

**Corrupted Gift III**: When attacking, if the caster's HP is higher than 80%, additionally inflicts 1 stack of \[Pollution\]. Lasts 1 round.

### Incantation

**Deranged Intimidation · Rank 1**: 1-target attack. Deals 175% Reality DMG. Inflicts 1 stack of \[Pollution\] for 1 round on the target hit.

**Deranged Intimidation · Rank 2**: 1-target attack. Deals 225% Reality DMG. Inflicts 1 stack of \[Pollution\] for 1 round on the target hit.

**Terrifying Roll · Rank 1**: Mass attack. Deals 120% Reality DMG to 2 enemies. Targets afflicted with \[Pollution\] take an additional 50% Reality DMG.

**Terrifying Roll · Rank 2**: Mass attack. Deals 150% Reality DMG to 2 enemies. Targets afflicted with \[Pollution\] take an additional 50% Reality DMG.

### Ultimate

**Suffocating Mist**: 1-target attack. Deals 500% Reality DMG. Inflicts 2 stacks of \[Pollution\] for 1 round on the target hit.

## Skill set 5

Issue 14 EX-3 · Battle 1 · Lucidscape

### Passive

**Intense Vendetta**: When taking fatal damage for the first time, purifies \[Stats Down\], \[Neg Status\], and \[Control\] from self, and gains \[Immunity\] this round, recovering 100% of Max HP, then attacks a random enemy target 1 time.

**Corrupted Gift III**: When attacking, if the caster's HP is higher than 80%, additionally inflicts 1 stack of \[Pollution\]. Lasts 1 round.

### Incantation

**Deranged Intimidation · Rank 1**: 1-target attack. Deals 175% Reality DMG. Inflicts 1 stack of \[Pollution\] for 1 round on the target hit.

**Deranged Intimidation · Rank 2**: 1-target attack. Deals 225% Reality DMG. Inflicts 1 stack of \[Pollution\] for 1 round on the target hit.

**Terrifying Roll · Rank 1**: Mass attack. Deals 120% Reality DMG to 2 enemies. Targets afflicted with \[Pollution\] take an additional 50% Reality DMG.

**Terrifying Roll · Rank 2**: Mass attack. Deals 150% Reality DMG to 2 enemies. Targets afflicted with \[Pollution\] take an additional 50% Reality DMG.

### Ultimate

**Suffocating Mist**: 1-target attack. Deals 500% Reality DMG. Inflicts 2 stacks of \[Pollution\] for 1 round on the target hit.

## Skill set 6

Issue 16 EX-3 · Battle 2 · Lucidscape

### Passive

**Control Resistance**: When a round ends, if the caster is in \[Control\], the caster gains 1 stack of \[Control Resistance\].

**Noxious**: After attacking, inflicts 1 stack of \[Pollution\] on the target for 1 round. When defeated, dispels \[Pollution\] from all enemies.

### Incantation

**Deranged Intimidation · Rank 1**: 1-target attack. Deals 175% Reality DMG. Inflicts 1 stack of \[Pollution\] for 1 round on the target hit.

**Deranged Intimidation · Rank 2**: 1-target attack. Deals 225% Reality DMG. Inflicts 1 stack of \[Pollution\] for 1 round on the target hit.

**Terrifying Roll · Rank 1**: Mass attack. Deals 120% Reality DMG to 2 enemies. Targets afflicted with \[Pollution\] take an additional 50% Reality DMG.

**Terrifying Roll · Rank 2**: Mass attack. Deals 150% Reality DMG to 2 enemies. Targets afflicted with \[Pollution\] take an additional 50% Reality DMG.

### Ultimate

**Suffocating Mist**: 1-target attack. Deals 500% Reality DMG. Inflicts 2 stacks of \[Pollution\] for 1 round on the target hit.

## Skill set 7

Issue 18 EX-3 · Battle 2 · Lucidscape

### Passive

**Corrupted Gift III**: When attacking, if the caster's HP is higher than 80%, additionally inflicts 1 stack of \[Pollution\]. Lasts 1 round.

### Incantation

**Deranged Intimidation · Rank 1**: 1-target attack. Deals 175% Reality DMG. Inflicts 1 stack of \[Pollution\] for 1 round on the target hit.

**Deranged Intimidation · Rank 2**: 1-target attack. Deals 225% Reality DMG. Inflicts 1 stack of \[Pollution\] for 1 round on the target hit.

**Terrifying Roll · Rank 1**: Mass attack. Deals 120% Reality DMG to 2 enemies. Targets afflicted with \[Pollution\] take an additional 50% Reality DMG.

**Terrifying Roll · Rank 2**: Mass attack. Deals 150% Reality DMG to 2 enemies. Targets afflicted with \[Pollution\] take an additional 50% Reality DMG.

### Ultimate

**Suffocating Mist**: 1-target attack. Deals 500% Reality DMG. Inflicts 2 stacks of \[Pollution\] for 1 round on the target hit.

## Statuses

- **Pollution**: After taking action, takes (the user's ATK x20%) Genesis DMG (stackable).
- **Control**: Statuses that limit characters' actions: Daze, Petrify, Nightmare, Freeze, Disarm, Silence, Seal.
- **Control Resistance**: At 4 stacks, turns into permanent Control Immunity.
- **Immunity**: Immune to \[Stats Down\], \[Neg Status\], and \[Control\] statuses.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Green Lake Lindwurm | 绿湖林德虫 | 綠湖林德蟲 | レイクミドロリンドワーム | 그린 레이크 린드웜 |
