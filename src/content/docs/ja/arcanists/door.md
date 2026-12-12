---
title: "ドア"
description: "ドアは★2の知本源の神秘学家で、リアルダメージを与え、自身のHPを犠牲に味方へシールドとモキシーを配る。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "ドアのアルティメットは自身のHPをすべて消費する。ドアはバトルから離脱し、他の味方がモキシー +2、シールド、鼓舞を得る。"
lastVerified: 2026-11-22
aliases:
  - "Door"
  - "門"
  - "门"
  - "문"
art:
  - title: "Reverse: 1999 Wiki (Fandom)、File:Door.png"
    url: https://reverse1999.fandom.com/wiki/File:Door.png
  - title: "画像ファイル、2023-11-11 アップロード"
    url: https://static.wikia.nocookie.net/reverse1999/images/3/36/Door.png/revision/latest?cb=20231111135218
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
  - title: "Reverse: 1999 Wiki (Fandom)、Door、版 88257"
    url: https://reverse1999.fandom.com/wiki/Door?oldid=88257
---

![ドアの全身立ち絵](/art/characters/door.webp)

| 項目 | 内容 |
| --- | --- |
| レア度 | ★2 |
| 本源 | 知 |
| ダメージタイプ | リアル |
| タグ | アタッカー、サポート |
| 誕生日 | 8月2日 |
| 共鳴の変調 | [Z字型グループ](/ja/systems/resonance/)：通暁、誠実、慈悲、泰然自若、均衡調和 |
| ゲーム内のおすすめ心相 | [長い夜話](/ja/psychubes/long-night-talk/)、[苦しい旅の途中](/ja/psychubes/take-the-hard-journey/)、[いざ出航](/ja/psychubes/lets-set-sail/) |
| 中国本土版の実装 | 2023-05-31 |
| グローバル版の実装 | 2023-10-26 |
| コスチューム | [自我之鉴](/ja/garments/events/) |
| プロフィール | [表紙、単品、文化、コスチューム、ボイス](/ja/arcanists/door/profile/) |

## ステータス

| 洞察 | レベル | HP | 攻撃力 | リアル防御力 | メンタル防御力 | クリティカルテクニック |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,270 | 211 | 110 | 110 | 178 |
| 0 | 30 | 1,927 | 320 | 166 | 166 | 178 |
| 1 | 40 | 3,231 | 536 | 278 | 278 | 201 |
| 2 | 50 | 4,818 | 799 | 414 | 414 | 224 |

洞察のたびにレベル1の値の13.4%（切り捨て）が加わり、表の値はそれを含む。心相と共鳴はこの基礎値に上乗せされる。

## スペル

### 深遠たる渦

**ランク1**：単体攻撃。200%のリアルダメージを与える。

**ランク2**：単体攻撃。300%のリアルダメージを与える。

**ランク3**：単体攻撃。500%のリアルダメージを与える。

### 集光レンズ

**ランク1**：範囲攻撃。敵2体に150%のリアルダメージを与える。

**ランク2**：範囲攻撃。敵2体に225%のリアルダメージを与える。

**ランク3**：範囲攻撃。敵2体に375%のリアルダメージを与える。

## アルティメット：巷間の宇宙へ

範囲バフ。全てのHPを失い、味方のMPを2増やす。さらに自身の攻撃力×100%分のシールドを付与し、2ターンの【鼓舞】状態を付与する。

## 伝承

**洞察 1・謙遜な品格**：離脱時、味方のMPが1増える。

**洞察 2・謙遜な品格Ⅱ**：バトル開始時、被ダメージが8%ダウンする。

| 洞察 | 最大レベル | 素材 |
| --- | --- | --- |
| 1 | 40 | 咬噛銭貨 5,000、岩の書の切れ端 ×1、星の書の切れ端 ×1、ガタガタトゥース ×2 |
| 2 | 50 | 咬噛銭貨 20,000、岩の書の書冊 ×2、星の書の書冊 ×2、精製マグネシウム ×1、予言の鳥 ×1 |

## 塑造

**塑造 1**：**巷間の宇宙へ**が付与する【シールド】の効果は発動者の攻撃力×150%分にアップする。

**塑造 2**：**深遠たる渦**スペルランク1/2/3の時、与えるリアルダメージがそれぞれ220/330/550%にアップする。

**塑造 3**：**巷間の宇宙へ**が付与する【シールド】の効果は発動者の攻撃力×200%分にアップする。

**塑造 4**：**集光レンズ**スペルランク1/2/3の時、与えるリアルダメージがそれぞれ165/245/400%にアップする。

**塑造 5**：**巷間の宇宙へ**が付与する【シールド】の効果は発動者の攻撃力×250%分にアップする。

## 状態

- **鼓舞**：ターン開始時、MP+1。
- **シールド**：効果が持続している間、一定ダメージを防ぐ。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Door | 门 | 門 | ドア | 문 |

## 版による違い

- 巷間の宇宙へ：中国本土版ではシールド量がドアの攻撃力の 100% で、ドア以外の味方全員に付与される。グローバル版では各対象の攻撃力の 100% で、味方全員に付与される。塑造の各レベルはどちらの版でもドアの攻撃力を基準にする。
