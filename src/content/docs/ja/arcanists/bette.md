---
title: "ベティ"
description: "ベティは★3の岩本源の神秘学家で、リアルダメージを与え、味方1体にシールドを張ってスペルのランクを上げる。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "毎回オーディションのシールドは対象の味方1体だけにかかり、耐久値は攻撃力の 100% で、塑造5で 250% に上がる。"
lastVerified: 2026-11-22
aliases:
  - "Bette"
  - "貝蒂"
  - "贝蒂"
  - "베티"
art:
  - title: "Reverse: 1999 Wiki (Fandom)、File:Bette.png"
    url: https://reverse1999.fandom.com/wiki/File:Bette.png
  - title: "画像ファイル、2023-11-11 アップロード"
    url: https://static.wikia.nocookie.net/reverse1999/images/0/0d/Bette.png/revision/latest?cb=20231111164507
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
  - title: "Reverse: 1999 Wiki (Fandom)、Bette、版 88263"
    url: https://reverse1999.fandom.com/wiki/Bette?oldid=88263
---

![ベティの全身立ち絵](/art/characters/bette.webp)

| 項目 | 内容 |
| --- | --- |
| レア度 | ★3 |
| 本源 | 岩 |
| ダメージタイプ | リアル |
| タグ | シールド、サポート |
| 誕生日 | 6月22日 |
| 共鳴の変調 | [Z字型グループ](/ja/systems/resonance/)：通暁、誠実、慈悲、泰然自若、均衡調和 |
| ゲーム内のおすすめ心相 | [舞台裏の注釈](/ja/psychubes/off-the-scene/)、[苦しい旅の途中](/ja/psychubes/take-the-hard-journey/)、[いざ出航](/ja/psychubes/lets-set-sail/) |
| 中国本土版の実装 | 2023-05-31 |
| グローバル版の実装 | 2023-10-26 |
| コスチューム | [コマ割りの人生](/ja/garments/events/) |
| プロフィール | [表紙、単品、文化、コスチューム、ボイス](/ja/arcanists/bette/profile/) |

## ステータス

| 洞察 | レベル | HP | 攻撃力 | リアル防御力 | メンタル防御力 | クリティカルテクニック |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,244 | 211 | 130 | 99 | 185 |
| 0 | 30 | 1,889 | 320 | 198 | 150 | 185 |
| 1 | 40 | 3,166 | 536 | 331 | 252 | 209 |
| 2 | 50 | 4,720 | 799 | 494 | 376 | 233 |

洞察のたびにレベル1の値の13.4%（切り捨て）が加わり、表の値はそれを含む。心相と共鳴はこの基礎値に上乗せされる。

## スペル

### 名シーン

**ランク1**：単体攻撃。160%のリアルダメージを与える。またこの攻撃時の貫通率が30%アップする。

**ランク2**：単体攻撃。240%のリアルダメージを与える。またこの攻撃時の貫通率が30%アップする。

**ランク3**：単体攻撃。400%のリアルダメージを与える。またこの攻撃時の貫通率が30%アップする。

### 大役

**ランク1**：単体バフ。2ターンの間、対象のリアル防御力とメンタル防御力が25%アップし、被ダメージが25%ダウンする。

**ランク2**：単体バフ。2ターンの間、対象のリアル防御力とメンタル防御力が30%アップし、被ダメージが30%ダウンする。

**ランク3**：単体バフ。3ターンの間、対象のリアル防御力とメンタル防御力が35%アップし、被ダメージが35%ダウンする。

## アルティメット：毎回オーディション

単体バフ。2ターンの間、対象に発動者の攻撃力×100%分の【シールド】を付与し、さらに【スペル強化Ⅱ】状態を付与する。

## 伝承

**洞察 1・励まされる物語**：アルティメットの発動後、最もMPの少ない味方のMPが1増える。

**洞察 2・励まされる物語Ⅱ**：バトル開始時、被ダメージが8%ダウンする。

| 洞察 | 最大レベル | 素材 |
| --- | --- | --- |
| 1 | 40 | 咬噛銭貨 5,000、岩の書の切れ端 ×2、マグネシウムの結晶 ×2 |
| 2 | 50 | 咬噛銭貨 20,000、岩の書の書冊 ×4、謎の骨 ×2、バイトボックス ×2 |

## 塑造

**塑造 1**：**毎回オーディション**が対象に付与する【シールド】の効果は発動者の攻撃力×130%分にアップする。

**塑造 2**：**名シーン**による貫通率の上昇効果が40%になる。

**塑造 3**：**毎回オーディション**が対象に付与する【シールド】の効果は発動者の攻撃力×160%分にアップする。

**塑造 4**：**毎回オーディション**が対象に付与する【シールド】の効果は発動者の攻撃力×200%分にアップする。

**塑造 5**：**毎回オーディション**が対象に付与する【シールド】の効果は発動者の攻撃力×250%分にアップする。

## 状態

- **シールド**：効果が持続している間、一定ダメージを防ぐ。
- **スペル強化Ⅱ**：ターン開始時、ランダムでスペル2枚のランク+1。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Bette | 贝蒂 | 貝蒂 | ベティ | 베티 |
