---
title: "Distortion of Faith"
description: "Distortion of Faith is a Spirit boss that deals Mental DMG, met in Mane's Bulletin."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "Level and HP are those of each stage: the same boss has other values in another stage or mode."
lastVerified: 2026-12-09
aliases:
  - "信仰的移位"
  - "信仰の変遷"
  - "신앙의 이동"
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
  - title: "Reverse: 1999 Wiki (Fandom), Distortion of Faith (Enemy), revision 86895"
    url: https://reverse1999.fandom.com/wiki/Distortion_of_Faith_(Enemy)?oldid=86895
---
| Field | Value |
| --- | --- |
| Afflatus | Spirit |
| Damage | Mental |
| Met in | [Mane's Bulletin](/enemies/manes-bulletin/) |

## Stages

| Stage | Mode | Level | HP |
| --- | --- | --- | --- |
| Distortion of Faith | Mane's Bulletin | Insight III Level 60 | 100,000,000 |

## Description

> A creature of fiction, more deeply rooted to the heart than faith, more stirring to the mind than legend. It's like a sweet song or a kind word, like a mother or an older sister, like an invisible hand brushing gently across your chest, offering comfort and calm, anytime, anywhere.

## Skills

### Passive

**Faith Dissociation**: After being attacked, Obscurity -2 (up to 5 times per round). After being attacked by a Stronger Afflatus, Obscurity -3 (up to 2 times per round). Immune to Control effects, which decrease Obscurity by 10 instead. After being targeted by an actively cast debuff incantation, Obscurity -5. When Obscurity reaches 0, the allied side gains \[Witness Round\] and scores additional points (up to 4 times). Obscurity restores after \[Witness Round\] ends.

**Consciousness Infection**: When being attacked, for each ally present, gains DMG Taken Reduction +30%, Critical Resist Rate +30%, and Critical DEF +30%. If no allies remain, the attacker's Incantation Might -20%. After being targeted by an actively cast debuff incantation, gains 1 stack of \[Infestation\]. After casting Ultimate, removes all \[Infestation\].

**Heresy Inquisition**: When attacking, DMG Bonus +50% for each \[Pos Status\] held. When abilities have been strengthened 1/2 times, this bonus becomes +100%/+200%.

**Transcendence**: After actively taking an action, Observation Point +1. When Observation Points are full, cast Ultimate.

**Blessing**: When attacked by a non-Stronger Afflatus, gains Critical DEF +100%. Any single instance of damage taken will not exceed 30 HP segments. After losing 20/40/100 HP segments, gains Genesis DMG Taken -30%/60%/90%, Final DMG Reduction +20%/40%/60%, and Final DMG Bonus +0%/40%/60%. For every additional 100 HP segments lost, gains Final DMG Reduction +5% and Final DMG Bonus +10% (up to 6 times). Upon losing 40/100 HP segments, abilities are strengthened 1/2 times.

**Reconstruction**: At the start of each round, if not in \[Witness Round\], all enemies gain 1 stack of \[Reconstruction · New\]. Starting from round 11, this unit additionally gains 2 stacks of \[Reconstruction · Verve\].

### Incantation

**Tide of Minds · Rank 1**: Mass attack. Deals 200% Mental DMG to 2 enemies. After attacking, summons 1 Omen of Benevolence. When abilities have been strengthened at least 1 time, deals an additional 60% Mental DMG.

**Shattered Paradise · Rank 1**: Mass attack. Deals 100% Mental DMG to all enemies and inflicts 1 stack of \[Collapse\]. After attacking, summons 1 Manifestation of Grace. When abilities have been strengthened at least 1 time, deals an additional 40% Mental DMG and inflicts 1 additional stack of \[Collapse\].

### Ultimate

**Annihilation of Free Will**: Mass attack. Deals 160% Mental DMG to all enemies and inflicts 2 stacks of \[Collapse\]. Deals an additional 100% Mental DMG for each ally present. When abilities have been strengthened at least 2 times, deals an additional 100% Mental DMG and inflicts 2 additional stacks of \[Collapse\].

## Statuses

- **Witness Round**: During \[Witness Round\], enemies cannot take active actions. Upon entering \[Witness Round\], the battle round limit increases accordingly.
- **Infestation**: At the end of the round, takes (Max HP x5%) Genesis DMG (stackable).
- **Reconstruction · New**: Incantation Might +5%, Ultimate Might +5%, DMG Taken Reduction +5% (stackable; undispellable).
- **Reconstruction · Verve**: Incantation Might +5%, Ultimate Might +5% (stackable; undispellable).
- **Collapse**: Critical Rate -30%, Critical DMG -30%, DMG Taken Reduction -15% (stackable; -1 stack after being targeted by a buff incantation, -3 stacks after casting a buff incantation).

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Distortion of Faith | 信仰的移位 | 信仰的移位 | 信仰の変遷 | 신앙의 이동 |
