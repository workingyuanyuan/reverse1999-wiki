---
title: "J"
description: "J is a 6-star Beast arcanist who deals Reality DMG with Burn and ripostes and shields allies; he has Euphoria."
appliesTo: "Reverse: 1999, global client 111.0.1077 (version 3.9) and mainland China client 113.0.1422 (version 4.1)"
caveat: "J's own Burn hurts him each time he attacks: 50% less, never below 15% HP, and only from Euphoria level 1 is he immune to it."
lastVerified: 2026-11-22
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:J.png"
    url: https://reverse1999.fandom.com/wiki/File:J.png
  - title: "Image file, uploaded 2024-07-03"
    url: https://static.wikia.nocookie.net/reverse1999/images/5/51/J.png/revision/latest?cb=20240703012011
sources:
  - title: "re1999-data-global, global client 111.0.1077: character, skill and Euphoria tables"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
  - title: "re1999-data-global, global client 111.0.1077: English text"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/7308a19ec644c60fd539034c9815cfaa23237dda/data/configs/language/language_en.json
  - title: "re1999-data, mainland client 113.0.1422: character.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json/character.json
  - title: "re1999-data, mainland client 113.0.1422: character_level.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json/character_level.json
  - title: "re1999-data, mainland client 113.0.1422: character_rank.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json/character_rank.json
  - title: "re1999-data, mainland client 113.0.1422: SkillConfig.lua (stats by level and Insight)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/SkillConfig.lua
  - title: "re1999-data, mainland client 113.0.1422: HeroMo.lua (base stats on the stats screen)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/model/HeroMo.lua
  - title: "Reverse: 1999 Wiki (Fandom), J, revision 94458"
    url: https://reverse1999.fandom.com/wiki/J?oldid=94458
  - title: "【重返未来1999】燃烧新宠？烧血新宠？——Joe 0塑造全面评测丨机制详解 技能解析 出牌思路 心相＆共鸣 (Bilibili, 春风满马, 2024-06-27)"
    url: https://www.bilibili.com/video/BV14n4y1X7DE/
  - title: "J机制测试 (NGA, 欧米嘉·风焰, 2024-06-27)"
    url: https://bbs.nga.cn/read.php?tid=40683186
  - title: "狂想J机制测试及护盾生存位横向对比 (NGA, 欧米嘉·风焰, 2026-06-12)"
    url: https://bbs.nga.cn/read.php?tid=46968110
---

![J, full-length art](/art/characters/j.webp)

| Field | Value |
| --- | --- |
| Rarity | 6 stars |
| Afflatus | Beast |
| Damage | Reality |
| Tags | Shield, Burn, Support, Riposte |
| Birthday | April 18 |
| Resonance Patterns | [Z-shaped set](/systems/resonance/): Elucidation, Genuinity, Mercy, Equanimity, Equibalance |
| Psychubes recommended in game | [The Unbearable Lightness](/psychubes/the-unbearable-lightness/), [Family Mentor](/psychubes/family-mentor/), [Blasphemer of Night](/psychubes/blasphemer-of-night/) |
| Mainland release | 2024-06-27 |
| Global release | 2024-11-21 |
| Garments | [The Lone Wolf's Howl](/garments/store/) |
| Profile | [Cover, items, stories, garments and voice lines](/arcanists/j/profile/) |

## Stats

| Insight | Level | HP | ATK | Reality DEF | Mental DEF | Critical Technique |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,449 | 241 | 129 | 129 | 368 |
| 0 | 30 | 2,199 | 367 | 196 | 196 | 368 |
| 1 | 40 | 3,687 | 614 | 329 | 329 | 417 |
| 2 | 50 | 5,498 | 916 | 490 | 490 | 466 |
| 3 | 60 | 6,468 | 1,077 | 577 | 577 | 515 |

Each Insight stage adds 13.4% of the level 1 value, rounded down; the rows include it. Psychubes and Resonance add to these base values.

## Incantations

### Hardness Testing

**Rank 1**: 1-target attack. Deals 180% Reality DMG. Inflicts 2 stacks of \[Burn\] on the target hit; for every stack of \[Burn\] on self, grant all allies DMG Dealt +1% for 2 rounds.

**Rank 2**: 1-target attack. Deals 270% Reality DMG. Inflicts 2 stacks of \[Burn\] on the target hit; for every stack of \[Burn\] on self, grant all allies DMG Dealt +1% for 2 rounds.

**Rank 3**: 1-target attack. Deals 450% Reality DMG. Inflicts 2 stacks of \[Burn\] on the target hit; for every stack of \[Burn\] on self, grant all allies DMG Dealt +1% for 2 rounds.

### Heat Treating

**Rank 1**: Mass counter. Grants all allies a \[Shield\] with (J's ATK x100%) HP for 2 rounds, with each stack of \[Burn\] on self granting an additional 3% Shield Multiplier. After an ally holding a Shield is attacked, J ripostes with \[Tempering\].

**Rank 2**: Mass counter. Grants all allies a \[Shield\] with (J's ATK x150%) HP for 2 rounds, with each stack of \[Burn\] on self granting an additional 3% Shield Multiplier. After an ally holding a Shield is attacked, J ripostes with \[Tempering\].

**Rank 3**: Mass counter. Grants all allies a \[Shield\] with (J's ATK x250%) HP for 2 rounds, with each stack of \[Burn\] on self granting an additional 3% Shield Multiplier. After an ally holding a Shield is attacked, J ripostes with \[Tempering\].

## Ultimate: Over the Haight Street!

Mass attack. Deals 350% Reality DMG to all enemies. Right before attacking, inflict \[Burn\] on the targets equal to the number of \[Burn\] stacks on self. J does not gain \[Burn\] stacks from this attack, and for every excess \[Burn\] stack on the main target, this attack deals an additional 10% Reality DMG.

## Inheritance

**Insight 1 · Bodily Furnace**: When attacking, gain an ATK percentage equal to 0.5x the number of \[Burn\] stacks on self, and resolve own \[Burn\] to deal damage to self while retaining the number of stacks. Every time after J's attack successfully inflicts \[Burn\], J grants the same number of \[Burn\] stacks to self. Take 50% less damage from resolving own \[Burn\] stacks, and never fall below 15% HP this way.

**Insight 2 · Bodily Furnace II**: DMG Dealt +8% when entering battle.

**Insight 3 · Bodily Furnace III**: J's \[Burn\] stack limit is increased to 35, and becomes immune to \[Freeze\] and \[Cold\] while in the \[Burn\] status. At the start of the round, if J is below 50% HP, dispel all non-Burn \[Stats Down\] and \[Neg Status\] from self, then grant Critical Rate +20% to self for 1 round.

| Insight | Max level | Materials |
| --- | --- | --- |
| 1 | 40 | Sharpodonty 18,000; Page of Beastly Thirst ×6; Magnesia Crystal ×6; Esoteric Bones ×5 |
| 2 | 50 | Sharpodonty 40,000; Scroll of Beastly Thirst ×10; Fox Tail ×5; Goose Neck ×5 |
| 3 | 60 | Sharpodonty 200,000; Tome of Beastly Thirst ×16; Platinum Ouija ×5; Mistilteinn ×3 |

## Portrait

**Portrait 1**: **Heat Treating**: \[Tempering\] now deals 40% Reality DMG. For every 10% Missing HP on self, now deals an additional 15% Reality DMG.

**Portrait 2**: **Bodily Furnace**: Now gain an ATK percentage equal to 1.0x the number of \[Burn\] stacks on self.

**Portrait 3**: **Bodily Furnace**: The \[Burn\] stack limit on self is increased to 45 stacks.

**Portrait 4**: **Over the Haight Street!**: Reality DMG is increased 450%. For every excess \[Burn\] stack on the main target, this attack now deals an additional 15% Reality DMG.

**Portrait 5**: **Bodily Furnace**: Now gain an ATK percentage equal to 1.5x the number of \[Burn\] stacks on self.

## Euphoria

**Epiphany 1, level 1**: **Bodily Furnace** Effects Enhanced:

When attacking, now gains an additional ATK +(base ATK bonus x100%).

\[Bodily Furnace\] Effects Changed:

After successfully inflicting \[Burn\] when attacking, gains the same number of \[Burn\] stacks (triggers even when inflicting excess stacks). Immune to \[Burn\] DMG. J's \[Burn\] stacks do not decrease when resolved.

\[Bodily Furnace III\] Effects Changed:

At the start of the round, triggers the following effects based on the number of J's \[Burn\] stacks (different effects can be gained multiple times):

At 10 stacks of \[Burn\] or above, grants DMG Taken Reduction +1% per stack of \[Burn\] to all allies for 1 round.

At 20 stacks of \[Burn\] or above, dispels all non-\[Burn\] \[Neg Status\] effects and 1 type of \[Stats Down\] or \[Control\] effect from J, and also dispels 1 type of \[Neg Status\], \[Stats Down\], or \[Control\] effect from all other allies.

At 30 stacks of \[Burn\] or above, grants Riposte DMG Bonus +1% per stack of \[Burn\] to all allies for 1 round.

**Epiphany 1, level 2**: **Hardness Testing** no longer grants DMG Dealt bonus to all allies, but it now deals an additional (base Reality DMG x100%) Reality DMG, inflicts 6 stacks of \[Burn\], and counts as a riposte.

**Epiphany 1, level 3**: **Over the Haight Street!** now deals an additional (base Reality DMG x100%) Reality DMG. For each excess stack of \[Burn\] on the main target, this attack now deals an additional (base additional Reality DMG x500%) Reality DMG. After attacking, for each stack of \[Burn\] on J, grants DMG Bonus +2.5% to all allies for 3 rounds.

**Over the Haight Street!** does not take up the allied Incantation Limit.

**Epiphany 1, level 4**: **Heat Treating** now grants a Shield with (base Shield Multiplier x150%) HP; for each stack of \[Burn\] on J, Shield Multiplier +5%. If a target is already holding a Shield, the value of this Shield is stacked on top of that target's existing Shield, up to a maximum Shield value of (J's ATK x600%) HP.

\[Tempering\] now deals an additional (base Reality DMG x900%) Reality DMG and no longer deals more Reality DMG based on J's Missing HP. Instead, it now deals an additional (base additional Reality DMG from Missing HP x50%) Reality DMG for each stack of \[Burn\] on J. After attacking, gains Moxie +1 and grants a Shield with (J's ATK x90%) HP to all allies; for each stack of \[Burn\] on J, Shield Multiplier +2%. If a target is already holding a Shield, the value of this Shield is stacked on top of that target's existing Shield, up to a maximum Shield value of (J's ATK x600%) HP. Extends the duration of each ally's \[Shield\] to 3 rounds. J can gain Moxie and grant Shields this way up to 2 times per round.

## Statuses

- **Burn**: Healing Taken -15% (unstackable). At the end of the round, takes (the holder's ATK x4%) Genesis DMG (stackable up to 30 times, multiple stacks of Burn is regarded as 1 \[Neg Status\], removes 50% of the stacks when triggered).
- **Shield**: Blocks certain DMG for a certain duration.
- **Tempering**: Mass attack. Deals 30% Reality DMG to all enemies. Inflicts 2 stacks of \[Burn\] on the targets hit. For every 10% Missing HP on self, deals an additional 10% Reality DMG.
- **Freeze**: Cannot act. Dispels the effect after taking Mental DMG attack.
- **Cold**: When there are 2 stacks, turns into Freeze status or extends the duration of existing Freeze status for 1 round.
- **Control**: Statuses that limit characters' actions: Daze, Petrify, Nightmare, Freeze, Disarm, Silence, Seal.

## Names

| English | Simplified Chinese | Traditional Chinese | Japanese | Korean |
| --- | --- | --- | --- | --- |
| J | J | J | J | J |

## Mechanics in detail

- In version 2.0, an enemy attack that hits a Shield from Heat Treating sets off [J](/arcanists/j/)'s Tempering riposte even when the attack breaks that Shield.[^1]
- In version 2.0, when one enemy mass attack hits the Heat Treating Shields of several allies, [J](/arcanists/j/) ripostes with Tempering once per ally hit (twice for 2, three times for 3, four times for 4), and each Tempering counts as an Extra Action.[^1]
- In version 2.0, the ATK increase of Bodily Furnace applies to the damage of the attack and is gone before Insight 1 resolves J's own Burn, so that Burn damage is calculated from his ATK without the increase.[^2]
- In version 2.0, the Burn damage that Insight 1 resolves on J is not absorbed by a Shield, while the Burn that resolves at the end of the round is, even when J is below 15% HP.[^2]
- In version 2.0, Preignition on J adds no Burn stacks to the ATK increase of the attack it comes with, but Insight 1 still turns the Burn it inflicts into Burn stacks on J.[^2]
- In version 2.0, Bodily Furnace III raises J's Critical Rate by 20% at the start of every round in which his HP is below 50%, whether or not there is anything to dispel.[^2]
- In version 2.0, the DMG Dealt increase of Hardness Testing is a Stats Up and conflicts with other DMG Bonus Stats Up; as with other buffs of the same name, the higher value is kept, and of equal values the one with more rounds left.[^2]
- In version 2.0, Hardness Testing counts J's Burn stacks for its DMG Dealt increase before Insight 1 and Preignition add the stacks from that attack: with 8 stacks before the cast it gives 8%, not 10%.[^2]
- In version 2.0, Tempering is triggered only while the ally holds J's own Shield; J's Shield cannot coexist with another Shield, and once another arcanist's Shield replaces it, attacks on that ally no longer trigger Tempering.[^2]
- In version 2.0, damage that [Kakania](/arcanists/kakania/) takes on for an ally holding J's Shield does not trigger Tempering, since sharing damage does not count as being attacked.[^2]
- In version 2.0, an attack that an ally holding J's Shield dodges through Riot and Roll from [Regulus](/arcanists/regulus/)'s Ultimate leaves the Shield intact but still triggers Tempering; since Tempering is an action, J's own Riot and Roll ends when he ripostes.[^2]
- In version 2.0, Over the Haight Street! counts only the excess Burn stacks on the main target, but the added damage applies to every target hit, and Preignition stacks on J count as excess too: with the target at 30 Burn stacks, 60 Preignition stacks on J added the full 600%.[^2]
- In version 2.0, enemy counterattacks on J's Shields do not trigger Tempering, and enemy attacks in the allied round, such as a boss's passive Ultimate, trigger no riposte at once: those ripostes are held and resolve together in the enemy round, after an enemy acts.[^2]
- In version 2.0, J cannot riposte with Tempering while Silenced, but can while Disarmed.[^2]
- In version 2.0, Tempering's extra damage for the HP J has lost rises in whole steps of 10% HP: its multiplier is a fixed 30% from 90% to 100% HP, 40% from 80% to 90%, 50% from 70% to 80%, and so on.[^2]
- In version 2.0, the HP that J loses through Bodily Furnace triggers Blood Thirst, the hidden buff that raises the follow-up multiplier of [Semmelweis](/arcanists/semmelweis/), also in the enemy round when he loses it along with a riposte.[^2]
- In version 3.8, with Euphoria, the ATK increase of Bodily Furnace raises only the damage of the attack: it does not raise the Shield that Tempering grants or the Shield cap, and the Shield multiplier counts the Burn stacks J had before that attack.[^3]
- In version 3.8, the ATK from Bodily Furnace is one of the percentage ATK bonuses gained after entering battle and adds to the others of that kind, such as the 12% from a fully amplified [The Unbearable Lightness](/psychubes/the-unbearable-lightness/).[^3]
- In version 3.8, immunity such as that from [Liang Yue](/arcanists/liang-yue/) keeps J from gaining Burn, but stacks he already has remain when the immunity comes later.[^3]
- In version 3.8, with Euphoria, J still gains Burn when he attacks a target already at its Burn stack limit, which he could not do before Euphoria, but in that version he gains none while the target holds more than 35 stacks, a bug.[^3]
- In version 3.8, J's Burn is applied before the debuff that [An-an Lee](/arcanists/an-an-lee/) with Euphoria adds to his attack, and Burn from her does not add to the Burn J gains, unlike Preignition: when the target went from 2 to 11 Burn stacks in one attack, J still gained only 6.[^3]
- In version 3.8, the DMG Taken Reduction that Bodily Furnace III grants with Euphoria is a Stats Up that takes effect together with the usual DMG Taken Reduction increases instead of conflicting with them.[^3]
- In version 3.8, with Euphoria, Hardness Testing counts as a riposte and so as an Extra Action, which lets it trigger every skill and Psychube effect tied to Extra Actions.[^3]
- In version 3.8, Tempering extends the allies' Shields to 3 rounds during the enemy round, so after the next round starts they show 2 rounds left by the time the allies act.[^3]
- In version 3.8, a bug doubles the extra damage that Over the Haight Street! gains from excess Burn stacks.[^3]
- In version 3.8, the DMG Dealt increase that Over the Haight Street! grants with Euphoria is an ordinary DMG Bonus Stats Up that does not stack with others of its kind, and its fraction counts: 87.5% at 35 Burn stacks.[^3]

[^1]: [【重返未来1999】燃烧新宠？烧血新宠？——Joe 0塑造全面评测丨机制详解 技能解析 出牌思路 心相＆共鸣 (Bilibili, 春风满马, 2024-06-27)](https://www.bilibili.com/video/BV14n4y1X7DE/)
[^2]: [J机制测试 (NGA, 欧米嘉·风焰, 2024-06-27)](https://bbs.nga.cn/read.php?tid=40683186)
[^3]: [狂想J机制测试及护盾生存位横向对比 (NGA, 欧米嘉·风焰, 2026-06-12)](https://bbs.nga.cn/read.php?tid=46968110)

## Edition differences

- Epiphany 1, level 3: the bonus that Over the Haight Street! gives all allies per Burn stack is DMG Dealt in the Chinese texts and DMG Bonus in the global client's English text.
