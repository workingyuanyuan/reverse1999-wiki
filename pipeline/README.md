# The pipeline: scripts and writers' references

Read this before running a script in this folder. `../AGENTS.md` holds the rules and the commands every change needs; `../SOURCES.md` the sources and the data codes; each script's header says what it reads and writes.

## Commands

```
python3 -I pipeline/fetch_data.py [--update]     # game tables at the commits pinned in records/sources.json -> cache/
python3 -I pipeline/build_records.py             # cache -> records/arcanists.json; game text per kit -> cache/source/<slug>.json
python3 -I pipeline/fetch_releases.py            # release dates from the Fandom infobox -> records/releases.json
python3 -I pipeline/glossary.py <slug> ... [--out F]      # official strings in five languages -> cache/glossary.json
python3 -I pipeline/kit.py <slug> [lang ...]              # an arcanist's kit text side by side, for writers
python3 -I pipeline/scaffold.py write <lang> <slug> ...   # page skeleton: frontmatter with WRITE marks, profile table and names; then kit_text.py write
python3 -I pipeline/scaffold.py videos                   # official video links and publisher notes from records/official-videos.json (then to-zh-cn)
python3 -I pipeline/scaffold.py profile <page.md> ...     # rewrite the profile table of finished pages (then to-zh-cn)
python3 -I pipeline/write_indexes.py             # the Afflatus index pages and the home page's generated parts
python3 -I pipeline/write_systems.py [lang ...]  # systems/releases, birthdays, insight, statuses, resonance, materials and resource-stages (materials.py)
python3 -I pipeline/enemies.py check | write [lang ...]   # enemies/: boss indexes, boss pages, chapter line-ups, the endgame modes from pipeline/enemy_modes.py: Mane's Bulletin, Isle of Echoes, Limbo, Lucidscape and the four indexes of the bosses met only in the last two (en zh-tw ja ko; zh-cn via to-zh-cn); asserts HP against Fandom and compares the clients first; then write_systems for the Boss column of resource-stages
python3 -I pipeline/garments.py check | write [lang ...]  # garments/: overview, Garment Shop, Roar Jukebox, events, Garment Gallery (en zh-tw ja ko; zh-cn via to-zh-cn); asserts the counts and each garment's place first; then scaffold.py profile for the Garments row of arcanist pages, and to-zh-cn
python3 -I pipeline/kit_text.py write <slug> ... # the kit of arcanist pages in the game's text
python3 -I pipeline/psychube.py text <slug> [lang ...] | write <lang> <slug|all> | check <page.md> ... | indexes | effects | art   # Psychube pages: text for writers, skeletons, check, index pages, effect sections, art lines
python3 -I pipeline/edition_notes.py write       # the edition differences at the end of arcanist and Psychube pages (then to-zh-cn)
python3 -I pipeline/mechanics.py write|check     # the mechanics from guide videos (records/mechanics.json) on arcanist, Psychube and system pages, with footnotes (after write_systems, then to-zh-cn)
python3 -I pipeline/profile.py write [slug ...]  # profile pages from character_data, skin and character_voice
python3 -I pipeline/check_profile.py [slug ...]  # profile pages, kits, Psychube and status effects hold the game's text only
python3 -I pipeline/check_pairs.py               # every Psychube-arcanist link has its link back, in every language
python3 -I pipeline/story.py fetch | write       # the Compendium at the pinned commit -> cache/story/repo; every story page in five languages
python3 -I pipeline/fetch_art.py [--psychubes] [slug ...]   # art from Fandom -> public/art/, records/art*.json
python3 -I pipeline/build_community.py [--check <claims.json> [<sources.json>]]   # community/ (en, zh-tw, ja, ko) from records/community/; --check validates one claims file (with sources not yet recorded), writes nothing (then to-zh-cn)
pnpm scout search 重返未来1999 评测 --since 2026-11-25   # newest guide videos on Bilibili; * = already a source
pnpm scout read <BV id> [--out DIR]   # a guide's description, tags, pinned comment with its pictures, the creator's replies (BILIBILI_COOKIES = cookie file); nothing it writes is committed
uv run --with opencc-python-reimplemented python3 -I pipeline/names_voc.py   # mainland names that differ from converted Taiwan names
```

The page scripts write every language but `zh-cn`; `to-zh-cn.py` writes that one. `story.py write` writes all five.

## Terms

- Official terms per language: `cache/glossary.json`. Insight 洞悉 / 洞察 / 통찰, Portrait 塑造 / 塑造 / 형상, Euphoria 狂想 / 狂想 / 광상, Inheritance 傳承 / 伝承 / 계승, Incantation 咒語 / スペル / 주문, Ultimate 至終的儀式 / アルティメット / 최종 술식, Moxie 激情 / モキシー / 열정, Genesis DMG 本源創傷 / ジェネシスダメージ / 고정 피해, Precognition 先覺 / 予察 / 선각, Epiphany 閃念 / 瞬想 / 발상 (in Traditional Chinese 啟示 is Eureka, a team mechanic).

## Community section

- `records/community/`: `sources.json` (one record per guide video; `mirror` the creator's YouTube upload, read and linked first where there is one) and `claims.json` (one record per piece of advice, with the second of the video it rests on, or the creator's comment); the `_about` of each gives the fields and how a source's version is set. `build_community.py` resolves every arcanist and Psychube name in a claim against the records or stops, and writes one page per arcanist (`community/<slug>`), each showing only its newest version's guides; the tier list (`community/tier-list`, from sources whose subject is `tier-list`: each creator's latest list of the newest version, one column per list, rows in the arcanist list's order, a cell marked with Euphoria (狂想, 광상) where the chart marks the card 「狂」 (`euphoria` of the claim; owner, 2026-12-16), each list's scale and conditions in a table of their own); the teams page (`community/teams`, from team videos about no single arcanist, subject `teams`, one section per video); one index of guide pages per Afflatus (`community/<afflatus>`, which the home page links: one list of every guide passes the first 5,000 characters) and the section index. A Psychube or Portrait gain table holds at most 12 rows, so that a readability-style extractor keeps the article. In the sidebar the topic pages, then the guide pages, appear only on the section's own pages (`src/routeData.ts`). Claims carry en, zh-tw, ja and ko; `to-zh-cn.py` writes the zh-cn pages. Transcripts, frames and pictures of a guide stay out of the repository (`../COMMUNITY.md`).
- A guide page with advice on card play opens with the default keys (`KEYS`, `key_section` in `build_community.py`), so that one page is enough to go from an order of cards to the actions; they repeat `systems/controls`, which is hand-written and holds the sources. Change both together. `checkCommunity` takes that section as game facts because it links the controls page.
- A mechanic a guide states, or that a player found by testing and posted on NGA, goes to `records/mechanics.json`, not to the claims: `mechanics.py` writes it to the section Mechanics in detail (機制細節) of the arcanist, Psychube or system page, after the game's text and before the edition differences, with one footnote per video or NGA thread and that source in `sources`. Each sentence names the game version of its source.
- Terms in claims are the official strings of each language. A term the global client lacks (洞知, a mainland-only mechanic) stays in Simplified Chinese in the English, Japanese and Korean sentences and is converted in Traditional Chinese, as in the edition notes (agent, 2026-12-01): no translation is made up for a game term.

## Look: decisions (approved 2026-11-22)

The header comment of `src/styles/reverse.css` describes the look and holds its values.

- Taken from the mainland and Taiwan official sites: parchment text, tan secondary text, one orange-brown accent family, serif headings (Noto Serif TC, SC, JP and KR from `@fontsource`, weight 600, each language's cut drawing its Latin letters too), a copper rhombus before section headings and the site name. Body text stays sans-serif. Favicon: a copper rhombus with rain lines.
- The site opens in the dark theme; a reader's choice of light, dark or auto is kept (`ThemeProvider.astro`, `ThemeSelect.astro`).
- The dark theme keeps the text column darkest and its links parchment with a copper line (copper small text falls short of contrast on black); the values, the size of character art and the screenshot check for a change of ground are in the next section.
- Not adopted, as too heavy for a reference site: narrative decoration (floating photos, background big type, catalogue micro text, mirrored titles), paper surfaces, serif body text.
- Motion: entrances measured from the official site, and rain that keeps rising, as the Storm does in the game's story. A mask keeps it out of the text column only, so it runs behind the sidebar, the table of contents, the margins and the bands outside the centred frame (owner, 2026-11-26).

## Look: values and checks

The decisions on the look are in the section above; the header comment of `src/styles/reverse.css` describes it.

- Dark theme: black painted ground, warm light leaking in from the window's edges so the text column stays darkest, a static grain over everything, square corners, no shadows, weights 400 and 600 only, tables ruled only across. Links and current items stay parchment with a copper line: copper small text falls short of contrast on black. Light theme: parchment paper with brown ink.
- Character art: the full-length figure, without frame or shadow, floats right of the profile table on a wide window (at most 26rem high) and stands above it on a phone (at most 20rem).
- Check a change of ground on background-only screenshots at 390, 1440, 1920 and 2560 px: centre darker than edges, maximum luma under 40, the text column's 16 px blocks at most 20 luma.

## What the page scripts write

- Psychube pages: profile table (rarity, tags, effect name, max level, stats at max level, the extra stat, the game's recommendations, whether the global client has it), the effect in the game's own text for Amplification 1 to 5, names table.
- Statuses page: the shared statuses are those that at least three arcanists' own kit text names in brackets; the effect column is the game's text of each status id (`skill_eff_desc.json`), the lead and the section intros are facts in our own words; the column of arcanists does not claim they apply the status.

## Story pages and the short sidebar

- Story pages (`pipeline/story.py`): a chapter's body starts with its table of stages, and no description says the page holds the text. Names of chapters and stages are the Compendium's headings in each language; a stage title that another page also has gets its chapter in brackets. The Compendium's bold marks are made to parse without changing a word. Only the six index pages are in the sidebar. `check_prose.py` and `to-zh-cn.py` skip `story/`.
- Short sidebar (agent): profile, chapter and stage pages show their own group whole and only the first link of every other group (`src/routeData.ts`), which keeps the build under the 1 GB that GitHub Pages serves. Stage pages are left out of `llms.txt` and the bundles; `llms.txt` says where they are. A stage is three steps from the home page, which `check-dist.mjs` allows for story pages only.
