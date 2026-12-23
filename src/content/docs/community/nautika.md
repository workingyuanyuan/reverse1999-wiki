---
title: "Nautika guide"
description: "The strength and play of Nautika were evaluated by 春风满马 in version 2.8."
aliases:
  - "諾諦卡攻略"
  - "ノーティカ攻略"
  - "노티카 공략"
  - "诺谛卡攻略"
appliesTo: "Version 2.8, CN server; 1 guide by 春风满马 (Bilibili, published 2025-05-15; read 2026-12-02)"
lastVerified: 2026-12-02
caveat: "Every figure and rating is the creator's own, under the conditions in its row, for the game version and server the creator played."
sources:
  - title: "【重返未来1999】二周年限定！薪血队大核到来！——诺谛卡0塑造全面评测丨机制详解 技能解析 适配队友 出牌思路 心相＆共鸣 (Bilibili, 春风满马, 2025-05-15)"
    url: https://www.bilibili.com/video/BV1zFE1zRE5m/
  - title: "re1999-data-global, global client 112.0.1112: key_binding.json (default keys)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/json/key_binding.json
  - title: "re1999-data-global, global client 112.0.1112: fight_technique.json (Battle Technique tutorial)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/json/fight_technique.json
  - title: "re1999-data-global, global client 112.0.1112: FightViewHandCard.lua (hand, keys and round start)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/view/FightViewHandCard.lua
  - title: "re1999-data-global, global client 112.0.1112: FightOperationDataMgr.lua (end of the actions, enemy lock)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/model/data/FightOperationDataMgr.lua
---

## Default keys

| Action | Mouse or touch | Keyboard (PC) |
| --- | --- | --- |
| Cast an incantation or the Ultimate | Click the card | 1 to 9, counted from the left end of the hand |
| Move a card, merge two cards | Drag the card | None |
| Lock an enemy as the target | Click the enemy | Q: to the left. E: to the right |
| Take back all of the round's actions | Click the action area | R |

- Two cards of the same incantation and rank merge into one of the next rank once they stand next to each other.
- Casting a card and moving one spend 1 AP each, and the round starts by itself when the last AP is spent ([Controls](/systems/controls/)).

## Role and rating

|  | [春风满马](https://www.bilibili.com/video/BV1zFE1zRE5m/) |
| --- | --- |
| Tip | Nautika is a Spirit main damage dealer and the core of the Bloodtithe team, carrying arcanists who burn their own HP. |
| Reason | She also brings strong damage reduction, a revive and higher Healing Taken, so she survives her own HP burning. |
| Reason | Her Max HP in battle often passes 30,000, which keeps her from dying suddenly while burning HP and drives her damage. |
| Reason | Her design meets essentially every need of an HP-burning main damage dealer. |
| Reason | As a limited arcanist she is tied to the Bloodtithe system rather than being a main damage dealer for any team. |
| Reason | She is a strong main damage dealer on her own: with no Bloodtithe teammates and only general supports such as Lopera, she still clears all kinds of hard stages. |

## Incantations and Insight

|  | [春风满马](https://www.bilibili.com/video/BV1zFE1zRE5m/) |
| --- | --- |
| Tip | Aim for A Thousand Scars rather than A Thousand Springs: its damage is higher in most cases. |
| Reason | However many spears she throws, they count as one attack: they cannot trigger extra-action effects several times, but they spend count-based buffs such as Bullet and Discernment efficiently. |
| Reason | At 30,000 Max HP each spear hits as if with 7,500 ATK and the final mass attack with 15,000, against about 2,000 ATK for an ordinary main damage dealer, or 2,500 with an ATK buffer, so her damage is huge even at 100%. |
| Tip | Have her act every round: each action refreshes all her Higge stacks, so once built they in effect never run out. |
| Reason | At Insight 3 max level with an HP Psychube and HP Resonance she has about 22,000 Max HP; Higge adds 30% and teammates about 2,000 more, past 30,000. |
| Reason | Haunting Pain is mediocre: it deals less damage than one spear of her Ultimate and usually yields only 1 or 2 Bloodtithe. |
| Tip | Use Haunting Pain mainly to stack Higge fast at the start and to lower her HP before a burst so she gains from the buffs. |
| Reason | Martyr of the Abyss is an all-rounder: one cast turns the whole team's HP into Bloodtithe, buffs the allies and still lands a little single-target damage. |
| Reason | With Adversity (from Martyr of the Abyss) and Mother Spirit's Guidance (from Weaver of Light) both on her, low HP leaves her very durable, and the higher Healing Taken refills HP for the next round of burning. |
| Reason | Each of her incantations burns a large share of her own HP, so Bloodtithe builds fast but her own survival is at risk. |
| Reason | With enough Bloodtithe she regains Reborn at the start of every round, and with the healing boost of Mother Spirit's Guidance she recovers over 10,000 HP when it triggers. |
| Tip | With these safeguards, push her HP down freely to reach her highest damage. |

## Psychubes

|  | [春风满马](https://www.bilibili.com/video/BV1zFE1zRE5m/) |
| --- | --- |
| Tip | Her exclusive Psychube Embrace the Past is strongly recommended, at full Amplification. |
| Reason | Its 4,300 base HP is 1,500 above ordinary Psychubes, and with 16% HP before battle and 15% more in battle it adds over 9,000 to her Max HP. |
| Reason | For Nautika, Max HP is damage. |
| Reason | It also gives her 32% Critical Rate and 48% Critical DMG, with conditions so easy that both stay active almost all fight. |
| Tip | The one condition to watch is 50 Max Bloodtithe for the team: Nautika supplies 38 herself, and the other three easily cover the last 12. |
| Reason | With the high Critical Rate and Critical DMG from this Psychube, Adieu, Mother Earth turns them into even more damage for her. |

## Resonance

|  | [春风满马](https://www.bilibili.com/video/BV1zFE1zRE5m/) |
| --- | --- |
| Tip | Fill her Resonance with HP pieces first, then raise Critical Rate, Critical DMG and DMG Bonus; leave out the three-cell ATK piece. |
| Tip | For the Resonance Pattern, choose Stupefaction, which raises her HP greatly, her key stat. |

## Teams

|  | [春风满马](https://www.bilibili.com/video/BV1zFE1zRE5m/) |
| --- | --- |
| Tip | Her teammates should also build Bloodtithe fast: Semmelweis with Euphoria, Bloodtithe Ezra, Eternity with Euphoria and Medicine Pocket with Euphoria each burn a share of HP after acting. |
| Reason | Burns count by the total HP they take, not by how often they happen: with no healing, the team's HP sinks and every later burn brings in less. |
| Tip | Bring a healer who restores the whole team's HP efficiently, such as Bloodtithe Ezra or Fatutu. |
| Reason | With enough healing, her own card plays alone still yield plenty of Bloodtithe. |
| Tip | To raise the 30% rate for HP lost to attacks, bring Fatutu or Kakania: damage they share counts as self-burn, so a team with Kakania keeps 65% of damage taken as Bloodtithe and one with Fatutu 82.5%. |
| Reason | Against heavy attacks, Fatutu can add 6 to 8 Bloodtithe to the team in a single round. |
| Reason | In the HP-burn team, most of what Ezra and Medicine Pocket add goes into building Bloodtithe, so a team with more direct damage buffs is the one to choose. |

### HP-burn team

|  | 春风满马 |
| --- | --- |
| Members | [Nautika](/arcanists/nautika/) + [Semmelweis](/arcanists/semmelweis/) + [Ezra](/arcanists/ezra/) + [Medicine Pocket](/arcanists/medicine-pocket/) |
| Note | A classic HP-burn team in which all four burn HP and buff Nautika: Semmelweis and Medicine Pocket with Euphoria, and Bloodtithe Ezra. |
| Reason | Semmelweis with Euphoria adds Max HP, DMG Bonus, Critical Rate and Critical DMG, extra-action damage, Healing Done and DMG Taken Reduction, exactly what Nautika needs most. |
| Reason | With Euphoria, Semmelweis also regains Moxie on her own, so she reaches her Ultimate and gives all her buffs without taking card plays. |
| Reason | Bloodtithe Ezra burns and heals at once: one card can bring a half-HP team to full, ripe mushrooms heal the team by percentage, and the Ultimate adds 6 Bloodtithe directly. |
| Reason | The drawback of Ezra is that burning and healing both need card plays: without them, the team gets almost nothing from that slot. |
| Reason | Medicine Pocket with Euphoria plays two healing cards free each round: they burn HP while the team is high and heal it while the team is low. |
| Tip | Play the debuff card of Medicine Pocket just before the Ultimate burst of Nautika for a useful extra buff. |
| Reason | Eternity with Euphoria is left out: she only burns HP, and only by playing her cards, competing for card plays with Nautika and Ezra. |

### Fatutu and Flutterpage team

|  | 春风满马 |
| --- | --- |
| Members | [Fatutu](/arcanists/fatutu/) + [Flutterpage](/arcanists/flutterpage/) + [Semmelweis](/arcanists/semmelweis/) or [Lopera](/arcanists/lopera/) + [Nautika](/arcanists/nautika/) |
| Note | Fatutu heals and builds Bloodtithe; once the team's follow-up attacks fill the 25 Gust stacks, Adieu, Mother Earth of Flutterpage turns Critical Rate and Critical DMG into DMG Bonus; Semmelweis with Euphoria or Lopera buffs, and Nautika deals the damage. |
| Reason | Here Fatutu takes the healer slot: she builds Bloodtithe fast against harder-hitting enemies and heals as much as Ezra after her Ultimate. |
| Reason | Fatutu gives extra actions 60% more damage and 60% Critical DMG, all of which the Ultimate of Nautika takes in full, a perfect match. |
| Reason | Reaching the 25 Gust stacks for Adieu, Mother Earth is easy in this team, since Nautika, Semmelweis and Fatutu each follow up reliably. |
| Reason | The high Critical Rate and Critical DMG that Nautika gets from Resonance and Psychube turn into a large damage buff under Adieu, Mother Earth, which is why Flutterpage joins. |
| Tip | Without Semmelweis, take Lopera: she adds the Might that Nautika lacks and raises the buff of Adieu, Mother Earth further. |
| Reason | In this team Nautika plays more like a follow-up attack damage dealer. |

## Card play

|  | [春风满马](https://www.bilibili.com/video/BV1zFE1zRE5m/) |
| --- | --- |
| Tip | Mother Spirit's Guidance needs renewing only once every 3 rounds; while it lasts, teammates' HP burning keeps setting off Mouth of the Mother, whose own HP cost in turn feeds Bloodtithe toward the next one. |
| Tip | When the team is below half HP, play healing cards first to raise it, then burn: the burns yield far more. |
| Tip | Against groups her Ultimate earns its keep with its second-stage mass attack, so cast it the moment it is ready. |
| Tip | Against a single enemy her Ultimate pays off best when cast late, once Bloodtithe has piled up and her HP is low: it then gets the full buffs and refills her HP in one go. |
| Tip | Play Gates of Horn and Ivory the moment you draw it; no card in the team ranks above it. |
| Tip | Haunting Pain ranks far lower and can usually wait; the exception is the start of a fight, when she needs Higge and Max HP quickly. |
