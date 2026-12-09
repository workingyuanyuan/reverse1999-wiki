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
