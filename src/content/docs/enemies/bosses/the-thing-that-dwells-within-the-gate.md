---
title: "The Thing That Dwells Within the \"Gate\""
description: "The Thing That Dwells Within the \"Gate\" is a Plant boss that deals Mental DMG, met in Limbo."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "“門”中物"
  - "“门”中物"
  - "「扉」の中にあるもの"
  - "‘문’ 너머의 존재"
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
| Afflatus | Plant |
| Damage | Mental |
| Met in | [Limbo](/enemies/limbo/) |

## Stages

| Stage | Mode | Level | HP |
| --- | --- | --- | --- |
| Issue 52 EX-7 · Battle 1 | Limbo | Insight III Level 45 | 470,468 |
| Issue 52 EX-7 · Battle 1 | Limbo | Insight III Level 45 | 470,468 |

## Description

> The "newborns" peeled away from the inner walls of the "gate" during long passages of time.
>
> Flesh-like, breathing, they clumsily mimic human gestures. They can "digest" anything. For them, "assimilation" is the best way to "learn."

## Skills

### Passive

**Vision Within the Gate**: At the end of the round, recovers (own Max HP x20%) HP. After being attacked, gains 3 stacks of \[Burn\] (up to 2 times per round).

**Burning Torment**: When being attacked, for every stack of \[Burn\], Critical DEF -3% to self.

### Incantation

**Dissolve · Rank 1**: 1-target attack. Deals 180% Mental DMG. If HP is above 50%, loses 5% of Max HP and deals additional 50% Mental DMG.

**Dissolve · Rank 2**: 1-target attack. Deals 200% Mental DMG. If HP is above 50%, loses 5% of Max HP and deals additional 80% Mental DMG.

**Derive · Rank 1**: Mass attack. Deals 150% Mental DMG to 2 enemies. Inflicts 1 stack of \[Torment\].

**Derive · Rank 2**: Mass attack. Deals 225% Mental DMG to 2 enemies. Inflicts 2 stacks of \[Torment\].

### Ultimate

**Flesh-Forged**: Mass attack. Deals 400% Mental DMG to all enemies. If the main target is in the \[Torment\] status, this attack gains Leech Rate +20%.

## Statuses

- **Burn**: Healing Taken -15% (unstackable). At the end of the round, takes (the holder's ATK x4%) Genesis DMG (stackable up to 30 times, multiple stacks of Burn is regarded as 1 \[Neg Status\], removes 50% of the stacks when triggered).
- **Torment**: At the end of the round, takes (the user's ATK x5%) Genesis DMG (stackable).

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| The Thing That Dwells Within the "Gate" | “门”中物 | “門”中物 | 「扉」の中にあるもの | ‘문’ 너머의 존재 |
