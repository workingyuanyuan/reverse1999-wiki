---
title: "オペラ座の霊・詠唱"
description: "オペラ座の霊・詠唱は 6TH に登場する霊本源のボスで、メンタルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "Singing Phantom - Recitativo"
  - "歌靈魅影·輕吟調"
  - "歌灵魅影·轻吟调"
  - "오페라의 유령·속삭임"
sources:
  - title: "re1999-data、中国本土版クライアント 113.0.1422：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data、中国本土版クライアント 113.0.1422：CharacterDataConfig.lua（敵のHP）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data-global、グローバル版クライアント 111.0.1077：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.jsonと各言語のテキスト"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
  - title: "Reverse: 1999 Story Compendium、commit 32bb097：メインストーリーのステージの順序（ステージコード）"
    url: https://github.com/VioletWilde/Reverse1999-Story-Compendium/tree/32bb0978c14b933df871cfc60f745fd2b5af9d6c
---
| 項目 | 内容 |
| --- | --- |
| 本源 | 霊 |
| ダメージタイプ | メンタル |
| 登場する章 | [6TH 星は光りぬ](/ja/enemies/6th/) |

## ステージ

| ステージ | モード | レベル | HP |
| --- | --- | --- | --- |
| 6TH-24 | ストーリー | 洞察3 Lv.1 | 43,146 |
| 6TH-24 | デンジャラスモード | 洞察3 Lv.30 | 48,573 |

## 紹介

> ヒステリックな人が呼んだ哀れな霊。
>
> 幕開きの際、彼女は顔を覆い、人の前から跡を隠す。その目は恭しく、陶酔のために陶酔し、慟哭のために慟哭する。

## スキル

### パッシブ

**阻害無効**：【行動阻害】の影響を受けない。

**連続行動Ⅰ**：行動回数+1。

**憎しみの炎**：攻撃を受けると、自身と攻撃者が【燃焼】を3スタック獲得する。このスペルがランク2/3の場合、自身が追加で【燃焼】を5スタック獲得する。

**心の燃えかす**：攻撃を受けた時、被ダメージが50%ダウンする。ターン開始時、自身に付与されている【燃焼】が30スタックの場合、2ターンの【燃えかす】状態になり、味方の陣法と敵全員の【状態異常】を解除する。

**哀艶な歌声**：バトル開始時及び4ターンごとに、陣法【哀艶な開幕】を配置する。ターン終了時、範囲攻撃を1回行う：敵全員に150%のリアルダメージを与える。攻撃後、対象に【氷の焔】を1スタック付与する。

### スペル

**訪れる素敵さ・ランク1**：単体攻撃。150%のリアルダメージを与える。攻撃後、対象に【氷の焔】を2スタック付与する。

**夢のように舞う蝶・ランク1**：範囲攻撃。敵2体に100%のリアルダメージを与える。攻撃後、対象に【氷の焔】を1スタック付与する。

### アルティメット

**花園の凋零**：範囲攻撃。敵全員に200%のリアルダメージを与える。攻撃後、対象に【氷の焔】を3スタック付与する。

## 状態

- **行動阻害**：気絶、石化、悪夢、氷結、武装解除、沈黙、封印など、キャラクターの行動を阻害する効果。
- **燃焼**：被回復効果が15%ダウンする（この効果は累積不可）。ターン終了時、所持者の攻撃力×4%分のジェネシスダメージを受ける。（最大30スタック。複数の燃焼は1つの【状態異常】と見なされ、効果発生後、スタック数が半分差し引かれる）
- **燃えかす**：行動不能、被ダメージが100%アップし、【燃焼】を獲得しなくなる。ターン終了時、自身の攻撃力×120%分のジェネシスダメージを受ける。
- **哀艶な開幕**：敵ターン開始時、【氷の焔】を2スタック獲得する。
- **氷の焔**：受けるジェネシスダメージが10%アップする。（スタック可能）

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Singing Phantom - Recitativo | 歌灵魅影·轻吟调 | 歌靈魅影·輕吟調 | オペラ座の霊・詠唱 | 오페라의 유령·속삭임 |
