# Following the sources

`pnpm upstream` (`pipeline/upstream.py`) compares the game data the pages were written from with the current game data, and changes no page.

## What is watched

- The two repositories of decoded client tables pinned in `records/sources.json`: `St-Pavlov-Foundation/re1999-data` (mainland client) and `St-Pavlov-Foundation/re1999-data-global` (global client). The script reads the head of each with `git ls-remote`, fetches the tables this site reads at that head into `cache/`, and compares what each page rests on.
- The Fandom revisions that pages cite (`?oldid=`), through the Fandom API. Fandom is a second witness, so a newer revision is a note.
- The Story Compendium (`records/story.json`) that the story pages are written from: the head of its repository. A newer commit that changes the reading text is a note, since the Compendium revises and adds text often.
- The art files that pages show (`records/art.json`, `records/art-psychubes.json`), through the Fandom API. A newer upload is a note, and so is a Psychube file that was missing and now exists.

## The report

One line per difference, naming the page:

| Line | Meaning | What to do |
| --- | --- | --- |
| `arcanists/<slug>: changed in record` | rarity, Afflatus, damage type, Euphoria, Insight materials, base stats (`character_level.json`, the effects of `character_rank.json`), a global name, or whether the global client has the arcanist | read the record in `records/arcanists.json` after the rebuild and correct the profile table, Inheritance or Names; for stats, `python3 -I pipeline/kit_text.py write <slug>` |
| `arcanists/<slug>: changed in zh-CN, en, …` | the game's text of the kit changed in those languages | compare `cache/source/<slug>.json` before and after the rebuild; restate the change |
| `index: <slug> now in the global client` | an arcanist out only on the mainland service reached the global client | remove it from the mainland-only table of every home page; its own page gets the official names and the global release |
| `index: <slug> new, mainland client only` | a new arcanist in the mainland client | add it to the mainland-only table; a page needs the owner's go-ahead |
| `index.md: <slug> global name changed` | a localized name changed for a mainland-only arcanist without a page | check `GLOBAL_NAME_KEYS` in `pipeline/build_records.py` against the global language tables before rebuilding the records |
| `community: new arcanist <slug>` | a new arcanist in the mainland client, so a new game version | look for guides of that version where the players publish (`pnpm scout search`, `../COMMUNITY.md`); add the guides that are found, as new records in `records/community/` |
| `systems/summoning: <client> banner type <id> changed` | the rule text of a banner type changed (markup and line breaks ignored) | read the text in `const.json` (id from `summon_pool_detail.json`) and correct the page |
| `systems/summoning: <client> rates and pity changed` | a pool has new base rates or pity counts | correct the rate and pity tables |
| `psychubes/<slug>: changed in …` | the Psychube's record changed: stats, extra stat, tags, recommendations, names or effect text (`text`) | run `python3 -I pipeline/psychube.py text <slug>` and compare; correct the effect, then regenerate the generated blocks by writing a new skeleton beside the page |
| `psychubes: new Psychube <slug>` | a new Psychube in the mainland client | `psychube.py write <lang> <slug>` in each language, write it, `psychube.py indexes` |
| `systems/statuses: <client> <id> changed` | the text of a status the Statuses page describes changed | correct its row in `records/statuses.json` and the translations, then `pipeline/write_systems.py` |
| `systems/insight: <rarity> changed` | a level cap or the Sharpodonty of an Insight changed | `pipeline/write_systems.py` rewrites the page |
| `systems/combat: … changed` | the Field Manual tips, a stat name or the Moxie cost of an Ultimate changed | read the change and correct Combat basics |
| `systems/resonance: … changed` | a Resonance level, grid size, material count, pattern cost, pattern stat or an arcanist's set changed | `pipeline/write_systems.py` rewrites the page; if it exits with an error, the values no longer agree within a rarity and the page needs a new table. A changed set or pattern name also changes the profile table of arcanist pages: `pipeline/scaffold.py profile` on them, then `scripts/to-zh-cn.py` |
| `note story: the Story Compendium has commit …` | the Compendium changed or added story text | set the new commit in `records/story.json`, then `python3 -I pipeline/story.py fetch` and `write`; read the diff of `src/content/docs/**/story/` (new chapters, chapters that reached the global client) before the owner confirms |
| `note …` | a new client build, a new arcanist in both clients, a newer Fandom revision | nothing fails; read when the pages are next checked |
| `note arcanists/<slug>: Fandom File:… has a newer upload` | the wiki replaced the art file | look at the new file; if it is still the full-length art, run `python3 -I pipeline/fetch_art.py <slug>` and copy the printed `art` lines into the page in every language |
| `note psychubes/<slug>: Fandom File:… has a newer upload` or `… now has File:…` | the wiki replaced or added a Psychube's illustration | look at the file; if it is the Psychube's own illustration, run `python3 -I pipeline/fetch_art.py --psychubes <slug>`, then `python3 -I pipeline/psychube.py art` and the zh-cn conversion |

Exit 0: no difference. 1: differences. 2: the comparison could not be made (network, a missing file).

## Updating the pages

1. `python3 -I pipeline/fetch_data.py --update` pins both repositories to their current head and fetches the tables.
2. `python3 -I pipeline/build_records.py` rebuilds `records/arcanists.json` and `cache/source/`.
3. Correct the English pages named in the report, then the zh-TW, ja and ko pages; write zh-CN with `scripts/to-zh-cn.py`.
4. Update `appliesTo` and the source links (commit and build) of every page that was read again, and its `lastVerified`.
5. `pnpm verify`. The change waits for the owner's Merge: this site has no kind of line whose change goes live by itself (`../WATCH.md`).

## Held lines

`upstream/held.json`, where it exists, maps the first two fields of a line (`"<page>: <detail>"`, the whole of most lines) to what the line waits on: the owner under a rule, a change to the scripts, a tool the unattended run lacks. A held line prints as `held: <line> — <reason>` and does not count as a difference. There is no manifest and no `--write`: the pins in `records/sources.json` are the record. An entry whose line is no longer reported prints as `note: held, not reported: <key>`; remove it then, and when what it waited on is done. A report with held lines only exits 0, so the workflow closes its issue.

## Unattended runs

`../site-watch.sh` runs this command every day and, when it reports a line, has an agent follow this file on a pull request (`../WATCH.md`). `upstream/unattended.json` names the lines of a new version.

## Schedule

`.github/workflows/upstream.yml` runs the command every day (owner, 2026-11-25; on Mondays and Thursdays before) and by hand (`gh workflow run upstream.yml`). A difference on the default branch opens one issue with the label `upstream`, assigned to the owner; later runs replace its text, comment when a line other than a note is added, removed or changed, and close it when there is no difference. A run that could not make the check fails the workflow and leaves the issue as it is.

GitHub stops scheduled workflows in a public repository after 60 days without activity in it; `gh workflow enable upstream.yml` starts them again.
