---
title: "ミス・ラジオ"
description: "ミス・ラジオは★2の霊本源の神秘学家で、メンタルダメージを与え、自身のHPと引き換えに敵のモキシーを減らす。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "アルティメットは自身のHPをすべて消費するため、発動するとミス・ラジオは戦場から離脱する。"
lastVerified: 2026-11-22
aliases:
  - "Ms. Radio"
  - "無線電小姐"
  - "无线电小姐"
  - "미스 라디오"
art:
  - title: "Reverse: 1999 Wiki (Fandom)、File:Ms. Radio.png"
    url: https://reverse1999.fandom.com/wiki/File:Ms._Radio.png
  - title: "画像ファイル、2023-07-29 アップロード"
    url: https://static.wikia.nocookie.net/reverse1999/images/c/c5/Ms._Radio.png/revision/latest?cb=20230729125557
sources:
  - title: "re1999-data-global、グローバル版クライアント 111.0.1077：キャラクターとスキルのテーブル"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
  - title: "re1999-data-global、グローバル版クライアント 111.0.1077：英語テキスト"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/7308a19ec644c60fd539034c9815cfaa23237dda/data/configs/language/language_en.json
  - title: "re1999-data、中国本土版クライアント 113.0.1422：character.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json/character.json
  - title: "re1999-data、中国本土版クライアント 113.0.1422：character_level.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json/character_level.json
  - title: "re1999-data、中国本土版クライアント 113.0.1422：character_rank.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json/character_rank.json
  - title: "re1999-data、中国本土版クライアント 113.0.1422：SkillConfig.lua（レベルと洞察ごとのステータス）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/SkillConfig.lua
  - title: "re1999-data、中国本土版クライアント 113.0.1422：HeroMo.lua（ステータス画面の基礎値）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/model/HeroMo.lua
  - title: "Reverse: 1999 Wiki (Fandom)、Ms. Radio、版 88256"
    url: https://reverse1999.fandom.com/wiki/Ms._Radio?oldid=88256
---

![ミス・ラジオの全身立ち絵](/art/characters/ms-radio.webp)

| 項目 | 内容 |
| --- | --- |
| レア度 | ★2 |
| 本源 | 霊 |
| ダメージタイプ | メンタル |
| タグ | アタッカー、行動阻害 |
| 誕生日 | 4月1日 |
| 共鳴の変調 | [U字型グループ](/ja/systems/resonance/)：亢奮、満足、沈静、節制、泰然自若 |
| ゲーム内のおすすめ心相 | [長い夜話](/ja/psychubes/long-night-talk/)、[苦しい旅の途中](/ja/psychubes/take-the-hard-journey/)、[いざ出航](/ja/psychubes/lets-set-sail/) |
| 中国本土版の実装 | 2023-05-31 |
| グローバル版の実装 | 2023-10-26 |
| コスチューム | [戦地のライフライン](/ja/garments/events/) |
| プロフィール | [表紙、単品、文化、コスチューム、ボイス](/ja/arcanists/ms-radio/profile/) |

## ステータス

| 洞察 | レベル | HP | 攻撃力 | リアル防御力 | メンタル防御力 | クリティカルテクニック |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,333 | 217 | 104 | 104 | 223 |
| 0 | 30 | 2,024 | 329 | 158 | 158 | 223 |
| 1 | 40 | 3,392 | 552 | 265 | 265 | 252 |
| 2 | 50 | 5,058 | 823 | 394 | 394 | 281 |

洞察のたびにレベル1の値の13.4%（切り捨て）が加わり、表の値はそれを含む。心相と共鳴はこの基礎値に上乗せされる。

## スペル

### BupD語

**ランク1**：単体攻撃。200%のメンタルダメージを与える。

**ランク2**：単体攻撃。300%のメンタルダメージを与える。

**ランク3**：単体攻撃。500%のメンタルダメージを与える。

### LeEe周波

**ランク1**：範囲攻撃。敵2体に150%のメンタルダメージを与える。

**ランク2**：範囲攻撃。敵2体に225%のメンタルダメージを与える。

**ランク3**：範囲攻撃。敵2体に375%のメンタルダメージを与える。

## アルティメット：明かされる真実の一角

範囲攻撃。全てのHPを失い、敵全員に100%のメンタルダメージを与える。命中時、対象のMPを4減らし、2ターンの【動揺】を付与する。

## 伝承

**洞察 1・暗黒の刻**：離脱時、敵全員のMPを1減らす。

**洞察 2・暗黒の刻Ⅱ**：バトル開始時、リアル防御力とメンタル防御力が10%アップする。

| 洞察 | 最大レベル | 素材 |
| --- | --- | --- |
| 1 | 40 | 咬噛銭貨 5,000、木の書の切れ端 ×1、獣の書の切れ端 ×1、マグネシウムの結晶 ×2 |
| 2 | 50 | 咬噛銭貨 20,000、木の書の書冊 ×2、獣の書の書冊 ×2、謎の骨 ×1、バイトボックス ×1 |

## 塑造

**塑造 1**：**明かされる真実の一角**の与えるメンタルダメージが120%にアップする。

**塑造 2**：**BupD語**スペルランク1/2/3の時、与えるメンタルダメージがそれぞれ220/330/550%にアップする。

**塑造 3**：**明かされる真実の一角**の与えるメンタルダメージが140%にアップする。

**塑造 4**：**LeEe周波**スペルランク1/2/3の時、与えるメンタルダメージがそれぞれ165/245/400%にアップする。

**塑造 5**：**明かされる真実の一角**の与えるメンタルダメージが160%にアップする。

## 状態

- **動揺**：MPが得られない。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Ms. Radio | 无线电小姐 | 無線電小姐 | ミス・ラジオ | 미스 라디오 |
