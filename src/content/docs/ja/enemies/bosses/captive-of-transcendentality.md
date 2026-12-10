---
title: "超越の囚人"
description: "超越の囚人はたてがみ手配書に登場する霊本源のボスで、メンタルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "Captive of Transcendentality"
  - "超限的囚徒"
  - "한계 초월의 죄수"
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
  - title: "Reverse: 1999 Wiki (Fandom)、Captive of Transcendentality (Enemy)、版 87123"
    url: https://reverse1999.fandom.com/wiki/Captive_of_Transcendentality_(Enemy)?oldid=87123
---
| 項目 | 内容 |
| --- | --- |
| 本源 | 霊 |
| ダメージタイプ | メンタル |
| 登場する章 | [たてがみ手配書](/ja/enemies/manes-bulletin/) |

## ステージ

| ステージ | モード | レベル | HP |
| --- | --- | --- | --- |
| 超越の囚人 | たてがみ手配書 | 洞察3 Lv.60 | 100,000,000 |

## 紹介

> 実在せず、文字の隙間に潜み、壁の隅に走る細かな亀裂、鏡の裏、一粒の埃、そして乾いた薔薇の花びらに宿る存在。
>
> 「何の意味もない。我々は常に、無意味なるものに意味を見出そうとする。それは、無限に等しいほどの長さを持ち、瞬く間に消える短さを持つ命を満たすための行為だ」

## スキル

### パッシブ

**文学交流**：攻撃を受けると、隠匿度-2（1ターンにつき最大5回まで発動）。不利相性の攻撃を受けると、隠匿度-3（1ターンにつき最大2回まで発動）。行動阻害を無効化し、その代わりに隠匿度-10。自ら使用されたアルティメット以外の単体スペルの対象になると、隠匿度-5。自身の隠匿度がリセットされると、対象が【目撃ターン】と追加スコアを獲得する（追加スコアは最大4回まで）。【目撃ターン】終了後、隠匿度が元の状態になる。

**質疑応答**：攻撃を受けた時、攻撃者のスペル威力-30%。単体追加行動の攻撃を受けた時、攻撃者のアルティメット威力+30%。ターン終了時、【目撃ターン】中ではない場合、敵全員に【回答】状態を3スタック付与する。範囲/単体攻撃を受けると、攻撃者の【回答】を1/2スタック解除する。

**ポリマス顧問の限界**：ターン終了時、【目撃ターン】中の場合、自身に【礼儀】を5スタック付与する。自身が1回/2回強化された時、10/20スタックを獲得するようになる。単体アルティメット攻撃を受けると、【礼儀】を5スタック失う。

**超越**：自ら行動した後、観測点+1。観測点が最大になると、アルティメットを発動する。

**恩恵**：不利相性以外の攻撃を受けると、クリティカル防御力+100%。1回の攻撃で受けるダメージが30ゲージまでとなる。HPを20/40/100ゲージ失った場合、受けるジェネシスダメージが30%/60%/90%ダウンし、最終ダメージ軽減が20%/40%/60%アップし、最終ダメージボーナスが0%/40%/60%アップする。その後、失った100ゲージにつき、最終ダメージ軽減が5%、最終ダメージボーナスが10%アップする（最大6回アップ可能）。HPを40/100ゲージ失った場合、自身の効果が1回/2回強化される。

**再造**：ターン開始時、【目撃ターン】中ではない場合、【再造・新】を1スタック獲得し、味方全員に反映する。11ターン以降、自身が追加で【再造・威力】を2スタック獲得する。

### スペル

**理念のひび割れ・ランク1**：範囲攻撃。敵2体に250%のメンタルダメージを与える。対象に2ターン【洗脳】を1スタック付与する。自身が1回以上強化された場合、追加で100%のメンタルダメージを与える。

**存在の消滅・ランク1**：範囲攻撃。敵2体に250%のメンタルダメージを与える。さらに、追加で対象の失ったHP×20%分のジェネシスダメージを与える。自身が1回以上強化された場合、追加で100%のメンタルダメージを与える。

### アルティメット

**無限再帰の答え**：範囲攻撃。敵全員に250%のメンタルダメージを与える。対象に1ターンの【思弁】状態を付与する。自身が2回強化された場合、追加で100%のメンタルダメージを与える。

## 状態

- **目撃ターン**：目撃ターン中、敵は自ら行動不可となる。目撃ターンになると、ターン数上限が増加する。
- **回答**：スペル威力-5%、アルティメット威力-5%。（最大20スタック）
- **礼儀**：アルティメット威力+3%。（最大100回までスタック可能、解除不可。アルティメット発動後に解除）
- **再造・新**：スペル威力+5%、アルティメット威力+5%、ダメージ軽減+5%。（スタック可能、解除不可）
- **再造・威力**：スペル威力+5%、アルティメット威力+5%。（スタック可能、解除不可）
- **洗脳**：最大HP-20%。（最大4スタック、各スタックの持続時間は単独で計算される）
- **思弁**：ダメージボーナス-200%。自らスペルを使用すると、MP+1。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Captive of Transcendentality | 超限的囚徒 | 超限的囚徒 | 超越の囚人 | 한계 초월의 죄수 |
