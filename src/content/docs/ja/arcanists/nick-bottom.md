---
title: "ニック・ボトム"
description: "ニック・ボトムは★4の獣本源の神秘学家で、メンタルダメージを与え、味方1体をバフとシールドで守る。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "アルティメットはニック・ボトムの現在HPの 99% を消費し、与えるシールドは失ったHPから計算される。"
lastVerified: 2026-11-22
aliases:
  - "Nick Bottom"
  - "尼克·波頓"
  - "尼克·波顿"
  - "닉 보텀"
art:
  - title: "Reverse: 1999 Wiki (Fandom)、File:Nick Bottom.png"
    url: https://reverse1999.fandom.com/wiki/File:Nick_Bottom.png
  - title: "画像ファイル、2023-11-05 アップロード"
    url: https://static.wikia.nocookie.net/reverse1999/images/e/e9/Nick_Bottom.png/revision/latest?cb=20231105090934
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
  - title: "Reverse: 1999 Wiki (Fandom)、Nick Bottom、版 88298"
    url: https://reverse1999.fandom.com/wiki/Nick_Bottom?oldid=88298
---

![ニック・ボトムの全身立ち絵](/art/characters/nick-bottom.webp)

| 項目 | 内容 |
| --- | --- |
| レア度 | ★4 |
| 本源 | 獣 |
| ダメージタイプ | メンタル |
| タグ | サポート |
| 誕生日 | 4月30日 |
| 共鳴の変調 | [U字型グループ](/ja/systems/resonance/)：亢奮、満足、沈静、節制、泰然自若 |
| ゲーム内のおすすめ心相 | [美しい新世界](/ja/psychubes/brave-new-world/)、[ホップスコッチ](/ja/psychubes/hopscotch/)、[二度目の人生](/ja/psychubes/her-second-life/) |
| 中国本土版の実装 | 2023-05-31 |
| グローバル版の実装 | 2023-10-26 |
| コスチューム | [「ボトムの夢」](/ja/garments/events/) |
| プロフィール | [表紙、単品、文化、コスチューム、ボイス](/ja/arcanists/nick-bottom/profile/) |

## ステータス

| 洞察 | レベル | HP | 攻撃力 | リアル防御力 | メンタル防御力 | クリティカルテクニック |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,596 | 200 | 132 | 99 | 175 |
| 0 | 30 | 2,422 | 304 | 201 | 150 | 175 |
| 1 | 40 | 4,059 | 509 | 336 | 252 | 198 |
| 2 | 50 | 6,053 | 759 | 500 | 376 | 221 |

洞察のたびにレベル1の値の13.4%（切り捨て）が加わり、表の値はそれを含む。心相と共鳴はこの基礎値に上乗せされる。

## スペル

### 野薔薇

**ランク1**：単体攻撃。200%のメンタルダメージを与える。

**ランク2**：単体攻撃。250%のメンタルダメージを与える。命中時、対象のMP-1。

**ランク3**：単体攻撃。400%のメンタルダメージを与える。命中時、対象のMP-2。

### 真夏のつる

**ランク1**：単体バフ。2ターンの間、対象のリアル防御力とメンタル防御力が25%アップし、被ダメージが25%ダウンする。

**ランク2**：単体バフ。2ターンの間、対象のリアル防御力とメンタル防御力が30%アップし、被ダメージが30%ダウンする。

**ランク3**：単体バフ。3ターンの間、対象のリアル防御力とメンタル防御力が35%アップし、被ダメージが35%ダウンする。

## アルティメット：森の追悼

単体バフ。自身が残りHPの99%を失い、対象の【ステータス低下】【状態異常】【行動阻害】を解除する。また3ターンの間、対象に今回失ったHP×100%分のシールドを付与し、【真夏の夢】状態を付与する。

## 伝承

**洞察 1・埃の中**：離脱時、最もHP割合の低い味方のHPを自身の最大HPの50%分回復する。

**洞察 2・埃の中Ⅱ**：バトル開始時、リアル防御力とメンタル防御力が10%アップする。

| 洞察 | 最大レベル | 素材 |
| --- | --- | --- |
| 1 | 40 | 咬噛銭貨 8,000、獣の書の切れ端 ×4、ガタガタトゥース ×4、粗末なシルバーインゴット ×2 |
| 2 | 50 | 咬噛銭貨 25,000、獣の書の書冊 ×8、精製マグネシウム ×4、予言の鳥 ×2 |

## 塑造

**塑造 1**：**森の追悼**が付与する【シールド】の効果は発動者の失ったHP×125%分にアップする。

**塑造 2**：**野薔薇**スペルランク1/2/3の時、与えるメンタルダメージがそれぞれ220/280/450%にアップする。

**塑造 3**：**真夏のつる**スペルランク1/2/3の時、リアル防御力、メンタル防御力及びダメージ軽減の上昇効果がそれぞれ30/35/40%になる。

**塑造 4**：**森の追悼**が付与する【シールド】の効果は発動者の失ったHP×150%分にアップする。

**塑造 5**：**森の追悼**が付与する【シールド】の効果は発動者の失ったHP×175%分にアップする。

## 状態

- **行動阻害**：気絶、石化、悪夢、氷結、武装解除、沈黙、封印など、キャラクターの行動を阻害する効果。
- **真夏の夢**：【ステータス低下】【状態異常】【行動阻害】にかからなくなる。ダメージ軽減+20%。ターン開始時にMP+1。
- **シールド**：効果が持続している間、一定ダメージを防ぐ。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Nick Bottom | 尼克·波顿 | 尼克·波頓 | ニック・ボトム | 닉 보텀 |

## 版による違い

- 洞察 1：ニック・ボトムが退場するとき、中国語テキストではニック・ボトムの最大 HP の 50% で味方を回復する。グローバル版の英語テキストではその味方の最大 HP の 50% である。
