---
title: "リサ＆ルイス"
description: "リサ＆ルイスは★3の霊本源の神秘学家で、メンタルダメージを与え、敵を弱体化し、金縛りを付与する。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "付与した状態の持続ターンを1ターン延ばす刻印術式は、1ターンおきにしか発動しない。"
lastVerified: 2026-11-22
aliases:
  - "Twins Sleep"
  - "麗莎&路易斯"
  - "丽莎&路易斯"
  - "리사&루이스"
art:
  - title: "Reverse: 1999 Wiki (Fandom)、File:Twins Sleep.png"
    url: https://reverse1999.fandom.com/wiki/File:Twins_Sleep.png
  - title: "画像ファイル、2023-11-05 アップロード"
    url: https://static.wikia.nocookie.net/reverse1999/images/8/8d/Twins_Sleep.png/revision/latest?cb=20231105090302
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
  - title: "Reverse: 1999 Wiki (Fandom)、Twins Sleep、版 88260"
    url: https://reverse1999.fandom.com/wiki/Twins_Sleep?oldid=88260
---

![リサ＆ルイスの全身立ち絵](/art/characters/twins-sleep.webp)

| 項目 | 内容 |
| --- | --- |
| レア度 | ★3 |
| 本源 | 霊 |
| ダメージタイプ | メンタル |
| タグ | サポート、行動阻害 |
| 誕生日 | 4月27日 |
| 共鳴の変調 | [U字型グループ](/ja/systems/resonance/)：亢奮、満足、沈静、節制、泰然自若 |
| ゲーム内のおすすめ心相 | [長い夜話](/ja/psychubes/long-night-talk/)、[苦しい旅の途中](/ja/psychubes/take-the-hard-journey/)、[いざ出航](/ja/psychubes/lets-set-sail/) |
| 中国本土版の実装 | 2023-05-31 |
| グローバル版の実装 | 2023-10-26 |
| コスチューム | [昇格のワルツ](/ja/garments/events/) |
| プロフィール | [表紙、単品、文化、コスチューム、ボイス](/ja/arcanists/twins-sleep/profile/) |

## ステータス

| 洞察 | レベル | HP | 攻撃力 | リアル防御力 | メンタル防御力 | クリティカルテクニック |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,397 | 211 | 115 | 130 | 139 |
| 0 | 30 | 2,120 | 320 | 174 | 198 | 139 |
| 1 | 40 | 3,554 | 536 | 292 | 331 | 157 |
| 2 | 50 | 5,300 | 799 | 435 | 494 | 175 |

洞察のたびにレベル1の値の13.4%（切り捨て）が加わり、表の値はそれを含む。心相と共鳴はこの基礎値に上乗せされる。

## スペル

### 挟み撃ち

**ランク1**：単体攻撃。200%のメンタルダメージを与える。

**ランク2**：単体攻撃。200%のメンタルダメージを与える。命中すると、2ターンの間、対象のメンタル防御力を25%ダウンさせる。

**ランク3**：単体攻撃。350%のメンタルダメージを与える。命中すると、3ターンの間、対象のメンタル防御力を35%ダウンさせる。

### かくれんぼ

**ランク1**：範囲デバフ。2ターンの間、敵全員に【虚弱】を1スタック付与し、クリティカル防御力を20%ダウンさせる。

**ランク2**：範囲デバフ。2ターンの間、敵全員に【虚弱】を1スタック付与し、クリティカル防御力を30%ダウンさせる。

**ランク3**：範囲デバフ。3ターンの間、敵全員に【虚弱】を2スタック付与し、クリティカル防御力を40%ダウンさせる。

## アルティメット：ねんねんよう

単体攻撃。450%のメンタルダメージを与える。命中時、対象に1ターンの【悪夢】状態を付与する。

## 伝承

**洞察 1・催眠双子**：1ターンおきに、1ターンの【刻印術式】状態になる。

**洞察 2・催眠双子Ⅱ**：バトル開始時、攻撃力が5%アップする。

| 洞察 | 最大レベル | 素材 |
| --- | --- | --- |
| 1 | 40 | 咬噛銭貨 5,000、木の書の切れ端 ×1、獣の書の切れ端 ×1、ガタガタトゥース ×2 |
| 2 | 50 | 咬噛銭貨 20,000、木の書の書冊 ×2、獣の書の書冊 ×2、精製マグネシウム ×2、予言の鳥 ×2 |

## 塑造

**塑造 1**：**ねんねんよう**の与えるメンタルダメージが500%にアップする。

**塑造 2**：**挟み撃ち**スペルランク1/2/3の時、与えるメンタルダメージがそれぞれ220/230/400%にアップする。

**塑造 3**：**ねんねんよう**の与えるメンタルダメージが550%にアップする。

**塑造 4**：**かくれんぼ**スペルランク1/2/3の時、クリティカル防御力の低下効果がそれぞれ30/40/50%になる。

**塑造 5**：**ねんねんよう**の与えるメンタルダメージが600%にアップする。

## 状態

- **虚弱**：攻撃する時、ダメージボーナス-25%。（発動すると1スタック減少）
- **悪夢**：行動不能。いずれかのダメージを受けると解除される。
- **刻印術式**：付与した状態効果の持続ターン+1。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Twins Sleep | 丽莎&路易斯 | 麗莎&路易斯 | リサ＆ルイス | 리사&루이스 |
