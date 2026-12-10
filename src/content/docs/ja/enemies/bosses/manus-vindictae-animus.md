---
title: "アニムス"
description: "アニムスは深眠域に登場する知本源のボスで、リアルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "Manus Vindictae - Animus"
  - "重塑之手·阿尼姆斯"
  - "재건의 손·아니무스"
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
| 本源 | 知 |
| ダメージタイプ | リアル |
| 登場する章 | [深眠域](/ja/enemies/limbo/) |

## ステージ

| ステージ | モード | レベル | HP |
| --- | --- | --- | --- |
| 第52期 EX-7・バトル2 | 深眠域 | 洞察3 Lv.45 | 374,263 |

## 紹介

> 「マヌス・ヴェンデッタ」の理念を最後まで守り通した忠実な使徒。
>
> 冷静沈着で思慮深く、蘇生の母に忠誠を誓い、その最初の奉仕者の一人として、自らの生涯をこの氷の大地に捧げた。
>
> だが、彼女が流した血や涙を知る者はおらず、多くの者は彼女の忠告を、ただ南極に長くいすぎた狂人の囁きとしか受け取らない。

## スキル

### パッシブ

**盲従**：ターン終了時、自身に1ターンの【賛祷】状態を付与する。単体アルティメットの攻撃を受けると、【賛祷】状態を失う。

**楽園の反響**：ターン開始時、ランダムな敵に1ターンの【楽園の反響】状態を付与する。ターン終了時、その対象の【状態異常】2種類または2スタックにつき、対象に【聖地の守護】を1回発動する（1ターンにつき最大3回まで発動）。

### スペル

**聖地の守護・ランク1**：単体攻撃。200%のリアルダメージを与える。【賛祷】状態中、2ターンの間、追加で対象の被ダメージが20%アップする。

**聖地の守護・ランク2**：単体攻撃。250%のリアルダメージを与える。【賛祷】状態中、2ターンの間、追加で対象の被ダメージが20%アップする。

**儀式の取り仕切り・ランク1**：範囲攻撃。敵2体に150%のリアルダメージを与える。対象に2ターンの【状態異常の集合】の効果をランダムで2種類付与する。【賛祷】状態中、追加で2ターンの【状態異常の集合】の効果をランダムで1種類付与する。

**儀式の取り仕切り・ランク2**：範囲攻撃。敵2体に225%のリアルダメージを与える。対象に2ターンの【状態異常の集合】の効果をランダムで3種類付与する。【賛祷】状態中、追加で2ターンの【状態異常の集合】の効果をランダムで1種類付与する。

### アルティメット

**「永遠」の使徒**：範囲バフ。味方全員に3ターンの【賛祷】状態を付与する。

## 状態

- **賛祷**：自ら通常スペルを使用する時、50%の確率で追加で1回発動する。追加行動とみなされる。
- **楽園の反響**：アニムスにマークされ、ターン終了時、自身の【状態異常】の数に応じてアニムスの攻撃を受ける（解除不可、最大3回まで発動）。
- **聖地の守護**：単体攻撃。200%のリアルダメージを与える。【賛祷】状態中、2ターンの間、追加で対象の被ダメージが20%アップする。
- **状態異常の集合**：合計5種類の効果がある：【傷口】、【汚染】、【中毒】、【腐蝕】、【流血】。（未所持の効果が優先付与される）
- **傷口**：攻撃を受けた時、追加で自身の攻撃力×20%分のジェネシスダメージを受ける。
- **汚染**：行動終了後、発動者の攻撃力×20%のジェネシスダメージを受ける。（スタック可）
- **中毒**：ターン終了時、発動者の攻撃力に基づいたジェネシスダメージを受ける。（スタック可）
- **腐蝕**：ターン終了時、所有者の残りHPに基づいたジェネシスダメージを受ける。
- **流血**：行動終了後、発動者の攻撃力×100%のジェネシスダメージを受ける。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Manus Vindictae - Animus | 重塑之手·阿尼姆斯 | 重塑之手·阿尼姆斯 | アニムス | 재건의 손·아니무스 |
