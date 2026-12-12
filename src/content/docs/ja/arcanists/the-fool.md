---
title: "ジェスター"
description: "ジェスターは★3の星本源の神秘学家で、メンタルダメージを与え、敵のモキシーを減らし、腐蝕で反撃する。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "腐蝕は毎ターン敵の残りHPの一定割合を与えるが、ジェスター自身の最大HPの同じ割合を超えることはない。"
lastVerified: 2026-11-22
aliases:
  - "The Fool"
  - "弄臣"
  - "광대"
art:
  - title: "Reverse: 1999 Wiki (Fandom)、File:The Fool.png"
    url: https://reverse1999.fandom.com/wiki/File:The_Fool.png
  - title: "画像ファイル、2023-10-22 アップロード"
    url: https://static.wikia.nocookie.net/reverse1999/images/8/81/The_Fool.png/revision/latest?cb=20231022003331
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
  - title: "Reverse: 1999 Wiki (Fandom)、The Fool、版 88261"
    url: https://reverse1999.fandom.com/wiki/The_Fool?oldid=88261
---

![ジェスターの全身立ち絵](/art/characters/the-fool.webp)

| 項目 | 内容 |
| --- | --- |
| レア度 | ★3 |
| 本源 | 星 |
| ダメージタイプ | メンタル |
| タグ | アタッカー |
| 誕生日 | 9月4日 |
| 共鳴の変調 | [U字型グループ](/ja/systems/resonance/)：亢奮、満足、沈静、節制、泰然自若 |
| ゲーム内のおすすめ心相 | [美しい新世界](/ja/psychubes/brave-new-world/)、[ホップスコッチ](/ja/psychubes/hopscotch/)、[二度目の人生](/ja/psychubes/her-second-life/) |
| 中国本土版の実装 | 2023-05-31 |
| グローバル版の実装 | 2023-10-26 |
| コスチューム | [影絵の操り手](/ja/garments/events/) |
| プロフィール | [表紙、単品、文化、コスチューム、ボイス](/ja/arcanists/the-fool/profile/) |

## ステータス

| 洞察 | レベル | HP | 攻撃力 | リアル防御力 | メンタル防御力 | クリティカルテクニック |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,460 | 198 | 112 | 125 | 151 |
| 0 | 30 | 2,216 | 301 | 169 | 190 | 151 |
| 1 | 40 | 3,715 | 503 | 284 | 318 | 171 |
| 2 | 50 | 5,540 | 750 | 424 | 474 | 191 |

洞察のたびにレベル1の値の13.4%（切り捨て）が加わり、表の値はそれを含む。心相と共鳴はこの基礎値に上乗せされる。

## スペル

### 智者

**ランク1**：単体攻撃。200%のメンタルダメージを与える。

**ランク2**：単体攻撃。250%のメンタルダメージを与える。命中時、対象のMP-1。

**ランク3**：単体攻撃。400%のメンタルダメージを与える。命中時、対象のMP-2。

### 愚者

**ランク1**：自己カウンター。1ターンの間、【挑発】状態になり、攻撃を受けると、その攻撃者に2ターンの【腐蝕】状態を付与する。腐蝕状態中は毎ターンの終了時に残りHP15%分（発動者の最大HP×15%を超えない）のジェネシスダメージを受ける。

**ランク2**：自己カウンター。1ターンの間、【挑発】状態になり、攻撃を受けると、その攻撃者に2ターンの【腐蝕】状態を付与する。腐蝕状態中は毎ターンの終了時に残りHP25%分（発動者の最大HP×25%を超えない）のジェネシスダメージを受ける。

**ランク3**：自己カウンター。1ターンの間、【挑発】状態になり、攻撃を受けると、その攻撃者に2ターンの【腐蝕】状態を付与する。腐蝕状態中は毎ターンの終了時に残りHP35%分（発動者の最大HP×35%を超えない）のジェネシスダメージを受ける。

## アルティメット：即興パフォーマンス

範囲攻撃。敵全員に250%のメンタルダメージを与える。命中時、対象が【腐蝕】状態の場合、その効果をさらに1ターン延長する。

## 伝承

**洞察 1・カーテンコールの前**：バトル開始時、2ターンの【劇中の愚者】状態になる。（最大1回まで発動）

**洞察 2・カーテンコールの前Ⅱ**：バトル開始時、リアル防御力とメンタル防御力が10%アップする。

| 洞察 | 最大レベル | 素材 |
| --- | --- | --- |
| 1 | 40 | 咬噛銭貨 5,000、星の書の切れ端 ×2、砕けた骨 ×2 |
| 2 | 50 | 咬噛銭貨 20,000、星の書の書冊 ×4、粗末なシルバーインゴット ×2、塩漬けマンドレイク ×2 |

## 塑造

**塑造 1**：**即興パフォーマンス**の与えるメンタルダメージが280%にアップする。

**塑造 2**：**智者**スペルランク1/2/3の時、与えるメンタルダメージがそれぞれ220/280/450%にアップする。

**塑造 3**：**愚者**スペルランク1/2の時、【腐蝕】で与えるジェネシスダメージが残りHPの20/30%にアップする。

**塑造 4**：**即興パフォーマンス**の与えるメンタルダメージが310%にアップする。

**塑造 5**：**即興パフォーマンス**の与えるメンタルダメージが350%にアップする。

## 状態

- **挑発**：敵の注意を引きつける。一部の攻撃を受けた際に、優先的に攻撃の対象に選ばれる。
- **腐蝕**：ターン終了時、所有者の残りHPに基づいたジェネシスダメージを受ける。
- **劇中の愚者**：ダメージ軽減とクリティカル耐性率+25%。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| The Fool | 弄臣 | 弄臣 | ジェスター | 광대 |
