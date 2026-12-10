---
title: "太陽の寵臣"
description: "太陽の寵臣はたてがみ手配書に登場する岩本源のボスで、メンタルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "The Sun's Thrall"
  - "太陽的寵臣"
  - "太阳的宠臣"
  - "태양의 충신"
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
---
| 項目 | 内容 |
| --- | --- |
| 本源 | 岩 |
| ダメージタイプ | メンタル |
| 登場する章 | [たてがみ手配書](/ja/enemies/manes-bulletin/) |

## ステージ

| ステージ | モード | レベル | HP |
| --- | --- | --- | --- |
| 太陽の寵臣 | たてがみ手配書 | 洞察3 Lv.60 | 100,000,000 |

## 紹介

> 実在せず、巨大な体躯を誇り、数多の異象を従え、止むことなく角笛を吹き鳴らし続けている。人々は両手を掲げ、太陽王と美しき時代の光が今という時を塗りつぶすのを待ちわびている。角笛の音が轟き、すべてが影へと溶けゆくその時まで。
>
> 街は空から降り注ぎ、雨は空を目指して昇っていく。こんな歪な時代に生きる我々に、次に訪れる怪異は何だろうか。

## スキル

### パッシブ

**色褪せぬもの**：攻撃を受けると、隠匿度-2（1ターンにつき最大5回まで発動）。不利相性の攻撃を受けると、隠匿度-3（1ターンにつき最大2回まで発動）。行動阻害を無効化し、その代わりに隠匿度-10。【術具】の攻撃を受けると、隠匿度-5（1ターンにつき最大3回まで発動）。自身の隠匿度がリセットされると、対象が【目撃ターン】と追加スコアを獲得する（追加スコアは最大4回まで）。【目撃ターン】終了後、隠匿度が元の状態になる。

**帰還するもの**：自らの行動による攻撃を受けた場合、不利相性とみなされる。スキル効果が1回以上強化された場合、ターン終了時、自身の観測点+1。

**なお輝くもの**：ターン開始時に解除し、敵全員に【仰望】を1スタック付与する。スキル効果が1/2回強化された場合、ターン開始時、敵全員に【仰望】を2/3スタック付与する。攻撃を受けた後、攻撃者が【仰望】状態の場合、敵全員に【仰望】を1スタック付与する。その後、攻撃者の【仰望】を2スタック解除する。

**超越**：自ら行動した後、観測点+1。観測点が最大になると、アルティメットを発動する。

**恩恵**：不利相性以外の攻撃を受けると、クリティカル防御力+100%。1回の攻撃で受けるダメージが30ゲージまでとなる。HPを20/40/100ゲージ失った場合、受けるジェネシスダメージが30%/60%/90%ダウンし、最終ダメージ軽減が20%/40%/60%アップし、最終ダメージボーナスが0%/40%/60%アップする。その後、失った100ゲージにつき、最終ダメージ軽減が5%、最終ダメージボーナスが10%アップする（最大6回アップ可能）。HPを40/100ゲージ失った場合、自身の効果が1回/2回強化される。

**再造**：ターン開始時、【目撃ターン】中ではない場合、【再造・新】を1スタック獲得し、味方全員に反映する。11ターン以降、自身が追加で【再造・威力】を2スタック獲得する。

### スペル

**古き栄光の誇り・ランク1**：範囲攻撃。敵全員に150%のメンタルダメージを与える。命中後、敵が【空虚】状態の場合、追加で対象に残りHP×40%分のジェネシスダメージを与え、【空虚】を解除する。そうでない場合、【空虚】状態を付与する。スキル効果が強化された場合、ダメージ倍率が50%アップする。

### アルティメット

**光満ちる海へ**：範囲攻撃。敵全員に250%のメンタルダメージを与える。敵全員に1ターンの【保守主義】状態を付与する。スキル効果が2回強化された場合、【保守主義】が2ターンになる。

## 状態

- **術具**：\[術具\]タグを持つキャラクター
- **目撃ターン**：目撃ターン中、敵は自ら行動不可となる。目撃ターンになると、ターン数上限が増加する。
- **仰望**：スペル威力-15%、アルティメット威力-15%、与えるジェネシスダメージ-15%。（解除不可、最大5スタック）
- **再造・新**：スペル威力+5%、アルティメット威力+5%、ダメージ軽減+5%。（スタック可能、解除不可）
- **再造・威力**：スペル威力+5%、アルティメット威力+5%。（スタック可能、解除不可）
- **空虚**：太陽の寵臣が付与されたキャラに追加のジェネシスダメージを与える。
- **保守主義**：追加行動時、クリティカル率が50%、クリティカルダメージが70%ダウンする。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| The Sun's Thrall | 太阳的宠臣 | 太陽的寵臣 | 太陽の寵臣 | 태양의 충신 |
