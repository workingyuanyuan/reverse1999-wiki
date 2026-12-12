---
title: "パヴィア"
description: "パヴィアは★4の獣本源の神秘学家で、自身のHPに応じた追加効果つきで敵2体にメンタルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "ダーティーシングの追加ダメージはパヴィアのHPが50%より高い間だけ、プアーガイは50%未満の間だけ発動する。"
lastVerified: 2026-11-22
aliases:
  - "Pavia"
  - "狼群"
  - "파비아"
art:
  - title: "Reverse: 1999 Wiki (Fandom)、File:Pavia.png"
    url: https://reverse1999.fandom.com/wiki/File:Pavia.png
  - title: "画像ファイル、2023-10-31 アップロード"
    url: https://static.wikia.nocookie.net/reverse1999/images/c/ca/Pavia.png/revision/latest?cb=20231031190110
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
  - title: "Reverse: 1999 Wiki (Fandom)、Pavia、版 88277"
    url: https://reverse1999.fandom.com/wiki/Pavia?oldid=88277
---

![パヴィアの全身立ち絵](/art/characters/pavia.webp)

| 項目 | 内容 |
| --- | --- |
| レア度 | ★4 |
| 本源 | 獣 |
| ダメージタイプ | メンタル |
| タグ | アタッカー |
| 誕生日 | 7月24日 |
| 共鳴の変調 | [T字型グループ](/ja/systems/resonance/)：通暁、誠実、亢奮、鼓舞、一意専心 |
| ゲーム内のおすすめ心相 | [サティスファイド・イーター](/ja/psychubes/a-satisfied-eater/)、[娯楽至上](/ja/psychubes/luxurious-leisure/) |
| 中国本土版の実装 | 2023-05-31 |
| グローバル版の実装 | 2023-10-26 |
| コスチューム | [狼の跳躍](/ja/garments/store/) |
| プロフィール | [表紙、単品、文化、コスチューム、ボイス](/ja/arcanists/pavia/profile/) |

## ステータス

| 洞察 | レベル | HP | 攻撃力 | リアル防御力 | メンタル防御力 | クリティカルテクニック |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,064 | 264 | 99 | 83 | 250 |
| 0 | 30 | 1,615 | 401 | 150 | 125 | 250 |
| 1 | 40 | 2,706 | 672 | 252 | 210 | 283 |
| 2 | 50 | 4,035 | 1,002 | 376 | 313 | 316 |

洞察のたびにレベル1の値の13.4%（切り捨て）が加わり、表の値はそれを含む。心相と共鳴はこの基礎値に上乗せされる。

## スペル

### ダーティーシング

**ランク1**：範囲攻撃。敵2体に120%のメンタルダメージを与える。自身の残りHPが50%以上の場合、追加で50%のメンタルダメージを与える。

**ランク2**：範囲攻撃。敵2体に180%のメンタルダメージを与える。自身の残りHPが50%以上の場合、追加で75%のメンタルダメージを与える。

**ランク3**：範囲攻撃。敵2体に300%のメンタルダメージを与える。自身の残りHPが50%以上の場合、追加で125%のメンタルダメージを与える。

### プアーガイ

**ランク1**：範囲攻撃。敵2体に135%のメンタルダメージを与える。自身の残りHPが50%以下の場合、追加で40%のメンタルダメージを与える。

**ランク2**：範囲攻撃。敵2体に200%のメンタルダメージを与える。自身の残りHPが50%以下の場合、追加で60%のメンタルダメージを与える。

**ランク3**：範囲攻撃。敵2体に330%のメンタルダメージを与える。自身の残りHPが50%以下の場合、追加で100%のメンタルダメージを与える。

## アルティメット：俺よりうるさい奴ら

単体攻撃。400%のメンタルダメージを与える。また自身は3ターンの【自己回復】状態になり、ターン開始時に失ったHPの25%を回復する。

## 伝承

**洞察 1・グレートシング**：味方が離脱するごとに、与ダメージ、クリティカル率及びクリティカル耐性率が10%アップし、被ダメージが10%ダウンする。

**洞察 2・グレートシングⅡ**：バトル開始時、被ダメージが8%ダウンする。

| 洞察 | 最大レベル | 素材 |
| --- | --- | --- |
| 1 | 40 | 咬噛銭貨 8,000、獣の書の切れ端 ×4、スイープスペル ×4、謎の骨 ×2 |
| 2 | 50 | 咬噛銭貨 25,000、獣の書の書冊 ×8、リキッドテラー ×3、ハロウドシルバーインゴット ×2 |

## 塑造

**塑造 1**：**俺よりうるさい奴ら**の与えるメンタルダメージが475%にアップする。

**塑造 2**：**ダーティーシング**スペルランク1/2/3の時、与える追加メンタルダメージがそれぞれ65/95/155%にアップする。

**塑造 3**：**プアーガイ**スペルランク1/2/3の時、与える追加メンタルダメージがそれぞれ55/80/130%にアップする。

**塑造 4**：**俺よりうるさい奴ら**の与えるメンタルダメージが550%にアップする。

**塑造 5**：**俺よりうるさい奴ら**与えるメンタルダメージが600%にアップする。また【自己回復】状態時の回復量が発動者の失ったHP35%分にアップする。

## 状態

- **自己回復**：ターン開始時、所有者の失ったHPに基づいてHPを回復する。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Pavia | 狼群 | 狼群 | パヴィア | 파비아 |
