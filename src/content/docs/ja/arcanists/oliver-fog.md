---
title: "オリバー・フォッグ"
description: "オリバー・フォッグは★4の星本源の神秘学家で、リアルダメージを与え、自身にシールドを張り、味方の防御を上げる。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "洞察1の伝承により、毎ターン終了時に残りHPの 15% を失う。それで得るシールドは次のターンの開始時までしか持たない。"
lastVerified: 2026-11-22
aliases:
  - "Oliver Fog"
  - "霧行者"
  - "雾行者"
  - "올리버 포그"
art:
  - title: "Reverse: 1999 Wiki (Fandom)、File:Oliver Fog.png"
    url: https://reverse1999.fandom.com/wiki/File:Oliver_Fog.png
  - title: "画像ファイル、2023-11-18 アップロード"
    url: https://static.wikia.nocookie.net/reverse1999/images/8/8b/Oliver_Fog.png/revision/latest?cb=20231118190914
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
  - title: "Reverse: 1999 Wiki (Fandom)、Oliver Fog、版 88299"
    url: https://reverse1999.fandom.com/wiki/Oliver_Fog?oldid=88299
---

![オリバー・フォッグの全身立ち絵](/art/characters/oliver-fog.webp)

| 項目 | 内容 |
| --- | --- |
| レア度 | ★4 |
| 本源 | 星 |
| ダメージタイプ | リアル |
| タグ | アタッカー、サポート |
| 誕生日 | 12月26日 |
| 共鳴の変調 | [Z字型グループ](/ja/systems/resonance/)：通暁、誠実、慈悲、泰然自若、均衡調和 |
| ゲーム内のおすすめ心相 | [アブサーディティ・ライフ](/ja/psychubes/remaining-absurdity/)、[ホップスコッチ](/ja/psychubes/hopscotch/)、[二度目の人生](/ja/psychubes/her-second-life/) |
| 中国本土版の実装 | 2023-05-31 |
| グローバル版の実装 | 2023-10-26 |
| コスチューム | [クラブで会おう](/ja/garments/events/) |
| プロフィール | [表紙、単品、文化、コスチューム、ボイス](/ja/arcanists/oliver-fog/profile/) |

## ステータス

| 洞察 | レベル | HP | 攻撃力 | リアル防御力 | メンタル防御力 | クリティカルテクニック |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,197 | 242 | 132 | 88 | 150 |
| 0 | 30 | 1,816 | 368 | 201 | 134 | 150 |
| 1 | 40 | 3,045 | 616 | 336 | 223 | 170 |
| 2 | 50 | 4,540 | 919 | 500 | 333 | 190 |

洞察のたびにレベル1の値の13.4%（切り捨て）が加わり、表の値はそれを含む。心相と共鳴はこの基礎値に上乗せされる。

## スペル

### 傘をさす時

**ランク1**：単体攻撃。160%のリアルダメージを与える。またこの攻撃時のHP吸収率が30%アップする。

**ランク2**：単体攻撃。240%のリアルダメージを与える。またこの攻撃時のHP吸収率が30%アップする。

**ランク3**：単体攻撃。400%のリアルダメージを与える。またこの攻撃時のHP吸収率が30%アップする。

### １０分後

**ランク1**：範囲バフ。2ターンの間、味方全員に【強固】を1スタック付与し、リアル防御力とメンタル防御力が10%アップする。

**ランク2**：範囲バフ。2ターンの間、味方全員に【強固】を1スタック付与し、リアル防御力とメンタル防御力が15%アップする。

**ランク3**：範囲バフ。2ターンの間、味方全員に【強固】を1スタック付与し、リアル防御力とメンタル防御力が20%アップする。

## アルティメット：想定内の無駄な仕事

単体攻撃。450%のリアルダメージを与える。またこの攻撃時の貫通率が30%アップする。

## 伝承

**洞察 1・霧の帰依**：ターン終了時、残りHPの15%を失い、今回失ったHP×150%分のシールドを次のターン開始前まで獲得する。シールドがある間は、被ダメージが20%ダウンする。

**洞察 2・霧の帰依Ⅱ**：バトル開始時、リアル防御力とメンタル防御力が10%アップする。

| 洞察 | 最大レベル | 素材 |
| --- | --- | --- |
| 1 | 40 | 咬噛銭貨 8,000、星の書の切れ端 ×4、ガタガタトゥース ×4、粗末なシルバーインゴット ×2 |
| 2 | 50 | 咬噛銭貨 25,000、星の書の書冊 ×8、精製マグネシウム ×4、予言の鳥 ×2 |

## 塑造

**塑造 1**：**想定内の無駄な仕事**の与えるリアルダメージが500%にアップする。

**塑造 2**：**傘をさす時**攻撃時のHP吸収率上昇効果が50%になる。

**塑造 3**：**想定内の無駄な仕事**による貫通率の上昇効果が40%になる。

**塑造 4**：**霧の帰依**の付与した【シールド】効果がオリバー・フォッグの失ったHPの200%分にアップする。

**塑造 5**：**想定内の無駄な仕事**による貫通率の上昇効果が50%になる。

## 状態

- **強固**：攻撃を受けた時、ダメージ軽減+25%。（発動すると1スタック減少）
- **シールド**：効果が持続している間、一定ダメージを防ぐ。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Oliver Fog | 雾行者 | 霧行者 | オリバー・フォッグ | 올리버 포그 |
