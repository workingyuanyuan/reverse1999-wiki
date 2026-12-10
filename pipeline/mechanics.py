#!/usr/bin/env python3
"""Write the mechanics that players found or explained in guide videos and forum posts onto the fact pages.

  python3 -I pipeline/mechanics.py write     every page named in records/mechanics.json, en, zh-tw, ja and ko
  python3 -I pipeline/mechanics.py check [F] validate records/mechanics.json (or file F), write nothing

A mechanic a guide states or its creator found by testing (how a skill picks its target, what
counts as a Neg Status, which multiplier a bonus joins) is a game fact the game's text seldom
gives (../COMMUNITY.md). Each one rests on that video or post alone, so it is stated plainly with a
numbered footnote that links it (../AGENTS.md, Visible page): one note per video or post, which
every fact from it cites. The section comes after the sections from the game's text, before the
edition differences, which edition_notes.py keeps last; the video joins the page's `sources`.

records/mechanics.json: `facts`, each with `page` (`arcanists/<slug>`, `psychubes/<slug>` or
`systems/<slug>`), `source` (a record of records/community/sources.json, or of `sources` in this file: the NGA
threads), `at` (the second of the Bilibili video, the copy read) or `reply` (the rpid of the
creator's comment) for a video, `post` for a thread (0, its opening post; else the pid of a reply
by its author, with `date`), an optional `version` where the post dates the paragraph to a later
version than the thread's, and `text` per language with {arc:简中名} and {psy:简中名}
placeholders. Where two sources disagree, one fact states both readings and names both creators
(../AGENTS.md, Research and provenance), and `also` cites the second document the same way
(`source` with `at`, `reply` or `post`), so the line carries both footnotes. Each text names the game version of its source, since a later version can change
the mechanic. Run it after the scripts that
write those pages (write_systems.py rewrites the system pages whole) and before scripts/to-zh-cn.py,
which gives zh-cn pages the section when it converts the zh-tw page.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'pipeline'))
import build_community as bc  # noqa: E402
import check_prose as cp  # noqa: E402

DOCS = ROOT / 'src' / 'content' / 'docs'
LANGS = bc.PREFIX
HEAD = {'en': 'Mechanics in detail', 'zh-tw': '機制細節', 'ja': '仕様の詳細', 'ko': '세부 메커니즘'}
EDITION = {'en': 'Edition differences', 'zh-tw': '版本差異', 'ja': '版による違い', 'ko': '판본 차이'}
COMMENT = {
	'en': "{creator}'s comment under {title} ({platform}, {date})",
	'zh-tw': '{creator}在〈{title}〉下的留言（{platform}，{date}）',
	'ja': '{creator}による「{title}」へのコメント（{platform}、{date}）',
	'ko': '{creator}가 「{title}」에 남긴 댓글({platform}, {date})',
}
REPLY = {
	'en': "{creator}'s reply in {title} ({platform}, {date})",
	'zh-tw': '{creator}在〈{title}〉的回覆（{platform}，{date}）',
	'ja': '{creator}による「{title}」での返信（{platform}、{date}）',
	'ko': '{creator}가 「{title}」에 단 답글({platform}, {date})',
}
REC = ROOT / 'records' / 'mechanics.json'
KINDS = ('arcanists', 'psychubes', 'systems')
SOURCES = {s['id']: s for s in json.loads((ROOT / 'records' / 'community' / 'sources.json').read_text())['sources']}
SOURCES.update({s['id']: s for s in json.loads(REC.read_text()).get('sources', [])})


def die(msg):
	raise SystemExit(f'records/mechanics.json: {msg}')


def doc(source, fact):
	"""The document a fact cites: the Bilibili video, the copy read, or the creator's comment under it."""
	s = SOURCES[source]
	if s['platform'] == 'NGA':
		if fact['post']:
			return {'url': f"https://bbs.nga.cn/read.php?pid={fact['post']}", 'video': s, 'comment': 'reply', 'date': fact['date']}
		return {'url': s['url'], 'video': s, 'comment': False}
	if 'reply' in fact:
		return {'url': f"{s['url']}#reply{fact['reply']}", 'video': s, 'comment': True}
	return {'url': s['url'], 'video': s, 'comment': False}


def note(d, lang):
	"""The footnote's text and the `sources` title of a document."""
	s, t = d['video'], bc.T[lang]
	creator = bc.creator(s.get('creator') or SOURCES_BY_URL[s['url']]['creator'], lang)
	if d['comment'] == 'reply':
		return REPLY[lang].format(creator=creator, title=s['title'], platform=s['platform'], date=d['date'])
	if d['comment']:
		return COMMENT[lang].format(creator=creator, title=s['title'], platform=s['platform'], date=s['published'])
	return t['src_title'].format(title=s['title'], platform=s['platform'], creator=creator, date=s['published'])


SOURCES_BY_URL = {}
for _s in SOURCES.values():
	SOURCES_BY_URL[_s['url']] = _s
	if _s.get('mirror'):
		SOURCES_BY_URL[_s['mirror']['url']] = _s


def version_of(source, fact=None):
	v = (fact or {}).get('version') or SOURCES[source]['version']
	return '1.0' if v == '公测' else v


def validate(facts, names, fill):
	for i, f in enumerate(facts):
		where = f'fact {i} ({f.get("page")})'
		kind, _, slug = f.get('page', '').partition('/')
		if kind not in KINDS or not (DOCS / kind / f'{slug}.md').exists():
			die(f'{where}: no page {f.get("page")!r}')
		cites = [f] + ([f['also']] if 'also' in f else [])
		for c in cites:
			if c.get('source') not in SOURCES:
				die(f'{where}: unknown source {c.get("source")!r}')
			if SOURCES[c['source']]['platform'] == 'NGA':
				if not isinstance(c.get('post'), int) or 'at' in c or 'reply' in c:
					die(f'{where}: a thread is cited by `post` (0 or the pid of a reply), not `at` or `reply`')
				if c['post'] and not re.fullmatch(r'\d{4}-\d{2}-\d{2}', c.get('date', '')):
					die(f'{where}: a reply needs its `date`')
			elif ('at' in c) == ('reply' in c) or 'post' in c:
				die(f'{where}: give `at` or `reply`, not both or neither')
		if 'also' in f:
			if doc(f['source'], f)['url'] == doc(f['also']['source'], f['also'])['url']:
				die(f'{where}: `also` cites the same document')
			for lang, x in f.get('text', {}).items():
				for c in cites:
					name = bc.creator(SOURCES[c['source']]['creator'], lang)
					if name not in x:
						die(f'{where}: a disagreement names both creators; the {lang} text lacks {name}')
		if set(f.get('text', {})) != set(LANGS):
			die(f'{where}: text not in en, zh-tw, ja and ko')
		v = version_of(f['source'], f)
		for lang, x in f['text'].items():
			fill(x, lang)  # stops on a name it does not know
			if v not in x:
				die(f'{where}: the {lang} text does not name version {v}: {x}')
			for kind, pats in cp.PATTERNS.items():
				for pat in pats + (cp.PATTERNS_JAKO[kind] if lang in ('ja', 'ko') else []):
					m = re.search(pat, x, flags=re.I)
					if m:
						die(f'{where}: {kind} wording "{m.group(0)}" in the {lang} text (pipeline/check_prose.py): {x}')


def rewrite(path, page, lang, facts, fill, urls):
	text = path.read_text()
	head, sep, body = text.partition('\n---\n')
	# Drop what an earlier run wrote: the section, and the videos in `sources`.
	body = re.sub(rf'\n## {re.escape(HEAD[lang])}\n.*?(?=\n## |\Z)', '', body, flags=re.S)
	head = re.sub(r'  - title: .*\n    url: (\S+)(?:\n|$)', lambda m: '' if m.group(1).split('#')[0] in urls or m.group(1).startswith('https://bbs.nga.cn/read.php?pid=') else m.group(0), head + '\n').rstrip('\n')
	mine = [f for f in facts if f['page'] == page]
	if mine:
		order, lines = [], []
		for f in mine:
			marks = ''
			for c in [f] + ([f['also']] if 'also' in f else []):
				d = doc(c['source'], c)
				if d['url'] not in [x['url'] for x in order]:
					order.append(d)
				marks += f"[^{[x['url'] for x in order].index(d['url']) + 1}]"
			lines.append(f"- {fill(f['text'][lang], lang)}{marks}")
		section = f'\n## {HEAD[lang]}\n\n' + '\n'.join(lines) + '\n\n'
		section += '\n'.join(f"[^{i}]: [{note(d, lang)}]({d['url']})" for i, d in enumerate(order, 1)) + '\n'
		m = re.search(rf'\n## {re.escape(EDITION[lang])}\n', body)
		body = body[:m.start()].rstrip('\n') + '\n' + section + body[m.start():] if m else body.rstrip('\n') + '\n' + section
		srcs = ''.join(f'\n  - title: {bc.yaml_str(note(d, lang))}\n    url: {d["url"]}' for d in order)
		head = re.sub(r'(\nsources:(?:\n  .*)+)', lambda m: m.group(1) + srcs, head, count=1)
	out = head + sep + body
	if not out.endswith('\n'):
		out += '\n'
	if out != text:
		path.write_text(out)
		return True
	return False


def main(argv):
	if not (argv == ['write'] or (argv[:1] == ['check'] and len(argv) <= 2)):
		print(__doc__)
		return 2
	rec = Path(argv[1]) if argv[1:] else REC
	facts = json.loads(rec.read_text())['facts'] if rec.exists() else []
	names = bc.Names()

	def wrap(kind, slug, name, lang):
		folder = 'arcanists' if kind == 'arc' else 'psychubes'
		return f'[{name}](/{LANGS[lang]}{folder}/{slug}/)' if (DOCS / folder / f'{slug}.md').exists() else name

	fill = bc.make_fill(names, wrap)
	validate(facts, names, fill)
	if argv[0] == 'check':
		print(f'facts valid: {len(facts)}')
		return 0
	urls = {doc(c['source'], c)['url'] for f in facts for c in [f] + ([f['also']] if 'also' in f else [])}
	for s in SOURCES.values():
		urls |= {s['url'], (s.get('mirror') or {}).get('url')}
	n = 0
	for kind in KINDS:
		for path in sorted((DOCS / kind).glob('*.md')):
			page = f'{kind}/{path.stem}'
			for lang, d in LANGS.items():
				p = DOCS / f'{d}{page}.md'
				if p.exists():
					n += rewrite(p, page, lang, facts, fill, urls)
	print(f'{len(facts)} facts; {n} page(s) changed')
	return 0


if __name__ == '__main__':
	sys.exit(main(sys.argv[1:]))
