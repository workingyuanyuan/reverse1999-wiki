---
title: "Facao"
description: "Facao is a Star boss that deals Reality DMG, met in Isle of Echoes."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "法曹"
  - "법조"
sources:
  - title: "re1999-data, mainland client 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, tower_boss.json, tower_boss_episode.json, tower_boss_time.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, mainland client 113.0.1422: CharacterDataConfig.lua (the HP of an enemy)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data, mainland client 113.0.1422: TowerConfig.lua (Isle of Echoes)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/tower/config/TowerConfig.lua
  - title: "re1999-data, mainland client 113.0.1422: TowerEpisodeMo.lua (Isle of Echoes)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/tower/model/TowerEpisodeMo.lua
  - title: "re1999-data-global, global client 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, tower_boss.json, tower_boss_episode.json, tower_boss_time.json and the text in each language"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
  - title: "Reverse: 1999 Wiki (Fandom), Facao (Enemy), revision 19016"
    url: https://reverse1999.fandom.com/wiki/Facao_(Enemy)?oldid=19016
---
| Field | Value |
| --- | --- |
| Afflatus | Star |
| Damage | Reality |
| Met in | [Isle of Echoes](/enemies/isle-of-echoes/) |

## Stages

| Stage | Mode | Level | HP |
| --- | --- | --- | --- |
| Mountain Ghost 5 | Isle of Echoes | Insight III Level 10 | 202,297 |

## Description

> The bailiff of Pei City, in charge of upholding the law.
>
> To the common people, he is a symbol of fairness and justice. He carries only a sword in his hands, using it solely for matters of law and order.

## Skills

### Passive

**Kindness and Cruelty**: Gain 1 stack of \[Triumphal\] when attacking or being attacked. After performing an active attack with over 4 stacks of \[Triumphal\], consume all \[Triumphal\] stacks for a follow-up attack.

**Righteous Facade**: For every 10% missing Max HP, gain DMG Taken Reduction +5%.

If no actions were taken this round, at the end of the round, recover 25% Max HP to self and grant 2 stacks of \[Rousing Morale\] to self, triggers up to 4 times.

### Incantation

**Righteous Path · Rank 1**: 1-target attack. Deals 180% Reality DMG. Inflicts the \[Harried\] status on the target hit. Deals an additional Reality DMG +40% and removes \[Harried\] if the target is already in the \[Harried\] status.

**Righteous Path · Rank 2**: 1-target attack. Deals 210% Reality DMG. Inflicts the \[Harried\] status on the target hit. Deals an additional Reality DMG +60% and removes \[Harried\] if the target is already in the \[Harried\] status.

**Zero Tolerance · Rank 1**: Mass attack. Deals 120% Reality DMG to 2 enemies. Inflicts Reality DEF -20% for 2 rounds on the targets hit.

**Zero Tolerance · Rank 2**: Mass attack. Deals 140% Reality DMG to 2 enemies. Inflicts Reality DEF -20% for 2 rounds on the targets hit.

### Ultimate

**Ethical Dilemmas**: Mass attack. Deals 320% Reality DMG to all enemies. Grants 1 stack of \[Rousing Morale\] to self.

## Statuses

- **Triumphal**: Buff mark. Enhances certain incantation effects.
- **Rousing Morale**: DMG Bonus +50% when attacking (reduced by 1 stack on trigger).
- **Harried**: Debuff mark. Triggers additional effects when receiving certain attacks.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Facao | 法曹 | 法曹 | 法曹 | 법조 |
