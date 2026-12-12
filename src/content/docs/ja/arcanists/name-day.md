---
title: "ネイムデー"
description: "ネイムデーは★5の岩本源のサポートで、メンタルダメージを与え、自身の前の味方のアルティメットを強化する。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "礼儀とネイムはネイムデーのすぐ前にいる味方だけにかかるため、編成順によって対象が決まる。"
lastVerified: 2026-11-22
aliases:
  - "Name Day"
  - "命名日"
  - "네임데이"
art:
  - title: "Reverse: 1999 Wiki (Fandom)、File:Name Day.png"
    url: https://reverse1999.fandom.com/wiki/File:Name_Day.png
  - title: "画像ファイル、2025-07-07 アップロード"
    url: https://static.wikia.nocookie.net/reverse1999/images/f/fc/Name_Day.png/revision/latest?cb=20250707132209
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
  - title: "Reverse: 1999 Wiki (Fandom)、Name Day、版 87550"
    url: https://reverse1999.fandom.com/wiki/Name_Day?oldid=87550
  - title: "【重返未来1999】仪式体系新成员！五星辅助天花板！ 命名日角色测评｜技能解析 配队组合  心相共鸣（Bilibili、春风满马、2025-04-12）"
    url: https://www.bilibili.com/video/BV1dwdoYPEJ2/
---

![ネイムデーの全身立ち絵](/art/characters/name-day.webp)

| 項目 | 内容 |
| --- | --- |
| レア度 | ★5 |
| 本源 | 岩 |
| ダメージタイプ | メンタル |
| タグ | サポート、アルティメット、バフ解除 |
| 誕生日 | 1月6日 |
| 共鳴の変調 | [U字型グループ](/ja/systems/resonance/)：亢奮、満足、沈静、節制、泰然自若 |
| ゲーム内のおすすめ心相 | [二度目の人生](/ja/psychubes/her-second-life/) |
| 中国本土版の実装 | 2025-04-10 |
| グローバル版の実装 | 2025-07-03 |
| コスチューム | [永遠の沈黙](/ja/garments/events/) |
| プロフィール | [表紙、単品、文化、コスチューム、ボイス](/ja/arcanists/name-day/profile/) |

## ステータス

| 洞察 | レベル | HP | 攻撃力 | リアル防御力 | メンタル防御力 | クリティカルテクニック |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,419 | 256 | 120 | 118 | 319 |
| 0 | 30 | 2,154 | 389 | 181 | 180 | 319 |
| 1 | 40 | 3,611 | 652 | 304 | 300 | 361 |
| 2 | 50 | 5,385 | 972 | 453 | 447 | 403 |
| 3 | 60 | 6,336 | 1,143 | 533 | 525 | 445 |

洞察のたびにレベル1の値の13.4%（切り捨て）が加わり、表の値はそれを含む。心相と共鳴はこの基礎値に上乗せされる。

## スペル

### 言葉のサイクル

**ランク1**：範囲攻撃。敵2体に120%のメンタルダメージを与える。

**ランク2**：範囲攻撃。敵2体に160%のメンタルダメージを与え、対象の全ての【カウンター】状態を解除する。

**ランク3**：範囲攻撃。敵2体に300%のメンタルダメージを与え、対象の全ての【カウンター】状態を解除する。

### 仰せのままに

**ランク1**：範囲バフ。2ターンの間、味方全員の与ダメージが20%アップし、再生率が20%アップする。

**ランク2**：範囲バフ。2ターンの間、味方全員の与ダメージが25%アップし、再生率が25%アップする。

**ランク3**：範囲バフ。3ターンの間、味方全員の与ダメージが35%アップし、再生率が35%アップする。

## アルティメット：雪に刻まれたもの

範囲バフ。3ターンの間、味方全員のアルティメットの与ダメージが50%アップする。自身の前にいる味方1体に2ターンの【ネイム】を付与する。

## 伝承

**洞察 1・不忘の誓い**：行動後、自身の前にいる味方1体に【礼儀】を2スタック付与する。

**洞察 2・不忘の誓いⅡ**：バトル開始時、被ダメージが8%ダウンする。

**洞察 3・不忘の誓いⅢ**：自身の前にいる味方1体がアルティメットを発動すると、ネイムデーのMP+1。

| 洞察 | 最大レベル | 素材 |
| --- | --- | --- |
| 1 | 40 | 咬噛銭貨 12,000、岩の書の切れ端 ×6、ガタガタトゥース ×4、乾いたセミの翅 ×4 |
| 2 | 50 | 咬噛銭貨 30,000、岩の書の書冊 ×8、ソリドゥス金貨 ×3、予言の鳥 ×3 |
| 3 | 60 | 咬噛銭貨 120,000、岩の書の全集 ×12、赤金コンパス ×4、善悪の知識の実 ×2 |

## 塑造

**塑造 1**：**言葉のサイクル**スペルランク1/2/3の時、与えるメンタルダメージがそれぞれ160/240/360%にアップする。

**塑造 2**：**仰せのままに**スペルランク1/2/3の時、与ダメージと再生率の上昇効果がそれぞれ25/30/40%にアップする。

**塑造 3**：**不忘の誓い**自身の前にいる味方1体に付与する【礼儀】が3スタックになる。

**塑造 4**：**雪に刻まれたもの**が付与する【ネイム】の持続ターン数が3ターンになる。

**塑造 5**：**雪に刻まれたもの**が味方全員に付与するアルティメット与ダメージ上昇効果が65%になる。

## 状態

- **カウンター**：持続的なカウンター状態。攻撃を受けると効果が発動する。
- **ネイム**：行動回数を消費せずにアルティメットを発動できる。
- **礼儀**：アルティメット威力+3%。（最大100回までスタック可能、解除不可。アルティメット発動後に解除）

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Name Day | 命名日 | 命名日 | ネイムデー | 네임데이 |

## 仕様の詳細

- バージョン 2.7 では、ネイムデーの洞察 1 を発動させる行動には受動的なスペル発動も含まれ、[レコレータ](/ja/arcanists/recoleta/)の虚構の物語集によって彼がアルティメットを発動した場合も洞察 1 が発動する。[^1]
- バージョン 2.7 では、ネイムデーの洞察 3 は[サーベス](/ja/arcanists/hissabeth/)のシャシャー！と[レコレータ](/ja/arcanists/recoleta/)の予備スペル虚構の物語集もアルティメットとして数え、彼の前にいる味方がどちらかを発動すると MP が1増える。[^1]
- バージョン 2.7 では、[ノワール](/ja/arcanists/noire/)のアルティメットの再発動もネイムデーの洞察 3 に数えられ、彼女のアルティメット1回で彼の MP は安定して2増え、一定の確率で3増える。[^1]

[^1]: [【重返未来1999】仪式体系新成员！五星辅助天花板！ 命名日角色测评｜技能解析 配队组合  心相共鸣（Bilibili、春风满马、2025-04-12）](https://www.bilibili.com/video/BV1dwdoYPEJ2/)
