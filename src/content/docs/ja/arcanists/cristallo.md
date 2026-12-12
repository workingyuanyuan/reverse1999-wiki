---
title: "クリスタッロ"
description: "クリスタッロは★4の岩本源のサポートで、リアルダメージを与え、味方の防御力を上げて敵の防御力を下げる。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "籠の鳥がリアル防御力を下げるのはランク2からで、ランク1ではただの 200% の攻撃である。"
lastVerified: 2026-11-22
aliases:
  - "Cristallo"
  - "鉛玻璃"
  - "铅玻璃"
  - "크리스탈로"
art:
  - title: "Reverse: 1999 Wiki (Fandom)、File:Cristallo.png"
    url: https://reverse1999.fandom.com/wiki/File:Cristallo.png
  - title: "画像ファイル、2023-11-04 アップロード"
    url: https://static.wikia.nocookie.net/reverse1999/images/8/8f/Cristallo.png/revision/latest?cb=20231104161833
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
  - title: "Reverse: 1999 Wiki (Fandom)、Cristallo、版 89899"
    url: https://reverse1999.fandom.com/wiki/Cristallo?oldid=89899
---

![クリスタッロの全身立ち絵](/art/characters/cristallo.webp)

| 項目 | 内容 |
| --- | --- |
| レア度 | ★4 |
| 本源 | 岩 |
| ダメージタイプ | リアル |
| タグ | サポート |
| 誕生日 | 12月30日 |
| 共鳴の変調 | [U字型グループ](/ja/systems/resonance/)：亢奮、満足、沈静、節制、泰然自若 |
| ゲーム内のおすすめ心相 | [長い夜話](/ja/psychubes/long-night-talk/)、[苦しい旅の途中](/ja/psychubes/take-the-hard-journey/)、[いざ出航](/ja/psychubes/lets-set-sail/) |
| 中国本土版の実装 | 2023-05-31 |
| グローバル版の実装 | 2023-10-26 |
| コスチューム | [ステンドグラスが見せる夢](/ja/garments/events/) |
| プロフィール | [表紙、単品、文化、コスチューム、ボイス](/ja/arcanists/cristallo/profile/) |

## ステータス

| 洞察 | レベル | HP | 攻撃力 | リアル防御力 | メンタル防御力 | クリティカルテクニック |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,662 | 231 | 77 | 77 | 150 |
| 0 | 30 | 2,523 | 351 | 117 | 117 | 150 |
| 1 | 40 | 4,229 | 588 | 196 | 196 | 170 |
| 2 | 50 | 6,305 | 876 | 292 | 292 | 190 |

洞察のたびにレベル1の値の13.4%（切り捨て）が加わり、表の値はそれを含む。心相と共鳴はこの基礎値に上乗せされる。

## スペル

### 籠の鳥

**ランク1**：単体攻撃。200%のリアルダメージを与える。

**ランク2**：単体攻撃。200%のリアルダメージを与える。命中すると、2ターンの間、対象のリアル防御力を25%ダウンさせる。

**ランク3**：単体攻撃。350%のリアルダメージを与える。命中すると、3ターンの間、対象のリアル防御力を35%ダウンさせる。

### 無塵花

**ランク1**：範囲バフ。2ターンの間、味方全員に【強固】を1スタック付与し、リアル防御力とメンタル防御力が10%アップする。

**ランク2**：範囲バフ。2ターンの間、味方全員に【強固】を1スタック付与し、リアル防御力とメンタル防御力が15%アップする。

**ランク3**：範囲バフ。2ターンの間、味方全員に【強固】を1スタック付与し、リアル防御力とメンタル防御力が20%アップする。

## アルティメット：放射線治療注意

範囲デバフ。敵全員に2ターンの【重傷】と【放射線治療】状態を付与する。毎ターンの終了時に発動者の攻撃力×100%のジェネシスダメージを与える。

## 伝承

**洞察 1・祈りの手帳**：攻撃を受けると、最もHP割合の低い味方のHPを自身の攻撃力×40%分回復する。

**洞察 2・祈りの手帳Ⅱ**：バトル開始時、再生率が10%アップする。

| 洞察 | 最大レベル | 素材 |
| --- | --- | --- |
| 1 | 40 | 咬噛銭貨 8,000、岩の書の切れ端 ×4、砕けた骨 ×2、リキッドテラー ×2 |
| 2 | 50 | 咬噛銭貨 25,000、岩の書の書冊 ×8、粗末なシルバーインゴット ×5、塩漬けマンドレイク ×2 |

## 塑造

**塑造 1**：**放射線治療注意**の与えるジェネシスダメージが攻撃力×110%にアップする。

**塑造 2**：**籠の鳥**スペルランク2/3の時、リアル防御力の低下効果がそれぞれ30/40%になる。

**塑造 3**：**放射線治療注意**の与えるジェネシスダメージが攻撃力×120%にアップする。

**塑造 4**：**放射線治療注意**の与えるジェネシスダメージが攻撃力×130%にアップする。

**塑造 5**：**放射線治療注意**の与えるジェネシスダメージが攻撃力×140%にアップする。

## 状態

- **強固**：攻撃を受けた時、ダメージ軽減+25%。（発動すると1スタック減少）
- **重傷**：被回復効果-50%。
- **放射線治療**：ダメージ軽減-15%。ターン終了時に発動者の攻撃力に基づいたジェネシスダメージを受ける。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Cristallo | 铅玻璃 | 鉛玻璃 | クリスタッロ | 크리스탈로 |
