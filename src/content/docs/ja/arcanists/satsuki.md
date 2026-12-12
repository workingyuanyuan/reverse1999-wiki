---
title: "五色月"
description: "五色月は★5の木本源の神秘学家で、メンタルダメージを与え、硬直を重ねて敵を石化する。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "硬直は2スタックで石化になり、石化はリアルダメージの攻撃を受けると切れるため、自身のメンタル攻撃なら維持できる。"
lastVerified: 2026-11-22
aliases:
  - "Satsuki"
  - "사츠키"
art:
  - title: "Reverse: 1999 Wiki (Fandom)、File:Satsuki.png"
    url: https://reverse1999.fandom.com/wiki/File:Satsuki.png
  - title: "画像ファイル、2023-10-31 アップロード"
    url: https://static.wikia.nocookie.net/reverse1999/images/e/e9/Satsuki.png/revision/latest?cb=20231031032734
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
  - title: "Reverse: 1999 Wiki (Fandom)、Satsuki、版 85052"
    url: https://reverse1999.fandom.com/wiki/Satsuki?oldid=85052
---

![五色月の全身立ち絵](/art/characters/satsuki.webp)

| 項目 | 内容 |
| --- | --- |
| レア度 | ★5 |
| 本源 | 木 |
| ダメージタイプ | メンタル |
| タグ | アタッカー、行動阻害 |
| 誕生日 | 5月1日 |
| 共鳴の変調 | [十字型グループ](/ja/systems/resonance/)：通暁、誠実、奇想天外、希望、無我夢中 |
| ゲーム内のおすすめ心相 | [夜を冒涜する者](/ja/psychubes/blasphemer-of-night/)、[娯楽至上](/ja/psychubes/luxurious-leisure/) |
| 中国本土版の実装 | 2023-05-31 |
| グローバル版の実装 | 2023-10-26 |
| コスチューム | [銀のばら](/ja/garments/pass/) |
| プロフィール | [表紙、単品、文化、コスチューム、ボイス](/ja/arcanists/satsuki/profile/) |

## ステータス

| 洞察 | レベル | HP | 攻撃力 | リアル防御力 | メンタル防御力 | クリティカルテクニック |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,381 | 244 | 115 | 92 | 254 |
| 0 | 30 | 2,097 | 370 | 175 | 140 | 254 |
| 1 | 40 | 3,515 | 620 | 292 | 234 | 288 |
| 2 | 50 | 5,242 | 924 | 436 | 348 | 322 |
| 3 | 60 | 6,167 | 1,086 | 512 | 410 | 356 |

洞察のたびにレベル1の値の13.4%（切り捨て）が加わり、表の値はそれを含む。心相と共鳴はこの基礎値に上乗せされる。

## スペル

### 縛られた両手

**ランク1**：単体攻撃。200%のメンタルダメージを与える。

**ランク2**：単体攻撃。220%のメンタルダメージを与える。命中時、対象に【硬直】を1スタック付与する。

**ランク3**：単体攻撃。330%のメンタルダメージを与える。命中時、対象に【硬直】を2スタック付与する。

### 伊豆の踊り子

**ランク1**：範囲攻撃。敵2体に120%のメンタルダメージを与える。またこの攻撃時の貫通率が30%アップする。

**ランク2**：範囲攻撃。敵2体に180%のメンタルダメージを与える。またこの攻撃時の貫通率が30%アップする。

**ランク3**：範囲攻撃。敵2体に300%のメンタルダメージを与える。またこの攻撃時の貫通率が30%アップする。

## アルティメット：桜道のお散歩

単体攻撃。550%のメンタルダメージを与える。命中時、対象に【硬直】を2スタック付与する。

## 伝承

**洞察 1・大正の女給**：バトル開始時、敵全員に【硬直】を1スタック付与する（最大1回まで発動）。離脱時、最も攻撃力の高い敵に2ターンの【石化】を付与する。

**洞察 2・大正の女給Ⅱ**：バトル開始時、貫通率が10%アップする。

**洞察 3・大正の女給Ⅲ**：【硬直】、【石化】状態の敵を攻撃した時、貫通率が15%アップする。【硬直】状態の敵から攻撃を受けた時、被ダメージが15%ダウンする。

| 洞察 | 最大レベル | 素材 |
| --- | --- | --- |
| 1 | 40 | 咬噛銭貨 12,000、木の書の切れ端 ×6、ガタガタトゥース ×4、精製マグネシウム ×3 |
| 2 | 50 | 咬噛銭貨 30,000、木の書の書冊 ×8、謎の骨 ×5、ハロウドシルバーインゴット ×4 |
| 3 | 60 | 咬噛銭貨 120,000、木の書の全集 ×12、狂人のささやき ×5、善悪の知識の実 ×2 |

## 塑造

**塑造 1**：**桜道のお散歩**の与えるメンタルダメージが600%にアップする。

**塑造 2**：**縛られた両手**スペルランク1/2/3の時、与えるメンタルダメージがそれぞれ220/250/380%にアップする。

**塑造 3**：**桜道のお散歩**の与えるメンタルダメージが650%にアップする。

**塑造 4**：**伊豆の踊り子**による貫通率の上昇効果が40%になる。

**塑造 5**：**桜道のお散歩**の与えるメンタルダメージが750%にアップする。

## 状態

- **硬直**：2回までスタックすると、石化効果に変わる。石化がすでに存在する場合はその効果の持続ターン+1。
- **石化**：行動不能。リアルダメージを受けると解除される。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Satsuki | 五色月 | 五色月 | 五色月 | 사츠키 |
