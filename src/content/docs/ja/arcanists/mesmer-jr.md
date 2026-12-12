---
title: "メスメル・Jr."
description: "メスメル・Jr.は★4の知本源の神秘学家で、メンタルダメージを与え、敵のバフを解除し、めまいで気絶させる。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "マグネティックカレントが対象のステータス上昇と状態強化を解除するのはランク2からで、ランク1はダメージのみである。"
lastVerified: 2026-11-22
aliases:
  - "Mesmer Jr."
  - "小梅斯梅爾"
  - "小梅斯梅尔"
  - "메스머 주니어"
art:
  - title: "Reverse: 1999 Wiki (Fandom)、File:Mesmer Jr..png"
    url: https://reverse1999.fandom.com/wiki/File:Mesmer_Jr..png
  - title: "画像ファイル、2023-11-18 アップロード"
    url: https://static.wikia.nocookie.net/reverse1999/images/d/da/Mesmer_Jr..png/revision/latest?cb=20231118191921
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
  - title: "Reverse: 1999 Wiki (Fandom)、Mesmer Jr.、版 88279"
    url: https://reverse1999.fandom.com/wiki/Mesmer_Jr.?oldid=88279
---

![メスメル・Jr.の全身立ち絵](/art/characters/mesmer-jr.webp)

| 項目 | 内容 |
| --- | --- |
| レア度 | ★4 |
| 本源 | 知 |
| ダメージタイプ | メンタル |
| タグ | アタッカー、行動阻害 |
| 誕生日 | 9月20日 |
| 共鳴の変調 | [Z字型グループ](/ja/systems/resonance/)：通暁、誠実、慈悲、泰然自若、均衡調和 |
| ゲーム内のおすすめ心相 | [心に刻み込んだもの](/ja/psychubes/the-severed-and-the-rest/) |
| 中国本土版の実装 | 2023-05-31 |
| グローバル版の実装 | 2023-10-26 |
| コスチューム | [ホリデー](/ja/garments/events/) |
| プロフィール | [表紙、単品、文化、コスチューム、ボイス](/ja/arcanists/mesmer-jr/profile/) |

## ステータス

| 洞察 | レベル | HP | 攻撃力 | リアル防御力 | メンタル防御力 | クリティカルテクニック |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,197 | 245 | 110 | 132 | 276 |
| 0 | 30 | 1,816 | 371 | 167 | 201 | 276 |
| 1 | 40 | 3,045 | 622 | 280 | 336 | 312 |
| 2 | 50 | 4,540 | 926 | 416 | 500 | 348 |

洞察のたびにレベル1の値の13.4%（切り捨て）が加わり、表の値はそれを含む。心相と共鳴はこの基礎値に上乗せされる。

## スペル

### マグネティックカレント

**ランク1**：単体攻撃。200%のメンタルダメージを与える。

**ランク2**：単体攻撃。250%のメンタルダメージを与え、さらに対象の全ての【ステータス上昇】【状態強化】を解除する。

**ランク3**：単体攻撃。450%のメンタルダメージを与え、さらに対象の全ての【ステータス上昇】【状態強化】を解除する。

### サプレッションリング

**ランク1**：範囲バフ。2ターンの間、味方全員のメンタル防御力が10%アップする。さらに【安定】を1スタック付与する。

**ランク2**：範囲バフ。2ターンの間、味方全員のメンタル防御力が15%アップする。さらに【安定】を1スタック付与する。

**ランク3**：範囲バフ。2ターンの間、味方全員のメンタル防御力が20%アップする。さらに【安定】を2スタック付与する。

## アルティメット：人工夢遊療法

範囲攻撃。敵全員に200%のメンタルダメージを与える。命中時、対象に【めまい】を1スタック付与する。さらに追加でメインターゲットに【めまい】を1スタック付与する。

## 伝承

**洞察 1・阻害薬**：2ターンの終了ごとに、最もHP割合の低い味方1体に【安定】を1スタック付与する。

**洞察 2・阻害薬Ⅱ**：バトル開始時、リアル防御力とメンタル防御力が10%アップする。

| 洞察 | 最大レベル | 素材 |
| --- | --- | --- |
| 1 | 40 | 咬噛銭貨 8,000、岩の書の切れ端 ×2、星の書の切れ端 ×2、砕けた骨 ×2、リキッドテラー ×2 |
| 2 | 50 | 咬噛銭貨 25,000、岩の書の書冊 ×4、星の書の書冊 ×4、粗末なシルバーインゴット ×5、塩漬けマンドレイク ×2 |

## 塑造

**塑造 1**：**人工夢遊療法**の与えるメンタルダメージが225%にアップする。

**塑造 2**：**マグネティックカレント**スペルランク1/2/3の時、与えるメンタルダメージがそれぞれ220/280/500%にアップする。

**塑造 3**：**人工夢遊療法**の与えるメンタルダメージが250%にアップする。

**塑造 4**：**人工夢遊療法**の与えるメンタルダメージが275%にアップする。

**塑造 5**：**人工夢遊療法**の与えるメンタルダメージが325%にアップする。

## 状態

- **安定**：メンタルダメージを受けた時、ダメージ軽減+30%。（発動すると1スタック減少）
- **めまい**：2回までスタックすると、気絶効果に変わる。気絶がすでに存在する場合はその効果の持続ターン+1。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Mesmer Jr. | 小梅斯梅尔 | 小梅斯梅爾 | メスメル・Jr. | 메스머 주니어 |
