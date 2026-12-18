---
title: "Glyndŵr"
description: "Glyndŵr is a 4-star Beast arcanist who deals Reality DMG with an eagle's follow-up attacks."
appliesTo: "Reverse: 1999, global client 112.0.1112 (version 3.9) and mainland China client 113.0.1455 (version 4.1)"
caveat: "The eagle's follow-ups and the Extra Action DMG Bonus need Valiant Fledgling on the field, and Glyndŵr's Ultimate summons it when it is not on the field."
lastVerified: 2026-11-22
aliases:
  - "格林杜爾"
  - "格林杜尔"
  - "グリンドゥル"
  - "글린두르"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Glyndŵr.png"
    url: https://reverse1999.fandom.com/wiki/File:Glynd%C5%B5r.png
  - title: "Image file, uploaded 2026-08-18"
    url: https://static.wikia.nocookie.net/reverse1999/images/c/c9/Glynd%C5%B5r.png/revision/latest?cb=20260818172956
sources:
  - title: "re1999-data-global, global client 112.0.1112: character and skill tables"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/f62368e408c79bc76cfcb35af3209aa4caed9380/data/json
  - title: "re1999-data-global, global client 112.0.1112: English text"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/configs/language/language_en.json
  - title: "re1999-data, mainland client 113.0.1455: character.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/4ebd80c77aa9a039c66af13dfede16aba3404620/data/json/character.json
  - title: "re1999-data, mainland client 113.0.1455: character_level.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/4ebd80c77aa9a039c66af13dfede16aba3404620/data/json/character_level.json
  - title: "re1999-data, mainland client 113.0.1455: character_rank.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/4ebd80c77aa9a039c66af13dfede16aba3404620/data/json/character_rank.json
  - title: "re1999-data, mainland client 113.0.1455: SkillConfig.lua (stats by level and Insight)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/4ebd80c77aa9a039c66af13dfede16aba3404620/data/lua/modules/logic/character/config/SkillConfig.lua
  - title: "re1999-data, mainland client 113.0.1455: HeroMo.lua (base stats on the stats screen)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/4ebd80c77aa9a039c66af13dfede16aba3404620/data/lua/modules/logic/character/model/HeroMo.lua
  - title: "Reverse: 1999 Wiki (Fandom), Glyndŵr, revision 113913"
    url: https://reverse1999.fandom.com/wiki/Glyndŵr?oldid=113913
---

![Glyndŵr, full-length art](/art/characters/glyndwr.webp)

| Field | Value |
| --- | --- |
| Rarity | 4 stars |
| Afflatus | Beast |
| Damage | Reality |
| Tags | DPS, Support, Extra Action, Follow-Up |
| Birthday | September 19 |
| Resonance Patterns | [Cross-shaped set](/systems/resonance/): Elucidation, Genuinity, Stupefaction, Aspirational, Hyperphrenia |
| Psychubes recommended in game | [Luck Be a Lady](/psychubes/luck-be-a-lady/) |
| Mainland release | 2026-09-24 |
| Global release | 2026-12-17 |
| Profile | [Cover, items, stories, garments and voice lines](/arcanists/glyndwr/profile/) |

## Stats

| Insight | Level | HP | ATK | Reality DEF | Mental DEF | Critical Technique |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,197 | 242 | 110 | 110 | 301 |
| 0 | 30 | 1,816 | 368 | 167 | 167 | 301 |
| 1 | 40 | 3,045 | 616 | 280 | 280 | 341 |
| 2 | 50 | 4,540 | 919 | 416 | 416 | 381 |

Each Insight stage adds 13.4% of the level 1 value, rounded down; the rows include it. Psychubes and Resonance add to these base values.

## Incantations

### Sweeping Talon

**Rank 1**: Mass attack. Deals 160% Reality DMG to 2 enemies.

If \[Valiant Fledgling\] is present, it performs a follow-up attack that deals 80% Reality DMG to the main target and 1 other random enemy. This follow-up attack counts as 1 extra action.

**Rank 2**: Mass attack. Deals 240% Reality DMG to 2 enemies.

If \[Valiant Fledgling\] is present, it performs a follow-up attack that deals 120% Reality DMG to the main target and 1 other random enemy. This follow-up attack counts as 1 extra action.

**Rank 3**: Mass attack. Deals 400% Reality DMG to 2 enemies.

If \[Valiant Fledgling\] is present, it performs a follow-up attack that deals 200% Reality DMG to the main target and 1 other random enemy. This follow-up attack counts as 1 extra action.

### Annwn's Benediction

**Rank 1**: Mass buff. Grants DMG Bonus +30% to all allies for 2 rounds.

If \[Valiant Fledgling\] is present, it grants Extra Action DMG Bonus +15% to all allies for 2 rounds.

**Rank 2**: Mass buff. Grants DMG Bonus +40% to all allies for 2 rounds.

If \[Valiant Fledgling\] is present, it grants Extra Action DMG Bonus +20% to all allies for 2 rounds.

**Rank 3**: Mass buff. Grants DMG Bonus +50% to all allies for 2 rounds.

If \[Valiant Fledgling\] is present, it grants Extra Action DMG Bonus +25% to all allies for 2 rounds.

## Ultimate: A Well-Earned Treat

Self heal. Recovers (ATK x50%) HP. If \[Valiant Fledgling\] is not present, summons \[Valiant Fledgling\]. Otherwise, casts a rank 1 \[Annwn's Benediction\] and a rank 1 \[Sweeping Talon\] consecutively (each counts as 1 extra action).

## Inheritance

**Insight 1 · Silent Hunter**: Ultimate does not consume AP.

When entering battle, gains Moxie +3.

**Insight 2 · Silent Hunter II**: ATK +5% when entering battle.

| Insight | Max level | Materials |
| --- | --- | --- |
| 1 | 40 | Sharpodonty 8,000; Page of Beastly Thirst ×4; Magnesia Crystal ×3; Perpetual Cog ×2 |
| 2 | 50 | Sharpodonty 25,000; Scroll of Beastly Thirst ×8; Fox Tail ×3; Red Lacquer Slab ×2 |

## Portrait

**Portrait 1**: **Silent Hunter**: When entering battle, now gains Moxie +5.

**Portrait 2**: **A Well-Earned Treat**: If \[Valiant Fledgling\] is present, it now casts \[Annwn's Benediction\] and \[Sweeping Talon\] at rank 2.

**Portrait 3**: **Sweeping Talon**: If \[Valiant Fledgling\] is present, its follow-up attack now deals 160%/240%/400% Reality DMG at rank 1/2/3.

**Portrait 4**: **Annwn's Benediction**: If \[Valiant Fledgling\] is present, it now grants Extra Action DMG Bonus +30%/40%/50% to all allies at rank 1/2/3.

**Portrait 5**: **A Well-Earned Treat**: If \[Valiant Fledgling\] is present, it now casts \[Annwn's Benediction\] and \[Sweeping Talon\] at rank 3.

## Statuses

- **Valiant Fledgling**: A dependent unit attached to Glyndŵr. Cannot be selected as a skill target and disappears when Glyndŵr is defeated. DMG dealt and effects triggered by this unit count as being triggered by Glyndŵr and are calculated based on Glyndŵr's stats.
- **Annwn's Benediction**: Mass buff. Grants DMG Bonus +30% to all allies for 2 rounds.

  If \[Valiant Fledgling\] is present, it grants Extra Action DMG Bonus +15% to all allies for 2 rounds.
- **Sweeping Talon**: Mass attack. Deals 160% Reality DMG to 2 enemies.

  If \[Valiant Fledgling\] is present, it performs a follow-up attack that deals 80% Reality DMG to the main target and 1 other random enemy. This follow-up attack counts as 1 extra action.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| Glyndŵr | 格林杜尔 | 格林杜爾 | グリンドゥル | 글린두르 |
