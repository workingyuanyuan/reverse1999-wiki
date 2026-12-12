---
title: "エリック"
description: "エリックは★4の星本源の神秘学家で、リアルダメージを与え、アルティメットで敵1体のバフを解除する。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "重い戦斧が対象のクリティカル耐性率とクリティカル防御力を下げるのはランク2以降で、持続も1ターンに限られる。"
lastVerified: 2026-11-22
aliases:
  - "Erick"
  - "埃里克"
  - "에릭"
art:
  - title: "Reverse: 1999 Wiki (Fandom)、File:Erick.png"
    url: https://reverse1999.fandom.com/wiki/File:Erick.png
  - title: "画像ファイル、2023-05-21 アップロード"
    url: https://static.wikia.nocookie.net/reverse1999/images/b/b6/Erick.png/revision/latest?cb=20230521233555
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
  - title: "Reverse: 1999 Wiki (Fandom)、Erick、版 88302"
    url: https://reverse1999.fandom.com/wiki/Erick?oldid=88302
---

![エリックの全身立ち絵](/art/characters/erick.webp)

| 項目 | 内容 |
| --- | --- |
| レア度 | ★4 |
| 本源 | 星 |
| ダメージタイプ | リアル |
| タグ | アタッカー、バフ解除 |
| 誕生日 | 5月14日 |
| 共鳴の変調 | [Z字型グループ](/ja/systems/resonance/)：通暁、誠実、慈悲、泰然自若、均衡調和 |
| ゲーム内のおすすめ心相 | [長い夜話](/ja/psychubes/long-night-talk/)、[苦しい旅の途中](/ja/psychubes/take-the-hard-journey/)、[いざ出航](/ja/psychubes/lets-set-sail/) |
| 中国本土版の実装 | 2023-05-31 |
| グローバル版の実装 | 2023-10-26 |
| コスチューム | [オースとボーナス](/ja/garments/events/) |
| プロフィール | [表紙、単品、文化、コスチューム、ボイス](/ja/arcanists/erick/profile/) |

## ステータス

| 洞察 | レベル | HP | 攻撃力 | リアル防御力 | メンタル防御力 | クリティカルテクニック |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,263 | 242 | 116 | 99 | 200 |
| 0 | 30 | 1,917 | 368 | 176 | 150 | 200 |
| 1 | 40 | 3,214 | 616 | 294 | 252 | 226 |
| 2 | 50 | 4,793 | 919 | 438 | 376 | 252 |

洞察のたびにレベル1の値の13.4%（切り捨て）が加わり、表の値はそれを含む。心相と共鳴はこの基礎値に上乗せされる。

## スペル

### 重い戦斧

**ランク1**：単体攻撃。200%のリアルダメージを与える。

**ランク2**：単体攻撃。200%のリアルダメージを与える。命中すると、1ターンの間、対象のクリティカル耐性率とクリティカル防御力を25%ダウンさせる。

**ランク3**：単体攻撃。300%のリアルダメージを与える。命中すると、1ターンの間、対象のクリティカル耐性率とクリティカル防御力を30%ダウンさせる。

### 木製ドラゴンシップ

**ランク1**：範囲攻撃。敵2体に120%のリアルダメージを与える。またこの攻撃時の貫通率が30%アップする。

**ランク2**：範囲攻撃。敵2体に180%のリアルダメージを与える。またこの攻撃時の貫通率が30%アップする。

**ランク3**：範囲攻撃。敵2体に300%のリアルダメージを与える。またこの攻撃時の貫通率が30%アップする。

## アルティメット：栄光のヴァイキング戦士

単体攻撃。対象の【ステータス上昇】【状態強化】【カウンター】状態を解除し、450%のリアルダメージを与える。さらに対象に1ターンの【武装解除】状態を付与する。

## 伝承

**洞察 1・凱旋の童謡**：敵が離脱すると、2ターンの間、味方全員の与ダメージが10%アップする。

**洞察 2・凱旋の童謡Ⅱ**：バトル開始時、与ダメージが8%アップする。

| 洞察 | 最大レベル | 素材 |
| --- | --- | --- |
| 1 | 40 | 咬噛銭貨 8,000、星の書の切れ端 ×4、ガタガタトゥース ×4、粗末なシルバーインゴット ×2 |
| 2 | 50 | 咬噛銭貨 25,000、星の書の書冊 ×8、精製マグネシウム ×4、予言の鳥 ×2 |

## 塑造

**塑造 1**：**栄光のヴァイキング戦士**の与えるリアルダメージが500%にアップする。

**塑造 2**：**重い戦斧**スペルランク1/2/3の時、与えるリアルダメージがそれぞれ220/230/350%にアップする。

**塑造 3**：**栄光のヴァイキング戦士**の与えるリアルダメージが550%にアップする。

**塑造 4**：**木製ドラゴンシップ**による貫通率の上昇効果が40%になる。

**塑造 5**：**栄光のヴァイキング戦士**の与えるリアルダメージが600%にアップする。

## 状態

- **カウンター**：持続的なカウンター状態。攻撃を受けると効果が発動する。
- **武装解除**：アタック系スペルが使用できない。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Erick | 埃里克 | 埃里克 | エリック | 에릭 |
