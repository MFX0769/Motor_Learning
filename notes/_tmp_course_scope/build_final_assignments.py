# -*- coding: utf-8 -*-
import re, base64, urllib.request
from pathlib import Path
SRC = Path(r'F:/电机复习_20261221/notes/_tmp_course_scope/assignments_all.md')
OUTDIR = Path(r'F:/电机复习_20261221/materials/作业')
IMGDIR = OUTDIR / 'images'
IMGDIR.mkdir(parents=True, exist_ok=True)
OUT = OUTDIR / '作业31项_题干与答案解析.md'
s = SRC.read_text(encoding='utf-8')
count = [0]
errors = []
def repl(m):
    val = m.group(1).strip()
    count[0] += 1
    idx = count[0]
    try:
        if val.startswith('data:image/'):
            head, b64 = val.split(',', 1)
            ext = '.png' if 'png' in head else ('.jpg' if 'jpeg' in head or 'jpg' in head else '.img')
            fn = f'img_{idx:02d}{ext}'
            (IMGDIR / fn).write_bytes(base64.b64decode(b64))
        elif val.startswith('http'):
            fn = 'img_%02d.png' % idx
            req = urllib.request.Request(val, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req, timeout=30) as resp:
                (IMGDIR / fn).write_bytes(resp.read())
        else:
            return m.group(0)
        return f'![公式图{idx}](images/{fn})'
    except Exception as e:
        errors.append((idx, str(e)))
        return m.group(0)
s2 = re.sub(r'\[图片 ([^\]]+)\]', repl, s)
s2 += '\n\n> 图片说明：文中 images/img_XX.png 是接口题面/选项中的公式或符号图片（共 18 张，已随本文件保存）。\n'
OUT.write_text(s2, encoding='utf-8', newline='')
print({'out': str(OUT), 'bytes': OUT.stat().st_size, 'images': count[0], 'saved': len(list(IMGDIR.glob('*'))), 'errors': errors})
