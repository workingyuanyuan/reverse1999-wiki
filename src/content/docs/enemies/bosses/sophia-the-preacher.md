---
title: "Sophia the Preacher"
description: "Sophia the Preacher is a Spirit boss that deals Mental DMG, met in Limbo."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "傳道者·蘇菲亞"
  - "传道者·苏菲亚"
  - "伝道者・ソフィア"
  - "전도자·소피아"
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
| Issue 55 EX-7 · Battle 1 | Limbo | Insight III Level 45 | 736,531 |

## Description

> Her once familiar face now seems foreign.​​
>
> When "choice" is brought up again, it no longer seems to matter, for you, or for her.

## Skills

### Passive

**Blessing of the Idol**: At the start of the round, randomly gains either \[Reality Boon\] or \[Mental Boon\]. When the \[Irrational Ascension\] status disappears, loses (Max HP x50%) HP.

**Control Adaption**: At the end of the round, if in a \[Control\] status, gains the \[Control Immunity\] status for 3 rounds.

**Old Wounds**: When in the \[Irrational Ascension\] status, after attacking, inflicts 1 effect from the \[Collection of Neg Status\] on the target for 1 round.

### Incantation

**Shed the Past · Rank 1**: 1-target attack. Deals 100% Mental DMG plus (the target's ATK x30%) Genesis DMG. When in the \[Irrational Ascension\] status, inflicts 1 stack of \[Paralyze\] on the target.

**Shed the Past · Rank 2**: 1-target attack. Deals 120% Mental DMG plus (the target's ATK x40%) Genesis DMG. When in the \[Irrational Ascension\] status, inflicts 1 stack of \[Paralyze\] on the target.

**Listen Within · Rank 1**: Mass attack. Deals 100% Mental DMG plus (the target's Current HP x6%) Genesis DMG to 2 enemies. When in the \[Irrational Ascension\] status, this attack inflicts 1 stack of \[Weakness\] on the targets.

**Listen Within · Rank 2**: Mass attack. Deals 120% Mental DMG plus (the target's Current HP x8%) Genesis DMG to 2 enemies. When in the \[Irrational Ascension\] status, this attack inflicts 1 stack of \[Weakness\] on the targets.

### Ultimate

**Her "Faith"**: Self buff. Gains the \[Irrational Ascension\] status.

## Statuses

- **Reality Boon**: Riposte after taking Reality DMG. Dispelled when taking Mental DMG.
- **Mental Boon**: Riposte after taking Mental DMG. Dispelled when taking Reality DMG.
- **Irrational Ascension**: Blocks (own Max HP x50%) HP worth of damage. AP +1, but cannot gain Moxie. At the end of the round, perform a mass attack (undispellable, unstackable with Shields).
- **Control**: Statuses that limit characters' actions: Daze, Petrify, Nightmare, Freeze, Disarm, Silence, Seal.
- **Control Immunity**: Immune to \[Control\] (cannot be dispelled).
- **Collection of Neg Status**: There are 5 effects: \[Gash\], \[Pollution\], \[Poison\], \[Corrode\], and \[Bleed\]. Prioritizes effects not yet applied.
- **Paralyze**: When there are 2 stacks, turns into Daze status or extends the duration of existing Daze status for 1 round.
- **Weakness**: DMG Bonus -25% when attacking (reduced by 1 stack on trigger).
- **Gash**: When attacked, take additional (own ATK x20%) Genesis DMG.
- **Pollution**: After taking action, takes (the user's ATK x20%) Genesis DMG (stackable).
- **Poison**: At the end of the round, takes Genesis DMG based on the user's ATK (stackable).
- **Corrode**: When a round ends, takes Genesis DMG based on the carrier's current HP.
- **Bleed**: After action, takes (the caster's ATK ×100%) Genesis DMG.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Sophia the Preacher | 传道者·苏菲亚 | 傳道者·蘇菲亞 | 伝道者・ソフィア | 전도자·소피아 |
