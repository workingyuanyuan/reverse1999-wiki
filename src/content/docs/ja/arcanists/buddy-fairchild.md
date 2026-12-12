---
title: "もぐナッツ"
description: "もぐナッツは★5の木本源の神秘学家で、リアルダメージを与え、スタックをためて強力なアルティメットを放つ。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "もぐナッツのアルティメットは持つ友情の勲章を常にすべて消費し、10スタック以上消費したときだけ確定クリティカルになる。"
lastVerified: 2026-11-22
aliases:
  - "Buddy Fairchild"
  - "嚼嚼松果"
  - "버디 페어차일드"
art:
  - title: "Reverse: 1999 Wiki (Fandom)、File:Buddy Fairchild.png"
    url: https://reverse1999.fandom.com/wiki/File:Buddy_Fairchild.png
  - title: "画像ファイル、2025-05-16 アップロード"
    url: https://static.wikia.nocookie.net/reverse1999/images/f/ff/Buddy_Fairchild.png/revision/latest?cb=20250516021508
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
  - title: "Reverse: 1999 Wiki (Fandom)、Buddy Fairchild、版 84963"
    url: https://reverse1999.fandom.com/wiki/Buddy_Fairchild?oldid=84963
  - title: "【重返未来1999】一个大招！上千倍率！嚼嚼松果全面评测丨机制详解 出牌思路 配队方案 心相＆共鸣（Bilibili、春风满马、2025-05-20）"
    url: https://www.bilibili.com/video/BV1X9JbzqE7P/
---

![もぐナッツの全身立ち絵](/art/characters/buddy-fairchild.webp)

| 項目 | 内容 |
| --- | --- |
| レア度 | ★5 |
| 本源 | 木 |
| ダメージタイプ | リアル |
| タグ | アタッカー、アルティメット |
| 誕生日 | 5月20日 |
| 共鳴の変調 | [Z字型グループ](/ja/systems/resonance/)：通暁、誠実、慈悲、泰然自若、均衡調和 |
| ゲーム内のおすすめ心相 | [終わらないQ&A](/ja/psychubes/never-ending-q-a/)、[除霊パートナー](/ja/psychubes/your-friendly-exorcist/) |
| 中国本土版の実装 | 2025-05-15 |
| グローバル版の実装 | 2025-09-19 |
| プロフィール | [表紙、単品、文化、コスチューム、ボイス](/ja/arcanists/buddy-fairchild/profile/) |

## ステータス

| 洞察 | レベル | HP | 攻撃力 | リアル防御力 | メンタル防御力 | クリティカルテクニック |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,552 | 246 | 123 | 116 | 300 |
| 0 | 30 | 2,356 | 374 | 187 | 176 | 300 |
| 1 | 40 | 3,949 | 626 | 313 | 294 | 340 |
| 2 | 50 | 5,889 | 933 | 467 | 438 | 380 |
| 3 | 60 | 6,927 | 1,097 | 549 | 515 | 420 |

洞察のたびにレベル1の値の13.4%（切り捨て）が加わり、表の値はそれを含む。心相と共鳴はこの基礎値に上乗せされる。

## スペル

### 大自然の恵み

**ランク1**：単体攻撃。200%のリアルダメージを与え、自身が【友情の勲章】を2スタック獲得する。

**ランク2**：単体攻撃。300%のリアルダメージを与え、自身が【友情の勲章】を3スタック獲得する。

**ランク3**：単体攻撃。500%のリアルダメージを与え、自身が【友情の勲章】を4スタック獲得する。

### 動物たちの模範

**ランク1**：自己バフ。【友情の勲章】を5スタック獲得する。【友情の勲章】のスタック数が上限を超えた場合、追加でMP+1。

**ランク2**：自己バフ。【友情の勲章】を7スタック獲得する。【友情の勲章】のスタック数が上限を超えた場合、追加でMP+1。

**ランク3**：自己バフ。【友情の勲章】を10スタック獲得する。【友情の勲章】のスタック数が上限を超えた場合、追加でMP+1。

## アルティメット：極地ナッツ先遣隊

範囲攻撃。敵全員に300%のリアルダメージを与える。全ての【友情の勲章】を消費し、消費した1スタックにつき追加で50%のリアルダメージを与える。10スタック以上消費した場合、この攻撃時、必ずクリティカルが発生する。攻撃後、3ターンの間、味方全員の与ダメージが30%アップする。

## 伝承

**洞察 1・もふもふ軍曹**：味方がアルティメットを発動した時、自身が【友情の勲章】を2スタック獲得する。

**洞察 2・もふもふ軍曹Ⅱ**：バトル開始時、攻撃力が5%アップする。

**洞察 3・もふもふ軍曹Ⅲ**：ターン開始時、自身の【友情の勲章】が10スタック以上の場合、MP+1、当該ターン中に自身が行動回数を消費せずにアルティメットを発動できる。

| 洞察 | 最大レベル | 素材 |
| --- | --- | --- |
| 1 | 40 | 咬噛銭貨 12,000、木の書の切れ端 ×6、砕けた骨 ×4、フォーチュンスペル ×4 |
| 2 | 50 | 咬噛銭貨 30,000、木の書の書冊 ×8、精製マグネシウム ×4、翼のカギ ×3 |
| 3 | 60 | 咬噛銭貨 120,000、木の書の全集 ×12、ブギーマン ×4、善悪の知識の実 ×2 |

## 塑造

**塑造 1**：**極地ナッツ先遣隊**の消費した【友情の勲章】1スタックにつき、追加で与えるリアルダメージが75%にアップする。

**塑造 2**：**極地ナッツ先遣隊**の与えるリアルダメージが400%にアップする。

**塑造 3**：**極地ナッツ先遣隊**が味方全員に付与する与ダメージ上昇効果が45%になる。

**塑造 4**：**極地ナッツ先遣隊**の与えるリアルダメージが500%にアップする。

**塑造 5**：**極地ナッツ先遣隊**の消費した【友情の勲章】1スタックにつき、追加で与えるリアルダメージが100%にアップする。

## 状態

- **友情の勲章**：攻撃力+3%。（最大10スタック）

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Buddy Fairchild | 嚼嚼松果 | 嚼嚼松果 | もぐナッツ | 버디 페어차일드 |

## 仕様の詳細

- バージョン 2.8 では、友情の勲章は特殊の状態で、解除できない。[^1]
- バージョン 2.8 では、そのターンに使えるスペルは前のターンの終了時に得たものであるため、ターン開始時に洞察 3 で[もぐナッツ](/ja/arcanists/buddy-fairchild/)が最後の 1 MP を得ても、そのターン中にアルティメットは得られない。[^1]
- バージョン 2.8 では、[サーベス](/ja/arcanists/hissabeth/)がアルティメットとみなされるシャシャー！を使った時も、洞察 1 で友情の勲章のスタックを得る。[^1]
- バージョン 2.8 では、迷想の海の 250M と 300M の味方キャラ、および背后灵がアルティメットを発動した時も、洞察 1 で友情の勲章のスタックを得る。[^1]

[^1]: [【重返未来1999】一个大招！上千倍率！嚼嚼松果全面评测丨机制详解 出牌思路 配队方案 心相＆共鸣（Bilibili、春风满马、2025-05-20）](https://www.bilibili.com/video/BV1X9JbzqE7P/)
