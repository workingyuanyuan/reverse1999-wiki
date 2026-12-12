---
title: "ダーレータッタ"
description: "ダーレータッタは★3の獣本源の神秘学家で、メンタルダメージを与え、回復し、味方にモキシーとダメージボーナスを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "アルティメットのモキシーとダメージボーナスはほかの味方だけに渡り、ダーレータッタ自身は代わりに回復を受ける。"
lastVerified: 2026-11-22
aliases:
  - "Darley Clatter"
  - "噠噠達利"
  - "哒哒达利"
  - "다그닥 달리"
art:
  - title: "Reverse: 1999 Wiki (Fandom)、File:Darley Clatter.png"
    url: https://reverse1999.fandom.com/wiki/File:Darley_Clatter.png
  - title: "画像ファイル、2023-11-05 アップロード"
    url: https://static.wikia.nocookie.net/reverse1999/images/0/0b/Darley_Clatter.png/revision/latest?cb=20231105084444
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
  - title: "Reverse: 1999 Wiki (Fandom)、Darley Clatter、版 88266"
    url: https://reverse1999.fandom.com/wiki/Darley_Clatter?oldid=88266
---

![ダーレータッタの全身立ち絵](/art/characters/darley-clatter.webp)

| 項目 | 内容 |
| --- | --- |
| レア度 | ★3 |
| 本源 | 獣 |
| ダメージタイプ | メンタル |
| タグ | サポート |
| 誕生日 | 1月19日 |
| 共鳴の変調 | [U字型グループ](/ja/systems/resonance/)：亢奮、満足、沈静、節制、泰然自若 |
| ゲーム内のおすすめ心相 | [二度目の人生](/ja/psychubes/her-second-life/) |
| 中国本土版の実装 | 2023-05-31 |
| グローバル版の実装 | 2023-10-26 |
| コスチューム | [ドレッサージュ](/ja/garments/events/) |
| プロフィール | [表紙、単品、文化、コスチューム、ボイス](/ja/arcanists/darley-clatter/profile/) |

## ステータス

| 洞察 | レベル | HP | 攻撃力 | リアル防御力 | メンタル防御力 | クリティカルテクニック |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,105 | 221 | 123 | 123 | 139 |
| 0 | 30 | 1,677 | 336 | 187 | 187 | 139 |
| 1 | 40 | 2,811 | 562 | 313 | 313 | 157 |
| 2 | 50 | 4,192 | 838 | 466 | 466 | 175 |

洞察のたびにレベル1の値の13.4%（切り捨て）が加わり、表の値はそれを含む。心相と共鳴はこの基礎値に上乗せされる。

## スペル

### タッタタップ

**ランク1**：単体攻撃。160%のメンタルダメージを与える。またこの攻撃時の貫通率が30%アップする。

**ランク2**：単体攻撃。240%のメンタルダメージを与える。またこの攻撃時の貫通率が30%アップする。

**ランク3**：単体攻撃。400%のメンタルダメージを与える。またこの攻撃時の貫通率が30%アップする。

### 威風堂々

**ランク1**：単体攻撃。150%のメンタルダメージを与える。また最もHPの低い味方キャラのHPを発動者の攻撃力×40%分回復する。

**ランク2**：単体攻撃。225%のメンタルダメージを与える。また最もHPの低い味方キャラのHPを発動者の攻撃力×60%分回復する。

**ランク3**：単体攻撃。375%のメンタルダメージを与える。また最もHPの低い味方キャラのHPを発動者の攻撃力×100%分回復する。

## アルティメット：始祖からのインスパイア

範囲バフ。味方のMPが1増える。また3ターンの間、味方のダメージボーナスが30%アップする。さらに自身が失ったHPの15%を回復する。

## 伝承

**洞察 1・再び栄光を掴む**：攻撃を受けて自身のHPが50%以下になると、MPが3増える。（最大1回まで発動）

**洞察 2・再び栄光を掴むⅡ**：バトル開始時、再生率が10%アップする。

| 洞察 | 最大レベル | 素材 |
| --- | --- | --- |
| 1 | 40 | 咬噛銭貨 5,000、獣の書の切れ端 ×2、砕けた骨 ×2 |
| 2 | 50 | 咬噛銭貨 20,000、獣の書の書冊 ×4、粗末なシルバーインゴット ×2、塩漬けマンドレイク ×2 |

## 塑造

**塑造 1**：**始祖からのインスパイア**発動後、味方のMP増加効果が2にアップする。

**塑造 2**：**タッタタップ**による貫通率の上昇効果が40%になる。

**塑造 3**：**始祖からのインスパイア**発動後、味方全員に付与する与ダメージ上昇効果が35%になる。

**塑造 4**：**威風堂々**スペルランク1/2/3の時、最もHP割合の低い味方1体のHP回復量がそれぞれ発動者の攻撃力×56/84/140%分にアップする。

**塑造 5**：**始祖からのインスパイア**発動後、自身のHP回復量が失ったHPの25%にアップする。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Darley Clatter | 哒哒达利 | 噠噠達利 | ダーレータッタ | 다그닥 달리 |
