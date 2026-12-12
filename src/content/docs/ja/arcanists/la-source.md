---
title: "ララ・ファウンテン"
description: "ララ・ファウンテンは★3の木本源の回復役で、メンタルダメージを与え、アルティメットで敵1体のモキシーを減らす。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "2つのスペルはいずれも「春の妖精」の名を持ち、敵2体への攻撃には鉤括弧が付き、味方全体の回復には付かない。"
lastVerified: 2026-11-22
aliases:
  - "La Source"
  - "拉拉泉"
  - "라 수르스"
art:
  - title: "Reverse: 1999 Wiki (Fandom)、File:La Source.png"
    url: https://reverse1999.fandom.com/wiki/File:La_Source.png
  - title: "画像ファイル、2023-11-17 アップロード"
    url: https://static.wikia.nocookie.net/reverse1999/images/1/1f/La_Source.png/revision/latest?cb=20231117121826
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
  - title: "Reverse: 1999 Wiki (Fandom)、La Source、版 88258"
    url: https://reverse1999.fandom.com/wiki/La_Source?oldid=88258
---

![ララ・ファウンテンの全身立ち絵](/art/characters/la-source.webp)

| 項目 | 内容 |
| --- | --- |
| レア度 | ★3 |
| 本源 | 木 |
| ダメージタイプ | メンタル |
| タグ | 回復 |
| 誕生日 | 1月29日 |
| 共鳴の変調 | [T字型グループ](/ja/systems/resonance/)：通暁、誠実、亢奮、鼓舞、一意専心 |
| ゲーム内のおすすめ心相 | [自業自得](/ja/psychubes/you-deserve-it/)、[苦しい旅の途中](/ja/psychubes/take-the-hard-journey/)、[いざ出航](/ja/psychubes/lets-set-sail/) |
| 中国本土版の実装 | 2023-05-31 |
| グローバル版の実装 | 2023-10-26 |
| コスチューム | [二律背反](/ja/garments/events/) |
| プロフィール | [表紙、単品、文化、コスチューム、ボイス](/ja/arcanists/la-source/profile/) |

## ステータス

| 洞察 | レベル | HP | 攻撃力 | リアル防御力 | メンタル防御力 | クリティカルテクニック |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,206 | 232 | 99 | 104 | 139 |
| 0 | 30 | 1,831 | 352 | 150 | 158 | 139 |
| 1 | 40 | 3,069 | 590 | 252 | 265 | 157 |
| 2 | 50 | 4,576 | 879 | 376 | 394 | 175 |

洞察のたびにレベル1の値の13.4%（切り捨て）が加わり、表の値はそれを含む。心相と共鳴はこの基礎値に上乗せされる。

## スペル

### 「春の妖精」

**ランク1**：範囲攻撃。敵2体に150%のメンタルダメージを与える。

**ランク2**：範囲攻撃。敵2体に225%のメンタルダメージを与える。

**ランク3**：範囲攻撃。敵2体に375%のメンタルダメージを与える。

### 春の妖精

**ランク1**：範囲回復。味方全員のHPを発動者の攻撃力×80%分回復する。

**ランク2**：範囲回復。味方全員のHPを発動者の攻撃力×120%分回復する。

**ランク3**：範囲回復。味方全員のHPを発動者の攻撃力×200%分回復する。

## アルティメット：別バージョンの伝説

単体攻撃。400%のメンタルダメージを与える。命中時、対象のMP-2。

## 伝承

**洞察 1・後悔の薬**：バトル開始後、最も攻撃力の高い敵に3ターンの【叶わぬ願い】状態を付与する。（最大1回まで発動）

**洞察 2・後悔の薬Ⅱ**：バトル開始時、再生率が10%アップする。

| 洞察 | 最大レベル | 素材 |
| --- | --- | --- |
| 1 | 40 | 咬噛銭貨 5,000、木の書の切れ端 ×2、シルバーオール ×2 |
| 2 | 50 | 咬噛銭貨 20,000、木の書の書冊 ×4、フォーチュンスペル ×2、ダブルヘッズスケルトン ×2 |

## 塑造

**塑造 1**：**別バージョンの伝説**が追加でMPを1減らす。

**塑造 2**：「**春の妖精**」スペルランク1/2/3の時、与えるメンタルダメージがそれぞれ165/245/400%にアップする。

**塑造 3**：**別バージョンの伝説**が追加でMPを1減らす。

**塑造 4**：**春の妖精**スペルランク1/2/3の時、味方全員のHP回復量がそれぞれ発動者の攻撃力×90/135/220%分にアップする。

**塑造 5**：**別バージョンの伝説**が追加でMPを1減らす。

## 状態

- **叶わぬ願い**：ダメージボーナス-20%。ダメージ軽減-20%。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| La Source | 拉拉泉 | 拉拉泉 | ララ・ファウンテン | 라 수르스 |
