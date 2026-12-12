---
title: "スイートハート"
description: "スイートハートは★5の獣本源の神秘学家で、リアルダメージを与え、敵の防御力を下げ、アルティメットで気絶させる。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "そよ風の追加ダメージは、ステータス低下、状態異常、行動阻害のいずれかを受けた対象にだけ発動する。"
lastVerified: 2026-11-22
aliases:
  - "Sweetheart"
  - "瑪麗蓮"
  - "玛丽莲"
  - "마릴린"
art:
  - title: "Reverse: 1999 Wiki (Fandom)、File:Sweetheart.png"
    url: https://reverse1999.fandom.com/wiki/File:Sweetheart.png
  - title: "画像ファイル、2023-10-23 アップロード"
    url: https://static.wikia.nocookie.net/reverse1999/images/c/c2/Sweetheart.png/revision/latest?cb=20231023062517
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
  - title: "Reverse: 1999 Wiki (Fandom)、Sweetheart、版 85062"
    url: https://reverse1999.fandom.com/wiki/Sweetheart?oldid=85062
---

![スイートハートの全身立ち絵](/art/characters/sweetheart.webp)

| 項目 | 内容 |
| --- | --- |
| レア度 | ★5 |
| 本源 | 獣 |
| ダメージタイプ | リアル |
| タグ | アタッカー、行動阻害 |
| 誕生日 | 6月1日 |
| 共鳴の変調 | [十字型グループ](/ja/systems/resonance/)：通暁、誠実、奇想天外、希望、無我夢中 |
| ゲーム内のおすすめ心相 | [娯楽至上](/ja/psychubes/luxurious-leisure/)、[家族の導き手](/ja/psychubes/family-mentor/) |
| 中国本土版の実装 | 2023-05-31 |
| グローバル版の実装 | 2023-10-26 |
| コスチューム | [ヴィーナスの伝道者](/ja/garments/pass/) |
| プロフィール | [表紙、単品、文化、コスチューム、ボイス](/ja/arcanists/sweetheart/profile/) |

## ステータス

| 洞察 | レベル | HP | 攻撃力 | リアル防御力 | メンタル防御力 | クリティカルテクニック |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,312 | 241 | 115 | 92 | 356 |
| 0 | 30 | 1,992 | 367 | 175 | 140 | 356 |
| 1 | 40 | 3,339 | 614 | 292 | 234 | 403 |
| 2 | 50 | 4,979 | 916 | 436 | 348 | 450 |
| 3 | 60 | 5,857 | 1,077 | 512 | 410 | 497 |

洞察のたびにレベル1の値の13.4%（切り捨て）が加わり、表の値はそれを含む。心相と共鳴はこの基礎値に上乗せされる。

## スペル

### 不発弾

**ランク1**：単体攻撃。200%のリアルダメージを与える。

**ランク2**：単体攻撃。300%のリアルダメージを与える。

**ランク3**：単体攻撃。500%のリアルダメージを与える。

### そよ風

**ランク1**：範囲攻撃。敵2体に135%のリアルダメージを与える。対象が【ステータス低下】【状態異常】【行動阻害】の場合、追加で30%のリアルダメージを与える。

**ランク2**：範囲攻撃。敵2体に200%のリアルダメージを与える。対象が【ステータス低下】【状態異常】【行動阻害】の場合、追加で45%のリアルダメージを与える。

**ランク3**：範囲攻撃。敵2体に335%のリアルダメージを与える。対象が【ステータス低下】【状態異常】【行動阻害】の場合、追加で75%のリアルダメージを与える。

## アルティメット：今夜は良い夢を

単体攻撃。400%のリアルダメージを与える。命中すると、3ターンの間、対象のリアル防御力とメンタル防御力を20%ダウンさせ、1ターンの【気絶】状態を付与する。

## 伝承

**洞察 1・ささやき**：攻撃を受けると、その攻撃者に2ターンの【魅了】を1スタック付与する。異性からの攻撃の場合、さらにもう1スタック付与する。

**洞察 2・ささやきⅡ**：バトル開始時、クリティカル率が10%アップする。

**洞察 3・ささやきⅢ**：攻撃の命中時、対象に2ターンの【魅了】を1スタック付与する。対象が異性の場合、さらにもう1スタック付与する。

| 洞察 | 最大レベル | 素材 |
| --- | --- | --- |
| 1 | 40 | 咬噛銭貨 12,000、獣の書の切れ端 ×6、砕けた骨 ×4、粗末なシルバーインゴット ×4 |
| 2 | 50 | 咬噛銭貨 30,000、獣の書の書冊 ×8、フォーチュンスペル ×6、ゴールデンペンデュラム ×2 |
| 3 | 60 | 咬噛銭貨 120,000、獣の書の全集 ×12、ブギーマン ×4、黄金の羊毛 ×2 |

## 塑造

**塑造 1**：**今夜は良い夢を**の与えるリアルダメージが450%にアップし、リアル防御力とメンタル防御力の低下効果が30%になる。

**塑造 2**：**不発弾**スペルランク1/2/3の時、与えるリアルダメージがそれぞれ220/330/550%にアップする。

**塑造 3**：**そよ風**スペルランク1/2/3の時、【ステータス低下】【状態異常】【行動阻害】の対象に対して与える追加リアルダメージがそれぞれ50/75/125%にアップする。

**塑造 4**：**今夜は良い夢を**の与えるリアルダメージが500%にアップする。

**塑造 5**：**今夜は良い夢を**の与えるリアルダメージが600%にアップする。

## 状態

- **行動阻害**：気絶、石化、悪夢、氷結、武装解除、沈黙、封印など、キャラクターの行動を阻害する効果。
- **気絶**：行動不能
- **魅了**：スイートハートに対する与ダメージを10%ダウンさせる。（スタック可。各スタックの持続時間は単独で計算される）

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Sweetheart | 玛丽莲 | 瑪麗蓮 | スイートハート | 마릴린 |
