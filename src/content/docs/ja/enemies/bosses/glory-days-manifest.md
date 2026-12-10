---
title: "旧日の栄光"
description: "旧日の栄光はたてがみ手配書に登場する獣本源のボスで、メンタルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "Glory Days Manifest"
  - "舊日的榮耀"
  - "旧日的荣耀"
  - "지난날의 영광"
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
  - title: "Reverse: 1999 Wiki (Fandom)、Glory Days Manifest (Enemy)、版 86803"
    url: https://reverse1999.fandom.com/wiki/Glory_Days_Manifest_(Enemy)?oldid=86803
---
| 項目 | 内容 |
| --- | --- |
| 本源 | 獣 |
| ダメージタイプ | メンタル |
| 登場する章 | [たてがみ手配書](/ja/enemies/manes-bulletin/) |

## ステージ

| ステージ | モード | レベル | HP |
| --- | --- | --- | --- |
| 旧日の栄光 | たてがみ手配書 | 洞察3 Lv.60 | 100,000,000 |

## 紹介

> 実在せず、戦士の姿を模しながら、蝶の翅と鳥の爪を併せ持つ。失われた栄光に執着し続けている。
>
> 「だが、枯れ果てたアガベは知っている。蝶になるということは、粉々に焼き尽くされることを。だが、血に染まった蜜は知っている。ハチドリになるということは、凱旋という名の虚飾に過ぎないことを」
>
> 彼らは語る。栄光とは太陽の血であり、黒曜石の刃先から滴り落ちるものなのだ、と。

## スキル

### パッシブ

**不屈者の反撃**：攻撃を受けると、隠匿度-2（1ターンにつき最大5回まで発動）。不利相性の攻撃を受けると、隠匿度-3（1ターンにつき最大2回まで発動）。行動阻害を獲得すると、隠匿度-10。【ステータス上昇】【状態強化】が6/8種類以上の対象から攻撃を受けると、隠匿度-3/6（1ターンにつき最大6回まで発動）。自身の隠匿度がリセットされると、対象が【目撃ターン】と追加スコアを獲得する（追加スコアは最大4回まで）。【目撃ターン】終了後、隠匿度が元の状態になる。

**殉教者の意志**：味方の離脱時、自身が【固守】を1スタック獲得する。

**忠義者の執着**：攻撃時、対象の【ステータス上昇】【状態強化】が6/8種類未満の場合、貫通率が10%/20%アップする。ターン終了時、当該ターン中に行動しなかった場合、【鬱憤】を1スタック獲得する。

**超越**：自ら行動した後、観測点+1。観測点が最大になると、アルティメットを発動する。

**恩恵**：不利相性以外の攻撃を受けると、クリティカル防御力+100%。1回の攻撃で受けるダメージが30ゲージまでとなる。HPを20/40/100ゲージ失った場合、受けるジェネシスダメージが30%/60%/90%ダウンし、最終ダメージ軽減が20%/40%/60%アップし、最終ダメージボーナスが0%/40%/60%アップする。その後、失った100ゲージにつき、最終ダメージ軽減が5%、最終ダメージボーナスが10%アップする（最大6回アップ可能）。HPを40/100ゲージ失った場合、自身の効果が1回/2回強化される。

**再造**：ターン開始時、【目撃ターン】中ではない場合、【再造・新】を1スタック獲得し、味方全員に反映する。11ターン以降、自身が追加で【再造・威力】を2スタック獲得する。

### スペル

**臆病者の災難・ランク1**：単体攻撃。200%のメンタルダメージを与える。自身のアビリティが1/2回強化された場合、追加で50%/100%のメンタルダメージを与える。フィールド上に栄光の面影がいない場合、再度召喚する。

**勇者の戴冠・ランク1**：単体バフ。フィールド上の味方1体につき、自身が【いばら】を1スタック獲得する。フィールド上に名声の葬儀がいない場合、再度召喚する。

### アルティメット

**猛者の突撃**：範囲攻撃。敵全員に300%のメンタルダメージを与える。メインターゲットの【ステータス上昇】【状態強化】が8種類未満の場合、【めまい】を1スタック付与する。自身のアビリティが1/2回強化された場合、追加で50%/100%のメンタルダメージを与える。対象の【ステータス上昇】【状態強化】が6/8種類以上の場合、メンタルダメージが100%/200%ダウンする。

## 状態

- **目撃ターン**：目撃ターン中、敵は自ら行動不可となる。目撃ターンになると、ターン数上限が増加する。
- **固守**：クリティカル防御力が3%アップする。（最大10スタック）
- **鬱憤**：メンタル防御力、リアル防御力、クリティカル耐性率-5%。（最大5スタック）
- **再造・新**：スペル威力+5%、アルティメット威力+5%、ダメージ軽減+5%。（スタック可能、解除不可）
- **再造・威力**：スペル威力+5%、アルティメット威力+5%。（スタック可能、解除不可）
- **いばら**：攻撃者に自身の攻撃力×15%分のジェネシスダメージを反射する。（最大50回までスタック可能、解除不可）
- **めまい**：2回までスタックすると、気絶効果に変わる。気絶がすでに存在する場合はその効果の持続ターン+1。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Glory Days Manifest | 旧日的荣耀 | 舊日的榮耀 | 旧日の栄光 | 지난날의 영광 |
