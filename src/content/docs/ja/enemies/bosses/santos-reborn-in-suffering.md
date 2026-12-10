---
title: "苦難の再造・サントス"
description: "苦難の再造・サントスは 8TH に登場する木本源のボスで、リアルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "記したHPはHPゲージ1本分で、このボスには同じHPのゲージが2本ある。"
lastVerified: 2026-12-09
aliases:
  - "Santos, Reborn in Suffering"
  - "苦難再造·桑托斯"
  - "苦难再造·桑托斯"
  - "고난의 재구성·산토스"
sources:
  - title: "re1999-data、中国本土版クライアント 113.0.1422：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data、中国本土版クライアント 113.0.1422：CharacterDataConfig.lua（敵のHP）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data-global、グローバル版クライアント 111.0.1077：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.jsonと各言語のテキスト"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
  - title: "Reverse: 1999 Story Compendium、commit 32bb097：メインストーリーのステージの順序（ステージコード）"
    url: https://github.com/VioletWilde/Reverse1999-Story-Compendium/tree/32bb0978c14b933df871cfc60f745fd2b5af9d6c
---
| 項目 | 内容 |
| --- | --- |
| 本源 | 木 |
| ダメージタイプ | リアル |
| 登場する章 | [8TH 悲しき熱帯](/ja/enemies/8th/) |

## ステージ

| ステージ | モード | レベル | HP |
| --- | --- | --- | --- |
| 8TH-19 | ストーリー | 洞察3 Lv.1 | 42,531 × 2本 |
| 8TH-19 | デンジャラスモード | 洞察3 Lv.30 | 45,365 × 2本 |

## 紹介

> 苦難と血肉でできた野生の体を捧げ、受難者に一瞬の希望をもたらす。
>
> 凡人の慟哭は血となって喉を詰まらせる。運命に恵まれることなく、神にも見捨てられた。

## スキル

### パッシブ

**虚偽の賜物**：1ターン目開始時、敵のスペルデッキに【空の薬莢】を12枚入れる。

**血潮の反哺**：ターン終了時、チーム1番目の敵に【血潮】を1スタック付与する。

**陣風**：Phase 2になると、怒りと恨みの偽神を召喚し、自身が【チャネル】状態を失う。その後、2ターンの【器用】状態になる。

### スペル

**不幸な災厄・ランク1**：単体攻撃。200%のリアルダメージを与え、敵のスペルデッキに【空の薬莢】を2枚入れる。

**残虐な歓び・ランク1**：自己チャネル。自身が【暴風の舞】状態になる。

### アルティメット

**邪性・偽神への捧げ物**：範囲攻撃。350%のリアルダメージを与え、1ターンの【器用】状態になる。

## 状態

- **空の薬莢**：何の効果もないスペル。（使用するとスペルが消えるが、行動回数-1）
- **血潮**：攻撃力+10%、ダメージ軽減-10%、HP吸収率+10%。
- **器用**：アルティメット以外のダメージを全て回避する。
- **暴風の舞**：ターン開始時に当該チャネル状態中である場合、敵全員に200%のリアルダメージを与え、ランダムで敵のスペル1枚が【破棄】効果に変わる。
- **破棄**：スペルタグを変更させる。スペルを使用した後、スペルを1枚破棄する。アルティメットは破棄できない。（他のスペルタグを変更させる効果と重複可能）

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Santos, Reborn in Suffering | 苦难再造·桑托斯 | 苦難再造·桑托斯 | 苦難の再造・サントス | 고난의 재구성·산토스 |
