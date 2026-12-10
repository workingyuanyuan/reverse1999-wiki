---
title: "伝道者・ソフィア"
description: "伝道者・ソフィアは深眠域に登場する霊本源のボスで、メンタルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "Sophia the Preacher"
  - "傳道者·蘇菲亞"
  - "传道者·苏菲亚"
  - "전도자·소피아"
sources:
  - title: "re1999-data、中国本土版クライアント 113.0.1422：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data、中国本土版クライアント 113.0.1422：CharacterDataConfig.lua（敵のHP）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data、中国本土版クライアント 113.0.1422：WeekwalkElementInfoMO.lua（深眠域）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk/model/WeekwalkElementInfoMO.lua
  - title: "re1999-data-global、グローバル版クライアント 111.0.1077：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.jsonと各言語のテキスト"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| 項目 | 内容 |
| --- | --- |
| 本源 | 霊 |
| ダメージタイプ | メンタル |
| 登場する章 | [深眠域](/ja/enemies/limbo/) |

## ステージ

| ステージ | モード | レベル | HP |
| --- | --- | --- | --- |
| 第55期 EX-7・バトル1 | 深眠域 | 洞察3 Lv.45 | 736,531 |

## 紹介

> かつて馴染みだった顔は、もはや他人のようになっている。
>
> 今となって、「選択」について語っても、あなたにも、彼女にも意味のないことのように思える。

## スキル

### パッシブ

**聖像の加護**：ターン開始時、ランダムで【リアルの加護】【メンタルの加護】から1種類を獲得する。【無理数の昇華】の解除時、最大HPの50%を失う。

**阻害適応**：ターン終了時、自身が【行動阻害】状態の場合、3ターンの【阻害無効】を獲得する。

**過ぎし日の痛み**：【無理数の昇華】状態中、攻撃後、対象に1ターンの【状態異常の集合】をランダムで1種類付与する。

### スペル

**過去を切り捨てる・ランク1**：単体攻撃。100%のメンタルダメージを与える。この攻撃時、追加で対象の攻撃力×30%分のジェネシスダメージを与える。自身が【無理数の昇華】状態の場合、この攻撃時、対象に【めまい】を1スタック付与する。

**過去を切り捨てる・ランク2**：単体攻撃。120%のメンタルダメージを与える。この攻撃時、追加で対象の攻撃力×40%分のジェネシスダメージを与える。自身が【無理数の昇華】状態の場合、この攻撃時、対象に【めまい】を1スタック付与する。

**目を通す・ランク1**：範囲攻撃。敵2体に100%のメンタルダメージを与える。この攻撃時、追加で対象の残りHP×6%分のジェネシスダメージを与える。自身が【無理数の昇華】状態の場合、この攻撃時、対象に【虚弱】を1スタック付与する。

**目を通す・ランク2**：範囲攻撃。敵2体に120%のメンタルダメージを与える。この攻撃時、追加で対象の残りHP×8%分のジェネシスダメージを与える。自身が【無理数の昇華】状態の場合、この攻撃時、対象に【虚弱】を1スタック付与する。

### アルティメット

**彼女が「信仰」するもの**：自己バフ。【無理数の昇華】状態を獲得する。

## 状態

- **リアルの加護**：リアルダメージを受けると反撃し、メンタルダメージを受けると解除される。
- **メンタルの加護**：メンタルダメージを受けると反撃し、リアルダメージを受けると解除される。
- **無理数の昇華**：自身の最大HP×50%のダメージをガードする。行動回数+1、MPを獲得できない。ターン終了時、範囲攻撃を1回行う（解除不可、シールドとスタック不可）。
- **行動阻害**：気絶、石化、悪夢、氷結、武装解除、沈黙、封印など、キャラクターの行動を阻害する効果。
- **阻害無効**：【行動阻害】の影響を受けない。（解除不可）
- **状態異常の集合**：合計5種類の効果がある：【傷口】、【汚染】、【中毒】、【腐蝕】、【流血】。（未所持の効果が優先付与される）
- **めまい**：2回までスタックすると、気絶効果に変わる。気絶がすでに存在する場合はその効果の持続ターン+1。
- **虚弱**：攻撃する時、ダメージボーナス-25%。（発動すると1スタック減少）
- **傷口**：攻撃を受けた時、追加で自身の攻撃力×20%分のジェネシスダメージを受ける。
- **汚染**：行動終了後、発動者の攻撃力×20%のジェネシスダメージを受ける。（スタック可）
- **中毒**：ターン終了時、発動者の攻撃力に基づいたジェネシスダメージを受ける。（スタック可）
- **腐蝕**：ターン終了時、所有者の残りHPに基づいたジェネシスダメージを受ける。
- **流血**：行動終了後、発動者の攻撃力×100%のジェネシスダメージを受ける。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Sophia the Preacher | 传道者·苏菲亚 | 傳道者·蘇菲亞 | 伝道者・ソフィア | 전도자·소피아 |
