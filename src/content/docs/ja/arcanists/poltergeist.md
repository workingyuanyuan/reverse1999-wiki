---
title: "ポルターガイスト"
description: "ポルターガイストは★4の霊本源の神秘学家で、メンタルダメージを与え、敵のメンタル防御力を下げて攻撃を引き受ける。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "覆い隠すが回避できるのはアルティメット以外の攻撃によるリアルダメージだけで、メンタルダメージとアルティメットは当たる。"
lastVerified: 2026-11-22
aliases:
  - "Poltergeist"
  - "吵鬧鬼"
  - "吵闹鬼"
  - "폴터가이스트"
art:
  - title: "Reverse: 1999 Wiki (Fandom)、File:Poltergeist.png"
    url: https://reverse1999.fandom.com/wiki/File:Poltergeist.png
  - title: "画像ファイル、2023-11-18 アップロード"
    url: https://static.wikia.nocookie.net/reverse1999/images/b/bb/Poltergeist.png/revision/latest?cb=20231118191200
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
  - title: "Reverse: 1999 Wiki (Fandom)、Poltergeist、版 88300"
    url: https://reverse1999.fandom.com/wiki/Poltergeist?oldid=88300
---

![ポルターガイストの全身立ち絵](/art/characters/poltergeist.webp)

| 項目 | 内容 |
| --- | --- |
| レア度 | ★4 |
| 本源 | 霊 |
| ダメージタイプ | メンタル |
| タグ | サポート |
| 誕生日 | 7月12日 |
| 共鳴の変調 | [U字型グループ](/ja/systems/resonance/)：亢奮、満足、沈静、節制、泰然自若 |
| ゲーム内のおすすめ心相 | [長い夜話](/ja/psychubes/long-night-talk/)、[苦しい旅の途中](/ja/psychubes/take-the-hard-journey/)、[いざ出航](/ja/psychubes/lets-set-sail/) |
| 中国本土版の実装 | 2023-05-31 |
| グローバル版の実装 | 2023-10-26 |
| コスチューム | [もうひとつの夏](/ja/garments/events/) |
| プロフィール | [表紙、単品、文化、コスチューム、ボイス](/ja/arcanists/poltergeist/profile/) |

## ステータス

| 洞察 | レベル | HP | 攻撃力 | リアル防御力 | メンタル防御力 | クリティカルテクニック |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,197 | 245 | 143 | 110 | 175 |
| 0 | 30 | 1,816 | 371 | 217 | 167 | 175 |
| 1 | 40 | 3,045 | 622 | 364 | 280 | 198 |
| 2 | 50 | 4,540 | 926 | 543 | 416 | 221 |

洞察のたびにレベル1の値の13.4%（切り捨て）が加わり、表の値はそれを含む。心相と共鳴はこの基礎値に上乗せされる。

## スペル

### 悪ふざけ

**ランク1**：単体攻撃。160%のメンタルダメージを与える。またこの攻撃時の貫通率が30%アップする。

**ランク2**：単体攻撃。240%のメンタルダメージを与える。またこの攻撃時の貫通率が30%アップする。

**ランク3**：単体攻撃。400%のメンタルダメージを与える。またこの攻撃時の貫通率が30%アップする。

### 耳打ち

**ランク1**：単体攻撃。200%のメンタルダメージを与える。

**ランク2**：単体攻撃。200%のメンタルダメージを与える。命中すると、2ターンの間、対象のメンタル防御力を25%ダウンさせる。

**ランク3**：単体攻撃。350%のメンタルダメージを与える。命中すると、3ターンの間、対象のメンタル防御力を35%ダウンさせる。

## アルティメット：太陽の光は優しくない

自己カウンター。3ターンの間、【挑発】状態になり、被ダメージが20%ダウンし、再生率が20%アップする。さらに1ターンの【隠匿】状態になる。

## 伝承

**洞察 1・いい子**：バトル開始時、2ターンの【隠匿】状態になる。（最大1回まで発動）

**洞察 2・いい子Ⅱ**：バトル開始時、再生率が10%アップする。

| 洞察 | 最大レベル | 素材 |
| --- | --- | --- |
| 1 | 40 | 咬噛銭貨 8,000、木の書の切れ端 ×2、獣の書の切れ端 ×2、スイープスペル ×4、謎の骨 ×2 |
| 2 | 50 | 咬噛銭貨 25,000、木の書の書冊 ×4、獣の書の書冊 ×4、リキッドテラー ×3、ハロウドシルバーインゴット ×2 |

## 塑造

**塑造 1**：**太陽の光は優しくない**発動後、再生率の上昇効果が35%になる。

**塑造 2**：**悪ふざけ**による貫通率の上昇効果が40%になる。

**塑造 3**：**太陽の光は優しくない**発動後、被ダメージの減少効果が30%になる。

**塑造 4**：**耳打ち**スペルランク1/2/3の時、与えるメンタルダメージがそれぞれ220/230/400%にアップする。

**塑造 5**：**太陽の光は優しくない**発動後、再生率の上昇効果が50%になる。

## 状態

- **挑発**：敵の注意を引きつける。一部の攻撃を受けた際に、優先的に攻撃の対象に選ばれる。
- **隠匿**：アルティメット以外のリアルダメージを回避する。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Poltergeist | 吵闹鬼 | 吵鬧鬼 | ポルターガイスト | 폴터가이스트 |
