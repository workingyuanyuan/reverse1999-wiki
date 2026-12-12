---
title: "APPLe"
description: "APPLeは★4の星本源の神秘学家で、メンタルダメージを与え、最も傷ついた味方を回復する。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "等量の光は残りHPが最も低い味方を、アルティメットはHP割合が最も低い味方を回復する。どちらの回復量もAPPLeの攻撃力に依存する。"
lastVerified: 2026-11-22
aliases:
  - "Apple"
art:
  - title: "Reverse: 1999 Wiki (Fandom)、File:APPLe.png"
    url: https://reverse1999.fandom.com/wiki/File:APPLe.png
  - title: "画像ファイル、2023-10-29 アップロード"
    url: https://static.wikia.nocookie.net/reverse1999/images/f/fc/APPLe.png/revision/latest?cb=20231029183031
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
  - title: "Reverse: 1999 Wiki (Fandom)、APPLe、版 88226"
    url: https://reverse1999.fandom.com/wiki/APPLe?oldid=88226
---

![APPLeの全身立ち絵](/art/characters/apple.webp)

| 項目 | 内容 |
| --- | --- |
| レア度 | ★4 |
| 本源 | 星 |
| ダメージタイプ | メンタル |
| タグ | 回復 |
| 誕生日 | 1月4日 |
| 共鳴の変調 | [T字型グループ](/ja/systems/resonance/)：通暁、誠実、亢奮、鼓舞、一意専心 |
| ゲーム内のおすすめ心相 | [長い夜話](/ja/psychubes/long-night-talk/)、[苦しい旅の途中](/ja/psychubes/take-the-hard-journey/)、[いざ出航](/ja/psychubes/lets-set-sail/) |
| 中国本土版の実装 | 2023-05-31 |
| グローバル版の実装 | 2023-10-26 |
| コスチューム | [ウッドストックのエコー](/ja/garments/events/)、[知恵の実](/ja/garments/events/) |
| プロフィール | [表紙、単品、文化、コスチューム、ボイス](/ja/arcanists/apple/profile/) |

## ステータス

| 洞察 | レベル | HP | 攻撃力 | リアル防御力 | メンタル防御力 | クリティカルテクニック |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,250 | 231 | 95 | 126 | 200 |
| 0 | 30 | 1,897 | 351 | 144 | 191 | 200 |
| 1 | 40 | 3,180 | 588 | 240 | 319 | 226 |
| 2 | 50 | 4,742 | 876 | 358 | 475 | 252 |

洞察のたびにレベル1の値の13.4%（切り捨て）が加わり、表の値はそれを含む。心相と共鳴はこの基礎値に上乗せされる。

## スペル

### 虹色の白

**ランク1**：単体攻撃。200%のメンタルダメージを与える。

**ランク2**：単体攻撃。300%のメンタルダメージを与える。

**ランク3**：単体攻撃。500%のメンタルダメージを与える。

### 等量の光

**ランク1**：単体攻撃。150%のメンタルダメージを与える。また最もHPの低い味方キャラのHPを発動者の攻撃力×40%分回復する。

**ランク2**：単体攻撃。225%のメンタルダメージを与える。また最もHPの低い味方キャラのHPを発動者の攻撃力×60%分回復する。

**ランク3**：単体攻撃。375%のメンタルダメージを与える。また最もHPの低い味方キャラのHPを発動者の攻撃力×100%分回復する。

## アルティメット：ささやかな成果

範囲攻撃。敵全員に300%のメンタルダメージを与える。また最もHP割合の低い味方キャラのHPを発動者の攻撃力×100%分回復する。

## 伝承

**洞察 1・ワイン**：ターン開始時、味方全員が各自の失ったHPの8%を回復する。

**洞察 2・ワインⅡ**：バトル開始時、回復率が10%アップする。

| 洞察 | 最大レベル | 素材 |
| --- | --- | --- |
| 1 | 40 | 咬噛銭貨 8,000、星の書の切れ端 ×4、シルバーオール ×4、精製マグネシウム ×2 |
| 2 | 50 | 咬噛銭貨 25,000、星の書の書冊 ×8、フォーチュンスペル ×5、ダブルヘッズスケルトン ×2 |

## 塑造

**塑造 1**：**ささやかな成果**の最もHP割合の低い味方のHP回復量が発動者の攻撃力×150%分にアップする。

**塑造 2**：**虹色の白**スペルランク1/2/3の時、与えるメンタルダメージがそれぞれ220/330/550%にアップする。

**塑造 3**：**等量の光**スペルランク1/2/3の時、HP回復量がそれぞれ発動者の攻撃力×56/84/140%分にアップする。

**塑造 4**：**ささやかな成果**の最もHP割合の低い味方のHP回復量が発動者の攻撃力×200%分にアップする。

**塑造 5**：**ささやかな成果**の最もHP割合の低い味方のHP回復量が発動者の攻撃力×250%分にアップする。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| APPLe | APPLe | Apple | APPLe | APPLe |
