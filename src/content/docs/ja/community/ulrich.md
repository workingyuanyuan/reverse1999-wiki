---
title: "ウルリッヒ攻略"
description: "ウルリッヒの強さと使い方は、バージョン 4.1 で暴雨科算日记が評価した。"
aliases:
  - "Ulrich guide"
  - "烏爾里希攻略"
  - "울리히 공략"
  - "乌尔里希攻略"
appliesTo: "バージョン 4.1、中国サーバー；暴雨科算日记の攻略 1 件（Bilibili、2026-11-13 投稿、2026-12-25 確認）"
lastVerified: 2026-12-25
caveat: "どの数値と評価も、投稿者がその行の条件で、プレイしたバージョンとサーバーについて示したものである。"
sources:
  - title: "【出牌手法】4.1版本 露西/组长电能队 最新养成与出牌手法 配队/共鸣/心相/调频/站位（Bilibili、暴雨科算日记、2026-11-13）"
    url: https://www.bilibili.com/video/BV16tWi6AEB3/
  - title: "re1999-data-global、グローバル版クライアント 112.0.1112：key_binding.json（初期設定のキー）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/json/key_binding.json
  - title: "re1999-data-global、グローバル版クライアント 112.0.1112：fight_technique.json（バトルテクニックのチュートリアル）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/json/fight_technique.json
  - title: "re1999-data-global、グローバル版クライアント 112.0.1112：FightViewHandCard.lua（手札、キー、ターンの開始）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/view/FightViewHandCard.lua
  - title: "re1999-data-global、グローバル版クライアント 112.0.1112：FightOperationDataMgr.lua（行動の終了条件、敵のロック）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/model/data/FightOperationDataMgr.lua
---

## 初期設定のキー

| 操作 | マウスまたはタッチ | キーボード（PC） |
| --- | --- | --- |
| スペルまたはアルティメットを使う | カードをクリック | 1〜9。手札の左端から数える |
| カードを移動する、2枚を融合する | カードをドラッグ | なし |
| 敵をターゲットとしてロックする | 敵をクリック | Q：左へ。E：右へ |
| そのターンの行動をすべて取り消す | 行動エリアをクリック | R |

- 同じスペルで同じランクの2枚が隣り合うと、1つ上のランクの1枚に融合する。
- カードを使うのも移動するのも行動回数を1回消費し、最後の1回を使うとターンは自動で始まる（[操作方法](/ja/systems/controls/)）。

## スペルと洞察

|  | [暴雨科算日记](https://www.bilibili.com/video/BV16tWi6AEB3/) |
| --- | --- |
| 理由 | 狂想レベル4の彼が電力50を持ち、チャネルカードを2枚手札に残し、構造解析と周波数解析がどちらも付いた状態でアルティメットを撃つと、行動1回で電力を55注入する。まず30、ターン終了時に15、チャネル中に自動で使う2枚で10。 |

## 編成

|  | [暴雨科算日记](https://www.bilibili.com/video/BV16tWi6AEB3/) |
| --- | --- |
| コツ | エニグマがいない場合、投稿者は彼の電力編成を基本的に勧めない。 |

### メインアタッカーとしての電力編成

|  | 暴雨科算日记 |
| --- | --- |
| メンバー | [エニグマ](/ja/arcanists/enigma/) + [カローン](/ja/arcanists/charon/) + [ウルリッヒ](/ja/arcanists/ulrich/) + [リアンノン](/ja/arcanists/rhiannon/) |
| 注記 | 1～4番の位置はエニグマ、カローン、狂想のウルリッヒ、リアンノン。 |
| コツ | メインアタッカーとしては3ターン目にアルティメットを撃ち、2ターン以内にモキシーを5に戻し、以後はLv.1の電場だけで使う。 |
| コツ | この編成は手番に大きな余裕があり、投稿者は未完成の調律を多用して彼のスペルを作ることを勧めている。 |

| キャラクター | 心相（暴雨科算日记） | 注記 |
| --- | --- | --- |
| エニグマ | 三度目の信頼または謎の境界線 | 生存が厳しいときは4番の位置で謎の境界線。 |
| カローン | 種に囁きかけ | — |
| ウルリッヒ | 秒針の住み処 | — |
| リアンノン | 昨日の雨音は軽く | — |

## カードの使い方

|  | [暴雨科算日记](https://www.bilibili.com/video/BV16tWi6AEB3/) |
| --- | --- |
| 理由 | 塑造0のエニグマとでは上限50のためカードに回せる電力が10しか残らず、手札にチャネルカードを3枚残しても注入量は増えない。塑造1のエニグマなら増える。 |
| コツ | リアンノンのいるルーシーの編成では、1ターン目にチャネルカードを2枚、3ターン目に掛け直す。その後のアルティメットはLv.1の電場だけで使い、間にチャネルカードを1枚はさむ。 |
