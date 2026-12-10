import { defineRouteMiddleware } from '@astrojs/starlight/route-data';
import { getCollection } from 'astro:content';
import { SITE, BASE, LOCALES, pageId, localeOf, idInLocale, htmlPath, mdPath, isoDate, isStoryText, isProfile, bareId } from './lib/site.mjs';

/** Ids of every page that exists, in every language (`index`, `zh-tw`, `ja/arcanists/sonetto`). */
const existing = new Set((await getCollection('docs', (doc) => !doc.data.draft)).map((doc) => doc.id));

/** Page id behind a site path such as `/reverse1999-wiki/ja/arcanists/` (with or without BASE). */
function idFromPath(path: string): string {
	const local = BASE && path.startsWith(BASE + '/') ? path.slice(BASE.length) : path;
	const trimmed = local.replace(/^\/+|\/+$/g, '');
	return trimmed === '' ? 'index' : trimmed;
}

type SidebarEntry = { type: 'link'; href: string } | { type: 'group'; entries: SidebarEntry[] };

/**
 * Drops links to pages a language does not have, and groups left empty. Starlight would
 * otherwise list its English fallback for a page that Japanese or Korean lack.
 */
function pruneSidebar(entries: SidebarEntry[]): SidebarEntry[] {
	return entries.flatMap((entry) => {
		if (entry.type === 'group') {
			const kept = pruneSidebar(entry.entries);
			return kept.length ? [{ ...entry, entries: kept }] : [];
		}
		if (/^[a-z]+:/i.test(entry.href)) return [entry];
		return existing.has(idFromPath(entry.href)) ? [entry] : [];
	});
}

/**
 * Adds the Markdown alternate link and JSON-LD to every page's <head>, keeps hreflang links
 * to the languages in which the page exists, and marks Starlight's fallback pages noindex.
 */
export const onRequest = defineRouteMiddleware((context) => {
	const route = context.locals.starlightRoute;
	route.sidebar = pruneSidebar(route.sidebar as SidebarEntry[]) as typeof route.sidebar;
	// Chapter and stage pages of the story (about 7,500) keep the Story group whole, and profile
	// pages (670) the Afflatus group of their arcanist; every other group keeps only its first
	// link, which the header's section links use. The whole sidebar (about 60 KB of HTML) on each
	// of them would take the site past the size GitHub Pages serves.
	// Pages of the community section keep the Community group whole, and every other group as its
	// index pages: the group's own links and the first link of each of its groups (the Arcanists
	// group: its six Afflatus pages). Every other page keeps only the Community group's first link
	// (the section index): its 85 guide links in every page's sidebar would push the answer, scope
	// and caveat past the first 5,000 characters of the HTML.
	const pid = pageId(route.entry.id);
	const community = (g: SidebarEntry) => JSON.stringify(g).includes('/community/');
	const inCommunity = /^community(\/|$)/.test(bareId(pid));
	// Boss pages (87 in each language) are not in the sidebar either: they keep the Enemies group
	// whole and every other group's first link, like profile pages. Pages outside enemies/ keep only
	// the Enemies group's first link: its 25 links would push the answer of the longest arcanist
	// pages (Nautika) past the first 5,000 characters of the HTML.
	const isBoss = /^enemies\/bosses\/[^/]+$/.test(bareId(pid));
	const enemies = (g: SidebarEntry) => JSON.stringify(g).includes('/enemies/');
	const inEnemies = /^enemies(\/|$)/.test(bareId(pid));
	const keep = isStoryText(pid)
		? (g: SidebarEntry) => JSON.stringify(g).includes('/story/')
		: isBoss
			? (g: SidebarEntry) => JSON.stringify(g).includes('/enemies/')
		: isProfile(pid)
			? (g: SidebarEntry) => JSON.stringify(g).includes(`/${bareId(pid).replace(/\/profile$/, '')}/"`)
			: inCommunity
				? community
				: (g: SidebarEntry) => !community(g) && (inEnemies || !enemies(g));
	if (keep) {
		const first = (entries: SidebarEntry[]): SidebarEntry[] => {
			for (const e of entries) {
				if (e.type === 'link') return [e];
				const inner = first(e.entries);
				if (inner.length) return inner;
			}
			return [];
		};
		// A kept group stays whole when its entries are links, and keeps only the kept groups
		// among its groups whole (the Arcanists group: the arcanist's Afflatus).
		const trim = (entries: SidebarEntry[]): SidebarEntry[] =>
			entries.map((g) => {
				if (g.type !== 'group') return g;
				if (!keep(g)) {
					const entries = inCommunity ? g.entries.flatMap((e) => (e.type === 'link' ? [e] : first(e.entries))) : first(g.entries);
					return { ...g, entries };
				}
				return g.entries.some((e) => e.type === 'group') ? { ...g, entries: trim(g.entries) } : g;
			});
		route.sidebar = trim(route.sidebar as SidebarEntry[]) as typeof route.sidebar;
	}

	const { data } = route.entry;
	const id = pageId(route.entry.id);
	// Starlight's built-in 404 page has no contract fields and no Markdown twin.
	if (!data.lastVerified || !data.sources) return;

	if (route.isFallback) {
		// An English page served at a Japanese or Korean address because that language does
		// not have it yet (records/pending.json). Not a page of that language: no index entry,
		// no hreflang links, no JSON-LD, not in that language's site search. Its Markdown
		// alternate is the English twin it shows. (route is a per-page copy.)
		route.entry.data.pagefind = false;
		route.head =route.head.filter((tag) => !(tag.tag === 'link' && tag.attrs?.hreflang));
		route.head.push({ tag: 'meta', attrs: { name: 'robots', content: 'noindex' }, content: '' });
		route.head.push({
			tag: 'link',
			attrs: { rel: 'alternate', type: 'text/markdown', href: SITE + mdPath(id) },
			content: '',
		});
		return;
	}

	// Starlight links every language; keep those in which this page exists.
	route.head = route.head.filter((tag) => {
		const lang = tag.tag === 'link' ? tag.attrs?.hreflang : undefined;
		if (!lang || lang === 'x-default') return true;
		const locale = LOCALES.find((l) => l.lang === lang);
		return Boolean(locale && existing.has(idInLocale(id, locale)));
	});

	route.head.push({
		tag: 'link',
		attrs: { rel: 'alternate', type: 'text/markdown', href: SITE + mdPath(id) },
		content: '',
	});

	const jsonLd = {
		'@context': 'https://schema.org',
		'@type': 'Article',
		headline: data.title,
		description: data.description,
		inLanguage: localeOf(id).lang,
		url: SITE + htmlPath(id),
		dateModified: isoDate(data.lastVerified),
		...(data.effectiveDate ? { datePublished: isoDate(data.effectiveDate) } : {}),
		...(data.aliases?.length ? { alternativeHeadline: data.aliases.join(', ') } : {}),
		about: {
			'@type': 'VideoGame',
			name: 'Reverse: 1999',
			alternateName: ['Reverse 1999', '重返未來：1999', '重返未来：1999', 'リバース：1999', '리버스: 1999'],
		},
		citation: data.sources.map((s: { url: string }) => s.url),
		encoding: { '@type': 'MediaObject', encodingFormat: 'text/markdown', contentUrl: SITE + mdPath(id) },
	};
	route.head.push({
		tag: 'script',
		attrs: { type: 'application/ld+json' },
		content: JSON.stringify(jsonLd).replace(/</g, '\\u003c'),
	});
});
