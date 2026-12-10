---
title: "イゾルデ（ボス）"
description: "イゾルデ（ボス）は 6TH と深眠域に登場する霊と星本源のボスで、メンタルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "イゾルデ（ボス）のスキルはステージによって違う。"
lastVerified: 2026-12-09
aliases:
  - "Isolde (Boss)"
  - "伊索爾德（首領）"
  - "伊索尔德（首领）"
  - "이졸데 (보스)"
  - "Isolde"
  - "伊索爾德"
  - "伊索尔德"
  - "イゾルデ"
  - "이졸데"
sources:
  - title: "re1999-data、中国本土版クライアント 113.0.1422：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data、中国本土版クライアント 113.0.1422：CharacterDataConfig.lua（敵のHP）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data、中国本土版クライアント 113.0.1422：WeekwalkElementInfoMO.lua（深眠域）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk/model/WeekwalkElementInfoMO.lua
  - title: "re1999-data-global、グローバル版クライアント 111.0.1077：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.jsonと各言語のテキスト"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
  - title: "Reverse: 1999 Story Compendium、commit 32bb097：メインストーリーのステージの順序（ステージコード）"
    url: https://github.com/VioletWilde/Reverse1999-Story-Compendium/tree/32bb0978c14b933df871cfc60f745fd2b5af9d6c
---
| 項目 | 内容 |
| --- | --- |
| 本源 | 霊、星 |
| ダメージタイプ | メンタル |
| 登場する章 | [6TH 星は光りぬ](/ja/enemies/6th/)、[深眠域](/ja/enemies/limbo/) |

## ステージ

| ステージ | モード | 本源 | レベル | HP | スキルセット |
| --- | --- | --- | --- | --- | --- |
| 6TH-10 | ストーリー | 霊 | 洞察2 Lv.45 | 59,622 | 1 |
| 6TH-10 | デンジャラスモード | 霊 | 洞察3 Lv.20 | 67,028 | 1 |
| 第51期 EX-5・バトル1 | 深眠域 | 霊 | 洞察3 Lv.10 | 38,661 | 1 |
| 第56期 EX-7・バトル2 | 深眠域 | 星 | 洞察3 Lv.45 | 382,255 | 2 |

## 紹介

> 気品ある演出家、ディッタースドルフ家の娘。
>
> わたしは…わたしは誰？ねえ、教えてくれる？わたしは、一体誰なの？

## スキルセット 1

6TH-10・ストーリー、6TH-10・デンジャラスモード、第51期 EX-5・バトル1・深眠域

### パッシブ

**阻害耐性**：ターン終了時、【行動阻害】にかかっていると、自身に【阻害耐性】を1スタック付与する。

**カーテンコール**：攻撃を受けた時、被ダメージが80%ダウンする。味方の離脱時、最大HPの33%を失う。

**エスコートさん**：攻撃を受けた後、味方が激昂を2スタック獲得し、失ったHPの30%を回復する。

### スペル

**旋回のハミング・ランク1**：範囲攻撃。敵2体に120%のリアルダメージを与える。命中時、対象に【燃焼】を2スタック付与する。

**意志の自由・ランク1**：範囲デバフ。2ターンの間、敵全員のクリティカル防御力とリアル防御力を15%ダウンさせる。

### アルティメット

**血に喉が詰まるまで**：対象に【燃焼】を10スタック付与し、対象以外の敵に【燃焼】を5スタック付与し、味方全員に【激昂】を1スタック付与する。追加で【インテルメッツォ】を1回発動し、この攻撃時のスペル威力がメインターゲットの上限数を超えた分の燃焼スタック数×5%分アップする。

## スキルセット 2

第56期 EX-7・バトル2・深眠域

### パッシブ

**阻害耐性**：ターン終了時、【行動阻害】にかかっていると、自身に【阻害耐性】を1スタック付与する。

**カーテンコール**：攻撃を受けた時、被ダメージが80%ダウンする。味方の離脱時、最大HPの33%を失う。

**エスコートさん**：攻撃を受けた後、味方が激昂を2スタック獲得し、失ったHPの30%を回復する。

### スペル

**旋回のハミング・ランク1**：範囲攻撃。敵2体に120%のリアルダメージを与える。命中時、対象に【燃焼】を2スタック付与する。

**意志の自由・ランク1**：範囲デバフ。2ターンの間、敵全員のクリティカル防御力とリアル防御力を15%ダウンさせる。

### アルティメット

**血に喉が詰まるまで**：対象に【燃焼】を10スタック付与し、対象以外の敵に【燃焼】を5スタック付与し、味方全員に【激昂】を1スタック付与する。追加で【インテルメッツォ】を1回発動し、この攻撃時のスペル威力がメインターゲットの上限数を超えた分の燃焼スタック数×5%分アップする。

## 状態

- **行動阻害**：気絶、石化、悪夢、氷結、武装解除、沈黙、封印など、キャラクターの行動を阻害する効果。
- **阻害耐性**：4回までスタックすると、バトル終了時まで行動阻害にかからなくなる。
- **燃焼**：被回復効果が15%ダウンする（この効果は累積不可）。ターン終了時、所持者の攻撃力×4%分のジェネシスダメージを受ける。（最大30スタック。複数の燃焼は1つの【状態異常】と見なされ、効果発生後、スタック数が半分差し引かれる）
- **激昂**：攻撃する時、ダメージボーナス+50%。（発動すると1スタック減少）
- **インテルメッツォ**：敵全員に50%のリアルダメージを与える。対象が【燃焼】状態の場合、【燃焼】状態1スタックにつき、追加で10%のリアルダメージを与える。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Isolde | 伊索尔德 | 伊索爾德 | イゾルデ | 이졸데 |
