---
title: "羽化の残響"
description: "羽化の残響はたてがみ手配書に登場する木本源のボスで、メンタルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "The Cocooned Lament"
  - "蛻化的殘響"
  - "蜕化的残响"
  - "탈피의 잔향"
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
| 羽化の残響 | たてがみ手配書 | 洞察3 Lv.60 | 100,000,000 |

## 紹介

> 実在せず、美しい繭として現れる存在。破れるその時まで、誰もが中から何が生まれるのかと胸を高鳴らせる。
>
> 果たしてそれは、羽を微かに震わせる、生まれたての色鮮やかな蛾なのだろうか？

## スキル

### パッシブ

**こわばり**：攻撃を受けると、隠匿度-2（1ターンにつき最大5回まで発動）。不利相性の攻撃を受けると、隠匿度-3（1ターンにつき最大2回まで発動）。行動阻害を無効化し、その代わりに隠匿度-10。追加行動の攻撃を受けると、隠匿度-3（1ターンにつき最大6回まで発動）。自身の隠匿度がリセットされると、対象が【目撃ターン】と追加スコアを獲得する（追加スコアは最大4回まで）。【目撃ターン】終了後、隠匿度が元の状態になる。

**繭の殻**：追加行動以外の攻撃を受けた時、クリティカル耐性率+50%、クリティカル防御力+50%。アルティメットの発動後、元の味方を撃破し、新しい味方を召喚する。

**蛻変**：味方キャラの行動後、自身が【羽化】を1スタック獲得する。自身が1回/2回強化された時、2/3スタックを獲得するようになる。アルティメットの発動後、自身の【羽化】状態を解除する。

**超越**：自ら行動した後、観測点+1。観測点が最大になると、アルティメットを発動する。

**恩恵**：不利相性以外の攻撃を受けると、クリティカル防御力+100%。1回の攻撃で受けるダメージが30ゲージまでとなる。HPを20/40/100ゲージ失った場合、受けるジェネシスダメージが30%/60%/90%ダウンし、最終ダメージ軽減が20%/40%/60%アップし、最終ダメージボーナスが0%/40%/60%アップする。その後、失った100ゲージにつき、最終ダメージ軽減が5%、最終ダメージボーナスが10%アップする（最大6回アップ可能）。HPを40/100ゲージ失った場合、自身の効果が1回/2回強化される。

**再造**：ターン開始時、【目撃ターン】中ではない場合、【再造・新】を1スタック獲得し、味方全員に反映する。11ターン以降、自身が追加で【再造・威力】を2スタック獲得する。

### スペル

**惑乱・ランク1**：単体攻撃。120%のメンタルダメージを与える。対象が【混乱】状態の場合、追加で100%のメンタルダメージを与え、2ターンの【武装解除】状態を付与する。自身が1回以上強化された場合、追加で80%のメンタルダメージを与える。

**迷乱・ランク1**：範囲攻撃。敵2体に300%のメンタルダメージを与え、対象に2ターンの【混乱】状態を付与する。自身が1回以上強化された場合、追加で80%のメンタルダメージを与える。

### アルティメット

**鱗粉の渦に惑わされて**：範囲攻撃。敵全員に240%のメンタルダメージを与え、対象に2ターンの【混乱】状態を付与する。さらに、追加でスペル1でランダムな対象を1回攻撃する。自身が2回強化された場合、追加で80%のメンタルダメージを与える。

## 状態

- **目撃ターン**：目撃ターン中、敵は自ら行動不可となる。目撃ターンになると、ターン数上限が増加する。
- **羽化**：ダメージボーナス、ダメージ軽減+2.5%。（スタック可能、解除不可）
- **再造・新**：スペル威力+5%、アルティメット威力+5%、ダメージ軽減+5%。（スタック可能、解除不可）
- **再造・威力**：スペル威力+5%、アルティメット威力+5%。（スタック可能、解除不可）
- **混乱**：3回スタックすると、2ターンの【ダメージボーナス低下Ⅰ】になる。
- **武装解除**：アタック系スペルが使用できない。
- **ダメージボーナス低下Ⅰ**：ダメージボーナス-40%。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| The Cocooned Lament | 蜕化的残响 | 蛻化的殘響 | 羽化の残響 | 탈피의 잔향 |
