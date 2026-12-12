---
title: "ギベオンズアイ"
description: "ギベオンズアイは★3の星本源の神秘学家で、リアルダメージを与え、敵を挑発し、武装解除と沈黙を付与する。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "捕獲されし者の追加ダメージは対象のHPが 50% より高いときにのみ発動し、塑造2で 40%、塑造4で 30% に下がる。"
lastVerified: 2026-11-22
aliases:
  - "aliEn T"
  - "星之眼"
  - "에일리언 T"
art:
  - title: "Reverse: 1999 Wiki (Fandom)、File:aliEn T.png"
    url: https://reverse1999.fandom.com/wiki/File:aliEn_T.png
  - title: "画像ファイル、2023-11-11 アップロード"
    url: https://static.wikia.nocookie.net/reverse1999/images/4/4f/AliEn_T.png/revision/latest?cb=20231111141405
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
  - title: "Reverse: 1999 Wiki (Fandom)、AliEn T、版 88267"
    url: https://reverse1999.fandom.com/wiki/AliEn_T?oldid=88267
---

![ギベオンズアイの全身立ち絵](/art/characters/alien-t.webp)

| 項目 | 内容 |
| --- | --- |
| レア度 | ★3 |
| 本源 | 星 |
| ダメージタイプ | リアル |
| タグ | アタッカー、行動阻害 |
| 誕生日 | 7月10日 |
| 共鳴の変調 | [U字型グループ](/ja/systems/resonance/)：亢奮、満足、沈静、節制、泰然自若 |
| ゲーム内のおすすめ心相 | [長い夜話](/ja/psychubes/long-night-talk/)、[苦しい旅の途中](/ja/psychubes/take-the-hard-journey/)、[いざ出航](/ja/psychubes/lets-set-sail/) |
| 中国本土版の実装 | 2023-05-31 |
| グローバル版の実装 | 2023-10-26 |
| プロフィール | [表紙、単品、文化、コスチューム、ボイス](/ja/arcanists/alien-t/profile/) |

## ステータス

| 洞察 | レベル | HP | 攻撃力 | リアル防御力 | メンタル防御力 | クリティカルテクニック |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,562 | 190 | 125 | 94 | 174 |
| 0 | 30 | 2,370 | 288 | 190 | 143 | 174 |
| 1 | 40 | 3,974 | 482 | 318 | 238 | 197 |
| 2 | 50 | 5,926 | 719 | 474 | 355 | 220 |

洞察のたびにレベル1の値の13.4%（切り捨て）が加わり、表の値はそれを含む。心相と共鳴はこの基礎値に上乗せされる。

## スペル

### 捕獲されし者

**ランク1**：単体攻撃。160%のリアルダメージを与える。対象の残りHPが50%以上の場合、追加で60%のリアルダメージを与える。

**ランク2**：単体攻撃。240%のリアルダメージを与える。対象の残りHPが50%以上の場合、追加で90%のリアルダメージを与える。

**ランク3**：単体攻撃。400%のリアルダメージを与える。対象の残りHPが50%以上の場合、追加で150%のリアルダメージを与える。

### 悪意なき者

**ランク1**：自己カウンター。1ターンの間、【挑発】状態になり、被ダメージが40%ダウンする。

**ランク2**：自己カウンター。2ターンの間、【挑発】状態になり、被ダメージが40%ダウンする。

**ランク3**：自己カウンター。3ターンの間、【挑発】状態になり、被ダメージが60%ダウンする。

## アルティメット：近未来星間戦争・序

範囲攻撃。敵全員に200%のリアルダメージを与える。命中時、対象に1ターンの【武装解除】と【沈黙】状態を付与する。

## 伝承

**洞察 1・無視してください！**：バトル開始時、2ターンの間、【挑発】状態になり、ギベオンズアイのリアル防御力×300%分のシールドを獲得する。（最大1回まで発動）

**洞察 2・無視してください！Ⅱ**：バトル開始時、被ダメージが8%ダウンする。

| 洞察 | 最大レベル | 素材 |
| --- | --- | --- |
| 1 | 40 | 咬噛銭貨 5,000、星の書の切れ端 ×2、スイープスペル ×2 |
| 2 | 50 | 咬噛銭貨 20,000、星の書の書冊 ×4、リキッドテラー ×2、ハロウドシルバーインゴット ×2 |

## 塑造

**塑造 1**：**近未来星間戦争・序**の与えるリアルダメージが230%にアップする。

**塑造 2**：**捕獲されし者**の追加リアルダメージの発動条件が対象のHP40%以上に変わる。

**塑造 3**：**近未来星間戦争・序**の与えるリアルダメージが270%にアップする。

**塑造 4**：**捕獲されし者**の追加リアルダメージの発動条件が対象のHP30%以上に変わる。

**塑造 5**：**近未来星間戦争・序**の与えるリアルダメージが300%にアップする。

## 状態

- **挑発**：敵の注意を引きつける。一部の攻撃を受けた際に、優先的に攻撃の対象に選ばれる。
- **武装解除**：アタック系スペルが使用できない。
- **沈黙**：バフ・デバフ・ヒール・カウンター系スペルが使用できない。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| aliEn T | 星之眼 | 星之眼 | ギベオンズアイ | 에일리언 T |
