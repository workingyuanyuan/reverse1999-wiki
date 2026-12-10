---
title: "近衛師団士官・トレミー"
description: "近衛師団士官・トレミーは 8TH と明晰域に登場する木と獣本源のボスで、リアルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "近衛師団士官・トレミーのスキルはステージによって違う。"
lastVerified: 2026-12-09
aliases:
  - "Ptolemy, Sentinel Officer"
  - "近衛團軍官·托勒密"
  - "近卫团军官·托勒密"
  - "근위단 장교·톨레미"
sources:
  - title: "re1999-data、中国本土版クライアント 113.0.1422：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk_ver2.json, weekwalk_ver2_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data、中国本土版クライアント 113.0.1422：CharacterDataConfig.lua（敵のHP）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data、中国本土版クライアント 113.0.1422：WeekWalk_2HeartResultView.lua（明晰域）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk_2/view/WeekWalk_2HeartResultView.lua
  - title: "re1999-data-global、グローバル版クライアント 111.0.1077：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk_ver2.json, weekwalk_ver2_scene.jsonと各言語のテキスト"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
  - title: "Reverse: 1999 Story Compendium、commit 32bb097：メインストーリーのステージの順序（ステージコード）"
    url: https://github.com/VioletWilde/Reverse1999-Story-Compendium/tree/32bb0978c14b933df871cfc60f745fd2b5af9d6c
---
| 項目 | 内容 |
| --- | --- |
| 本源 | 木、獣 |
| ダメージタイプ | リアル |
| 登場する章 | [8TH 悲しき熱帯](/ja/enemies/8th/)、[明晰域](/ja/enemies/lucidscape/) |

## ステージ

| ステージ | モード | 本源 | レベル | HP | スキルセット |
| --- | --- | --- | --- | --- | --- |
| 8TH-18 | ストーリー | 木 | 洞察3 Lv.1 | 29,357 | 1 |
| 8TH-18 | デンジャラスモード | 木 | 洞察3 Lv.30 | 34,043 | 1 |
| 第1期 EX-4・バトル1 | 明晰域 | 獣 | 洞察3 Lv.45 | 499,872 | 2 |
| 第11期 EX-4・バトル1 | 明晰域 | 木 | 洞察3 Lv.45 | 888,538 | 1 |

## 紹介

> ゼノミリタリーの士官。冷酷非道な行動を取りながら、部下を思いやる親切な一面もある。
>
> 神秘学の事故によって左目を失ったが、それでも過激な神秘学家人種主義者である。

## スキルセット 1

8TH-18・ストーリー、8TH-18・デンジャラスモード、第11期 EX-4・バトル1・明晰域

### パッシブ

**火力強化**：【バレット】がある状態で攻撃した場合、この攻撃時、必ずクリティカルが発生する。

**物資封鎖**：1ターン目開始時、敵のスペルデッキに【爆弾トラップ】を12枚入れる。

### スペル

**精確牽制・ランク1**：単体攻撃。200%のリアルダメージを与える。敵のスペル枠にある【爆弾トラップ】を起爆させる。【爆弾トラップ】1個につき、敵全員に各自の最大HP×10%のジェネシスダメージを与える。

**精確牽制・ランク2**：単体攻撃。250%のリアルダメージを与える。敵のスペル枠にある【爆弾トラップ】を起爆させる。【爆弾トラップ】1個につき、敵全員に各自の最大HP×10%のジェネシスダメージを与える。

**休養戦術・ランク1**：自己バフ。自身のMP+2、ランダムなバレットを2個補充する。

**休養戦術・ランク2**：自己バフ。自身のMP+2、ランダムなバレットを3個補充する。

### アルティメット

**3点バースト**：自己チャネル。1ターンの【3点バースト】状態になる。

## スキルセット 2

第1期 EX-4・バトル1・明晰域

### パッシブ

**火力強化**：【バレット】がある状態で攻撃した場合、この攻撃時、必ずクリティカルが発生する。

**警告する夢**：ターン開始時、覚醒フィールド中の場合、2ターンの間、味方キャラのリアル防御力+25%、メンタル防御力+25%。

### スペル

**精確牽制・ランク1**：単体攻撃。200%のリアルダメージを与える。敵のスペル枠にある【爆弾トラップ】を起爆させる。【爆弾トラップ】1個につき、敵全員に各自の最大HP×10%のジェネシスダメージを与える。

**精確牽制・ランク2**：単体攻撃。250%のリアルダメージを与える。敵のスペル枠にある【爆弾トラップ】を起爆させる。【爆弾トラップ】1個につき、敵全員に各自の最大HP×10%のジェネシスダメージを与える。

**休養戦術・ランク1**：自己バフ。自身のMP+2、ランダムなバレットを2個補充する。

**休養戦術・ランク2**：自己バフ。自身のMP+2、ランダムなバレットを3個補充する。

### アルティメット

**3点バースト**：自己チャネル。1ターンの【3点バースト】状態になる。

## 状態

- **爆弾トラップ**：敵のスペルによって起爆されると、味方全員がジェネシスダメージを受ける。（使用するとスペルが消えるが、行動回数-1）
- **3点バースト**：ターン開始時に当該チャネル状態中である場合、敵単体に400%のリアルダメージを与え、MP+2（チャネル中は行動不能）。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Ptolemy, Sentinel Officer | 近卫团军官·托勒密 | 近衛團軍官·托勒密 | 近衛師団士官・トレミー | 근위단 장교·톨레미 |
