---
title: "破滅の履帯"
description: "破滅の履帯はたてがみ手配書に登場する星本源のボスで、リアルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "Caterpillar of Destruction"
  - "毀滅的履帶"
  - "毁灭的履带"
  - "괴멸의 궤도"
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
| 本源 | 星 |
| ダメージタイプ | リアル |
| 登場する章 | [たてがみ手配書](/ja/enemies/manes-bulletin/) |

## ステージ

| ステージ | モード | レベル | HP |
| --- | --- | --- | --- |
| 破滅の履帯 | たてがみ手配書 | 洞察3 Lv.60 | 100,000,000 |

## スキル

### パッシブ

**超越**：自ら行動した後、観測点+1。観測点が最大になると、アルティメットを発動する。

**恩恵**：不利相性以外の攻撃を受けると、クリティカル防御力+100%。1回の攻撃で受けるダメージが30ゲージまでとなる。HPを20/40/100ゲージ失った場合、受けるジェネシスダメージが30%/60%/90%ダウンし、最終ダメージ軽減が20%/40%/60%アップし、最終ダメージボーナスが0%/40%/60%アップする。その後、失った100ゲージにつき、最終ダメージ軽減が5%、最終ダメージボーナスが10%アップする（最大6回アップ可能）。HPを40/100ゲージ失った場合、自身の効果が1回/2回強化される。

**再造**：ターン開始時、【目撃ターン】中ではない場合、【再造・新】を1スタック獲得し、味方全員に反映する。11ターン以降、自身が追加で【再造・威力】を2スタック獲得する。

**硝煙の雨**：攻撃を受けると、隠匿度-2（1ターンにつき最大5回まで発動）。不利相性の攻撃を受けると、隠匿度-3（1ターンにつき最大2回まで発動）。行動阻害を無効化し、その代わりに隠匿度-10。範囲攻撃かつ不利相性の攻撃を受けると、隠匿度-2（1ターンにつき最大6回まで発動）。自身の隠匿度がリセットされると、対象が【目撃ターン】と追加スコアを獲得する（追加スコアは最大4回まで）。【目撃ターン】終了後、隠匿度が元の状態になる。

**増援**：ターン開始時、破滅の信者を2体召喚する。自身のアビリティが1回以上強化された場合、代わりに破滅の信者を1体、破滅の猟犬を1体召喚するようになる。味方の離脱時、【無念の咆哮】を獲得する。8スタックになると、【暴露】状態になり、付与されている最大レベルの【強化弾】を解除する。

**塹壕の遮蔽**：不利相性以外の単体攻撃のダメージを受けた時、ダメージ軽減が25%アップする。ターン開始時、【遮蔽】を1スタック獲得する。自身のアビリティが2回強化された時、追加で【遮蔽】を1スタック獲得する。

### スペル

**火力掃射・ランク1**：範囲攻撃。敵全員に200%のリアルダメージを与える。

自身のアビリティが1回以上強化された場合、追加で80%のリアルダメージを与える。

自身のアビリティが2回強化された時、【高速装填】を1スタックを獲得する。

**無限弾薬・ランク1**：自己チャネル。チャネル状態になり、順番に【強化弾】を1種類装填する。

自身のアビリティが1回以上強化された場合、味方全員に【遮蔽】を1スタック付与する。

### アルティメット

**戦争のレクイエム**：範囲攻撃。敵2体に450%のリアルダメージを与える。対象が【状態異常】【行動阻害】状態の場合、追加で対象の最大HP×20%分のジェネシスダメージを与える。

自身のアビリティが1回以上強化された場合、追加で150%のリアルダメージを与え、対象の【遮蔽】を解除する。

自身のアビリティが2回強化された時、この攻撃時、ダメージボーナスが50%アップする。

## 状態

- **目撃ターン**：目撃ターン中、敵は自ら行動不可となる。目撃ターンになると、ターン数上限が増加する。
- **再造・新**：スペル威力+5%、アルティメット威力+5%、ダメージ軽減+5%。（スタック可能、解除不可）
- **再造・威力**：スペル威力+5%、アルティメット威力+5%。（スタック可能、解除不可）
- **無念の咆哮**：8スタックになると、【暴露】状態になり、付与されている最大レベルの【強化弾】を解除する。
- **暴露**：ダメージ軽減-70%。獲得時、付与された【遮蔽】を解除する。
- **強化弾**：合計4種類：【強化弾Ⅰ】【強化弾Ⅱ】【強化弾Ⅲ】【強化弾Ⅳ】。装填時は低レベルのバレットが優先され、解除時は高レベルのバレットが優先される。
- **遮蔽**：獲得時、付与された【暴露】を解除する。1スタックにつき、ダメージ軽減+30%。攻撃を受けると、1スタック減少する。（最大3スタック）
- **高速装填**：ターン終了時、【無限弾薬】を1回発動する。（最大2スタック、解除不可）
- **行動阻害**：気絶、石化、悪夢、氷結、武装解除、沈黙、封印など、キャラクターの行動を阻害する効果。
- **強化弾Ⅰ**：攻撃後、2ターンの間、対象のダメージ軽減が20%ダウンする。アルティメットの発動後、このバレットを解除する。
- **強化弾Ⅱ**：攻撃後、ターゲットに【虚弱】を1スタック付与するアルティメットの発動後、このバレットを解除する。
- **強化弾Ⅲ**：攻撃後、対象に【めまい】を1スタック付与する。アルティメットの発動後、このバレットを解除する。
- **強化弾Ⅳ**：攻撃時、自身の貫通率+30%。アルティメットの発動後、このバレットを解除する。
- **無限弾薬**：自己チャネル。チャネル状態になり、順番に【強化弾】を1種類装填する。

  自身のアビリティが1回強化された場合、味方全員に【遮蔽】を1スタック付与する。
- **虚弱**：攻撃する時、ダメージボーナス-25%。（発動すると1スタック減少）
- **めまい**：2回までスタックすると、気絶効果に変わる。気絶がすでに存在する場合はその効果の持続ターン+1。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Caterpillar of Destruction | 毁灭的履带 | 毀滅的履帶 | 破滅の履帯 | 괴멸의 궤도 |
