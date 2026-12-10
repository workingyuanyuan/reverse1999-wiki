---
title: "急性渇血症"
description: "急性渇血症はたてがみ手配書に登場する木本源のボスで、メンタルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "Insatiable Bloodsucker"
  - "急性猩紅症"
  - "急性猩红症"
  - "급성 선홍증"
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
| 本源 | 木 |
| ダメージタイプ | メンタル |
| 登場する章 | [たてがみ手配書](/ja/enemies/manes-bulletin/) |

## ステージ

| ステージ | モード | レベル | HP |
| --- | --- | --- | --- |
| 急性渇血症 | たてがみ手配書 | 洞察3 Lv.60 | 100,000,000 |

## 紹介

> 「本物の吸血鬼のおじさんでもいればいいんだけどな。新聞社の催促メールじゃビクともしない遅筆野郎どもだって、血に飢えた翼や牙が相手なら、嫌でも筆が進むだろう」
>
> ひたすら望んでいれば、いつか理想が現実となる日を見届けられるのだろうか。

## スキル

### パッシブ

**超越**：自ら行動した後、観測点+1。観測点が最大になると、アルティメットを発動する。

**恩恵**：不利相性以外の攻撃を受けると、クリティカル防御力+100%。1回の攻撃で受けるダメージが30ゲージまでとなる。HPを20/40/100ゲージ失った場合、受けるジェネシスダメージが30%/60%/90%ダウンし、最終ダメージ軽減が20%/40%/60%アップし、最終ダメージボーナスが0%/40%/60%アップする。その後、失った100ゲージにつき、最終ダメージ軽減が5%、最終ダメージボーナスが10%アップする（最大6回アップ可能）。HPを40/100ゲージ失った場合、自身の効果が1回/2回強化される。

**再造**：ターン開始時、【目撃ターン】中ではない場合、【再造・新】を1スタック獲得し、味方全員に反映する。11ターン以降、自身が追加で【再造・威力】を2スタック獲得する。

**夜闇の裏**：攻撃を受けると、隠匿度-2（1ターンにつき最大5回まで発動）。不利相性の攻撃を受けると、隠匿度-3（1ターンにつき最大2回まで発動）。行動阻害を無効化し、その代わりに隠匿度-10。範囲攻撃を受けると、隠匿度-2（1ターンにつき最大8回まで発動）。自身の隠匿度がリセットされると、対象が【目撃ターン】と追加スコアを獲得する（追加スコアは最大4回まで）。【目撃ターン】終了後、隠匿度が元の状態になる。

**血族の感染**：ターン開始時、味方フィールド上に空き場所がある場合、渇血症の患者を最大2体召喚する。ターン開始時、【渇血】が6スタックに達した場合、陣法【吸血の疫病】を配置する。自身のアビリティが2回強化された時、【渇血】が5スタックに達すると、陣法【吸血の疫病】を配置する。

**終わりなき吸血**：敵に【行動阻害】がある場合、【渇血】を1スタック獲得する。チャネル状態のキャラに攻撃された時、対象に【チャネル干渉】を1スタック付与する。ターン終了時、敵全員に【血の侵蝕】を2スタック付与する。自身の基本リアル防御力とメンタル防御力が20%アップする。

### スペル

**深紅の侵食・ランク1**：単体攻撃。250%のメンタルダメージを与え、対象に【血の侵蝕】を5スタック付与する。自身のアビリティが1回以上強化された場合、追加で100%のメンタルダメージを与える。

**血の渇望・ランク1**：範囲攻撃。敵全員に150%のメンタルダメージを与え、対象に【血の侵蝕】を3スタック付与する。自身に【渇血】を1スタック付与する。自身のアビリティが1回以上強化された場合、追加で60%のメンタルダメージを与える。

### アルティメット

**夜の帳に捧ぐ饗宴**：範囲攻撃。敵全員に400%のメンタルダメージを与える。対象の【血の侵蝕】1スタックにつき、この攻撃時、追加で10%のメンタルダメージを与える。攻撃後、敵全員に【血の侵蝕】を3スタック付与し、自身に【渇血】を1スタック付与する。自身のアビリティが2回強化された場合、追加で150%のメンタルダメージを与える。

## 状態

- **目撃ターン**：目撃ターン中、敵は自ら行動不可となる。目撃ターンになると、ターン数上限が増加する。
- **再造・新**：スペル威力+5%、アルティメット威力+5%、ダメージ軽減+5%。（スタック可能、解除不可）
- **再造・威力**：スペル威力+5%、アルティメット威力+5%。（スタック可能、解除不可）
- **渇血**：ターン開始時、6スタックに達した場合、陣法【吸血の疫病】を配置する。自身のアビリティが2回強化された時、【渇血】が5スタックに達すると、陣法【吸血の疫病】を配置する。（最大6スタック、解除不可）
- **吸血の疫病**：【陣法】効果：ターン開始時、1ターンの間、急性渇血症のリアル防御力が30%アップする。ターン終了時、敵全員にその最大HP×30%分のジェネシスダメージを与える。
- **行動阻害**：気絶、石化、悪夢、氷結、武装解除、沈黙、封印など、キャラクターの行動を阻害する効果。
- **チャネル干渉**：3スタックになると、2ターンの【気絶】状態になる。（解除不可）
- **血の侵蝕**：被回復効果-30%（この効果は累積不可）。1ターン中、味方キャラがバフ系・カウンター系スペルまたはアルティメットを合計3回以上使用した後、10スタック減少する。（最大20スタック、解除不可）
- **陣法**：バトルフィールドの効果。フィールド上のキャラに持続的な影響を与える。（敵味方双方の陣法は最大1つまで同時存在可能）
- **気絶**：行動不能

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Insatiable Bloodsucker | 急性猩红症 | 急性猩紅症 | 急性渇血症 | 급성 선홍증 |
