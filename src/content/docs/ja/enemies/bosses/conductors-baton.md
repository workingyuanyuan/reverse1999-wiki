---
title: "楽章の指揮棒"
description: "楽章の指揮棒は深眠域に登場する木本源のボスで、メンタルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "Conductor's Baton"
  - "樂章指揮杖"
  - "乐章指挥杖"
  - "악장 지휘봉"
sources:
  - title: "re1999-data、中国本土版クライアント 113.0.1422：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data、中国本土版クライアント 113.0.1422：CharacterDataConfig.lua（敵のHP）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data、中国本土版クライアント 113.0.1422：WeekwalkElementInfoMO.lua（深眠域）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk/model/WeekwalkElementInfoMO.lua
  - title: "re1999-data-global、グローバル版クライアント 111.0.1077：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.jsonと各言語のテキスト"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| 項目 | 内容 |
| --- | --- |
| 本源 | 木 |
| ダメージタイプ | メンタル |
| 登場する章 | [深眠域](/ja/enemies/limbo/) |

## ステージ

| ステージ | モード | レベル | HP |
| --- | --- | --- | --- |
| 第60期 EX-6・バトル2 | 深眠域 | 洞察3 Lv.20 | 98,379 |

## 紹介

> 盗聴者の手に持っている「武器」。指揮棒らしきものだ。
>
> 指揮は奥深い学問だ。影に潜むこの盗聴者は、足音を立てずに近づくコツを覚えていないようだ。

## スキル

### パッシブ

**美しいハーモニー**：自らアタック系スペルを使用した後、自身が【ユニゾン】を1スタック獲得する。

### スペル

**テンポ合わせ・ランク1**：範囲攻撃。敵2体に150%のメンタルダメージを与える。【ユニゾン】が2スタック以上ある場合、【ユニゾン】を2スタック消費し、追加で自身の攻撃力×50%のジェネシスダメージを与える。

## 状態

- **ユニゾン**：自身の攻撃力と防御力+2%。（最大10スタック）

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Conductor's Baton | 乐章指挥杖 | 樂章指揮杖 | 楽章の指揮棒 | 악장 지휘봉 |
