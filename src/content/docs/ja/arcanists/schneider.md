---
title: "シュナイダー"
description: "シュナイダーはメインストーリーに登場する★5の獣本源の神秘学家で、メンタルダメージを与える。プレイアブル未実装。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "シュナイダーのスキル、プロフィール、ボイスは両方の版のクライアントのキャラクターデータにあるが、グローバル版でも中国本土版でもプレイアブルとして実装されていない。"
lastVerified: 2026-11-24
aliases:
  - "Schneider"
  - "斯奈德"
  - "슈나이더"
art:
  - title: "Reverse: 1999 Wiki (Fandom)、File:Schneider.png"
    url: https://reverse1999.fandom.com/wiki/File:Schneider.png
  - title: "画像ファイル、2023-10-25 アップロード"
    url: https://static.wikia.nocookie.net/reverse1999/images/e/ea/Schneider.png/revision/latest?cb=20231025021642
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
  - title: "Reverse: 1999 Wiki (Fandom)、Schneider、版 85053"
    url: https://reverse1999.fandom.com/wiki/Schneider?oldid=85053
  - title: "Reverse: 1999 Story Compendium、commit 32bb097：5言語の閲覧用テキスト。ストーリーのテキストの権利は Bluepoch に帰属"
    url: https://github.com/VioletWilde/Reverse1999-Story-Compendium/tree/32bb0978c14b933df871cfc60f745fd2b5af9d6c/readable/story_reader_linked
---

![シュナイダーの全身立ち絵](/art/characters/schneider.webp)

| 項目 | 内容 |
| --- | --- |
| レア度 | ★5 |
| 本源 | 獣 |
| ダメージタイプ | メンタル |
| 誕生日 | 10月22日 |
| 中国本土版の実装 | プレイアブル未実装 |
| グローバル版の実装 | プレイアブル未実装 |
| プロフィール | [表紙、単品、文化、コスチューム、ボイス](/ja/arcanists/schneider/profile/) |

## ステータス

| 洞察 | レベル | HP | 攻撃力 | リアル防御力 | メンタル防御力 | クリティカルテクニック |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,257 | 241 | 103 | 103 | 356 |
| 0 | 30 | 1,908 | 367 | 157 | 157 | 356 |
| 1 | 40 | 3,199 | 614 | 262 | 262 | 403 |
| 2 | 50 | 4,770 | 916 | 391 | 391 | 450 |
| 3 | 60 | 5,611 | 1,077 | 459 | 459 | 497 |

洞察のたびにレベル1の値の13.4%（切り捨て）が加わり、表の値はそれを含む。心相と共鳴はこの基礎値に上乗せされる。

## スペル

### 銃を持つ者

**ランク1**：単体攻撃。150%のメンタルダメージを与える。命中時、1ターンの間、対象の被ダメージを20%アップさせる。

**ランク2**：単体攻撃。230%のメンタルダメージを与える。命中すると、1ターンの間、対象の被ダメージを25%アップさせる。

**ランク3**：単体攻撃。400%のメンタルダメージを与える。命中すると、1ターンの間、対象の被ダメージを35%アップさせる。

### 罪を負う人

**ランク1**：単体攻撃。150%のメンタルダメージを与える。命中すると、1ターンの間、対象の与ダメージを20%ダウンさせる。

**ランク2**：単体攻撃。230%のメンタルダメージを与える。命中すると、1ターンの間、対象の与ダメージを25%ダウンさせる。

**ランク3**：単体攻撃。400%のメンタルダメージを与える。命中すると、1ターンの間、対象の与ダメージを35%ダウンさせる。

## アルティメット：ダークネス・ユナイテッド

範囲攻撃。敵全員に360%のメンタルダメージを与え、さらに自身のMPが1増える。

## 伝承

**洞察 1・生存の名の下に**：アルティメットの発動後、MP+1。

**洞察 2・生存の名の下にⅡ**：バトル開始時、HP吸収率が10%アップする。

**洞察 3・生存の名の下にⅢ**：味方の離脱時、MP+2。

| 洞察 | 最大レベル | 素材 |
| --- | --- | --- |
| 1 | 40 | 咬噛銭貨 12,000、獣の書の切れ端 ×6、シルバーオール ×5、リキッドテラー ×3 |
| 2 | 50 | 咬噛銭貨 30,000、獣の書の書冊 ×8、精製マグネシウム ×4、ダブルヘッズスケルトン ×3 |
| 3 | 60 | 咬噛銭貨 120,000、獣の書の全集 ×12、シルバーバレット ×5、善悪の知識の実 ×2 |

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Schneider | 斯奈德 | 斯奈德 | シュナイダー | 슈나이더 |

## ストーリーでの登場

シュナイダーはメインストーリーの次のステージでセリフがある：

- [われらの時代](/ja/story/in-our-time/)：[1ST-09 証券カーニバル](/ja/story/in-our-time/1st-09/)、[1ST-12 スイートな前菜](/ja/story/in-our-time/1st-12/)、[1ST-13 笛吹き男](/ja/story/in-our-time/1st-13/)、[1ST-14 嵐の目](/ja/story/in-our-time/1st-14/)、[1ST-15 隠し通路](/ja/story/in-our-time/1st-15/)、[1ST-16 エンジェル](/ja/story/in-our-time/1st-16/)
- [夜はやさし](/ja/story/tender-is-the-night/)：[2ND-02 マヌス・ヴェンデッタ](/ja/story/tender-is-the-night/2nd-02/)、[2ND-03 青みかん](/ja/story/tender-is-the-night/2nd-03/)、[2ND-07 グッドニュース](/ja/story/tender-is-the-night/2nd-07/)、[2ND-08 大衆文学](/ja/story/tender-is-the-night/2nd-08/)、[2ND-09 真珠と弾痕](/ja/story/tender-is-the-night/2nd-09/)、[2ND-11 ポリポーション](/ja/story/tender-is-the-night/2nd-11/)、[2ND-14 愛玩犬](/ja/story/tender-is-the-night/2nd-14/)、[2ND-15 空っぽのクローゼット](/ja/story/tender-is-the-night/2nd-15/)
- [復楽園](/ja/story/paradise-regained/)：[10TH-21 来た道の巡礼](/ja/story/paradise-regained/10th-21/)

第2章での最後のセリフは、ストームが訪れる[2ND-15 空っぽのクローゼット](/ja/story/tender-is-the-night/2nd-15/)で：

> **シュナイダー:** **あたいを忘れないで**。
>
> **シュナイダー:** あたいの右胸の鼓動を耳に刻んで。
