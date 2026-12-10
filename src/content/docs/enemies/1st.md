---
title: "1ST enemies"
description: "1ST In Our Time has 11 battle stages in Story Mode and 11 in Hard Mode, with 7 bosses."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "A Hard Mode stage carries the code of the Story Mode stage it follows, with its own enemies, levels and HP."
lastVerified: 2026-12-09
aliases:
  - "1ST 敵人"
  - "1ST 敌人"
  - "1ST の敵"
  - "1ST 적"
  - "In Our Time"
  - "在我們的時代裡"
  - "在我们的时代里"
  - "われらの時代"
  - "우리들의 시대에"
sources:
  - title: "re1999-data, mainland client 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, mainland client 113.0.1422: CharacterDataConfig.lua (the HP of an enemy)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data-global, global client 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json and the text in each language"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
  - title: "Reverse: 1999 Story Compendium, commit 32bb097: the order of the main-story stages (stage codes)"
    url: https://github.com/VioletWilde/Reverse1999-Story-Compendium/tree/32bb0978c14b933df871cfc60f745fd2b5af9d6c
tableOfContents:
  maxHeadingLevel: 2
---
## Story Mode

### 1ST-01 Wretched Brats

| Wave | Enemy | Afflatus | Damage | Level | HP | Count |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Pumpkin Head Jame | Star | Reality | Lv.1 | 600 | 1 |
| 1 | Little Giant Tommy | Mineral | Reality | Lv.1 | 508 | 1 |

### 1ST-04 Chicago Rescue

| Wave | Enemy | Afflatus | Damage | Level | HP | Count |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Rock · Lindwurm | Mineral | Mental | Lv.1 | 799 | 1 |
| 1 | Beast·Carbuncle | Beast | Reality | Lv.1 | 753 | 1 |
| 2 | Rock · Lindwurm | Mineral | Mental | Lv.1 | 799 | 1 |
| 2 | [Jackalope](/enemies/bosses/jackalope/) (Boss) | Beast | Mental | Lv.1 | 1,197 | 1 |

### 1ST-04 Chicago Rescue · 1st Clear

| Wave | Enemy | Afflatus | Damage | Level | HP | Count |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Rock · Lindwurm | Mineral | Mental | Lv.1 | 799 | 1 |
| 1 | Beast·Carbuncle | Beast | Reality | Lv.1 | 753 | 1 |

### 1ST-05 Sharpodonty and Black Wine

| Wave | Enemy | Afflatus | Damage | Level | HP | Count |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Drunkard John | Mineral | Reality | Lv.1 | 1,036 | 1 |
| 1 | Drunken Joe | Mineral | Reality | Lv.1 | 1,036 | 1 |

### 1ST-06 The Rosa Killer

| Wave | Enemy | Afflatus | Damage | Level | HP | Count |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Drummer | Mineral | Reality | Lv.3 | 984 | 1 |
| 1 | [Girl in Feather Skirt](/enemies/bosses/girl-in-feather-skirt/) (Boss) | Beast | Mental | Lv.3 | 1,576 | 1 |

### 1ST-07 Scorched Woods

| Wave | Enemy | Afflatus | Damage | Level | HP | Count |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Dryad | Plant | Mental | Lv.5 | 1,408 | 2 |
| 2 | Dryad | Plant | Reality | Lv.5 | 1,408 | 2 |

### 1ST-08 Druvis III

| Wave | Enemy | Afflatus | Damage | Level | HP | Count |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Dryad | Plant | Mental | Lv.7 | 1,438 | 2 |
| 1 | Dryad | Plant | Reality | Lv.7 | 1,438 | 1 |
| 2 | Dryad | Plant | Reality | Lv.7 | 1,438 | 2 |
| 2 | Dryad | Plant | Mental | Lv.7 | 1,438 | 1 |

### 1ST-11 Charge Baby, Charge!

| Wave | Enemy | Afflatus | Damage | Level | HP | Count |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Mineral·Carbuncle | Mineral | Reality | Lv.9 | 1,722 | 3 |
| 2 | [Winged Cat](/enemies/bosses/winged-cat/) (Boss) | Spirit | Mental | Lv.9 | 1,887 | 1 |
| 2 | Mineral·Carbuncle | Mineral | Reality | Lv.9 | 1,722 | 2 |

### 1ST-12 Appetizers

| Wave | Enemy | Afflatus | Damage | Level | HP | Count |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Violent Joel | Mineral | Reality | Lv.11 | 1,700 | 1 |
| 1 | Violent Dandy | Beast | Reality | Lv.11 | 1,700 | 1 |
| 1 | [Schneider](/enemies/bosses/schneider/) (Boss) | Beast | Mental | Lv.11 | 2,592 | 1 |

### 1ST-14 The Eye of the Storm

| Wave | Enemy | Afflatus | Damage | Level | HP | Count |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Drummer | Mineral | Reality | Lv.13 | 1,616 | 3 |
| 2 | [Etiquette](/enemies/bosses/etiquette/) (Boss) | Star | Mental | Lv.13 | 1,956 | 1 |
| 2 | Drummer | Mineral | Reality | Lv.13 | 1,616 | 2 |

### 1ST-15 Underground Labyrinth

| Wave | Enemy | Afflatus | Damage | Level | HP | Count |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Concierge](/enemies/bosses/concierge/) (Boss) | Beast | Reality | Lv.15 | 2,100 | 1 |
| 1 | Rioters Allen | Plant | Reality | Lv.15 | 1,735 | 1 |
| 1 | Trianglist | Beast | Mental | Lv.15 | 1,839 | 1 |

### 1ST-16 Heaven Apostles

| Wave | Enemy | Afflatus | Damage | Level | HP | Count |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Wand Lady](/enemies/bosses/wand-lady/) (Boss) | Plant | Mental | Lv.18 | 8,010 | 1 |

## Hard Mode

### 1ST-01 Wretched Brats

| Wave | Enemy | Afflatus | Damage | Level | HP | Count |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Pumpkin Head Jame | Star | Reality | Lv.20 | 1,574 | 1 |
| 1 | Little Giant Tommy | Mineral | Reality | Lv.20 | 1,574 | 1 |

### 1ST-04 Chicago Rescue

| Wave | Enemy | Afflatus | Damage | Level | HP | Count |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Beast·Carbuncle | Beast | Reality | Lv.20 | 1,816 | 1 |
| 1 | Rock · Lindwurm | Mineral | Mental | Lv.20 | 1,925 | 2 |
| 2 | Beast·Carbuncle | Beast | Reality | Lv.20 | 1,816 | 1 |
| 2 | Rock · Lindwurm | Mineral | Mental | Lv.20 | 1,925 | 1 |
| 2 | [Jackalope](/enemies/bosses/jackalope/) (Boss) | Beast | Mental | Lv.20 | 1,923 | 1 |

### 1ST-05 Sharpodonty and Black Wine

| Wave | Enemy | Afflatus | Damage | Level | HP | Count |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Drunkard | Mineral | Reality | Lv.20 | 1,695 | 4 |

### 1ST-06 The Rosa Killer

| Wave | Enemy | Afflatus | Damage | Level | HP | Count |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Girl in Feather Skirt](/enemies/bosses/girl-in-feather-skirt/) (Boss) | Beast | Mental | Lv.20 | 4,154 | 1 |
| 1 | Etiquette | Star | Mental | Lv.20 | 1,923 | 1 |
| 1 | Drummer | Mineral | Reality | Lv.20 | 1,816 | 1 |

### 1ST-07 Scorched Woods

| Wave | Enemy | Afflatus | Damage | Level | HP | Count |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Dryad | Plant | Mental | Lv.25 | 1,959 | 3 |
| 2 | Dryad | Plant | Reality | Lv.25 | 1,959 | 3 |

### 1ST-08 Druvis III

| Wave | Enemy | Afflatus | Damage | Level | HP | Count |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Dryad | Plant | Mental | Lv.25 | 1,959 | 3 |
| 2 | Dryad | Plant | Reality | Lv.25 | 1,959 | 3 |

### 1ST-11 Charge Baby, Charge!

| Wave | Enemy | Afflatus | Damage | Level | HP | Count |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Mineral·Carbuncle | Mineral | Reality | Lv.25 | 2,253 | 3 |
| 2 | [Winged Cat](/enemies/bosses/winged-cat/) (Boss) | Spirit | Mental | Lv.25 | 2,612 | 1 |
| 2 | Mineral·Carbuncle | Mineral | Reality | Lv.25 | 2,253 | 2 |

### 1ST-12 Appetizers

| Wave | Enemy | Afflatus | Damage | Level | HP | Count |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Violent Joel | Mineral | Reality | Lv.28 | 2,612 | 1 |
| 1 | Violent Dandy | Beast | Reality | Lv.28 | 2,612 | 1 |
| 1 | [Schneider](/enemies/bosses/schneider/) (Boss) | Beast | Mental | Lv.28 | 4,512 | 1 |

### 1ST-14 The Eye of the Storm

| Wave | Enemy | Afflatus | Damage | Level | HP | Count |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Trianglist | Beast | Mental | Lv.28 | 1,938 | 1 |
| 1 | Drummer | Mineral | Reality | Lv.28 | 1,828 | 2 |
| 2 | Etiquette | Star | Mental | Lv.28 | 1,936 | 1 |
| 2 | Drummer | Mineral | Reality | Lv.28 | 1,828 | 1 |
| 2 | Trianglist | Beast | Mental | Lv.28 | 1,938 | 1 |

### 1ST-15 Underground Labyrinth

| Wave | Enemy | Afflatus | Damage | Level | HP | Count |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Concierge](/enemies/bosses/concierge/) (Boss) | Beast | Reality | Lv.28 | 2,074 | 1 |
| 1 | Trianglist | Beast | Mental | Lv.28 | 2,077 | 2 |
| 1 | Rioters Allen | Plant | Reality | Lv.28 | 1,959 | 1 |

### 1ST-16 Heaven Apostles

| Wave | Enemy | Afflatus | Damage | Level | HP | Count |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Trianglist | Beast | Mental | Lv.30 | 2,642 | 1 |
| 1 | Trianglist | Beast | Mental | Lv.30 | 2,642 | 1 |
| 1 | [Wand Lady](/enemies/bosses/wand-lady/) (Boss) | Plant | Mental | Lv.30 | 10,998 | 1 |
