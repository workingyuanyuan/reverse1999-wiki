---
title: "TTT"
description: "TTTは★4の星本源の神秘学家で、メンタルダメージを与え、カウンターを解除し、敵のモキシー獲得を止める。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "ネットワークセキュリティがカウンターを解除するのはランク2以降で、ランク1では通常の攻撃のみを行う。"
lastVerified: 2026-11-22
art:
  - title: "Reverse: 1999 Wiki (Fandom)、File:TTT.png"
    url: https://reverse1999.fandom.com/wiki/File:TTT.png
  - title: "画像ファイル、2023-11-05 アップロード"
    url: https://static.wikia.nocookie.net/reverse1999/images/5/5b/TTT.png/revision/latest?cb=20231105091253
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
  - title: "Reverse: 1999 Wiki (Fandom)、TTT、版 88274"
    url: https://reverse1999.fandom.com/wiki/TTT?oldid=88274
---

![TTTの全身立ち絵](/art/characters/ttt.webp)

| 項目 | 内容 |
| --- | --- |
| レア度 | ★4 |
| 本源 | 星 |
| ダメージタイプ | メンタル |
| タグ | アタッカー、行動阻害、バフ解除 |
| 誕生日 | 3月12日 |
| 共鳴の変調 | [Z字型グループ](/ja/systems/resonance/)：通暁、誠実、慈悲、泰然自若、均衡調和 |
| ゲーム内のおすすめ心相 | [長い夜話](/ja/psychubes/long-night-talk/)、[苦しい旅の途中](/ja/psychubes/take-the-hard-journey/)、[いざ出航](/ja/psychubes/lets-set-sail/) |
| 中国本土版の実装 | 2023-05-31 |
| グローバル版の実装 | 2023-10-26 |
| コスチューム | [サタデースペシャル](/ja/garments/events/) |
| プロフィール | [表紙、単品、文化、コスチューム、ボイス](/ja/arcanists/ttt/profile/) |

## ステータス

| 洞察 | レベル | HP | 攻撃力 | リアル防御力 | メンタル防御力 | クリティカルテクニック |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,330 | 220 | 110 | 121 | 200 |
| 0 | 30 | 2,018 | 334 | 167 | 184 | 200 |
| 1 | 40 | 3,383 | 560 | 280 | 308 | 226 |
| 2 | 50 | 5,045 | 835 | 416 | 459 | 252 |

洞察のたびにレベル1の値の13.4%（切り捨て）が加わり、表の値はそれを含む。心相と共鳴はこの基礎値に上乗せされる。

## スペル

### ネットワークセキュリティ

**ランク1**：単体攻撃。200%のメンタルダメージを与える。

**ランク2**：単体攻撃。250%のメンタルダメージを与え、さらに対象の全ての【カウンター】状態を解除する。

**ランク3**：単体攻撃。450%のメンタルダメージを与え、さらに対象の全ての【カウンター】状態を解除する。

### 感電注意

**ランク1**：単体攻撃。160%のメンタルダメージを与える。またこの攻撃時の貫通率が30%アップする。

**ランク2**：単体攻撃。240%のメンタルダメージを与える。またこの攻撃時の貫通率が30%アップする。

**ランク3**：単体攻撃。400%のメンタルダメージを与える。またこの攻撃時の貫通率が30%アップする。

## アルティメット：今すぐプラグを抜け！

範囲攻撃。敵全員に200%のメンタルダメージを与える。命中時、対象に2ターンの【動揺】状態を付与する。

## 伝承

**洞察 1・プライバシー保護**：ターン開始時、HPが50%以下の場合、2ターンの【隠匿】状態になる。（最大1回まで発動）

**洞察 2・プライバシー保護Ⅱ**：バトル開始時、攻撃力が5%アップする。

| 洞察 | 最大レベル | 素材 |
| --- | --- | --- |
| 1 | 40 | 咬噛銭貨 8,000、星の書の切れ端 ×4、マグネシウムの結晶 ×3、フォーチュンスペル ×2 |
| 2 | 50 | 咬噛銭貨 25,000、星の書の書冊 ×8、謎の骨 ×2、バイトボックス ×2 |

## 塑造

**塑造 1**：**今すぐプラグを抜け**！の与えるメンタルダメージが225%にアップする。

**塑造 2**：**ネットワークセキュリティ**スペルランク1/2/3の時、与えるメンタルダメージがそれぞれ220/280/500%にアップする。

**塑造 3**：**今すぐプラグを抜け**！の与えるメンタルダメージが275%にアップする。

**塑造 4**：**感電注意**攻撃時の貫通率上昇効果が40%になる。

**塑造 5**：**今すぐプラグを抜け**！の与えるメンタルダメージが300%にアップする。

## 状態

- **カウンター**：持続的なカウンター状態。攻撃を受けると効果が発動する。
- **動揺**：MPが得られない。
- **隠匿**：アルティメット以外のリアルダメージを回避する。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| TTT | TTT | TTT | TTT | TTT |
