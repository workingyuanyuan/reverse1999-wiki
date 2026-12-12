---
title: "ベビーブルー"
description: "ベビーブルーは★5の星本源の神秘学家で、メンタルダメージを与え、敵にデバフと金縛りを付与する。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "アルティメットで金縛りを付与できるのは、すでにステータス低下、状態異常、行動阻害のいずれかを持つ敵に限られる。"
lastVerified: 2026-11-22
aliases:
  - "Baby Blue"
  - "嬰兒藍"
  - "婴儿蓝"
  - "베이비 블루"
art:
  - title: "Reverse: 1999 Wiki (Fandom)、File:Baby Blue.png"
    url: https://reverse1999.fandom.com/wiki/File:Baby_Blue.png
  - title: "画像ファイル、2023-10-22 アップロード"
    url: https://static.wikia.nocookie.net/reverse1999/images/c/c6/Baby_Blue.png/revision/latest?cb=20231022043712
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
  - title: "Reverse: 1999 Wiki (Fandom)、Baby Blue、版 84954"
    url: https://reverse1999.fandom.com/wiki/Baby_Blue?oldid=84954
---

![ベビーブルーの全身立ち絵](/art/characters/baby-blue.webp)

| 項目 | 内容 |
| --- | --- |
| レア度 | ★5 |
| 本源 | 星 |
| ダメージタイプ | メンタル |
| タグ | アタッカー、サポート、行動阻害 |
| 誕生日 | 3月14日 |
| 共鳴の変調 | [U字型グループ](/ja/systems/resonance/)：亢奮、満足、沈静、節制、泰然自若 |
| ゲーム内のおすすめ心相 | [美しい新世界](/ja/psychubes/brave-new-world/)、[ホップスコッチ](/ja/psychubes/hopscotch/)、[二度目の人生](/ja/psychubes/her-second-life/) |
| 中国本土版の実装 | 2023-05-31 |
| グローバル版の実装 | 2023-10-26 |
| コスチューム | [雀が丘で](/ja/garments/pass/) |
| プロフィール | [表紙、単品、文化、コスチューム、ボイス](/ja/arcanists/baby-blue/profile/) |

## ステータス

| 洞察 | レベル | HP | 攻撃力 | リアル防御力 | メンタル防御力 | クリティカルテクニック |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,603 | 214 | 112 | 138 | 127 |
| 0 | 30 | 2,432 | 325 | 169 | 209 | 127 |
| 1 | 40 | 4,077 | 544 | 284 | 351 | 144 |
| 2 | 50 | 6,080 | 810 | 423 | 523 | 161 |
| 3 | 60 | 7,152 | 953 | 498 | 615 | 178 |

洞察のたびにレベル1の値の13.4%（切り捨て）が加わり、表の値はそれを含む。心相と共鳴はこの基礎値に上乗せされる。

## スペル

### おままごと

**ランク1**：単体攻撃。200%のメンタルダメージを与える。

**ランク2**：単体攻撃。200%のメンタルダメージを与える。命中すると、2ターンの間、対象のメンタル防御力を25%ダウンさせる。

**ランク3**：単体攻撃。350%のメンタルダメージを与える。命中すると、3ターンの間、対象のメンタル防御力を35%ダウンさせる。

### 咳止めシロップ

**ランク1**：範囲デバフ。2ターンの間、敵全員の与ダメージを15%ダウンさせ、被ダメージを15%アップさせる。

**ランク2**：範囲デバフ。2ターンの間、敵全員の与ダメージを20%ダウンさせ、被ダメージを20%アップさせる。

**ランク3**：範囲デバフ。3ターンの間、敵全員の与ダメージを25%ダウンさせ、被ダメージを25%アップさせる。

## アルティメット：友だちとティーパーティー

範囲攻撃。敵全員に250%のメンタルダメージを与える。対象が【ステータス低下】【状態異常】【行動阻害】の場合、さらに1ターンの【悪夢】状態を付与する。

## 伝承

**洞察 1・彼女に触るな**：メンタルダメージ攻撃を受けた時、被ダメージが20%ダウンし、クリティカル防御力が20%アップする。

**洞察 2・彼女に触るなⅡ**：バトル開始時、クリティカル耐性率が10%アップする。

**洞察 3・彼女に触るなⅢ**：メンタルダメージ攻撃を受けた時、その攻撃者に2ターンの【フェアリーランドのお客さま】状態を1スタック付与する。

| 洞察 | 最大レベル | 素材 |
| --- | --- | --- |
| 1 | 40 | 咬噛銭貨 12,000、星の書の切れ端 ×6、シルバーオール ×5、フォーチュンスペル ×4 |
| 2 | 50 | 咬噛銭貨 30,000、星の書の書冊 ×8、ソリドゥス金貨 ×3、バイトボックス ×2 |
| 3 | 60 | 咬噛銭貨 120,000、星の書の全集 ×12、腐らない猿の手 ×5、ミスティルテイン ×2 |

## 塑造

**塑造 1**：**友だちとティーパーティー**の与えるメンタルダメージが350%にアップする。

**塑造 2**：**おままごと**スペルランク1/2/3の時、与えるメンタルダメージがそれぞれ220/230/400%にアップする。

**塑造 3**：**友だちとティーパーティー**の与えるメンタルダメージが400%にアップする。

**塑造 4**：**友だちとティーパーティー**の与えるメンタルダメージが450%にアップする。

**塑造 5**：**咳止めシロップ**スペルランク2/3の時、被ダメージ増加効果がそれぞれ25/30%になる。

## 状態

- **行動阻害**：気絶、石化、悪夢、氷結、武装解除、沈黙、封印など、キャラクターの行動を阻害する効果。
- **悪夢**：行動不能。いずれかのダメージを受けると解除される。
- **フェアリーランドのお客さま**：ダメージボーナス-10%。（スタック可。各スタックの持続時間は単独で計算される）

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Baby Blue | 婴儿蓝 | 嬰兒藍 | ベビーブルー | 베이비 블루 |
