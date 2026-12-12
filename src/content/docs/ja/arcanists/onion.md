---
title: "オニオン"
description: "オニオンは★3の岩本源の神秘学家で、リアルダメージを与え、アルティメットの後に敵の攻撃を引きつける。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "ただのショーにすぎないの追加ダメージは残りHPが 50% 未満の対象にのみ入る。塑造4でこの基準が 60% に上がる。"
lastVerified: 2026-11-22
aliases:
  - "ONiON"
  - "洋蔥頭"
  - "洋葱头"
  - "어니언"
art:
  - title: "Reverse: 1999 Wiki (Fandom)、File:ONiON.png"
    url: https://reverse1999.fandom.com/wiki/File:ONiON.png
  - title: "画像ファイル、2023-11-05 アップロード"
    url: https://static.wikia.nocookie.net/reverse1999/images/a/a7/ONiON.png/revision/latest?cb=20231105090019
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
  - title: "Reverse: 1999 Wiki (Fandom)、ONiON、版 88264"
    url: https://reverse1999.fandom.com/wiki/ONiON?oldid=88264
---

![オニオンの全身立ち絵](/art/characters/onion.webp)

| 項目 | 内容 |
| --- | --- |
| レア度 | ★3 |
| 本源 | 岩 |
| ダメージタイプ | リアル |
| タグ | アタッカー |
| 誕生日 | 2月5日 |
| 共鳴の変調 | [十字型グループ](/ja/systems/resonance/)：通暁、誠実、奇想天外、希望、無我夢中 |
| ゲーム内のおすすめ心相 | [長い夜話](/ja/psychubes/long-night-talk/)、[苦しい旅の途中](/ja/psychubes/take-the-hard-journey/)、[いざ出航](/ja/psychubes/lets-set-sail/) |
| 中国本土版の実装 | 2023-05-31 |
| グローバル版の実装 | 2023-10-26 |
| コスチューム | [スポーツ速報](/ja/garments/events/) |
| プロフィール | [表紙、単品、文化、コスチューム、ボイス](/ja/arcanists/onion/profile/) |

## ステータス

| 洞察 | レベル | HP | 攻撃力 | リアル防御力 | メンタル防御力 | クリティカルテクニック |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,219 | 236 | 99 | 83 | 213 |
| 0 | 30 | 1,850 | 358 | 150 | 127 | 213 |
| 1 | 40 | 3,101 | 600 | 252 | 212 | 241 |
| 2 | 50 | 4,625 | 894 | 376 | 316 | 269 |

洞察のたびにレベル1の値の13.4%（切り捨て）が加わり、表の値はそれを含む。心相と共鳴はこの基礎値に上乗せされる。

## スペル

### フィクションではない

**ランク1**：単体攻撃。180%のリアルダメージを与える。対象が【ステータス低下】【状態異常】【行動阻害】の場合、追加で40%のリアルダメージを与える。

**ランク2**：単体攻撃。270%のリアルダメージを与える。対象が【ステータス低下】【状態異常】【行動阻害】の場合、追加で60%のリアルダメージを与える。

**ランク3**：単体攻撃。450%のリアルダメージを与える。対象が【ステータス低下】【状態異常】【行動阻害】の場合、追加で100%のリアルダメージを与える。

### ただのショーにすぎない

**ランク1**：単体攻撃。160%のリアルダメージを与える。対象の残りHPが50%以下の場合、追加で60%のリアルダメージを与える。

**ランク2**：単体攻撃。240%のリアルダメージを与える。対象の残りHPが50%以下の場合、追加で90%のリアルダメージを与える。

**ランク3**：単体攻撃。400%のリアルダメージを与える。対象の残りHPが50%以下の場合、追加で150%のリアルダメージを与える。

## アルティメット：怪現象が時々起こる

範囲攻撃。敵全員に250%のリアルダメージを与え、さらに味方全員に【強固】を2スタック付与する。

## 伝承

**洞察 1・正気の者**：アルティメットの発動後、1ターンの間、【挑発】状態になり、被ダメージが30%ダウンする。

**洞察 2・正気の者Ⅱ**：バトル開始時、再生率が10%アップする。

| 洞察 | 最大レベル | 素材 |
| --- | --- | --- |
| 1 | 40 | 咬噛銭貨 5,000、岩の書の切れ端 ×2、マグネシウムの結晶 ×2 |
| 2 | 50 | 咬噛銭貨 20,000、岩の書の書冊 ×4、謎の骨 ×2、バイトボックス ×2 |

## 塑造

**塑造 1**：**怪現象が時々起こる**の与えるリアルダメージが300%にアップする。

**塑造 2**：**フィクションではない**スペルランク1/2/3の時、対象が【ステータス低下】【状態異常】【行動阻害】の場合、追加で与えるリアルダメージがそれぞれ65/95/160%にアップする。

**塑造 3**：**怪現象が時々起こる**の与えるリアルダメージが350%にアップする。

**塑造 4**：**ただのショーにすぎない**の追加リアルダメージの発動条件が対象のHP60%以下に変わる。

**塑造 5**：**怪現象が時々起こる**の与えるリアルダメージが400%にアップする。

## 状態

- **行動阻害**：気絶、石化、悪夢、氷結、武装解除、沈黙、封印など、キャラクターの行動を阻害する効果。
- **強固**：攻撃を受けた時、ダメージ軽減+25%。（発動すると1スタック減少）
- **挑発**：敵の注意を引きつける。一部の攻撃を受けた際に、優先的に攻撃の対象に選ばれる。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| ONiON | 洋葱头 | 洋蔥頭 | オニオン | 어니언 |
