# Work log

Who wrote and checked what, and the state of the work on each date. Rules are in `AGENTS.md`; results of the agent tests are in `tests/agent-eval/results/`.

## State

State on 2026-11-23: a page for every released arcanist (138; Evelyn not yet), six Afflatus index pages, a page for every Psychube (116, 109 of them with art) with five index pages, six system pages (Summoning and pity, Combat basics, Statuses, Insight and levels, Resonance, Release dates), the story (6 index pages, 136 chapters, 1,499 stages, with the full text in each language) and the home page, in English and translated. Published 2026-11-23 at https://yuanaruru.com/reverse1999-wiki/: the arcanist pages first, the Psychube and four newer system pages the same day, then Resonance and the Psychube art, the Resonance set on every arcanist page, and the story. Not yet published (2026-11-24): the kit of every arcanist page, the effect of every Psychube page and the effect column of the Statuses page in the game's own text, with edition differences; a profile page for each of the 134 arcanists out on the global service; Schneider's page and profile; no page opens with a paragraph (story chapters, five system pages); the prose ledger (`reviews/prose-ledger.json`).

- Scope of the first release: every released arcanist, after three sample pages of different rarities were approved (2026-11-22).
- Second scope (2026-11-23): Combat basics, Statuses, Insight and levels, every Psychube, and the release dates of both services. Resonance waits for a later batch.
- Third batch (2026-11-23): Resonance, and the Psychube art; each arcanist page names its Resonance set and patterns in the profile table.

## 2026-12-02: community section 社群攻略

- Sources: 84 arcanist guides of 春风满马 (Bilibili collection 重返未来1999; 19 also uploaded by the creator to YouTube, recorded as `mirror`). Previews, version and pull-advice videos left out. Kassandra's YouTube upload is another narration (different length and narrator), so her claims come from the Bilibili video alone.
- Reading: Bilibili videos downloaded; frames at 1 fps with local OCR of the burned-in subtitles and on-screen cards (`ocr`, RapidOCR), speech by local `asr`; where OCR was too slow, a Gemini timeline in 120 s parts (`yt-video` on the local file, gemini-3.5-flash-lite, a part whose narration did not match the speech redone with gemini-3.8-flash); YouTube uploads through `yt-video` on the URL. Every timeline part was compared with the speech, and Gemini's invented lines (seen on Nautika, Hissabeth, Windsong, Anjo Nala) were dropped. Comments, the pinned one and the creator's replies by `pnpm scout read`.
- Claims: one Claude Opus 5.5 writer per source, reading the frames and the speech; then a fresh Claude Opus 5.5 checker per source against the same frames, speech and comments (over 1,100 flags, nearly all adopted; restoring time words was rejected); a fix round by the writer. Each file passed `build_community.py --check`, a prose check and a check for runs copied from the narration. A later reviewer rewrote 7 files whose card play was retold turn by turn. 5,114 claims in four languages, 5,088 after the prose review.
- Claims from the pinned comments of co-writer 元气少年老约翰 (Lucy 5, Lopera 4) are credited to the guide, which credits him. Mechanics stated without advice are leads for fact pages, not claims.
- Prose ledger: Claude Opus 5.5 (`claude -p`, effort high, no tools) read about 20,000 new units; 117 flags, of which 26 were accepted as misreadings (the guide-page answer template, narration-versus-card sentences, a Psychube name, gain-table row conditions) and the rest fixed in the claims by a Claude Opus 5.5 agent (26 claims merged into their neighbours, 39 rewritten), checked by diff against the claims before. Index pages per Afflatus, a 12-row cap on gain tables and a sidebar that lists guide pages only on the section's pages followed from `pnpm verify`. `pnpm scout watch` reads 春风满马's uploads and YouTube channel and four keyword searches (no NGA board found yet).

## 2026-12-04: community watch, unattended run

- 26 candidates, none taken: 春风满马's evaluations of Perchta and Evelyn were already sources. 7 declined (previews, a version-system video and their YouTube uploads, a newcomer resource guide); 19 held for the owner (character evaluations by other creators, Euphoria analyses, version tier lists, team videos), since the section takes only 春风满马's evaluations and has no page for the other kinds. Decided by Claude Opus 5.5 from titles and the rules; no video read, so no claim to check.

## 2026-12-09: community watch, unattended run

- 1 new candidate: 春风满马's YouTube upload of the Evelyn evaluation (yt:QPvcuXG_3GI), the same video as the source `chunfeng-evelyn` (793 s against 792.6 s; local `asr` of the YouTube audio matches the narration at the second of each of the 50 claims; empty description, no comments). Held, not recorded as `mirror`: the mirror changes the answer line of the Evelyn guide pages, and the unattended run could not start the prose reader, so `pnpm verify` would fail. 20 candidates stay held for the owner. Claude Opus 5.5; no claim written, so none to check.

## Advisors (2026-11-22)

Fable, Astra and Neon were asked (`~/.local/state/delegation-log/docs-sites/20261122-r1999-plan*`). All three proposed the global service; the owner chose the mainland service (`AGENTS.md`, Decisions: Service).

## Enemies (2026-12-09)

Fable advised on the design (`~/.local/state/delegation-log/reverse1999-wiki/20261209-222056-fable*`); two Claude Opus 5.5 workers wrote `pipeline/enemies.py` (main story, resource stages) and `pipeline/enemy_modes.py` (Mane's Bulletin, Isle of Echoes, Limbo, Lucidscape). HP follows the client's `CharacterDataConfig.getMonsterHp`; 20 monsters match Fandom. Limbo issues 1–24 and the Surface have no battles in the client data, so they have no pages. The prose ledger read 1,114 units: 8 about-page sentences rewritten, none accepted. `dist` is 982.8 MB of the 1 GB GitHub Pages serves; the Pagefind index (126 MB) is the largest part.

## Garments (2026-12-10)

Fable advised on the design (`~/.local/state/delegation-log/reverse1999-wiki/20261210-101500-fable*`); a Claude Opus 5.5 worker wrote `pipeline/garments.py`: five pages per language (overview, store, pass, events, gallery sets) and a Garments row in each arcanist's profile table. Obtain routes are `skin.json` `gainApproach` read through the client's `CharacterEnum.SkinGainApproach`. `store_goods.json` keeps one row per garment, its latest sale window, so the pages give that window and its price per client, never a first release; the UTC+8 zone is the one the clients' own coupon text gives for the same end times. 59 of 66 prices match Fandom; the other 7 are first-sale or launch-discount prices. No Live2D column: `skin.json` `live2d` and the store tags disagree on 17 garments and Fandom settles neither reading. `profile.py` now names a garment by `characterSkin`, the name the dressing screen shows (some `name` cells held the arcanist's name). The global client's four placeholder rows (`gainApproach` 0, no arcanist) count as not on that service. The prose ledger flagged 6 about-page caveats, rewritten. `SOURCES.md` passed 25,000 bytes: its game-data section moved to `SOURCES-game-data.md`; the site's Look decisions moved to `pipeline/README.md` to free `AGENTS.md`.

## Limbo and Lucidscape bosses (2026-12-10)

The 102 bosses met only in Limbo or Lucidscape now have pages (42 Limbo only, 50 Lucidscape only, 10 both); the Pagefind cut of the same day made room (`dist` 930.9 MB). Four indexes list them, two per mode split at the issue first met, since one list of about 50 absolute links passes the first 5,000 characters; the home page links the four in place of the two issue pages, which the indexes link and which are now titled Limbo issues and Lucidscape issues. The sidebar is unchanged: every page carries it. A boss whose Afflatus or damage differs by stage gives it per stage in its Stages table. Two bosses share the Japanese name エチケット: One of Etiquette takes its English name in brackets in ja. `check_prose.py` no longer reads the slug `the-unknown-beyond` as a hedge.

## Mechanics from NGA tests (2026-12-10)

The game's NGA board (fid 510389) was found by its board index; its essence threads were listed and the 41 test threads of 欧米嘉·风焰 used: one 机制测试 per arcanist (2.0 to 4.0, 37 arcanists), the 3.7 damage formula, and two on the 术具 energy box. The author's posts in each thread (opening post and replies) were read as text through the HTML pages; pictures were not read. `mechanics.py` now cites a thread by `post` (0, or a reply's pid with its date), and the threads are the `sources` of `records/mechanics.json`. Writers: seven Claude Opus 5.5 agents, one batch of threads each, after a trial batch of two threads was read against the threads by the main agent; checkers: a fresh Claude Opus 5.5 agent per batch, against every cited post (437 records read; 75 rewritten, mostly Traditional Chinese sentences that kept runs of the post's wording, readings wider than the post, kit text restated and one wrong term; 8 dropped). The main agent dropped one more that rested on an analogy. 428 facts on 37 arcanist pages and Combat basics. The prose ledger (Claude Opus 5.5) read 2,048 new units and flagged none. Where a thread and an earlier record from 春风满马 disagreed, the main agent read both (the thread and the video's speech) the same day: Windsong's Measure per heal hit, Lopera's conversion with Windsong's, Kassandra's Adrenaline while Rush Assassination is held and Brume's order at round end now state both readings in one line naming both creators, with both footnotes (`also` in `mechanics.py`); Lopera gains the author's reply that after the October 2024 change no such conversion stacks (the announcement itself was not found); Flutterpage and Hedone were no disagreement (Power Burst, which applies only on attacking, was added as a fact; the thread's refill after smelting may be the next round's refill). The checkers listed 40 facts the writers left out; Windsong's was already in the disagreement line. Two more Claude Opus 5.5 writers read the other 39 against their posts and wrote 34 records: they skipped Kassandra's extra cards, which every edition's kit text calls active actions, which the thread denies; Avgust's Greetings! and a Psychube the post does not name; a counter bonus the kit text already limits to counters, at a figure it does not give; a Twins Psychube passage whose meaning is unclear; and a Twins count that the kit and an existing record already state. Two fresh Claude Opus 5.5 checkers read every record against its post: 8 rewritten (a ja term, test figures stated as fixed, readings wider than the post, runs of the post's wording) and 1 dropped as kit text restated, leaving 33 facts on 19 arcanist pages, one Psychube page, Combat basics and Resonance. Kassandra's extra cards were then added as one line that gives both readings: the thread's, naming its author, and the kit text's Sovereign Incantation.

## Japanese kept unconverted in the Simplified pages (2026-12-11)

Written by the main session (Claude Opus 5.5). `scripts/to-zh-cn.py` converted the header cell 日本語 of the Summoning name table to 日本语; it now keeps it, as zzz-wiki does. In a table whose header lacks either script, a column headed 繁體中文, 日文, 日本語 or 其他語言, and the value of a row labelled 繁體中文 or 日文, stay as written (no page has such a table today); the script stops when a Japanese run of a zh-tw page (kana with the kanji around it, the middle dot ・ excepted) is missing from its zh-cn output, before the mainland client's kit, effect, enemy and garment text replaces parts of the page (mutation-tested: with no kept column it stops on `psychubes/a-dream-beyond-light.md`). A first scan that counted ・ as kana reported about 2,300 converted segments; with ・ excepted there were none. Checks: no new prose units (zh-cn is written by script); `pnpm verify` passed, 11,820 pages.

## Base stats on arcanist pages (2026-12-12)

Written by a cloud session (Claude Opus 5.5). Every arcanist page in five languages now has a Stats section after the profile table: HP, ATK, Reality DEF, Mental DEF and Critical Technique at each row of `character_level.json` (levels 1, 30, 70, 120, 180, shown as Insight 0 level 1 and 30, Insight 1 level 40, Insight 2 level 50, Insight 3 level 60), written by `scaffold.py stats` through `kit_text.py`. The client Lua was read at the pinned mainland commit (`SkillConfig.lua`, `HeroMo.lua`, `HeroConfig.lua`, `CharacterTipView.lua`): the stats screen adds to each row the Insight bonus of `character_rank.json` (`4#134`: 13.4% of the level-1 value per Insight, rounded down), so the values include it, and the Insight page's table of what each Insight unlocks now says so. Kept out: interpolated levels (the client rounds them down between rows), the constant `cri` 0 and `cri_dmg` 1300 (the screen's Critical Rate and DMG also hold what Critical Technique converts, which the pages do not state), and Schneider's page follows the other facts on it (she has the table). Mainland-only arcanists get the table in every language. The two clients agree on every row and effect of the 135 arcanists both have; `check_profile.py check_stats` reads the tables directly and fails a page whose table differs or where the clients come to differ (mutation-tested on one cell and on a removed table); `pnpm upstream` now watches the rows and the Insight effects. No second source was read: Fandom's API was not reachable from this session, so the independent check should compare a few arcanists with Fandom's stats. Labels are the client's stat names in each language (`character_attribute.json` 101–105); the zh-cn materials table still shows Traditional Chinese, as before this change. Checks: `scaffold.py check` (only the 7 earlier faults: Rubuska's Ultimate heading, Schneider's `lastVerified`), `check_profile.py` 695 Stats tables with no fault, `pnpm verify` fails only on 24 unread prose units (the table heads, the note under each table and the Insight page's three cells, in four languages).

Checked by a separate cloud session (Claude Opus 5.5): read `SkillConfig.getHeroRankAttribute`/`getHeroAttributeByRankConfig`, `HeroMo.getHeroBaseAttrDict`, `HeroConfig.getShowLevel` and `CharacterTipView` at the pinned mainland commit and settled independently that the bonus is cumulative over every `character_rank` row up to the rank reached, applies to HP, ATK, Reality DEF, Mental DEF and Critical Technique, takes the level-1 row as its base and is floored per rank and stat; every rank 2–4 row has `4#134` and no rank 1 row has a `4#` effect. An own script (`/tmp`, not `check_profile.py`) recomputed all 695 Stats tables (139 arcanists × 5 languages, 16,550 value cells) from the cached tables: 0 mismatches, floating and exact-integer flooring agree, every last row matches the rank cap, the two clients agree on rows and rank effects for every arcanist both have, and Sonetto Insight 3 level 60 is 6,783 / 975 / 579 / 512 / 247. Column labels equal `character_attribute` 101–105 in each client's language (zh-cn from the mainland client); Insight, Level, Psychube and Resonance words match strings in the global language files. Regenerating with `kit_text.py write` and `to-zh-cn.py` gives no diff. The note under each table and the Insight page cells state only what the Lua supports. Prose ledger: 24 units read, 0 flagged. No second witness: Fandom is refused by this session's network.

## Tier list (2026-12-16)

Written by Claude Opus 5.5 (attended session). Two version tier lists by 绝不是dd were read: `dd-tier-4.1` (BV1mXxZ6VEk1, 2026-11-05, 75 arcanists) and `dd-tier-4.1-2` (BV1yBykzpETZ, 2026-11-26, 76 arcanists), 151 `tier` claims, each citing the finished chart at the end of the video (479 s and 482 s). `pnpm scout read` with the Bilibili cookie: no description, no pinned comment, one reply by the creator (the arrows on the cards are the change since the previous version's list; not recorded). Names were read from the card labels on the final chart, the large portrait shown when each card was placed, and the creator's burned-in captions (`subs --ocr`); the count of claims per tier equals the cards per row of each chart. The page shows each creator's latest list of the newest version, so only `dd-tier-4.1-2`.

Checked by Claude Sonnet 5.5 (a subagent given only the videos, the claims and the arcanist names): all 151 claims against the frames, card by card, independently listing the names on each row first. 151 confirmed, 0 wrong. In a first pass four (维拉 and 兔毛手袋 in each list) were placed only by elimination, their labels unreadable; the creator's captions naming each with its tier when its card is placed (a.mp4 59.5–61 s and 288–290 s, b.mp4 106–109 s and 428–433 s) confirmed them. Every card on each chart is covered by exactly one claim and no claim names an arcanist off the chart.

## 2026-12-16: upstream watch, unattended run (mainland 113.0.1455, global 111.0.1080)

Written by Claude Opus 5.5 in the unattended upstream stage. `records/sources.json` now pins mainland 4ebd80c (113.0.1455) and global e489b59 (111.0.1080), the commits of the report; `build_records.py` adds Aisling, Bozzetto and Ògail (mainland only; Ògail not yet playable), Evelyn released on the mainland, and Rubuska's and Kaalaa Baunaa's mainland-only Euphoria.

- Kits: `kit_text.py write` on the 38 arcanists of the report and on 6, J, Jessica, Liang Yue and Kaalaa Baunaa, whose kit source changed although the report did not name them. The mainland text names a target rule for automatic casts (首领优先, 状态优先) on 25 arcanists; the global Korean text of Burn and Halo now counts the applier's ATK, also on the Korean Statuses page (two cells set to the game's text; `write_systems.py` itself stops on the new arcanists' names). Moldir, Paper Heron and Shamane changed only in skill forms the pages do not show. Profile pages of Alexios, Enigma and Lilya rewritten for global text changes.
- Edition notes (`records/edition-notes.json`) for Anjo Nala, Cheng Heguang, Jessica, Jiu Niangzi and Pickles, where the mainland 首领优先 and the global text name different targets; Rubuska and Kaalaa Baunaa get the generated mainland-only Euphoria note.
- Summoning: banner type 31, Courtesy of the Water (湖的礼遇, mainland only), with its own row; type 30 shares the rule text of type 24 (度朔飞琼) and type 15 lost only the brackets around 湖的涟漪, so neither changes the page. Combat basics: 133 of 141 released arcanists use 5 Moxie; Evelyn fills Clue points instead.
- Not done, waiting on script changes outside the run's paths: the home page's mainland-only table and the new Psychubes need names in `UNOFFICIAL` of `pipeline/scaffold.py` and `pipeline/psychube.py`; the mainland's new Psychube 夜以继夜 has the English name Night After Night and the same slug as the global Psychube 夜夜亦然, so `psychube.py` hides the older one (Night After Night and Brave New World pages, Eternity's recommendation, and the zh-cn page that `to-zh-cn.py` would overwrite were left as they were); `garments.py check` fails on its expected counts (new mainland garments and renamed ones), so the garments pages and the garment rows that `to-zh-cn.py` and `scaffold.py profile` would change were left as they were; `CN_VER` in `scaffold.py` still says version 4.1 while the client now holds version 4.2 banners. The community lines belong to the community stage.
- Checked by a fresh Claude Opus 5.5 agent against the cached tables: the summoning row, the combat counts and the edition notes; it found Jiu Niangzi's note wrong on the rank (Tipsy casts the Bottoms Up of its own rank), fixed, and two clumsy row wordings, rewritten. Prose ledger: 49 new units read by a fresh Claude Opus 5.5 subagent through `PROSE_READER` (`claude -p` cannot start in the unattended sandbox), none flagged.

## Tier list: the 「狂」 mark (2026-12-16)

Written by Claude Opus 5.5 (delegated session). The owner settled that 「狂」 on a card of these charts means the arcanist is rated with their Euphoria (狂想). Every `tier` claim now carries `euphoria` (true or false); the tier list page writes a marked tier as "T3 (with Euphoria)", 「T3（含狂想）」, 「T3（狂想込み）」, 「T3(광상 포함)」 (zh-cn by `to-zh-cn.py`), and each list's conditions say what the mark means. `build_community.py` stops on a tier claim without the field and on one marked for an arcanist whose record has no Euphoria. The arrows stay unrecorded. Read on the final charts (a.mp4 479 s, b.mp4 482.0–485.5 s; in b.mp4 the T0 row is one card to the left until 481.2 s, while the first card is placed): every card cropped and zoomed, its identity from the card label, or for an unlabelled card from the site's art. Marked: 43 of 75 in `dd-tier-4.1` and 43 of 76 in `dd-tier-4.1-2` (T0 3/3, T0.5 6/7, T1 9/9, T2 11/10, T3 9/9, T4 5/5). Every marked arcanist has a Euphoria in the records; of those with one, only 新巴别塔 and 野树莓 are unmarked, in both lists.

Checked by Claude Sonnet 5.5 (a subagent given only the videos, the names of each row in alphabetical order and the site's art, not the first reading): it identified every card and read the mark by eye on all 151, then its readings were compared with the claims: 151 agree, present and absent, 0 differ, none unsettled. Red hair or clothes near the corner (玛尔纱, 赫多涅, 芭卡洛儿, 阿莱夫, 伊芙琳, 卡珊德拉) is not the mark. Prose ledger: 4 new units (the conditions cells) read by Claude Sonnet 5.5 through `PROSE_READER`, none flagged.

## 2026-12-18: upstream watch, unattended run (global 112.0.1112)

Written by Claude Opus 5.5 in the unattended upstream stage. `records/sources.json` now pins global f62368e (112.0.1112), the commit of the report (set by hand: `fetch_data.py --update` needs `gh`, which has no token in the sandbox; the head was read with `upstream.head()`); mainland stays at 4ebd80c (113.0.1455). `build_records.py`: Drake, Glyndŵr and Huntsworn Lilya are in the global client with official ja, ko and zh-TW names; 37 and Beryl have their Euphoria there. Their global dates come from Fandom's release revisions (Glyndŵr and Huntsworn Lilya 2026-12-17, Drake 2027-01-07).

- Kits: `kit_text.py write` on the 19 arcanists of the report and on 37, Ezra and Matilda, whose kit source changed although the report did not name them; Moldir, Noire and Nora came out unchanged. The three new global arcanists get profile pages (`profile.py`), names tables and art lines, and leave the home page's mainland-only table; their profile rows give the global dates, the Pursuit tag in its official terms and official Psychube names. 32 other profile pages were rewritten for new global garment stories and voice lines; profile and zh-cn pages that changed only in `appliesTo` were kept as they were.
- Psychubes: Atop the Tempest, Flows in All Things Alike, Living in the Moment and To Choose Against Fate are in the global client; The Silent Anthem's text now says Energy. Brave New World no longer recommends Evelyn (her `equipRec` is now empty).
- Statuses: the global texts of Bloodtithe, Lingering Glow and Pursuit Scope state that they exclude each other, so the team intro says so in four languages and the edition notes of Ezra, Isolde, Nautika and Rubuska that said the global text lacked it are removed. Mechanics: 26 facts on Drake, Huntsworn Lilya, Perchta and Combat basics take the official en, ja and ko terms in place of mainland terms.
- Summoning: banner types 23 and 29 changed their rules; the Cassette of the Lost sentence now names the banners whose rules list it and what it buys (the limited arcanist or materials, and on some banners the rate-up 5-stars).
- `write_indexes`, `write_systems`, `psychube.py indexes` and `scaffold.py profile` stop on the unnamed mainland arcanists (Aisling, Bozzetto, Ògail) and Psychubes (1453, 1454, 1581, 1582); they were run with those left out (a wrapper in the run folder), so the pages of those items stay as they were.
- Held (`upstream/held.json`): the five garments lines, because `garments.py check` fails on its expected counts (mainland 172 against 167, global 157 against 149, sets 13 and 29 against 12 and 27); the Garments rows of the profile tables were kept.
- Not done, waiting on script changes outside the run's paths: names in `UNOFFICIAL` of `scaffold.py` and `psychube.py`; the slug shared by 夜以继夜 and Night After Night; `GL_VER` in `scaffold.py` still says version 3.9 (Fandom gives 4.0 for these arcanists; the global client's version was not confirmed); the garments counts. The releases page counts Drake as out on both services before his global date. Community pages still use the earlier ja and ko names of the three arcanists (community stage). Pre-existing: 司辰技能 in two Combat basics facts (the client term is Tuning), and Rubuska's Ultimate heading in zh-tw, ja and ko.
- Checked by a fresh Claude Opus 5.5 agent against the cached tables: statuses intro, edition notes and Drake's and Huntsworn Lilya's mechanics terms correct; it found the hand-written lines of Beryl, Matilda and Glyndŵr narrower than the kits, Centurion's and Atop the Tempest's too close to the source, terms in Glyndŵr, Centurion (ja), Huntsworn Lilya (ko), 37 (ko), The Silent Anthem and a Drake fact (ja), and the summoning sentence's test and shop names; all fixed. `to-zh-cn.py` wrote two zh-cn boss pages with no English page (Earthshaper · Morgan, The Bullet-Torn Winter); they were deleted. Prose ledger: 238 units read by a fresh Claude Opus 5.5 subagent through `PROSE_READER`, 3 flagged and accepted (ja and ko community guide-page lines, unread again only because the names became official), then 33 units after the fixes, none flagged.

## Simplified Chinese Insight materials (2026-12-19)

The kit rewrite in `scripts/to-zh-cn.py` used to replace the converted Insight table with the Traditional Chinese one. `pipeline/kit_text.py` and the page scaffold now use the same table generator, which takes zh-cn item and currency names directly from the mainland records. `check_profile.py` checks the Simplified Chinese header and every row against those records even on a checkout without the client tables.

The check caught all 139 affected pages before regeneration. All 384 rows (1,595 costs) match `character_rank.json`, `item.json` and `currency.json` at both the mainland commit each page cites and the pinned 4ebd80c. An independent review checked every row against the pinned tables. The full conversion reproduced the same 139 arcanist pages. The other four languages kept their original tables.

## Aisling and Bozzetto in the global language tables (2026-12-20)

The mainland character rows for Aisling (3161) and Bozzetto (3167) match both the English and Simplified Chinese values of `language_10134671` and `language_10134669` in global build 112.0.1112 (f62368e). The records now take Traditional Chinese, Japanese and Korean from those keys until the global character rows arrive. This leaves the release and kit flags unchanged. Ògail (3162) has no matching name in the pinned global tables. Its Traditional Chinese name is converted from 诺格青枝, and オーガイル and 오가일 are provisional transliterations of Ògail.

An independent review checked the six new strings and all 715 name lookups. In a separate output tree, the writers produced 24 Afflatus indexes and 28 system pages, then the Simplified Chinese conversion completed. These test outputs include unrelated changes to the roster and other sections and are not part of this generator repair. A missing Japanese name failed the check without a game-data cache. A simulated change to a global name key reached the upstream report alongside an unrelated change.

## 2026-12-21: community watch, unattended run (version 4.2)

Written by Claude Opus 5.5 in the unattended community stage. Three sources from two videos:

- `dd-tier-4.2` (绝不是dd, BV1FSCLzME5d, 2026-12-10, 507 s): 77 `tier` claims from the finished chart at 503 s (T0 9, T0.5 19, T1 17, T2 15, T3 11, T4 6). Names were read from the card labels on row crops enlarged 250%, the large portrait shown as cards were placed, and the narration (speech recognition); every tier the narration names agrees with the chart. The chart holds the 76 arcanists of `dd-tier-4.1-2` plus Aisling (T0.5, no page yet, so the tier page names her without a link). `pnpm scout read`: no description, no pinned comment, no reply by the creator. Conditions and scale are those of the 4.1 lists: the legend on screen is unchanged.
- `chunfeng-rubuska-euphoria` and `chunfeng-kaalaa-baunaa-euphoria` (春风满马, BV1EuC4zPEkp, read from the YouTube upload afrg5-vvA-U, 737 s): 12 and 24 claims on the two arcanists' 4.2 Euphoria. Read from the speech (speech recognition, checked against the burned-in captions), the frames every 10 s and full-size frames of the summary card, team, Psychubes, Resonance and rotation chart. The pinned comment gives Kaalaa Baunaa's Resonance codes; not recorded. Euphoria claims use the existing topics (role, skills, portray, psychube, resonance, play, a team) rather than the `euphoria` topic, which no claim used before. These two pages now show only the 4.2 source; the earlier evaluations stay in the records.

Checked by Claude Sonnet 5.5 (a subagent that wrote none of it, given the frames, crops, transcripts and records): all 77 tier claims card by card and all 36 other claims against speech and frames. One flag: the T0 card reads 「SP红弩箭」, which is Huntsworn Lilya (狩勋女巫红弩箭), as in `dd-tier-4.1-2`; kept. Codex could not start in the run's sandbox (read-only home).

`to-zh-cn.py` needs the game-data cache for its kit, Psychube and status steps, which the run's fresh clone lacks; it was run on a root holding only `zh-tw/community`, and the zh-cn community pages copied back. Regenerating also moved three ja/ko guide pages (Drake, Huntsworn Lilya) to Psychube names that became official in global 112.0.1112.

## 2026-12-22: community watch, unattended run (version 4.2)

Written by Claude Opus 5.5 in the unattended community stage. Four sources, 69 claims, all version 4.2 on the mainland server:

- `chunfeng-aisling` (春风满马, BV1KXC5zjE9M, mirror YouTube c6mQ_AmqBNA, 650 s): 18 claims. The YouTube copy answered 403 to every download attempt, so the Bilibili copy was read; both last 650 s, and the claims' seconds are those of the Bilibili copy. Read from the speech (speech recognition, checked against the burned-in captions), frames every 10 s from 440 s and full-size frames of the team, slot choice, rotation chart and Psychube cards. The pinned comment gives the Tuning and the Portray advice (3 claims cite it) and a Resonance code, not recorded.
- `mianbei-aisling` (叫我棉被, BV188C7zZEDL, 451 s): 25 claims, from speech, captions and frames of the rotation, Resonance, Psychube, team and Portray screens. The Portray gains are the creator's single-target chart. Version from the release period of Aisling and the tag 荒野或仙境 (the tags give no version number).
- `xueji-bozzetto` (雪霁霁_, BV1sZCjzSEvr, 565 s): 19 claims. The speech recognition looped after 07:20, so the burned-in captions were read with `subs --ocr` for the whole video.
- `xueji-rubuska-euphoria` (雪霁霁_, BV1GHCLzxEPx, 268 s): 7 claims, from speech, captions and the Euphoria screen.

Aisling and Bozzetto get community pages although neither has an arcanist page yet; their names come from the records. Their own Psychube (食梦者之梦) has no page, so claims describe it without its name. New creators in `watch.json`: 叫我棉被 (mid 6014992) and 雪霁霁_ (mid 5866623).

Checked by Claude Sonnet 5.5 (a subagent that wrote none of it, given the videos, transcripts, comments and claims): 71 claims checked, 67 confirmed. One was wrong (Rubuska's first incantation is for a short Ultimate cycle, not a short HP burn) and was fixed. Two were uncertain because their creator replies were too short to carry the sentence (Bozzetto's Psychube, Rubuska's Portray 2), so they were dropped. Rubuska's Euphoria number (400 Max HP in the narration against 4,000 on the screen) was taken out of the Resonance claim, and her Portray 1 claim was reworded. Codex was not used. Prose ledger: 250 units read by Claude Sonnet through `PROSE_READER`. 10 guide-page descriptions in the generated pattern were flagged and accepted.

`to-zh-cn.py` was run on a root holding only `zh-tw/community`, as in the last run, because the game-data cache is missing; the zh-cn community pages were copied back.

## 2026-12-23: community watch, unattended run (versions 4.1 and 4.2)

Written by Claude Opus 5.6 in the unattended community stage. Four sources, 81 claims, mainland server, all read from the Bilibili copy (a YouTube search for 问就是操作解决 and 雪霁霁_ found no upload of theirs):

- `mianbei-evelyn` (叫我棉被, BV1RxyUzREyk, 440 s, version 4.1): 27 claims. The Portrait gains are the creator's chart at 238 s; teams and Psychubes from the cards at 172 s and 204 s (the card's 昨夜雨声轻 is 昨日雨声轻).
- `xueji-aisling` (雪霁霁_, BV1pyCLz6Eg1, 443 s, version 4.2): 22 claims.
- `xueji-kaalaa-baunaa-euphoria` (雪霁霁_, BV1wyC7zEEXX, 432 s, version 4.2): 23 claims.
- `caozuo-bozzetto` (问就是操作解决, BV1wfCWzAEDp, 315 s, version 4.2): 9 claims, one from the creator's reply that sets the condition of the 90% figure (full Portrait, 80% to 90%). The creator also names a later Psychube (夜以继夜 on screen), left out because it has no name record. New in `watch.json` (mid 30149084).

Each video was read from its burned-in captions (OCR) with speech recognition as second reading, contact sheets of one frame per 8 s opened for the team, build and Portrait parts, and full-size frames of teams, Psychubes, Portrait and Tuning screens. Resonance codes in comments are not recorded. Nine sentences of earlier claims (Aisling, Bozzetto) that left 恍然惊诧 and 安恬泰然 in Chinese in en, ja and ko now use the official names on the Resonance page (Stupefaction, Equanimity).

Checked by Claude Sonnet (a subagent that wrote none of it, given the videos, captions, transcripts, comments and claims): all 80 claims of the first draft, 68 confirmed and 12 flagged. Fixed: a Psychube called Evelyn's own that the creator only calls the event shop's, Euphoria written as Shift, one claim about the line-up written as one about Kaalaa Baunaa, Aisling's Portrait 1, a dropped version condition, and wording. The corrected and added claims were checked again and confirmed; after that, one claim, one team note and one hedge were taken out for the prose review. Prose ledger: read by Claude Sonnet through `PROSE_READER`, 257 units with 3 flagged and fixed, then 51 and 5 units with none flagged; nothing accepted. The last 5 are wording changes after the second check (`check_prose.py` refuses words such as 現在 and "according to" in ja and ko; "the current version" became version 4.2, the version of the video).

`to-zh-cn.py` was run on a root holding only `zh-tw/community`, as in the last runs, because the game-data cache is missing; the zh-cn community pages were copied back.

## 2026-12-23: attended review of the 12/21 to 12/23 community runs (pull request 15)

Reviewed and corrected by a Claude Opus 5.6 session that wrote none of the three runs; every claim they added was read again (263: 77 `tier`, 186 others), no sampling.

- Video counts: `build_community.py` counted source records, and BV1EuC4zPEkp is two of them (Rubuska and Kaalaa Baunaa). Records with one address now count, are listed and are cited as one video: 92 on the index (was 93), 22 on the Mineral page (was 23).
- Guide-page descriptions: the old sentence listed the parts of the page, which the prose rubric refuses, and it named no player, so the reasons of 14 ledger entries accepted in these runs ("names whose advice it is") did not hold. The sentence now says who evaluated the arcanist in which version, on all 86 guide pages; the reader passed it in every language. The 15 entries accepted in these runs were taken out and their units read again. Older entries with the same reason stay in the ledger, but no page has their text any more.
- Claims: conditions put on figures (Amplification 5 and a Mineral wearer for The Silent Anthem's 16%, the first or second Euphoria, Portrait 0, slot 1), statements of time tied to a version, English commands reworded as the creator's way of playing, official terms in en, ja and ko in place of mainland or literal ones (Portrait, Critical, Nexus Points, Shadow Cloak, Energy Accumulation and others), first-choice notes on five Psychube rows, and errors of content: Kaalaa Baunaa makes a yellow orb for every 2 energy, Rubuska's 40% to 50% is her total and not the gain, Evelyn's bonus starts at 6 casts, 叫我棉被 names 食梦者之梦 rather than Aisling's own Psychube, 雪霁霁_ recommends the Pattern Overindulgence for Rubuska. The 14 older claims of `chunfeng-evelyn` with 脉络点 in en, ja and ko take the official term too, because they share her page.
- Korean: the particle 이나/나 after a name now follows the name (19 places in ko guide pages).

Checked by Claude Opus subagents that wrote none of the claims or corrections, against burned-in captions (all ten videos), speech recognition where it was ready, frames, comments and the cached game text: all 263 claims in the corrected text (234 without a remark, 10 wrong, 19 doubtful), then the 27 claims corrected after it (22, 1, 4), then 16 (13, 0, 3), then the last 6. Every wrong or doubtful point was fixed except one: 问就是操作解决 also mentions a later Psychube (夜以继夜) for Bozzetto, left out because it has no name record. The tier chart was counted card by card and agrees with all 77 claims.

Left as they are: Korean particles after names that end in a digit, and 다/이다, 라면, 이며, 와의 after a name, in claims of earlier runs; older English claims worded as commands. `to-zh-cn.py` was run in full with the game-data cache at the pinned commits; what it changed outside `community/` (seven Garments rows and Night After Night) was put back, because it is not part of this change.

Prose ledger: read by Claude Sonnet through `PROSE_READER`, 408, 35 and 18 units; 51 flagged in the first pass, of which 47 descriptions were fixed by the new sentence and 4 were accepted with their reasons.

## Controls page and the default keys on the guide pages (2026-12-23)

- `systems/controls` in five languages (zh-cn by script): battle keys with mouse and keyboard, a round step by step, AP and Moxie of each action, merging, when the Ultimate can be cast, Auto Combat, Replay and speed, keys outside battle, changing the keys, and the shorthand of the guides. Keys from `key_binding.json`, the same in both clients; what a key does from the Lua that handles it; the rest from the tutorial text (`SOURCES-game-data.md`, Controls). Hand-written, like Combat basics.
- The guide pages with advice on card play (76 of 86, in each language) open with four of those keys and two rules (`build_community.py`). No claim changed. `checkCommunity` passes a section that links the controls page, as on the NTE wiki.
- Followed by `pnpm upstream` (`systems/controls`). Four tables added to `fetch_data.py`. The conversion to zh-cn has new wording entries for mouse, window, menu and tab.
- Checked: the 13 rows of battle keys in each of the five languages compared by script with the key table; each function named in `SOURCES-game-data.md` compared between the clients. The writer read the 376 new units of prose by the rubric; there was no independent reader, and no one pressed the keys in the game.
- Left out: gamepad keys (the client turns them on only in a gamepad build), Space in story scenes (one screen only), the AP per number of allies, and the names of the modes with X3 speed.
- Running `to-zh-cn.py` with the pinned tables also changes seven arcanist pages and one Psychube page in zh-cn (newer client text than the pages hold); those were left as they were.
- Checked by a second Claude session that wrote none of it, against the key tables, tutorial text and Lua of both clients fetched again at the pinned commits: every key, the AP and Moxie of each action, merging, taking back and the unlock stages hold; no source outside the client gives the keys, and Prydwen's beginner guide agrees that casting and moving cost AP and that casting, moving and merging give Moxie.
- It added three conditions the page lacked (Tuning only before the round's first action; Enter in the pause menu leaves the battle without asking; the round also starts when no card in the hand can be cast) and removed the row 133 / 1133, which no source defines.

## 2026-12-24: community watch, unattended run (versions 4.1 and 4.2)

Written by Claude Opus 5.6 in the unattended community stage. Four sources, 56 claims, mainland server, all read from the Bilibili copy (one YouTube search for each creator found no upload):

- `caozuo-aisling` (问就是操作解决, BV1wyCLz6EyV, 645 s, version 4.2): 18 claims.
- `caozuo-kaalaa-baunaa-euphoria` (问就是操作解决, BV1NBCLzyEA6, 297 s, version 4.2): 9 claims, six of them from the creator's pinned comment and replies. The video has no burned-in captions, so its three `at` claims rest on speech recognition and the frames. The creator calls the verdict provisional, because it depends on whether the Ultimate really gets two Divinations; the claims say so.
- `caozuo-evelyn` (问就是操作解决, BV1Nny1zaE8s, 610 s, version 4.1): 16 claims, one from a reply.
- `xueji-evelyn` (雪霁霁_, BV1m8yyziEoK, 379 s, version 4.1): 13 claims, two from replies in which the creator accepts a viewer's correction (first incantations without the rewrite count toward the Ultimate's bonus) and limits it.

The videos were read from their captions (OCR), with speech recognition as second reading, contact sheets of the frames, and full-size frames of the Psychube, Resonance and team screens. Resonance codes in comments are not recorded, nor the advice to save for a later banner. 14 candidates were declined in `seen.json`; 12 were left unrecorded and are listed again.

Checked by Claude Sonnet (two subagents that wrote none of it, given the videos, captions, transcripts, comments and claims): all 52 claims of the first draft, 44 confirmed, 7 doubtful and 1 wrong (it gave scarce Nexus Points as the reason to prefer long fights). All eight were corrected, one of them split in two, and three claims were added from the checker's list of what was missing. The second subagent read 15 corrected or added claims: 13 confirmed, 2 doubtful for differences between the languages; both were fixed, and one confirmed claim was tightened. Those last three wordings follow the checker's own text and were not checked again.

Prose ledger: read by Claude Sonnet through `PROSE_READER`, 209 units with 3 flagged, then 52 with none. Two were reworded; the third, the zh-tw answer line of the Evelyn guide, was accepted with its reason. `pnpm verify` then refused a source phrase in one Japanese claim (`caozuo-evelyn` at 145); its first rewording was flagged and its second passed.

`to-zh-cn.py` was run on a root holding only `zh-tw/community`, as in earlier unattended runs, because the game-data cache is missing; the zh-cn community pages were copied back.

## 2026-12-25: community watch, unattended run (versions 4.1 and 4.2)

Written by Claude Opus 5.6 in the unattended community stage. Four guides in six source records, 116 claims, mainland server:

- `qilin-aisling` and `qilin-rubuska-euphoria` (麒麟Kt, BV1CwC6zLEQD, first part, 1251 s, version 4.2): 28 and 10 claims. The second part is a recorded fight with music only and was not used.
- `xueji-aisling-play` (雪霁霁_, BV1EbCxzhEgS, 971 s, version 4.2): 13 claims. The creator's YouTube upload is linked first; its sound was compared with the Bilibili copy at five points and runs in step with it, so the seconds hold for both.
- `baoyu-aisling` (暴雨科算日记, BV1djC7zqEoV, 319 s, version 4.2): 26 claims.
- `baoyu-lucy` and `baoyu-ulrich` (暴雨科算日记, BV16tWi6AEB3, 1188 s, version 4.1): 28 and 11 claims, many from the charts in the creator's pinned comment. The Lucy and Ulrich pages now show this guide in place of the older ones by 春风满马 (`chunfeng-lucy`, 1.9, and `chunfeng-ulrich`, 2.8), whose claims stay in the records.

Read from the machine subtitles, contact sheets and full-size frames, the creators' comments and their pictures; the caption OCR was started but did not finish. Resonance codes and pull advice are not recorded. 暴雨科算日记 and 麒麟Kt were added to `watch.json`. Eight candidates were left unrecorded and are listed again.

Checked by Claude Sonnet (three subagents that wrote none of it, given the videos, subtitles, comments, pictures and claims): all 115 claims of the first draft. The remarks were mostly dropped conditions (Euphoria stage 4 and 50 Dynamo for the 55 of Ulrich's Ultimate, Portrait 0 or 1 of Lucy, 小零食 for the third round of Aisling's buff), a claim that the mark is worth the same on either side of a single target, one Korean term, and nine claims that cited the wrong one of two comments. 41 claims were corrected or added and read again by the same subagents; four remarks were left, and those wordings follow the checkers' text and were not read again. Nor were two claims reworded after the prose review.

Prose ledger: read by Claude Sonnet through `PROSE_READER`, 381 units with 5 flagged, then 8 with none. Three were reworded; two generated page descriptions (ja Rubuska, ko Aisling) were accepted with their reason. `pnpm verify` then refused a source phrase in two Japanese claims of `xueji-aisling-play`; both were reworded and read again.

`to-zh-cn.py` was run on a root holding only `zh-tw/community`, as in earlier unattended runs, because the game-data cache is missing; the zh-cn community pages were copied back.

## 2026-12-25: corrections to the two community batches of 4.1 and 4.2 (attended)

Written by Claude Opus 5.6. GPT-6.2 Sol and Gemini 4 Neon had reviewed the pull request; each finding was checked against the mainland client's data (build 113.0.1453: `skill`, `skill_eff_desc`, `skill_buff`, `character_destiny_facets`), the fact pages, and the subtitles, comments and charts of the eight videos, read again.

- Conditions added to what the creators say in their own setup: the Portrait (Aisling's 30% mark, 4% of the team's Max HP, 3-round buff and four stacks; one rank 3 card for Evelyn; the whole team at Portrait 0 in 麒麟Kt's rotation chart), the Euphoria level (Rubuska, Semmelweis, Lucy, Ulrich), the second Epiphany of Shamane and Centurion, current HP and Max HP, and the round in which Evelyn's eight casts count.
- Wrong or misleading: Nautika's card that burns HP is Martyr of the Abyss, not the counter card or a "third skill"; Enigma's Closed-Loop Principle is an Extra Action, not a follow-up; Aisling starts with one 小零食; Rubuska's Ultimate spares its target's Shadow Cloak; at Portrait 5 two marks apply together; Portraits of Nautika raise Max HP and its conversion, not ATK itself.
- Pull advice removed or reworded as an assessment: `caozuo-aisling` at 108, `caozuo-evelyn` at 43, `xueji-evelyn` at 346, `baoyu-aisling` at 80.
- Members of the two Dynamo teams with Enigma in slot 1 stand in slot order; the charts give Lucy and Ulrich either middle slot.
- English names of two Psychubes from the mainland client: An Edible Puzzle and The Dream-Eater's Dream, in the older claims on the same pages too. 洞知 is Pursuit, 洞見 and 간파, as the global client has it.
- `build_community.py`: the sources tables link the YouTube upload first, as the guides do.

Left as they were: rank, Portrait and cap details that a reader does not need for the claim.

Prose ledger: read by Claude Sonnet through `PROSE_READER`, 189 units with 1 flagged (ja Evelyn, the ceiling at Portrait 0), accepted because the reader's own reason says it passes. `to-zh-cn.py` was run on a root holding only `zh-tw/community`, as in the unattended runs.

Second round: GPT-6.2 Sol and Gemini 4 Neon checked the corrected claims; Claude Opus 5.6 settled their points against the client's data, the subtitles, one reply read from the comment thread, and the creators' charts.

- Rotations completed: Aisling's attack card belongs in the round of the enemy's Ultimate; her 3-round loop matches the enemy only past 10 million points; Rubuska casts on Nautika before Nautika casts; Lucy's round 2 has two cards.
- Lucy's 125 is now given as its parts, from the injection chart, so the conditions show; the line without Enigma's Ultimate names Lucy's casts; a second Closed-Loop Principle needs one already cast in the same round.
- Evelyn's team: Centurion and Shamane need the second Epiphany, with the level where one effect depends on it; An Edible Puzzle's 24% values are those of full Amplification and three moves; four Nexus Points are enough only after a rearrangement that collects one.
- Semmelweis's 125% and 2,000 HP are dropped, since the creator gives no setup for them; the 2 Bloodtithe come in rounds that end in Feral Instinct.
- Portrait advice is stated as the creator's rating, and the last pull recommendation (`mianbei-evelyn` at 423) is removed.
- The sources tables show the YouTube upload's own title.

Prose ledger: read by Claude Sonnet through `PROSE_READER`, 102 units with 1 flagged (Semmelweis as best fit, stated without its author), reworded in four languages and read again.

Second-model check of the changed claims: see the pull request.
## 2026-12-25: upstream watch, unattended run (mainland 113.0.1457, global 112.0.1113)

Written by Claude Opus 5.6 in the unattended upstream stage. `records/sources.json` pins mainland 36d5ec1 and global 9a9d30e, the commits of the report (set by hand: `fetch_data.py --update` needs `gh`, which has no token in the sandbox).

- Kits (`kit_text.py write`, zh-cn only; the other languages came out unchanged): the mainland text now names what 状态优先 ranks targets by for Brume (逃票乘客), Corvus (高温焊合), Igor (重点锁定) and Lopera (the most 燃烧, which adds 燃烧 to her status list); Everecho's Portrait 4 says 回复 instead of 获得. No number changed. No edition note was added: the other languages already state these priorities in the status text (Brume, Corvus, Igor) or in the mechanics (Lopera). `appliesTo` and the source links of the five pages moved to the new builds in every language; `lastVerified` stays at the date `scaffold.py` sets.
- Profiles (`profile.py write` on all 138): the report does not cover profile text, but the global update rewrote the Korean story of one garment each of A Knight, An-an Lee, Balloon Party and Зима. Those four pages are written in every language; the other 134 changed only in build and commit and were put back.
- Aisling's Portrait 1 text changed on the mainland too; she has no page yet.
- `upstream/held.json` is emptied: its five garments lines are no longer reported, because the pins already hold that data. The garment pages are still not rewritten: `garments.py check` fails on 12 counts, which needs a change to the script.
- Checked by script against the cached tables: `scaffold.py check` (20 pages), `check_profile.py`, `check_pairs.py`, no problem. No independent reader: every changed sentence is the game's own text. Prose ledger: no unread unit. `upstream.py` with the Story Compendium note left out (it needs `gh`): 0 differences.

## 2026-12-25: version labels of the client builds

Written by Claude Opus 5.6 (delegated session). The pages called mainland 113.0.1455 and 113.0.1457 version 4.1 and global 112.0.1112 and 112.0.1113 version 3.9, because the versions were constants in four scripts while the pins moved. They are 4.2 and 4.0.

- Mainland 4.2: the activity table of 113.0.1455 holds 荒野或仙境 and 4.2活动掉落 (ids 14201 to 14235), absent from 113.0.1422; the mainland official site gives 荒野或仙境 as version 4.2.0, updated 2026-12-10, and the game's Bilibili account announced it for that day.
- Global 4.0: the tables of 112.0.1112 add Pa gur yv y porthaur? (ids 14001 to 14043) and the banners of Huntsworn Lilya and Drake, absent from 111.0.1077 and 111.0.1080; the official Japanese X account announced the maintenance for version 4.0 on 2026-12-17 (read in a search result, since X refuses the fetch).
- 113.0.1422 stays 4.1; 111.0.1077 and 111.0.1080 stay 3.9.
- `fetch_data.py` now writes `version` beside `build` in `records/sources.json`, read from the banner pictures in `summon_pool.json`; it gives the versions above for all seven builds. `scaffold.py`, `profile.py`, `story.py` and `garments.py` read it from there.
- 578 pages changed in the label beside the four builds and in the profile caveat that names the version, by script, in all five languages; nothing else on them was read again, so `lastVerified` stays.

## 2026-12-26: community guides, unattended run (versions 4.1 and 4.2)

Written by Claude Opus 5.6 in the unattended community stage: two guides, 27 claims.

- `baoyu-evelyn` (暴雨科算日记, BV1B7yUzcE6W, 305 s, version 4.1): 24 claims, two of them from the charts in the creator's pinned comment.
- `caozuo-rubuska-euphoria` (问就是操作解决, BV1vfCLzcEEq, 40 s, version 4.2): 3 claims, one from the creator's reply.

Read from the captions, contact sheets and larger frames, the creators' comments and their pictures. Resonance codes and pull advice were not recorded.

Two more guides were read, written and checked, then held in `seen.json`: 元气少年老约翰 on Aisling (BV17GCLzaEAG, 24 claims) and on Evelyn (BV1fvymzfEoh, 18 claims). `build_community.py` names every creator in a guide page's description, and with them the descriptions pass the limit of `check-dist.mjs`: 118 characters on the English Aisling page and 111 on the English Evelyn page (limit 110), 73 on the Japanese Aisling page (limit 70). They can be taken once the script shortens the description.

Checked by Claude Sonnet (one subagent that wrote none of it, given the videos, captions, comments, charts and claims): all 69 claims of the four guides in the four languages. Of its seven remarks, six were applied, on the guides of Evelyn and Aisling. One was left: whether "if you lack materials" qualifies the advice on Rubuska's Euphoria, since the clause also reads as the start of the next sentence. The corrected wordings were not read again by the checker.

Prose review: read by Claude Sonnet through `PROSE_READER` while all four guides were on the pages, so the ledger also holds units of the two held guides. Eight units were flagged: one table condition of a held guide was reworded in four languages, and four generated page descriptions were accepted with their reason (two of them, ko Aisling and ko Evelyn, are of the pages with the held guides).

`to-zh-cn.py` was run on a root holding only `zh-tw/community`, as in earlier unattended runs, because the game-data cache is missing; the zh-cn community pages were copied back.

## 2026-12-27: community guides, unattended run (version 4.2, team videos)

Written by Claude Opus 5.6 in the unattended community stage: four guides by 问就是操作解决, all of version 4.2, 75 claims, 10 teams. They open the section's Teams page.

- `caozuo-manes-era-relic` (BV1ZTCszdEvP, 62 s): 11 claims.
- `caozuo-focused-flashback-8` (BV1gUyFz1Evn, 1468 s): 40 claims. The video has four parts: `parts` in `sources.json` gives their lengths, and `at` counts on through them.
- `caozuo-manes-myth` (BV1MXmXzeEwT, 56 s): 7 claims.
- `caozuo-manes-famine` (BV1LESpzAEoN, 67 s): 17 claims.

Read from the captions, contact sheets and larger frames; the videos have no pinned comment and no creator replies. Psychubes come from their names on screen or from their pictures matched with the site's art. Not identified, so left out: Aisling's in the Focused Flashback team, 37's, and Perchta's in the myth and famine teams. Stage skill and Tuning names in each language come from the global client's language files. The three Mane's Bulletin targets are not in those files, so en, ja and ko keep the Simplified Chinese name.

Two more candidates were read and left for the next run, because a run takes four guides at most: BV1sdC5zVEtA (麒麟Kt) and BV1ony2znEFc (喆溯哉).

Checked by Claude Sonnet (one subagent that wrote none of it, given the videos, captions, art and claims): all 75 claims in the four languages. Corrected after it: Semmelweis's Portrait in the video against the one the creator calls enough, the time of the Conduit builds, "within 6 turns" in ja and ko, 37 as an arcanist borrowed through Assist, and conditions missing from some claims. It then read the changed claims again and found no problem. One Japanese sentence was reworded after that for `check_prose.py`, with the same meaning; only the prose reader read it.

Prose review: read by Claude Sonnet through `PROSE_READER`. The title of the new page and its other names are masked as names on every page, so 2,474 units came up in the first run, most of them older sentences. Sixteen flagged units were accepted with a reason each: five generated lines of the Teams page, and 11 older sentences on arcanist pages whose text did not change. A flagged tip that repeated a team's note was removed.

`to-zh-cn.py` was run as on 2026-12-26.
## 2026-12-27: attended source review

GPT-6.3 Astra removed two unused prose acceptances and corrected Evelyn's ranking conditions, damage split, Portrait descriptions and Centurion's Epiphany requirement. Gemini 4 Neon and GPT-6.2 Sol reviewed the two character guides (27 claims) against the game records, captions, pinned charts and creator replies. The on-screen caption at 1:58 reads 5塑提升29%. The automatic transcript's apparent extra condition is unsupported.

## 2026-12-27: Teams source review

GPT-6.3 Astra compared the four videos with captions, creator comments, preview frames and short equipment and tooltip clips. Gemini 4 Neon and GPT-6.2 Sol identified Shamane's unrestricted Psychube in Focused Flashback part 4 at 0:33. His second Epiphany is required for this setup. Sol checked all 75 claims, including the ten lineups and 34 Psychube rows. Clarified the Moxie effect, the creator's estimate for Bloodtithe and the fourth-round action when Shamane is present.

## 2026-12-29: community guides, unattended run (versions 4.1 and 4.2)

Written by Claude Opus 5.6 in the unattended community stage: four guides, 72 claims.

- `yuehan-aisling` (元气少年老约翰, BV17GCLzaEAG, 337 s, version 4.2): 26 claims, two of them from the rotation chart in the pinned comment.
- `yuehan-evelyn` (元气少年老约翰, BV1fvymzfEoh, 335 s, version 4.1): 17 claims.
- `baoyu-rubuska-euphoria` (暴雨科算日记, BV1KzUTz6EoP, 229 s, version 4.2): 22 claims.
- `qilin-manes-era-relic` (麒麟Kt, BV1sdC5zVEtA, 1053 s, version 4.2): 7 claims, one team on the Teams page.

The first two are the guides held on 2026-12-26 for the length of the page description, which `build_community.py` now shortens. Their claims were written anew. Both are also on the creator's YouTube channel (fSD1pko0frY, nxOiPoHlYlE), where the loudness curves match the Bilibili videos throughout, with no shift in time. They are held in `seen.json`, not recorded as `mirror`: with their links added to the source table, `check-dist.mjs` finds that a readability-style extractor keeps neither the headings nor the answer of the Japanese section index. They can be recorded once `build_community.py` makes that table lighter in links. The next guides may reach the same limit without them. 元气少年老约翰 joined the creators in `watch.json`, with that channel. A YouTube search found no upload of the other two guides.

Eight candidates. Three previews of 诺格青枝 were declined in `seen.json`, judged from their titles (for BV1piSjz4Ej6 also the tags and description), with the YouTube upload of one of them. BV1ony2znEFc (喆溯哉, a version 4.1 team) was read and left for the next run, because a run takes four guides at most.

Read from the captions, contact sheets and larger frames, the creators' comments and their pictures. Pull advice was not recorded.

Checked by Claude Sonnet (one subagent that wrote none of it, given the videos, captions, comments, charts and claims): all 72 claims in the four languages. Its corrections were applied, among them Max HP in Rubuska's table (what she gives the target, not her own), Aisling's Portrait 5 in the team video, and conditions missing from some claims. It then read the changed claims again and found two more points, both applied: Liang Yue's follow-up attack team was missing from Evelyn's ranking (confirmed on the frame at 0:12), and Rubuska's table assumes her Euphoria. It did not read those last two wordings; the prose reader did.

Not confirmed: what the gains of about 20% and 30% at Aisling's Portraits 1 and 2 are measured against. Portraits of the other three members of 麒麟Kt's team could not be confirmed, so they are left out. Semmelweis's cards in the rotation chart were identified by their art and by elimination.

Prose review: read by Claude Sonnet through `PROSE_READER`. The first run read 211 units and flagged two, which were reworded; the later runs read the changed units (62, then 8) and flagged none. Nothing was accepted.

`to-zh-cn.py` was run as on 2026-12-26.

## 2026-12-30: community guides, unattended run (version 4.2)

Written by Claude Opus 5.6 in the unattended community stage: one guide, 23 claims.

- `yuehan-kaalaa-baunaa-euphoria` (元气少年老约翰, BV17tCWzWETJ, 172 s, version 4.2): 23 claims, two of them from the rotation chart in the pinned comment and two from the creator's replies.

Only one guide was taken because the Japanese section index holds no more. With two of this run's guides on it, in any combination, the readability-style extractor of `check-dist.mjs` keeps neither its headings nor its answer; with any one alone it does. The limit is the number of links in the index's source table, which `build_community.py` writes and an unattended run may not change. Held in `seen.json` until that table is lighter: 元气少年老约翰 on Rubuska's Euphoria (BV1xCCJzoEJd, and its YouTube upload N0VMStc8I68), the creator's three Focused Flashback videos of version 4.2 (YouTube BFDks8-xcuw, 4kH2A0CkvcM, HLiszm-dyMk), 喆溯哉's Evelyn team (BV1ony2znEFc, version 4.1), and the YouTube upload of the guide taken (WYmgnt5Yvrg). fSD1pko0frY and nxOiPoHlYlE stay held for the same reason. No claims were written for the held guides. The loudness curves of the first four Bilibili and YouTube pairs of this run (the guide taken, Rubuska's Euphoria, Focused Flashback 1 and 2) match throughout with no shift in time.

Fifteen candidates. Seven were declined, judged from their titles: five previews of arcanists or Euphorias, one version prediction, one video of pull advice.

Read from the captions, speech recognition, contact sheets and larger frames, the creator's comments and the chart. Pull advice and the Resonance code were not recorded.

Checked by Claude Sonnet (one subagent that wrote none of it, given the video, captions, comments, chart and claims): all claims, 22 at the time, in the four languages. It found two dropped conditions, both applied: stopping at Portrait 2 or 4 is no loss, and the 10% on Auto Combat is "in theory". One claim was split in two. It read the changed claims again and found no error; the last one was reworded after that on its advice, and only the prose reader read that wording.

Not confirmed: the rotation chart has no names. Hedone's and Coppelia's cards were identified by their colours and by elimination; Kaalaa Baunaa's card matches the one the video names.

Prose review: read by Claude Sonnet through `PROSE_READER`, 71 units, then 4. Four units were flagged, the generated description of Kaalaa Baunaa's guide page in four languages, and accepted with a reason, as on the other guide pages.

`to-zh-cn.py` was run as on 2026-12-26.
## 2026-12-29: Official videos on Regulus and Sonetto (#30)

Codex checked the Taiwan homepage and video gallery and Bluepoch's Japanese releases 13 and 2 against the vidIQ listings for @1999reverse and @reverse1999_jp. The six individual uploads give Regulus four links and Sonetto two. The Japanese cast program links both pages to one more upload. Region identifies the publisher. Playback, audio and timestamps were not checked. No video was downloaded.

The five tests in `python3 -I tests/test_official_videos.py` passed after the build. In Chromium, the Afflatus indexes led to all three pages (Regulus, Sonetto and APPLe) in each language. At 390 and 1440 px the tables fit, HTML matched the Markdown links and APPLe had no video row. The ten source pages differ only in the new row and citations. The existing 20 differences reported by `scaffold.py check` on the eight source pages before Simplified conversion remain (client versions, pinned sources and Regulus's garments).

## 2026-12-30: review of the community batch before merging

Claude Opus 5.6 corrected the batch from its records, the client text and two reviews by GPT-6.2 Sol. No video was opened again. Removed: percentages without a baseline, two rotation rows, the Hedone and Coppélia sentence, rerun advice and an unreleased buff. Direct advice now reads as the creator's play. Aisling's Portrait 5 rows (`baoyu-aisling` 236 s, `yuehan-aisling` 239 s) keep the ally's DMG Bonus and the enemy's DMG Taken Reduction apart. The three YouTube uploads of 元气少年老约翰 are recorded as `mirror`, since the lighter source table leaves room for them; the loudness check of 2026-12-29 above covers the Evelyn and Aisling uploads, the entry of 2026-12-30 the Kaalaa Baunaa one. `to-zh-cn.py` keeps 么, which occurs only in Simplified source titles.

## 2027-01-01: upstream watch, unattended run (mainland 113.0.1458)

Written by Claude Opus 5.6 in the unattended upstream stage. `records/sources.json` pins mainland fda5122, the commit of the report (set by hand); global stays at 9a9d30e. The mainland head moved to 727123e (113.0.1459) during the run: of the files this site reads only `meta.json` differs, so the pin was left.

- Marsha (`kit_text.py write`, zh-cn only): the status 修行 is reworded (+20% for 提升20%, 攻击时 for 造成伤害时). No number changed, and the other fields of its rows in `skill_buff.json` are the same, so no edition note was added.
- Brave New World: the mainland recommendation list no longer names Ògail (her `equipRec` is now empty). The page never listed her, so its table stays.
- Both pages: `appliesTo` and the client source links moved to the new builds in every language; `lastVerified` stays at the date the scripts set.
- `records/arcanists.json`: Ògail is marked online, with the tags 治疗, 中毒, 辅助 and 净化.
- Not done: the new Psychube 柔软的誓言 (A Sapling's Resolve, 1583) needs names in `UNOFFICIAL` of `pipeline/psychube.py`, as 1453, 1454, 1581 and 1582 do. It is in `upstream/held.json`, although the new pin already keeps `upstream.py` from reporting it; keep the entry until the page exists. The client now holds Ògail's kit; she has no page, nor have Aisling, Bozzetto and Evelyn, and the report did not name her.
- Checked by script: `scaffold.py check` (4 Marsha pages) no problem; `psychube.py check` (4 pages) flags only the numbers of the mechanics section and its footnote, no generated block; `check_profile.py`, `check_pairs.py` and `pnpm verify` pass. No independent reader: the one changed sentence is the game's own text. Prose ledger: no unread unit. `upstream.py` without the Story Compendium note (it needs `gh`): 0 differences.

## 2027-01-02: upstream watch, unattended run (mainland 113.0.1459)

Written by Claude Opus 5.6 in the unattended upstream stage. `records/sources.json` pins mainland 727123e, the commit of the report (set by hand); global stays at 9a9d30e. Of the files this site reads only `meta.json` differs from fda5122, and `SkillConfig.lua` and `HeroMo.lua`, which Marsha's page cites, are the same in both. The report was made against `main`; its lines on Marsha and Brave New World were done in the run of 2027-01-01.

- Marsha and Brave New World: `appliesTo` and the mainland source links moved to the new build in every language. `kit_text.py write marsha` changes nothing. `lastVerified` stays.
- zh-cn Anjo Nala, Coppélia, Combat basics and Statuses: a cited video title reads 怎么 again, not 怎幺; `to-zh-cn.py` was corrected on 2026-12-30, and these pages had not been written since.
- `to-zh-cn.py` needs `story.py fetch` first. It also rewrote 216 zh-cn enemy pages, 5 garment pages and Night After Night, and added 2 boss pages (`earthshaper-morgan`, `the-bullet-torn-winter`). All were put back: the other languages still hold the data of 113.0.1422, and Night After Night would get the effect of 夜以继夜 (1453), which shares its slug.
- Not done: A Sapling's Resolve (held, as on 2027-01-01). The enemy pages lack Limbo issues 64 and 65 and the two bosses above; `enemies.py write` in every language is due, and `upstream.py` no longer reports it because the pins hold that data. The garment pages wait for new counts in `garments.py`.
- Checked by script: `scaffold.py check` (4 Marsha pages) no problem; `psychube.py check` (4 pages) flags only the numbers of the mechanics section and its footnote; `check_profile.py`, `check_pairs.py` and `pnpm verify` pass; prose ledger: no unread unit. `upstream.py` without the Story Compendium note: 0 differences. No independent reader: no new fact or sentence.
