---
title: "조작법"
description: "리버스: 1999 조작: 카드를 클릭해 시전하고 드래그해 옮기거나 융합한다. PC에서는 1~9 키로 패를 쓴다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 112.0.1112와 중국 본토 클라이언트 113.0.1455. 키는 PC 클라이언트 기준"
caveat: "마지막 행동을 쓰면 턴이 저절로 시작되고 그 뒤에는 취소할 수 없다. 턴을 끝내는 키는 없다. 키는 PC 클라이언트의 기본값이며 대부분 플레이어가 바꿀 수 있다."
lastVerified: 2026-12-23
aliases:
  - "Controls"
  - "操作方法"
  - "Keybinds"
  - "Hotkeys"
  - "按鍵"
  - "快速鍵"
  - "按键"
  - "快捷键"
  - "キー設定"
  - "단축키"
  - "End turn"
sources:
  - title: "re1999-data-global, 글로벌 클라이언트 112.0.1112: key_binding.json(기본 키)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/json/key_binding.json
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1455: key_binding.json(기본 키)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/4ebd80c77aa9a039c66af13dfede16aba3404620/data/json/key_binding.json
  - title: "re1999-data-global, 글로벌 클라이언트 112.0.1112: key_block.json(지정할 수 없는 키)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/json/key_block.json
  - title: "re1999-data-global, 글로벌 클라이언트 112.0.1112: fight_technique.json(전투 기술 튜토리얼)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/json/fight_technique.json
  - title: "re1999-data-global, 글로벌 클라이언트 112.0.1112: guide_step.json(튜토리얼 단계)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/json/guide_step.json
  - title: "re1999-data-global, 글로벌 클라이언트 112.0.1112: loading_text.json(작전 매뉴얼 팁)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/json/loading_text.json
  - title: "re1999-data-global, 글로벌 클라이언트 112.0.1112: open.json(기능별 해금 스테이지)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/json/open.json
  - title: "re1999-data-global, 글로벌 클라이언트 112.0.1112: language_prefab.json(화면의 표기)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/json/language_prefab.json
  - title: "re1999-data-global, 글로벌 클라이언트 112.0.1112: FightViewHandCard.lua(패, 키, 턴 시작)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/view/FightViewHandCard.lua
  - title: "re1999-data-global, 글로벌 클라이언트 112.0.1112: FightViewHandCardItem.lua(카드 클릭, 드래그, 길게 누르기)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/view/FightViewHandCardItem.lua
  - title: "re1999-data-global, 글로벌 클라이언트 112.0.1112: FightViewPlayCardItem.lua(행동 취소)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/view/FightViewPlayCardItem.lua
  - title: "re1999-data-global, 글로벌 클라이언트 112.0.1112: FightSkillSelectView.lua(적 고정)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/view/FightSkillSelectView.lua
  - title: "re1999-data-global, 글로벌 클라이언트 112.0.1112: FightViewClothSkill.lua(튜닝)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/view/FightViewClothSkill.lua
  - title: "re1999-data-global, 글로벌 클라이언트 112.0.1112: FightQuitTipView.lua(일시 정지 메뉴)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/view/FightQuitTipView.lua
  - title: "re1999-data-global, 글로벌 클라이언트 112.0.1112: FightAutoBtnView.lua(자동 전투)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/view/FightAutoBtnView.lua
  - title: "re1999-data-global, 글로벌 클라이언트 112.0.1112: FightModel.lua(전투 배속)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/model/FightModel.lua
  - title: "re1999-data-global, 글로벌 클라이언트 112.0.1112: FightOperationDataMgr.lua(행동 종료 조건, 적 고정)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/model/data/FightOperationDataMgr.lua
  - title: "re1999-data-global, 글로벌 클라이언트 112.0.1112: FightOperationItemData.lua(카드의 대상)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/model/data/FightOperationItemData.lua
  - title: "re1999-data-global, 글로벌 클라이언트 112.0.1112: FightCardDataHelper.lua(행동 횟수 소모와 융합 조건)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/model/datahelper/FightCardDataHelper.lua
  - title: "re1999-data-global, 글로벌 클라이언트 112.0.1112: FightEntityMO.lua(행동별 열정)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/model/mo/FightEntityMO.lua
  - title: "re1999-data-global, 글로벌 클라이언트 112.0.1112: StoryDialogAdapter.lua(스토리의 키)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/pcInput/activityAdapter/StoryDialogAdapter.lua
  - title: "re1999-data-global, 글로벌 클라이언트 112.0.1112: KeyMapAlertView.lua(키 변경)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/settings/view/KeyMapAlertView.lua
  - title: "【重返未来1999】放弃燃烧？可燃点0塑造全面评测丨机制详解 技能解析 循环建议(Bilibili, 春风满马, 2023-11-30)"
    url: https://www.bilibili.com/video/BV1pb4y1M7Mp/
---
## 전투 키

| 동작 | 마우스 또는 터치 | 키보드(PC) |
| --- | --- | --- |
| 주문 또는 최종 술식 시전 | 카드를 클릭 | 1~9: 패의 왼쪽 끝부터 센 카드의 자리 |
| 카드를 선택하고 상세 보기 | 카드를 길게 누르기. 글로벌판은 우클릭도 가능 | A: 왼쪽으로 한 장. D: 오른쪽으로 한 장 |
| 선택한 카드 시전 | 카드를 클릭 | 스페이스 |
| 카드 이동, 두 장 융합 | 카드를 새 자리로 드래그 | 없음 |
| 이번 턴의 모든 행동 취소 | 행동 구역을 클릭 | R |
| 적을 목표로 고정 | 적을 클릭 | Q: 왼쪽의 다음 적. E: 오른쪽의 다음 적 |
| 적의 상세 보기 | 적을 길게 누르기. 글로벌판은 우클릭도 가능 | Tab(적군 및 아군 정보) |
| 튜닝 열기, 닫기 | 아이콘을 클릭 | 왼쪽 Ctrl |
| 튜닝을 연 상태에서 스킬 1, 2 시전 | 스킬을 클릭 | W, S |
| 자동 전투 켜기, 끄기 | 버튼을 클릭 | F2 |
| 전투 배속 | 버튼을 클릭 | F1 |
| 일시 정지 메뉴 열기(전투 진행, 다시 시작, 전투 퇴장, 튜토리얼) | 버튼을 클릭 | G(‘정보’ 탭) 또는 Esc |
| 확인 창에서 확인, 취소 | 버튼을 클릭 | Enter, Esc |

- 숫자는 카드가 아니라 자리를 뜻한다. 카드가 패를 떠나면 남은 카드는 왼쪽부터 다시 센다.
- 선택한 카드가 없을 때 A는 패의 왼쪽 끝부터, D는 오른쪽 끝부터 선택한다.
- 턴이 진행되는 동안, 자동 전투 중, 행동 재현 중에는 카드 키가 작동하지 않는다. 다른 창이 열려 있거나 튜토리얼 단계가 진행 중이면 전투 키는 모두 작동하지 않는다.
- 아군 한 명에게 쓰는 주문은 아군 창을 연다. 효과를 받을 캐릭터를 클릭한다.
- 튜닝은 타임키퍼의 열정을 소모한다. 이 열정은 팀이 주문을 시전하거나 옮기거나 융합할 때, 그리고 매 턴 쌓인다. 이번 턴에 아직 행동하지 않았을 때만 쓸 수 있으며, 행동한 뒤에는 먼저 취소해야 한다(R).
- 일시 정지 메뉴가 열린 상태에서 Enter를 누르면 다시 묻지 않고 바로 전투에서 나간다. Esc는 메뉴를 닫고 전투로 돌아간다.

## 한 턴의 순서

1. 행동 구역의 빈 슬롯을 센다. 슬롯 하나가 이번 턴의 행동 1회이다.
2. 적 하나를 고정한다. 그 적에게 영감이 유리한 카드에는 「상성」 표식이 붙는다. 카드는 시전한 순간에 고정되어 있던 적에게 가므로, 한 턴의 카드로 서로 다른 적을 노릴 수 있다. 고정은 그 적이 쓰러지거나 다른 적을 클릭할 때까지 이어진다.
3. 빈 슬롯이 찰 때까지 주문을 시전하고 옮기고 융합한다. 행동이 1회 이상 남아 있으면 행동 구역을 클릭할 때 마지막 하나가 아니라 이번 턴의 행동이 모두 취소된다.
4. 마지막 행동을 쓰거나 패에 시전할 수 있는 카드가 없으면 턴이 저절로 시작된다. 주문을 시전하지 않고 넘기려면 카드를 옮긴다. 이동은 행동을 쓰고 열정을 준다.

## 행동별 행동 횟수와 열정

| 행동 | 쓰는 행동 횟수 | 카드 주인의 열정 |
| --- | --- | --- |
| 주문 시전 | 1 | +1 |
| 최종 술식 시전 | 1 | 소모 |
| 카드 이동 | 1 | +1 |
| 두 장 융합 | 0 | +1 |

일부 캐릭터의 능력은 이 수치를 바꾸며, 8명은 열정 대신 다른 자원을 채운다([전투 기본](/ko/systems/combat/)).

## 카드 융합

- 같은 캐릭터의 같은 주문이고 단계도 같은 두 장이 나란히 놓이면 한 단계 높은 한 장으로 융합된다. 최고는 3단계이다.
- 나란히 놓는 방법은 두 가지다. 한 장을 다른 한 장 옆으로 드래그하거나, 사이에 있는 카드를 시전한다. 빈틈이 메워지면 두 장이 융합되고 행동은 더 들지 않는다.
- 최종 술식은 융합되지 않는다.

## 최종 술식을 시전할 수 있는 때

- 캐릭터의 열정이 가득 차면 다음 턴이 시작될 때 최종 술식 카드가 패에 들어온다. 시전 방법은 다른 카드와 같다.
- 시전하기 전에 열정이 줄면 그 카드는 패에서 사라진다.

## 자동 전투, 행동 재현, 배속

| 기능 | 사용 방법 | 내용 | 해금 스테이지 |
| --- | --- | --- | --- |
| 자동 전투 | 전투 중 F2 또는 버튼. 다시 누르면 꺼진다 | 이번 턴에 남은 행동을 쓰고 다음 턴들도 진행한다. 손으로 주문을 시전할 수 없다. 적을 클릭하면 목표가 되고, 다시 클릭하면 풀린다. 쓸 수 없는 스테이지도 있다 | 1ST-11 |
| 행동 재현 | 클리어한 스테이지의 편제 화면에 있는 버튼 | 지난번 클리어한 편제로 같은 지시를 되풀이하며, 둘 다 바꿀 수 없다. 모든 목표를 달성해 클리어하면 기록이 저장되지만, 스토리 스테이지의 첫 클리어는 제외된다. 배율을 올리면 드롭과 소모하는 활성이 같은 배수로 늘어난다. 쓸 수 없는 스테이지도 있다 | 1ST-11 |
| 전투 배속 | 전투 중 F1 또는 버튼 | X1과 X2를 바꾼다. 일부 모드에는 X3도 있다 | 1ST-01 |

## 전투 밖의 키

| 화면 | 키 |
| --- | --- |
| 메인 화면 | F1: 유후 주크박스; F2: 이벤트; 백쿼트: 개인 프로필; E: 우편; Q: 임무; B: 창고; R: 은행; Tab: 설정; 왼쪽 Ctrl: UI 숨기기; I: 이벤트 탭; H: 이벤트 메인 화면; Enter: 스토리; W: 끝없는 황무지; C: 캐릭터; S: 모집 |
| 세 번째 문 | W, A, S, D: 이동; M: 지도 on/off; B: 아이템 창 on/off; 1~9: 아이템 1번부터 9번까지; G: ‘정보’ 탭; Tab: 사라진 과거 |
| 끝없는 황무지 | G: ‘정보’ 탭; F1: 톱니 동전 수령; F2: 미세입자 수령; F3: 캐릭터 신뢰 상승; 왼쪽 Ctrl: UI 숨기기; 스페이스: 고대 로비; R: 구매; Tab: 배치 방안; C: 캐릭터 배치; Enter: 황무지 편집; W, A, S, D: 시점 이동; Q: 시계 방향 회전; E: 반시계 방향 회전 |
| 스토리 | F1: 자동 재생; F2: 건너뛰기; 1~3: 대답 선택 |

## 키 변경

- PC 클라이언트의 메인 화면에서 Tab을 누르고 첫 번째 탭 「키 설정」을 연다. 탭 안의 키는 메인 화면, 세 번째 문, 전투 화면, 끝없는 황무지로 나뉘어 있다.
- 키를 클릭하고 새 키를 누른 뒤 확인한다. 같은 화면의 다른 동작이 그 키를 쓰고 있으면 두 동작의 키가 서로 바뀐다.
- 모든 화면의 Esc와 전투 및 세 번째 문의 1~9는 바꿀 수도, 다른 동작에 지정할 수도 없다. 스토리와 확인 창의 키도 고정이며 이 탭에 나오지 않는다.
- 같은 탭의 「키 알림」을 켜면 화면에 각 키가 표시된다. 처음에는 꺼져 있다.

## 플레이어가 쓰는 카드 용어

| 표기 | 뜻 | 조작 |
| --- | --- | --- |
| 小技能, 小牌(작은 기술) | 최종 술식이 아닌 일반 주문 | 카드를 클릭한다 |
| 大招, 开大(큰 기술) | 최종 술식 | 패에 들어온 카드를 클릭한다 |
| 1阶, 2阶, 3阶(단계) | 카드의 단계 | 1단계 두 장을 융합하면 2단계, 2단계 두 장을 융합하면 3단계 |
| 合牌, 合成, 升阶(융합) | 두 장을 한 단계 높은 한 장으로 만들기 | 같은 카드 옆으로 드래그하거나 사이의 카드를 시전한다 |
| 攒牌, 扣(아끼기) | 카드를 나중 턴까지 남기기 | 다른 카드에 행동을 쓴다 |
| 过牌(패 순환) | 새 카드가 들어올 자리 비우기 | 패를 시전하거나 융합한다 |
| 牌权(낼 수 있는 장수) | 팀이 한 턴에 쓸 수 있는 행동 횟수 | 빈 슬롯을 센다 |
| 21112, 21212 | 한 캐릭터의 두 주문을 시전하는 순서. [스파토데아](/ko/arcanists/spathodea/)는 1이 꼬마 복서, 2가 ‘발화점’이고, 마지막 숫자 뒤에 최종 술식이 이어진다[^1] | 첫 숫자부터 마지막 숫자까지 차례로 시전한다. 여러 턴에 걸쳐도 된다 |

[^1]: [【重返未来1999】放弃燃烧？可燃点0塑造全面评测丨机制详解 技能解析 循环建议(Bilibili, 春风满马, 2023-11-30)](https://www.bilibili.com/video/BV1pb4y1M7Mp/)
