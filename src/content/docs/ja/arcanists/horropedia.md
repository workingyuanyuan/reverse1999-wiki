---
title: "ホラーペディア"
description: "ホラーペディアは★5の岩本源の神秘学家で、メンタルダメージを与え、敵のバフを解除する。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "ロジックそのままがバフを解除するのはランク2からで、ジャグリングの追加ダメージはステータス上昇も状態強化も持たない対象にのみ発生する。"
lastVerified: 2026-11-22
aliases:
  - "Horropedia"
  - "恐怖通"
  - "호러피디아"
art:
  - title: "Reverse: 1999 Wiki (Fandom)、File:Horropedia.png"
    url: https://reverse1999.fandom.com/wiki/File:Horropedia.png
  - title: "画像ファイル、2023-12-03 アップロード"
    url: https://static.wikia.nocookie.net/reverse1999/images/4/4b/Horropedia.png/revision/latest?cb=20231203043647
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
  - title: "Reverse: 1999 Wiki (Fandom)、Horropedia、版 84994"
    url: https://reverse1999.fandom.com/wiki/Horropedia?oldid=84994
---

![ホラーペディアの全身立ち絵](/art/characters/horropedia.webp)

| 項目 | 内容 |
| --- | --- |
| レア度 | ★5 |
| 本源 | 岩 |
| ダメージタイプ | メンタル |
| タグ | アタッカー、サポート、バフ解除 |
| 誕生日 | 1月3日 |
| 共鳴の変調 | [Z字型グループ](/ja/systems/resonance/)：通暁、誠実、慈悲、泰然自若、均衡調和 |
| ゲーム内のおすすめ心相 | [長い夜話](/ja/psychubes/long-night-talk/)、[苦しい旅の途中](/ja/psychubes/take-the-hard-journey/)、[いざ出航](/ja/psychubes/lets-set-sail/) |
| 中国本土版の実装 | 2023-08-17 |
| グローバル版の実装 | 2023-12-28 |
| コスチューム | [陰陽道人](/ja/garments/events/) |
| プロフィール | [表紙、単品、文化、コスチューム、ボイス](/ja/arcanists/horropedia/profile/) |

## ステータス

| 洞察 | レベル | HP | 攻撃力 | リアル防御力 | メンタル防御力 | クリティカルテクニック |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,451 | 230 | 103 | 115 | 229 |
| 0 | 30 | 2,202 | 349 | 157 | 175 | 229 |
| 1 | 40 | 3,691 | 584 | 262 | 292 | 259 |
| 2 | 50 | 5,504 | 871 | 391 | 436 | 289 |
| 3 | 60 | 6,475 | 1,024 | 459 | 512 | 319 |

洞察のたびにレベル1の値の13.4%（切り捨て）が加わり、表の値はそれを含む。心相と共鳴はこの基礎値に上乗せされる。

## スペル

### ロジックそのまま

**ランク1**：単体攻撃。200%のメンタルダメージを与える。

**ランク2**：単体攻撃。250%のメンタルダメージを与え、さらに対象の全ての【ステータス上昇】【状態強化】を解除する。

**ランク3**：単体攻撃。450%のメンタルダメージを与え、さらに対象の全ての【ステータス上昇】【状態強化】を解除する。

### ジャグリング

**ランク1**：単体攻撃。160%のメンタルダメージを与える。対象が【ステータス上昇】【状態強化】ではない場合、追加で60%のメンタルダメージを与える。

**ランク2**：単体攻撃。240%のメンタルダメージを与える。対象が【ステータス上昇】【状態強化】ではない場合、追加で90%のメンタルダメージを与える。

**ランク3**：単体攻撃。400%のメンタルダメージを与える。対象が【ステータス上昇】【状態強化】ではない場合、追加で150%のメンタルダメージを与える。

## アルティメット：双子トリック

範囲攻撃。敵全員に300%のメンタルダメージを与える。攻撃後、対象に【危惧】を1スタック付与する。

## 伝承

**洞察 1・ジャンプスケア**：ランク2以上の【ロジックそのまま】を発動する時、追加で対象の全ての【カウンター】を解除する。

**洞察 2・ジャンプスケアⅡ**：バトル開始時、被ダメージが8%ダウンする。

**洞察 3・ジャンプスケアⅢ**：ランク2以上スペルの発動時、与ダメージが20%アップする。

| 洞察 | 最大レベル | 素材 |
| --- | --- | --- |
| 1 | 40 | 咬噛銭貨 12,000、岩の書の切れ端 ×6、マグネシウムの結晶 ×4、粗末なシルバーインゴット ×4 |
| 2 | 50 | 咬噛銭貨 30,000、岩の書の書冊 ×8、謎の骨 ×4、予言の鳥 ×3 |
| 3 | 60 | 咬噛銭貨 120,000、岩の書の全集 ×12、プラチナウィジャボード ×4、黄金の羊毛 ×2 |

## 塑造

**塑造 1**：**双子トリック**の与えるメンタルダメージが350%にアップする。

**塑造 2**：**ロジックそのまま**スペルランク1/2/3の時、与えるメンタルダメージがそれぞれ220/280/500%にアップする。

**塑造 3**：**双子トリック**の与えるメンタルダメージが400%にアップする。

**塑造 4**：**ジャグリング**スペルランク1/2/3の時、与えるメンタルダメージがそれぞれ180/270/450%にアップする。

**塑造 5**：**双子トリック**が追加で対象に【危惧】を1スタック付与する。

## 状態

- **危惧**：受けるメンタルダメージが25%アップする。（発動すると1スタック減少）
- **カウンター**：持続的なカウンター状態。攻撃を受けると効果が発動する。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Horropedia | 恐怖通 | 恐怖通 | ホラーペディア | 호러피디아 |
