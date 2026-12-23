# Writes the Simplified Chinese pages (src/content/docs/zh-cn/) from the Traditional
# Chinese pages (src/content/docs/zh-tw/). Run it after every change to a zh-tw page:
#
#   uv run --with opencc-python-reimplemented scripts/to-zh-cn.py
#
# Steps: replace Taiwan wording with the wording of the mainland official site (VOC), convert the characters (OpenCC tw2s), swap the title with its
# Simplified alias, and point links at /zh-cn/. Source URLs are kept as they are.
# OpenCC's phrase mode (tw2sp) is not used: it rewrites game terms.

import glob
import os
import re
import sys

from opencc import OpenCC

cc = OpenCC('tw2s')
root = sys.argv[1] if len(sys.argv) > 1 else 'src/content/docs'

# Taiwan wording -> wording of the mainland official site (re.bluepoch.com) and of the
# mainland client's text. Applied in order, before the character conversion. Names of
# arcanists, skills, statuses and items whose mainland string is not the plain conversion of
# the global Traditional Chinese one are added from records/names-voc.json.
VOC = [
    # Wording
    ('機率', '概率'), ('伺服器', '服务器'), ('透過', '通过'), ('帳號', '账号'), ('登入', '登录'),
    ('介面', '界面'), ('用戶端', '客户端'), ('遊戲資料', '游戏数据'), ('網路', '网络'), ('資訊', '信息'),
    ('計畫', '计划'), ('中國大陸', '中国大陆'),
    # Devices and keys (systems/controls, the keys of community/)
    ('滑鼠', '鼠标'), ('空白鍵', '空格键'), ('預設按鍵', '默认按键'), ('預設為關閉', '默认关闭'), ('暫停選單', '暂停菜单'), ('它的圖示', '它的图标'), ('分頁', '标签页'),
    ('確認視窗', '确认窗口'), ('其他視窗', '其他窗口'), ('隊友視窗', '队友窗口'), ('會儲存記錄', '会保存记录'),
]

# Sentences that quote a Traditional Chinese name: put the name back after conversion.
# Names whose Simplified form in the game is not the plain conversion of the Traditional one
# (written by pipeline/names_voc.py from the records). Longest first, before the wording list.
import json  # noqa: E402
_names = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'records', 'names-voc.json')
if os.path.exists(_names):
    VOC = [tuple(p) for p in json.load(open(_names, encoding='utf-8')) if tuple(p) not in VOC] + VOC

FIXES = {}

# Table columns and row labels whose cells are names in another language or script (see page()).
KEEP_COLUMNS = {'繁體中文', '日文', '日本語', '其他語言'}
KEEP_ROWS = {'繁體中文', '日文'}
CELL = re.compile(r'(?<!\\)\|')
# A Japanese run: kana (not the middle dot ・, which Chinese names use too) with the kanji around it.
KANA_RUN = re.compile(r'[\u3005\u4e00-\u9fff\u3041-\u3096\u30a1-\u30fa\u30fc]*[\u3041-\u3096\u30a1-\u30fa\u30fc][\u3005\u4e00-\u9fff\u3041-\u3096\u30a1-\u30fa\u30fc]*')


def conv(s):
    for a, b in VOC:
        s = s.replace(a, b)
    return cc.convert(s)


def page(src, rel):
    text = open(src, encoding='utf-8').read()
    m = re.match(r'---\n(.*?)\n---\n(.*)', text, re.S)
    lines, body = m.group(1).split('\n'), m.group(2)

    title = next(l for l in lines if l.startswith('title:'))[6:].strip()
    start = next((k for k, l in enumerate(lines) if l.startswith('aliases:')), None)
    aliases, end = [], None
    if start is not None:
        end = start + 1
        while end < len(lines) and lines[end].startswith('  - '):
            aliases.append(lines[end][4:])
            end += 1
    # The Simplified name is an alias of the zh-tw page: it becomes the title, and the
    # Traditional title takes its place among the aliases.
    simplified = conv(title)
    if simplified != title:
        if simplified not in aliases:
            sys.exit(f'{rel}: add the alias "{simplified}" to the zh-tw page')
        aliases = [title if a == simplified else a for a in aliases]
        title = simplified

    out = []
    for k, l in enumerate(lines):
        if l.startswith('title:'):
            out.append('title: ' + title)
        elif start is not None and start < k < end:
            out.append('  - ' + aliases[k - start - 1])
        elif l.lstrip().startswith('url:'):
            out.append(l)
        else:
            out.append(conv(l))
    front = '\n'.join(out)

    if '```' in body:
        sys.exit(f'{rel}: code blocks are not handled; keep them unconverted before using them')
    # A table whose header names both scripts holds names in each script: its rows stay
    # as written and only the header is converted. In other tables, a column of Traditional
    # Chinese, Japanese or other-language names, and the value of a row labelled with one of
    # those languages, stay as written. The header cell 日本語 names the language in its own
    # script, as English and 한국어 do beside it, and stays too.
    out_lines, keep, keep_cols = [], False, set()
    for l in body.split('\n'):
        if not l.startswith('|'):
            keep, keep_cols = False, set()
            out_lines.append(conv(l))
            continue
        cells = CELL.split(l)[1:-1]
        if not out_lines or not out_lines[-1].startswith('|'):
            keep = '繁體中文' in l and '簡體中文' in l
            keep_cols = {i for i, c in enumerate(cells) if c.strip() in KEEP_COLUMNS}
            out_lines.append('|' + '|'.join(c if c.strip() == '日本語' else conv(c) for c in cells) + '|')
            continue
        if keep:
            out_lines.append(l)
            continue
        row = cells[0].strip() in KEEP_ROWS
        out_lines.append('|' + '|'.join(c if i in keep_cols or (row and i > 0) else conv(c)
                                        for i, c in enumerate(cells)) + '|')
    body = '\n'.join(out_lines)
    for a, b in FIXES.get(rel, []):
        if a not in front + body:
            sys.exit(f'{rel}: FIXES entry no longer matches: {a}')
        front, body = front.replace(a, b), body.replace(a, b)
    body = body.replace('/zh-tw/', '/zh-cn/')
    # Japanese is never converted: every Japanese run of the zh-tw page is still there.
    for run in sorted(set(KANA_RUN.findall(m.group(2)))):
        if run not in body:
            sys.exit(f'{rel}: the Japanese text "{run}" was converted; add its column to KEEP_COLUMNS or its row to KEEP_ROWS')

    dst = os.path.join(root, 'zh-cn', rel)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    open(dst, 'w', encoding='utf-8').write('---\n' + front + '\n---\n' + body)


base = os.path.join(root, 'zh-tw')
files = sorted(glob.glob(base + '/**/*.md', recursive=True))
# The story and profile pages of zh-cn hold the mainland client's own text: pipeline/story.py
# and pipeline/profile.py write them. The enemy and garment pages are written below (pipeline/enemies.py,
# pipeline/garments.py).
files = [f for f in files if not os.path.relpath(f, base).startswith('story' + os.sep)
    and not os.path.relpath(f, base).startswith('enemies' + os.sep)
    and not os.path.relpath(f, base).startswith('garments' + os.sep)
    and not re.match(r'arcanists/[^/]+/profile\.md$', os.path.relpath(f, base).replace(os.sep, '/'))]
for f in files:
    page(f, os.path.relpath(f, base))
print(len(files), 'pages written to', os.path.join(root, 'zh-cn'))

# The kit of an arcanist page is the game's own text: the zh-cn page takes the mainland
# client's, not a conversion of the global client's Traditional Chinese (pipeline/kit_text.py).
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'pipeline'))
import kit_text  # noqa: E402
done = [m.group(1) for m in (re.match(r'arcanists/([^/]+)\.md$', os.path.relpath(f, base).replace(os.sep, '/')) for f in files) if m]
done = [s for s in done if kit_text.has_game_kit(s)]
for s in done:
    kit_text.rewrite(s, 'zh-cn')
print(len(done), 'arcanist kits written from the mainland client')

# The effect of a Psychube page likewise (pipeline/psychube.py).
import psychube  # noqa: E402
cubes = [m.group(1) for m in (re.match(r'psychubes/([^/]+)\.md$', os.path.relpath(f, base).replace(os.sep, '/')) for f in files) if m]
cubes = [s for s in cubes if s in psychube.REC]
for s in cubes:
    psychube.rewrite_effect(s, 'zh-cn')
print(len(cubes), 'Psychube effects written from the mainland client')

# And the effect column of the Statuses page (pipeline/write_systems.py).
import write_systems  # noqa: E402
st = os.path.join(root, 'zh-cn', 'systems', 'statuses.md')
page_text = write_systems.zh_cn_statuses(open(st, encoding='utf-8').read())
open(st, 'w', encoding='utf-8').write(page_text)
print('statuses: effects written from the mainland client')

# The enemy pages: labels converted from zh-tw, names, levels and game text from the mainland
# client (pipeline/enemies.py).
import enemies  # noqa: E402
print(enemies.write_zh_cn(conv), 'enemy pages written from the mainland client')

# The garment pages likewise, and the Garments row of the arcanist pages, whose names are the
# mainland client's (pipeline/garments.py).
import garments  # noqa: E402
pages_written, rows = garments.write_zh_cn(conv)
print(pages_written, 'garment pages written from the mainland client;', rows, 'arcanist pages given the mainland garment names')
