# -*- coding: utf-8 -*-
import json, re, html, urllib.request, hashlib, unicodedata
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import RecordingPen

BASE = Path(r'F:/电机复习_20261221/notes/_tmp_course_scope')
NOTO = Path(r'C:/Windows/Fonts/NotoSansSC-VF.ttf')
OUT = Path(r'F:/电机复习_20261221/notes/_tmp_course_scope/assignments_all.md')

ORDER = [
 ('基础原理','磁场、磁链与磁能',89060769),
 ('基础原理','机电能量转换原理',89060770),
 ('基础原理','电磁转矩的生成',89060771),
 ('基础原理','空间矢量',89060772),
 ('基础原理','空间矢量与转矩生成',89060773),
 ('直流电机','直流电动机基本结构和工作原理',89340464),
 ('直流电机','直流电枢绕组',89341502),
 ('直流电机','直流电机磁场',89347480),
 ('直流电机','直流电机的感应电动势和电磁转矩',89348863),
 ('直流电机','直流电动机的基本方程',89833448),
 ('直流电机','直流电动机的运行特性',89834621),
 ('直流电机','直流电动机稳定运行的条件',89836713),
 ('交流电机理论','交流绕组的构成',91025972),
 ('交流电机理论','交流绕组的电动势',91050468),
 ('交流电机理论','单相绕组的磁动势',91050880),
 ('交流电机理论','三相绕组磁动势、电动势作业',89026151),
 ('交流电机理论','三相绕组的电流、磁链、电动势和电压矢量',91060998),
 ('交流电机理论','坐标变换与矢量变换',91061639),
 ('交流电机理论','交流电动机的电磁转矩及其控制',91062033),
 ('同步电机','同步电机的基本结构、励磁方式和额定值',91064600),
 ('同步电机','隐极同步电机的定子电压矢量和相量方程、相矢图和等效电路',91067295),
 ('同步电机','凸极同步电动机的定子电压矢量和相量方程、相矢图和等效电路',91097837),
 ('同步电机','同步电动机的电磁功率和功率方程、电磁转矩和转矩方程',91093741),
 ('同步电机','同步电动机的运行特性',91101967),
 ('同步电机','永磁同步电动机',91102707),
 ('感应电机','感应电动机的结构和工作原理',91843138),
 ('感应电机','三相感应电动机的电压方程和等效电路',91844621),
 ('感应电机','三相感应电动机的功率方程和转矩方程',91847179),
 ('感应电机','三相感应电动机的转矩-转差率特性',91915625),
 ('感应电机','三相感应电动机的工作特性',91922497),
 ('感应电机','三相感应电动机的运动方程',91929631),
]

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
    raw = ''.join(mp.get(ch, ch) for ch in s)
    return unicodedata.normalize('NFKC', raw)

def decode_html(s, mp):
    if not s:
        return ''
    def repl(m):
        return m.group(1) + dec_text(m.group(2), mp) + m.group(3)
    s = re.sub(r'(<span[^>]*xuetangx-com-encrypted-font[^>]*>)(.*?)(</span>)', repl, s, flags=re.S)
    s = re.sub(r'<img[^>]*src=["\']([^"\']+)["\'][^>]*>', r'[图片 \1]', s, flags=re.I)
    s = re.sub(r'<br\s*/?>', '\n', s, flags=re.I)
    s = re.sub(r'</p\s*>', '\n', s, flags=re.I)
    s = re.sub(r'<[^>]+>', '', s)
    s = html.unescape(s).replace('\xa0', ' ')
    s = re.sub(r'[ \t]+', ' ', s)
    s = re.sub(r'\n\s*\n+', '\n', s)
    return s.strip()

def fmt_answer(ans):
    if ans in (None, [], {}, ''):
        return ''
    if isinstance(ans, list):
        vals = []
        for x in ans:
            if x == 'true': vals.append('正确')
            elif x == 'false': vals.append('错误')
            else: vals.append(str(x))
        return '、'.join(vals)
    if ans == 'true': return '正确'
    if ans == 'false': return '错误'
    return str(ans)

def main():
    lines = []
    lines.append('# 雨课堂作业 31 项：题干、选项、答案与解析')
    lines.append('')
    lines.append('> 来源：雨课堂 · 电机学（杨秀丽，2026秋-24机器人工程1-2，classroom_id=32700362）学习日志 type=19 学习单元/作业，共 31 项。')
    lines.append('> 获取时间：2026-12-17。31 项均“已截止考核”；数据来自作业接口同一响应中的题面、选项、作答/答案与解析。')
    lines.append('> 说明：题干与选项中的 xuetangx-com-encrypted-font 已按同响应字体解码（字形轮廓比对思源黑体/Noto Sans SC），共 226 题；填空题的空白答案接口未给出时保留“[填空]”占位；主观题参考答案来自 user.explain，可能为平台参考答案而非官方评分标准。')
    lines.append('> 章节顺序：基础原理 → 直流电机 → 交流电机理论 → 同步电机 → 感应电机。')
    lines.append('')
    # TOC
    lines.append('## 目录')
    lines.append('')
    count = 0
    total_score = 0
    for mod, title, leaf in ORDER:
        raw = json.loads((BASE / f'assign_{leaf}_raw.json').read_text(encoding='utf-8'))
        n = len(raw.get('problems', []))
        score = sum(float(p.get('score') or 0) for p in raw.get('problems', []))
        count += n; total_score += score
        lines.append(f"- {mod}｜{title}（{n} 题 / {score:g} 分）")
    lines.append('')
    lines.append(f'**合计：31 项，{count} 题，{total_score:g} 分。**')
    lines.append('')
    current_mod = None
    processed = 0
    for mod, title, leaf in ORDER:
        raw = json.loads((BASE / f'assign_{leaf}_raw.json').read_text(encoding='utf-8'))
        mp = font_map(raw['font'])
        if mod != current_mod:
            current_mod = mod
            lines += ['', f'# {mod}', '']
        lines += ['', f'## {title}', '', f'> leaf={leaf}｜{len(raw.get("problems", []))} 题']
        for p in raw.get('problems', []):
            processed += 1
            lines += ['', f'### {p.get("index")}. {p.get("type")}（{p.get("score")} 分）', '']
            body = decode_html(p.get('body', ''), mp)
            lines.append(body if body else '(题干为空)')
            for o in p.get('options', []):
                val = decode_html(o.get('value', ''), mp)
                if val:
                    lines.append(f'- **{o.get("key")}** {val}')
            ans = fmt_answer(p.get('answer'))
            if ans:
                lines.append(f'- **答案**：{ans}')
            exp = decode_html(p.get('explain', ''), mp)
            if exp:
                lines.append(f'- **解析/参考答案**：{exp}')
        lines.append('')
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text('\n'.join(lines), encoding='utf-8', newline='')
    print(json.dumps({'out': str(OUT), 'assignments': len(ORDER), 'questions': count, 'score': total_score, 'processed': processed, 'bytes': OUT.stat().st_size, 'lines': len(lines)}, ensure_ascii=False))

if __name__ == '__main__':
    main()
