---
title: "ミス・モアッサン"
description: "ミス・モアッサンは★4の岩本源の神秘学家で、リアルダメージを与え、味方全体にシールドを張り、敵を氷結させる。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "アルティメットで付与した氷結は、氷結中の敵がメンタルダメージの攻撃を受けると即座に解除される。"
lastVerified: 2026-11-22
aliases:
  - "Ms. Moissan"
  - "莫桑女士"
  - "무아상"
art:
  - title: "Reverse: 1999 Wiki (Fandom)、File:Ms. Moissan.png"
    url: https://reverse1999.fandom.com/wiki/File:Ms._Moissan.png
  - title: "画像ファイル、2023-11-17 アップロード"
    url: https://static.wikia.nocookie.net/reverse1999/images/8/82/Ms._Moissan.png/revision/latest?cb=20231117125001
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
  - title: "Reverse: 1999 Wiki (Fandom)、Ms. Moissan、版 88297"
    url: https://reverse1999.fandom.com/wiki/Ms._Moissan?oldid=88297
---

![ミス・モアッサンの全身立ち絵](/art/characters/ms-moissan.webp)

| 項目 | 内容 |
| --- | --- |
| レア度 | ★4 |
| 本源 | 岩 |
| ダメージタイプ | リアル |
| タグ | シールド、行動阻害 |
| 誕生日 | 11月25日 |
| 共鳴の変調 | [Z字型グループ](/ja/systems/resonance/)：通暁、誠実、慈悲、泰然自若、均衡調和 |
| ゲーム内のおすすめ心相 | [長い夜話](/ja/psychubes/long-night-talk/)、[苦しい旅の途中](/ja/psychubes/take-the-hard-journey/)、[いざ出航](/ja/psychubes/lets-set-sail/) |
| 中国本土版の実装 | 2023-05-31 |
| グローバル版の実装 | 2023-10-26 |
| コスチューム | [教会の外](/ja/garments/events/) |
| プロフィール | [表紙、単品、文化、コスチューム、ボイス](/ja/arcanists/ms-moissan/profile/) |

## ステータス

| 洞察 | レベル | HP | 攻撃力 | リアル防御力 | メンタル防御力 | クリティカルテクニック |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,316 | 231 | 110 | 121 | 125 |
| 0 | 30 | 1,998 | 351 | 167 | 184 | 125 |
| 1 | 40 | 3,349 | 588 | 280 | 308 | 141 |
| 2 | 50 | 4,994 | 876 | 416 | 459 | 157 |

洞察のたびにレベル1の値の13.4%（切り捨て）が加わり、表の値はそれを含む。心相と共鳴はこの基礎値に上乗せされる。

## スペル

### 陶芸家

**ランク1**：単体攻撃。200%のリアルダメージを与える。

**ランク2**：単体攻撃。250%のリアルダメージを与え、さらに対象の全ての【カウンター】状態を解除する。

**ランク3**：単体攻撃。450%のリアルダメージを与え、さらに対象の全ての【カウンター】状態を解除する。

### 育成者

**ランク1**：範囲バフ。2ターンの間、味方全員に発動者の攻撃力×80%分の【シールド】を付与する。

**ランク2**：範囲バフ。2ターンの間、味方全員に発動者の攻撃力×120%分の【シールド】を付与する。

**ランク3**：範囲バフ。2ターンの間、味方全員に発動者の攻撃力×200%分の【シールド】を付与する。

## アルティメット：ユニークな工具たち

単体攻撃。400%のリアルダメージを与える。命中時、対象に1ターンの【氷結】を付与する。

## 伝承

**洞察 1・責任の所在**：行動終了後、攻撃力×40%分のHPを回復する。

**洞察 2・責任の所在Ⅱ**：バトル開始時、貫通率が10%アップする。

| 洞察 | 最大レベル | 素材 |
| --- | --- | --- |
| 1 | 40 | 咬噛銭貨 8,000、岩の書の切れ端 ×4、砕けた骨 ×2、リキッドテラー ×2 |
| 2 | 50 | 咬噛銭貨 25,000、岩の書の書冊 ×8、粗末なシルバーインゴット ×5、塩漬けマンドレイク ×2 |

## 塑造

**塑造 1**：**ユニークな工具たち**の与えるリアルダメージが450%にアップする。

**塑造 2**：**陶芸家**スペルランク1/2/3の時、与えるリアルダメージがそれぞれ220/280/500%にアップする。

**塑造 3**：**ユニークな工具たち**の与えるリアルダメージが500%にアップする。

**塑造 4**：**育成者**スペルランク1/2/3の時、味方に付与する【シールド】効果はそれぞれ発動者の攻撃力×90/135/225%分にアップする。

**塑造 5**：**ユニークな工具たち**の与えるリアルダメージが550%にアップする。

## 状態

- **カウンター**：持続的なカウンター状態。攻撃を受けると効果が発動する。
- **シールド**：効果が持続している間、一定ダメージを防ぐ。
- **氷結**：行動不能。メンタルダメージを受けると解除される。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Ms. Moissan | 莫桑女士 | 莫桑女士 | ミス・モアッサン | 무아상 |
