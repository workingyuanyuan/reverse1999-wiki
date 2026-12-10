---
title: "信仰の変遷"
description: "信仰の変遷はたてがみ手配書に登場する霊本源のボスで、メンタルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "Distortion of Faith"
  - "信仰的移位"
  - "신앙의 이동"
sources:
  - title: "re1999-data、中国本土版クライアント 113.0.1422：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, activity.json, activity128_stage.json, activity128_episode.json, activity128_countboss.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data、中国本土版クライアント 113.0.1422：CharacterDataConfig.lua（敵のHP）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data、中国本土版クライアント 113.0.1422：BossRushController.lua（たてがみ手配書）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/bossrush/controller/BossRushController.lua
  - title: "re1999-data、中国本土版クライアント 113.0.1422：Activity128Config.lua（たてがみ手配書）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/versionactivity1_4/act128/config/Activity128Config.lua
  - title: "re1999-data-global、グローバル版クライアント 111.0.1077：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, activity.json, activity128_stage.json, activity128_episode.json, activity128_countboss.jsonと各言語のテキスト"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
  - title: "Reverse: 1999 Wiki (Fandom)、Distortion of Faith (Enemy)、版 86895"
    url: https://reverse1999.fandom.com/wiki/Distortion_of_Faith_(Enemy)?oldid=86895
---
| 項目 | 内容 |
| --- | --- |
| 本源 | 霊 |
| ダメージタイプ | メンタル |
| 登場する章 | [たてがみ手配書](/ja/enemies/manes-bulletin/) |

## ステージ

| ステージ | モード | レベル | HP |
| --- | --- | --- | --- |
| 信仰の変遷 | たてがみ手配書 | 洞察3 Lv.60 | 100,000,000 |

## 紹介

> 実在せず、信仰よりも深く人の心に入り込み、伝説よりも激しく思考を揺さぶる存在。美しい歌、優しい言葉、母や姉のように、そして見えない手が心臓を撫でるように、いつもあなたを慰め、安らぎを与えてくれる。

## スキル

### パッシブ

**信仰の崩壊**：攻撃を受けると、隠匿度-2（1ターンにつき最大5回まで発動）。不利相性の攻撃を受けると、隠匿度-3（1ターンにつき最大2回まで発動）。行動阻害を無効化し、その代わりに隠匿度-10。自ら使用されたデバフ系スペルの対象になると、隠匿度-5。自身の隠匿度がリセットされると、対象が【目撃ターン】と追加スコアを獲得する（追加スコアは最大4回まで）。【目撃ターン】終了後、隠匿度が元の状態になる。

**意識の汚染**：攻撃を受けた時、フィールド上の味方1体につき、自身のダメージ軽減、クリティカル耐性率、クリティカル防御力が30%アップする。味方がいない場合、攻撃者のスペル威力-20%。自ら使用されたデバフ系スペルの対象になると、【浸染】を1スタック獲得する。アルティメットの発動後、自身の【浸染】を解除する。

**異端審問**：攻撃時、自身の【状態強化】1種類につき、与ダメージが50%アップする。自身が1回/2回強化された時、与ダメージアップの効果が100%/200%になる。

**超越**：自ら行動した後、観測点+1。観測点が最大になると、アルティメットを発動する。

**恩恵**：不利相性以外の攻撃を受けると、クリティカル防御力+100%。1回の攻撃で受けるダメージが30ゲージまでとなる。HPを20/40/100ゲージ失った場合、受けるジェネシスダメージが30%/60%/90%ダウンし、最終ダメージ軽減が20%/40%/60%アップし、最終ダメージボーナスが0%/40%/60%アップする。その後、失った100ゲージにつき、最終ダメージ軽減が5%、最終ダメージボーナスが10%アップする（最大6回アップ可能）。HPを40/100ゲージ失った場合、自身の効果が1回/2回強化される。

**再造**：ターン開始時、【目撃ターン】中ではない場合、【再造・新】を1スタック獲得し、味方全員に反映する。11ターン以降、自身が追加で【再造・威力】を2スタック獲得する。

### スペル

**精神の波・ランク1**：範囲攻撃。敵2体に200%のメンタルダメージを与える。攻撃後、福祉の兆しを1体召喚する。自身が1回以上強化された場合、追加で60%のメンタルダメージを与える。

**砕かれた楽園・ランク1**：範囲攻撃。敵全員に100%のメンタルダメージを与える。対象に【崩壊】状態を1スタック付与する。攻撃後、恩恵の表れを1体召喚する。自身が1回以上強化された場合、追加で40%のメンタルダメージを与え、追加で対象に【崩壊】状態を1スタック付与する。

### アルティメット

**自由意志の消滅**：範囲攻撃。敵全員に160%のメンタルダメージを与える。対象に【崩壊】状態を2スタック付与する。フィールド上の味方1体につき、追加で100%のメンタルダメージを与える。自身が2回強化された場合、追加で100%のメンタルダメージを与え、追加で対象に【崩壊】状態を2スタック付与する。

## 状態

- **目撃ターン**：目撃ターン中、敵は自ら行動不可となる。目撃ターンになると、ターン数上限が増加する。
- **浸染**：ターン終了時、自身の最大HP×5%分のジェネシスダメージを受ける。（スタック可能）
- **再造・新**：スペル威力+5%、アルティメット威力+5%、ダメージ軽減+5%。（スタック可能、解除不可）
- **再造・威力**：スペル威力+5%、アルティメット威力+5%。（スタック可能、解除不可）
- **崩壊**：クリティカル率-30%、クリティカルダメージ-30%、ダメージ軽減-15%。（スタック可能。バフ系スペルの対象になると、1スタック解除される。バフ系スペルの発動後、3スタック解除される）

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Distortion of Faith | 信仰的移位 | 信仰的移位 | 信仰の変遷 | 신앙의 이동 |
