---
title: "自己憐憫者"
description: "自己憐憫者はたてがみ手配書に登場するボスで、メンタルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "The Self-Pitying Avenger"
  - "自我同情者"
  - "자기연민자"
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
| 本源 | — |
| ダメージタイプ | メンタル |
| 登場する章 | [たてがみ手配書](/ja/enemies/manes-bulletin/) |

## ステージ

| ステージ | モード | レベル | HP |
| --- | --- | --- | --- |
| 自己憐憫者 | たてがみ手配書 | 洞察3 Lv.60 | 100,000,000 |

## 紹介

> 実在せず、判別不能な呼び声によって構成されている。密閉された球体の中で響き渡るのは、他ならぬ己自身の反響なのだ。
>
> 「光栄、偉大、先進、模範、勇壮、そして不朽。連なる美辞のすべては、死者に捧げられた記章だ」
>
> あなたはさらなる高みへ、より遠くへ行くべきだ。

## スキル

### パッシブ

**壮大なる勢い**：バトル開始時、【リンボの虚像】を1スタック獲得する。ターン開始時、【リンボの虚像】1スタックにつき、【高らかな宣告】を1スタック獲得する。ターン開始時、自身のスキル効果が2回強化され、自身が本源耐性低下状態ではない場合、【高らかな宣告】を2スタック獲得する。

**でっち上げられた助手**：ターン終了時、歪曲された観点と掻き立てられた衝動を交互に召喚する。味方がいない場合は両方を同時に召喚し、【リンボの虚像】を1スタック失う。

**失声**：本源耐性低下状態になるとHPがダウンし、敵の【心の揺らぎ】の持続ターン数-1。2ターン後に元の状態に回復する。

ターン開始時、本源耐性低下状態から回復した場合、自身の本源弱点を星/岩の間で切り替える。

**超越**：自ら行動した後、観測点+1。観測点が最大になると、アルティメットを発動する。

**阻害無効**：【行動阻害】の影響を受けない。

**再造**：ターン開始時、耐力ブレイク状態ではない場合、【再造・新】を1スタック獲得し、味方全員に反映する。11ターン以降、自身が追加で【再造・威力】を2スタック獲得する。

**恩恵**：1回の攻撃で受けるダメージが30ゲージまでとなる。HPを20/40/100ゲージ失った場合、受けるジェネシスダメージが30%/60%/90%ダウンし、最終ダメージ軽減が20%/40%/60%アップし、最終ダメージボーナスが0%/40%/60%アップする。その後、失った100ゲージにつき、最終ダメージ軽減が5%、最終ダメージボーナスが10%アップする（最大6回アップ可能）。HPを40/100ゲージ失った場合、自身の効果が1回/2回強化される。

### スペル

**すべてが果たされる前に・ランク1**：範囲攻撃。敵全員に200%のメンタルダメージを与える。スキル効果が1回強化された場合、追加で100%のメンタルダメージを与える。その後、【高らかな宣告】が5スタック以上の場合、【高らかな宣告】を5スタック消費し、追加でスキル2で攻撃する。

**すべてが忘れ去られた後に・ランク1**：範囲攻撃。敵全員に150%のメンタルダメージを与える。スキル効果が1回強化された場合、追加で100%のメンタルダメージを与える。命中後、敵全員に2ターンの【心の揺らぎ】を1スタック付与する。その後、【高らかな宣告】が5スタック以上の場合、【高らかな宣告】を5スタック消費し、追加でスキル1で攻撃する。

### アルティメット

**明日への足並み**：範囲攻撃。敵全員に400%のメンタルダメージを与える。【リンボの虚像】をすべて消費し、1スタックにつき、ダメージ倍率が100%アップし、敵全員に2ターンの【心の揺らぎ】を2スタック付与する。その後、【リンボの虚像】を1スタック獲得する。スキル効果が2回強化された場合、【リンボの虚像】を2スタック獲得するようになる。

## 状態

- **リンボの虚像**：クリティカル耐性率+40%、クリティカル防御力+40%、受けるジェネシスダメージが40%ダウンする。（最大2スタック、解除不可）
- **高らかな宣告**：攻撃力+20%、リアル防御力+20%、メンタル防御力+20%、ダメージボーナス+20%、ダメージ軽減+20%。（解除不可）
- **心の揺らぎ**：ターン終了時、最大HPの10%を失う。（解除不可、最大5スタック、各スタックの持続時間は単独で計算される。1ターンにつき最大1回まで発動。ヒール系スペルの影響を受けると、1ターン減少する）
- **行動阻害**：気絶、石化、悪夢、氷結、武装解除、沈黙、封印など、キャラクターの行動を阻害する効果。
- **再造・新**：スペル威力+5%、アルティメット威力+5%、ダメージ軽減+5%。（スタック可能、解除不可）
- **再造・威力**：スペル威力+5%、アルティメット威力+5%。（スタック可能、解除不可）

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| The Self-Pitying Avenger | 自我同情者 | 自我同情者 | 自己憐憫者 | 자기연민자 |
