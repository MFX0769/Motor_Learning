import sys, json, re, html, urllib.request, os, hashlib
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import RecordingPen

BASE = Path(r'F:/电机复习_20261221/notes/_tmp_course_scope')
NOTO = Path(r'C:/Windows/Fonts/NotoSansSC-VF.ttf')

def sig(font, gname):
    pen = RecordingPen()
    font.getGlyphSet()[gname].draw(pen)
    return tuple((op, tuple(tuple(p) if isinstance(p, (tuple, list)) else p for p in args)) for op, args in pen.value)

_ref = None
def ref_map():
    global _ref
    if _ref is None:
        nf = TTFont(str(NOTO))
        _ref = {}
        for cp, g in nf.getBestCmap().items():
            _ref[sig(nf, g)] = chr(cp)
    return _ref

def font_map(url):
    name = url.rsplit('/', 1)[-1]
    p = BASE / name
    if not p.exists():
        urllib.request.urlretrieve(url, p)
    key = hashlib.sha1(p.read_bytes()).hexdigest()
    cache = BASE / ('map_' + key + '.json')
    if cache.exists():
        return json.loads(cache.read_text(encoding='utf-8'))
    cf = TTFont(str(p))
    cmap = cf.getBestCmap()
    ref = ref_map()
    mp = {}
    for cp, g in cmap.items():
        s = sig(cf, g)
        if s in ref:
            mp[chr(cp)] = ref[s]
    cache.write_text(json.dumps(mp, ensure_ascii=False), encoding='utf-8')
    return mp

def dec_text(s, mp):
    return ''.join(mp.get(ch, ch) for ch in s)

def decode_html(s, mp):
    if not s:
        return ''
    def repl(m):
        inner = m.group(2)
        return m.group(1) + dec_text(inner, mp) + m.group(3)
    s = re.sub(r'(<span[^>]*xuetangx-com-encrypted-font[^>]*>)(.*?)(</span>)', repl, s, flags=re.S)
    # images -> markdown placeholder
    s = re.sub(r'<img[^>]*src=["\']([^"\']+)["\'][^>]*>', r' [图片 \1] ', s, flags=re.I)
    s = re.sub(r'<br\s*/?>', '\n', s, flags=re.I)
    s = re.sub(r'</p\s*>', '\n', s, flags=re.I)
    s = re.sub(r'<[^>]+>', '', s)
    s = html.unescape(s)
    s = s.replace('\xa0', ' ')
    s = re.sub(r'[ \t]+', ' ', s)
    s = re.sub(r'\n\s*\n+', '\n', s)
    return s.strip()

def md_for(raw):
    mp = font_map(raw['font'])
    out = [f"## {raw['name']}", '', f"- leaf: {raw['leaf']}；题量: {len(raw['problems'])}"]
    for p in raw['problems']:
        out += ['', f"### {p['index']}. {p['type']}（{p['score']}分）", '', decode_html(p['body'], mp)]
        opts = [o for o in p.get('options', []) if o.get('value') or o.get('key') not in ('true', 'false')]
        for o in p.get('options', []):
            val = decode_html(o.get('value', ''), mp)
            if val:
                out.append(f"- **{o.get('key')}** {val}")
        ans = p.get('answer')
        if ans not in (None, [], {}, ''):
            out.append(f"- **答案**：{ans}")
        exp = decode_html(p.get('explain', ''), mp)
        if exp:
            out.append(f"- **解析/参考答案**：{exp}")
    return '\n'.join(out)

if __name__ == '__main__':
    raw = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
    print(md_for(raw))
