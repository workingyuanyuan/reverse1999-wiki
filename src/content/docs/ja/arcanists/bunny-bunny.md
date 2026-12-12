---
title: "バニーバニー"
description: "バニーバニーは★4の獣本源の神秘学家で、リアルダメージを与え、味方全体の回復とデバフ解除を行う。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "スイートグローブが重傷を付与するのはランク2からで、ランク1では通常の攻撃のみである。"
lastVerified: 2026-11-22
aliases:
  - "Bunny Bunny"
  - "芭妮芭妮"
  - "바니바니"
art:
  - title: "Reverse: 1999 Wiki (Fandom)、File:Bunny Bunny.png"
    url: https://reverse1999.fandom.com/wiki/File:Bunny_Bunny.png
  - title: "画像ファイル、2023-11-02 アップロード"
    url: https://static.wikia.nocookie.net/reverse1999/images/d/d1/Bunny_Bunny.png/revision/latest?cb=20231102064251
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
  - title: "Reverse: 1999 Wiki (Fandom)、Bunny Bunny、版 88272"
    url: https://reverse1999.fandom.com/wiki/Bunny_Bunny?oldid=88272
---

![バニーバニーの全身立ち絵](/art/characters/bunny-bunny.webp)

| 項目 | 内容 |
| --- | --- |
| レア度 | ★4 |
| 本源 | 獣 |
| ダメージタイプ | リアル |
| タグ | 回復、デバフ解除 |
| 誕生日 | 11月6日 |
| 共鳴の変調 | [Z字型グループ](/ja/systems/resonance/)：通暁、誠実、慈悲、泰然自若、均衡調和 |
| ゲーム内のおすすめ心相 | [美しい新世界](/ja/psychubes/brave-new-world/)、[ホップスコッチ](/ja/psychubes/hopscotch/)、[二度目の人生](/ja/psychubes/her-second-life/) |
| 中国本土版の実装 | 2023-05-31 |
| グローバル版の実装 | 2023-10-26 |
| コスチューム | [給仕の一日](/ja/garments/events/) |
| プロフィール | [表紙、単品、文化、コスチューム、ボイス](/ja/arcanists/bunny-bunny/profile/) |

## ステータス

| 洞察 | レベル | HP | 攻撃力 | リアル防御力 | メンタル防御力 | クリティカルテクニック |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,303 | 236 | 109 | 91 | 250 |
| 0 | 30 | 1,978 | 358 | 166 | 139 | 250 |
| 1 | 40 | 3,315 | 599 | 277 | 232 | 283 |
| 2 | 50 | 4,943 | 893 | 413 | 346 | 316 |

洞察のたびにレベル1の値の13.4%（切り捨て）が加わり、表の値はそれを含む。心相と共鳴はこの基礎値に上乗せされる。

## スペル

### カスタムボトル

**ランク1**：単体攻撃。160%のリアルダメージを与える。またこの攻撃時のクリティカル率とクリティカルダメージが25%アップする。

**ランク2**：単体攻撃。240%のリアルダメージを与える。またこの攻撃時のクリティカル率とクリティカルダメージが25%アップする。

**ランク3**：単体攻撃。400%のリアルダメージを与える。またこの攻撃時のクリティカル率とクリティカルダメージが25%アップする。

### スイートグローブ

**ランク1**：単体攻撃。200%のリアルダメージを与える。

**ランク2**：単体攻撃。250%のリアルダメージを与える。命中時、対象に2ターンの【重傷】状態を付与する。

**ランク3**：単体攻撃。400%のリアルダメージを与える。命中時、対象に3ターンの【重傷】状態を付与する。

## アルティメット：バニーガールの勲章

範囲回復。味方全員の【ステータス低下】【状態異常】【行動阻害】を解除し、発動者の攻撃力×200%分のHPを回復する。

## 伝承

**洞察 1・ベストスタッフ**：バトル開始時、敵全員に2ターンの【親切なおもてなし】状態を付与する。（最大1回まで発動）

**洞察 2・ベストスタッフⅡ**：バトル開始時、クリティカルダメージが15%アップする。

| 洞察 | 最大レベル | 素材 |
| --- | --- | --- |
| 1 | 40 | 咬噛銭貨 8,000、獣の書の切れ端 ×4、シルバーオール ×4、精製マグネシウム ×2 |
| 2 | 50 | 咬噛銭貨 25,000、獣の書の書冊 ×8、フォーチュンスペル ×5、ダブルヘッズスケルトン ×2 |

## 塑造

**塑造 1**：**バニーガールの勲章**の味方全員のHP回復量が発動者の攻撃力×220%分にアップする。

**塑造 2**：**カスタムボトル**攻撃時のクリティカル率とクリティカルダメージの上昇効果が30%になる。

**塑造 3**：**スイートグローブ**の与えるリアルダメージがそれぞれ220/280/450%にアップする。

**塑造 4**：**バニーガールの勲章**の味方全員のHP回復量が発動者の攻撃力×240%分にアップする。

**塑造 5**：**バニーガールの勲章**の味方全員のHP回復量が発動者の攻撃力×260%分にアップする。

## 状態

- **重傷**：被回復効果-50%。
- **行動阻害**：気絶、石化、悪夢、氷結、武装解除、沈黙、封印など、キャラクターの行動を阻害する効果。
- **親切なおもてなし**：クリティカル耐性率とクリティカル防御力-25%。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Bunny Bunny | 芭妮芭妮 | 芭妮芭妮 | バニーバニー | 바니바니 |
