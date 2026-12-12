---
title: "レイラニ"
description: "レイラニは★3の獣本源の神秘学家で、リアルダメージを与え、チームにモキシーを配る。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "スペルの追加ダメージには条件がある。挨拶は対象がステータス低下、状態異常、行動阻害のいずれかを持つとき、細かい観察は対象のHPが 50% 未満のときに発動する。"
lastVerified: 2026-11-22
aliases:
  - "Leilani"
  - "莉拉妮"
  - "레일라니"
art:
  - title: "Reverse: 1999 Wiki (Fandom)、File:Leilani.png"
    url: https://reverse1999.fandom.com/wiki/File:Leilani.png
  - title: "画像ファイル、2023-11-19 アップロード"
    url: https://static.wikia.nocookie.net/reverse1999/images/9/9c/Leilani.png/revision/latest?cb=20231119075656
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
  - title: "Reverse: 1999 Wiki (Fandom)、Leilani、版 88265"
    url: https://reverse1999.fandom.com/wiki/Leilani?oldid=88265
---

![レイラニの全身立ち絵](/art/characters/leilani.webp)

| 項目 | 内容 |
| --- | --- |
| レア度 | ★3 |
| 本源 | 獣 |
| ダメージタイプ | リアル |
| タグ | アタッカー、サポート |
| 誕生日 | 9月23日 |
| 共鳴の変調 | [Z字型グループ](/ja/systems/resonance/)：通暁、誠実、慈悲、泰然自若、均衡調和 |
| ゲーム内のおすすめ心相 | [二度目の人生](/ja/psychubes/her-second-life/) |
| 中国本土版の実装 | 2023-05-31 |
| グローバル版の実装 | 2023-10-26 |
| コスチューム | [遠い峰の旅](/ja/garments/events/) |
| プロフィール | [表紙、単品、文化、コスチューム、ボイス](/ja/arcanists/leilani/profile/) |

## ステータス

| 洞察 | レベル | HP | 攻撃力 | リアル防御力 | メンタル防御力 | クリティカルテクニック |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,105 | 234 | 110 | 99 | 176 |
| 0 | 30 | 1,677 | 355 | 166 | 150 | 176 |
| 1 | 40 | 2,811 | 595 | 278 | 252 | 199 |
| 2 | 50 | 4,192 | 887 | 414 | 376 | 222 |

洞察のたびにレベル1の値の13.4%（切り捨て）が加わり、表の値はそれを含む。心相と共鳴はこの基礎値に上乗せされる。

## スペル

### 挨拶

**ランク1**：単体攻撃。180%のリアルダメージを与える。対象が【ステータス低下】【状態異常】【行動阻害】の場合、追加で40%のリアルダメージを与える。

**ランク2**：単体攻撃。270%のリアルダメージを与える。対象が【ステータス低下】【状態異常】【行動阻害】の場合、追加で60%のリアルダメージを与える。

**ランク3**：単体攻撃。450%のリアルダメージを与える。対象が【ステータス低下】【状態異常】【行動阻害】の場合、追加で100%のリアルダメージを与える。

### 細かい観察

**ランク1**：単体攻撃。160%のリアルダメージを与える。対象の残りHPが50%以下の場合、追加で60%のリアルダメージを与える。

**ランク2**：単体攻撃。240%のリアルダメージを与える。対象の残りHPが50%以下の場合、追加で90%のリアルダメージを与える。

**ランク3**：単体攻撃。400%のリアルダメージを与える。対象の残りHPが50%以下の場合、追加で150%のリアルダメージを与える。

## アルティメット：ハワイアン・アーチェリー

範囲攻撃。敵全員に300%のリアルダメージを与え、さらに味方のMPが1増える。

## 伝承

**洞察 1・社交上手**：バトル開始時、味方全員のMP+1。さらに追加で自身のMP+1。（最大1回まで発動）

**洞察 2・社交上手Ⅱ**：バトル開始時、与ダメージが8%アップする。

| 洞察 | 最大レベル | 素材 |
| --- | --- | --- |
| 1 | 40 | 咬噛銭貨 5,000、獣の書の切れ端 ×2、シルバーオール ×2 |
| 2 | 50 | 咬噛銭貨 20,000、獣の書の書冊 ×4、フォーチュンスペル ×2、ダブルヘッズスケルトン ×2 |

## 塑造

**塑造 1**：**ハワイアン・アーチェリー**は追加でMPが1増える。

**塑造 2**：**挨拶**の対象が【ステータス低下】【状態異常】【行動阻害】の場合、与える追加リアルダメージがそれぞれ65/95/160%にアップする。

**塑造 3**：**ハワイアン・アーチェリー**の与えるリアルダメージが350%にアップする。

**塑造 4**：**細かい観察**の対象の残りHPが50%以下の場合、与える追加リアルダメージが85/125/210%にアップする。

**塑造 5**：**ハワイアン・アーチェリー**の与えるリアルダメージが400%にアップする。

## 状態

- **行動阻害**：気絶、石化、悪夢、氷結、武装解除、沈黙、封印など、キャラクターの行動を阻害する効果。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Leilani | 莉拉妮 | 莉拉妮 | レイラニ | 레일라니 |
