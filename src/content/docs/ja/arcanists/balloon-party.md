---
title: "バルーンパーティー"
description: "バルーンパーティーは★5の岩本源の回復役で、リアルダメージを与え、攻撃者を傷つける風船を配る。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "ゴホンゴホンがパーティーバルーンを与えるのはランク2と3だけで、ランク1ではただの範囲回復である。"
lastVerified: 2026-11-22
aliases:
  - "Balloon Party"
  - "氣球派對"
  - "气球派对"
  - "벌룬 파티"
art:
  - title: "Reverse: 1999 Wiki (Fandom)、File:Balloon Party.png"
    url: https://reverse1999.fandom.com/wiki/File:Balloon_Party.png
  - title: "画像ファイル、2023-10-24 アップロード"
    url: https://static.wikia.nocookie.net/reverse1999/images/9/9d/Balloon_Party.png/revision/latest?cb=20231024175558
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
  - title: "Reverse: 1999 Wiki (Fandom)、Balloon Party、版 84955"
    url: https://reverse1999.fandom.com/wiki/Balloon_Party?oldid=84955
---

![バルーンパーティーの全身立ち絵](/art/characters/balloon-party.webp)

| 項目 | 内容 |
| --- | --- |
| レア度 | ★5 |
| 本源 | 岩 |
| ダメージタイプ | リアル |
| タグ | 回復 |
| 誕生日 | 4月14日 |
| 共鳴の変調 | [U字型グループ](/ja/systems/resonance/)：亢奮、満足、沈静、節制、泰然自若 |
| ゲーム内のおすすめ心相 | [勇ましい者の言葉](/ja/psychubes/the-fighters-best-wishes/) |
| 中国本土版の実装 | 2023-05-31 |
| グローバル版の実装 | 2023-10-26 |
| コスチューム | [銀翅の唄](/ja/garments/pass/) |
| プロフィール | [表紙、単品、文化、コスチューム、ボイス](/ja/arcanists/balloon-party/profile/) |

## ステータス

| 洞察 | レベル | HP | 攻撃力 | リアル防御力 | メンタル防御力 | クリティカルテクニック |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,520 | 218 | 144 | 106 | 170 |
| 0 | 30 | 2,307 | 332 | 218 | 161 | 170 |
| 1 | 40 | 3,866 | 556 | 366 | 269 | 192 |
| 2 | 50 | 5,765 | 829 | 545 | 401 | 214 |
| 3 | 60 | 6,783 | 975 | 641 | 472 | 236 |

洞察のたびにレベル1の値の13.4%（切り捨て）が加わり、表の値はそれを含む。心相と共鳴はこの基礎値に上乗せされる。

## スペル

### ピニャータ

**ランク1**：単体攻撃。160%のリアルダメージを与える。自身が【パーティーバルーン】または【イノセントバルーン】を所有している場合、この攻撃時の貫通率が50%アップする。

**ランク2**：単体攻撃。240%のリアルダメージを与える。自身が【パーティーバルーン】または【イノセントバルーン】を所有している場合、この攻撃時の貫通率が50%アップする。

**ランク3**：単体攻撃。400%のリアルダメージを与える。自身が【パーティーバルーン】または【イノセントバルーン】を所有している場合、この攻撃時の貫通率が50%アップする。

### ゴホンゴホン

**ランク1**：範囲回復。味方全員が失ったHPの25%を回復する。

**ランク2**：範囲回復。味方全員が失ったHPの30%を回復し、さらに【パーティーバルーン】を1個獲得する。

**ランク3**：範囲回復。味方全員が失ったHPの40%を回復し、さらに【パーティーバルーン】を2個獲得する。

## アルティメット：いい子と悪い大人

範囲攻撃。敵全員に250%のリアルダメージを与える。また味方全員は【イノセントバルーン】と【パーティーバルーン】をそれぞれ1個獲得する。さらに最もHP割合の低い味方キャラが失ったHPの10%を回復する。

## 伝承

**洞察 1・パンパンバルーン**：ターン開始時、【パーティーバルーン】を1個獲得する。（最大3回まで発動）

**洞察 2・パンパンバルーンⅡ**：バトル開始時、回復率が10%アップする。

**洞察 3・パンパンバルーンⅢ**：ターン開始時に獲得した【パーティーバルーン】の効果がバトル終了時まで続く。

| 洞察 | 最大レベル | 素材 |
| --- | --- | --- |
| 1 | 40 | 咬噛銭貨 12,000、岩の書の切れ端 ×6、シルバーオール ×5、リキッドテラー ×3 |
| 2 | 50 | 咬噛銭貨 30,000、岩の書の書冊 ×8、精製マグネシウム ×4、ダブルヘッズスケルトン ×3 |
| 3 | 60 | 咬噛銭貨 120,000、岩の書の全集 ×12、シルバーバレット ×5、善悪の知識の実 ×2 |

## 塑造

**塑造 1**：**いい子と悪い大人**発動後、最もHP割合の低い味方のHP回復量が失ったHPの20%分にアップする。

**塑造 2**：**ピニャータ**発動時、自身が【パーティーバルーン】または【イノセントバルーン】を所有している場合、貫通率の上昇効果が70%になる。

**塑造 3**：**ゴホンゴホン**スペルランク1/2/3の時、味方全員のHP回復量がそれぞれ失ったHPの30/35/45%分にアップする。

**塑造 4**：**いい子と悪い大人**の与えるリアルダメージが300%にアップする。

**塑造 5**：**いい子と悪い大人**発動後、最もHP割合の低い味方のHP回復量が失ったHPの30%分にアップする。

## 状態

- **パーティーバルーン**：攻撃者にバルーンパーティーのリアル防御力×100%のジェネシスダメージを与える。（発動すると1スタック減少）
- **イノセントバルーン**：ダメージ軽減+25%。攻撃を受けると失ったHPの20%を回復する。（発動すると1スタック減少）

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Balloon Party | 气球派对 | 氣球派對 | バルーンパーティー | 벌룬 파티 |
