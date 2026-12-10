---
title: "撮影者の幽霊"
description: "撮影者の幽霊は深眠域に登場する木本源のボスで、メンタルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "Videographer Spirit"
  - "跟拍的幽靈"
  - "跟拍的幽灵"
  - "파파라치 유령"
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
| 本源 | 木 |
| ダメージタイプ | メンタル |
| 登場する章 | [深眠域](/ja/enemies/limbo/) |

## ステージ

| ステージ | モード | レベル | HP |
| --- | --- | --- | --- |
| 第61期 EX-6・バトル1 | 深眠域 | 洞察3 Lv.20 | 187,679 |

## 紹介

> 人ごみを行き来する幽霊。
>
> 足が宙に浮いている。生きている間はこれほどリラックスした気分はなかった。

## スキル

### パッシブ

**新撮影論**：2ターンごとに、1ターンの【隠見】状態になる。

**新撮影論Ⅲ**：自身が【隠見】状態の時、貫通率が30%アップする。

**連続行動Ⅰ**：行動回数+1。

**阻害耐性**：ターン終了時、【行動阻害】にかかっていると、自身に【阻害耐性】を1スタック付与する。

### スペル

**傍観者・ランク1**：単体攻撃。200%のメンタルダメージを与える。

**傍観者・ランク2**：単体攻撃。250%のメンタルダメージを与える。命中時、対象に1ターンの【盲目】状態を付与する。

**目撃者・ランク1**：単体攻撃。200%のメンタルダメージを与える。

**目撃者・ランク2**：単体攻撃。250%のメンタルダメージを与える。命中時、対象のMP-1。

### アルティメット

**高価な写真**：範囲攻撃。敵全員に300%のメンタルダメージを与える。また味方に1ターンの【隠見】状態を付与する。

## 状態

- **隠見**：リアルタイプの攻撃を受けた時、ダメージ軽減+50%。
- **行動阻害**：気絶、石化、悪夢、氷結、武装解除、沈黙、封印など、キャラクターの行動を阻害する効果。
- **阻害耐性**：4回までスタックすると、バトル終了時まで行動阻害にかからなくなる。
- **盲目**：単体攻撃時、ダメージボーナス-30%。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Videographer Spirit | 跟拍的幽灵 | 跟拍的幽靈 | 撮影者の幽霊 | 파파라치 유령 |

## 版による違い

- グローバル版クライアントでは、第61期 EX-6・バトル1の撮影者の幽霊の本源は獣。
