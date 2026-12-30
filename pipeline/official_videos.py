"""Publisher links in the arcanist table and page notes. No player or playback claims."""
import re
from datetime import date

# Publisher pages only. The Japanese releases use Bluepoch's PR TIMES company ID.
PUBLISHERS = {
	'tw': r'https://re1999\.movergames\.com/(?:video\.html\?type=video)?',
	'jp': r'https://prtimes\.jp/main/html/rd/p/\d+\.000123449\.html',
}

LABELS = {
	'en': dict(title='Official videos', status='Playback not tested', link='{kind} ({region})',
		showcase='Character showcase', pv='Character trailer', interview='Voice actor interview', show='Joint cast program',
		tw='Taiwan', jp='Japan', showcases='Taiwan character showcases', trailers='Taiwan video gallery',
		regulus='Bluepoch Japan, Regulus trailer and interview', program='Bluepoch Japan, cast program'),
	'zh-tw': dict(title='官方影片', status='播放未核', link='{kind}（{region}）',
		showcase='角色展示', pv='人物 PV', interview='聲演訪談', show='聲優共演節目',
		tw='繁中區', jp='日區', showcases='繁中官網角色展示', trailers='繁中官網影片庫',
		regulus='Bluepoch 日區星銻 PV 與訪談公告', program='Bluepoch 日區聲優共演節目公告'),
	'ja': dict(title='公式動画', status='再生テスト未実施', link='{kind}（{region}）',
		showcase='キャラクター紹介', pv='キャラクターPV', interview='声優インタビュー', show='声優共演番組',
		tw='台湾', jp='日本', showcases='台湾公式サイトのキャラクター紹介', trailers='台湾公式サイトの動画一覧',
		regulus='Bluepoch 日本公式のレグルスPV・インタビュー公開告知', program='Bluepoch 日本公式の声優共演番組告知'),
	'ko': dict(title='공식 영상', status='재생 미확인', link='{kind} ({region})',
		showcase='캐릭터 소개', pv='캐릭터 PV', interview='성우 인터뷰', show='성우 공동 출연 방송',
		tw='대만', jp='일본', showcases='대만 공식 사이트 캐릭터 소개', trailers='대만 공식 사이트 영상 모음',
		regulus='Bluepoch 일본 레굴루스 PV 및 인터뷰 공개 공지', program='Bluepoch 일본 성우 공동 출연 방송 공지'),
}


def by_character(records, characters):
	"""One upload per character, even when several publisher pages link it."""
	sources = records['sources']
	uploads, pages = {}, {}
	for video in records['videos']:
		vid = video.get('id', '')
		key = video['platform'], vid
		if key[0] != 'youtube' or not re.fullmatch(r'[\w-]{11}', vid, re.ASCII):
			raise ValueError(f'invalid upload: {key}')
		try:
			date.fromisoformat(video.get('checked', ''))
		except ValueError:
			raise ValueError(f'{vid}: missing or invalid check date') from None
		slugs = video.get('characters', [])
		if not slugs or set(slugs) - characters.keys():
			raise ValueError(f'{vid}: unknown or missing arcanist {slugs}')
		if video.get('kind') not in ('showcase', 'pv', 'interview', 'show'):
			raise ValueError(f'{vid}: unknown purpose')
		if not video.get('sources'):
			raise ValueError(f'{vid}: missing publisher source')
		for name in video['sources']:
			source = sources.get(name, {})
			region = source.get('region')
			if (name not in ('showcases', 'trailers', 'regulus', 'program') or region not in PUBLISHERS
					or not re.fullmatch(PUBLISHERS[region], source.get('url', ''))):
				raise ValueError(f'{vid}: invalid publisher source {name}')
			identity = video['kind'], region
			if uploads.setdefault(key, identity) != identity:
				raise ValueError(f'{vid}: conflicting purpose or region')
			for slug in slugs:
				links, notes = pages.setdefault(slug, ({}, {}))
				links[key] = identity
				notes[source['url']] = name
	return pages


def render(page, lang):
	if not page:
		return '', ''
	t = LABELS[lang]
	links, notes = page
	items = []
	for (_, vid), (kind, region) in links.items():
		label = t['link'].format(kind=t[kind], region=t[region])
		items.append(f'[{label}](https://www.youtube.com/watch?v={vid})')
	row = f'| {t["title"]} | {" · ".join(items)} ({t["status"]}) |'
	sources = ''.join(f'\n  - title: "{t["title"]} · {t[name]}"\n    url: {url}' for url, name in notes.items())
	return row, sources


def update(text, page, lang):
	"""Replace only our own notes, keeping the pinned game and mechanics citations."""
	row, notes = render(page, lang)
	title = LABELS[lang]['title']
	if not row and title not in text:
		return text
	prefix = re.escape(title + ' · ')
	head, sep, body = text.partition('\n---\n')
	head = re.sub(rf'\n  - title: "{prefix}[^\n]*"\n    url: \S+', '', head)
	body = re.sub(rf'^\| {re.escape(title)} \| .*\|\n', '', body, flags=re.M)
	if row:
		body, count = re.subn(r'^\|.*\|\n(?!\|)', lambda m: m[0] + row + '\n', body, count=1, flags=re.M)
		if not count or '\nsources:\n' not in head:
			raise ValueError('missing profile table or page sources')
	return head.replace('\nsources:\n', '\nsources:' + notes + '\n', 1) + sep + body
