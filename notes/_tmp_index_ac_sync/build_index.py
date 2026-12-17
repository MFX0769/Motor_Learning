import json
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path.cwd()
TMP = ROOT / "notes" / "_tmp_index_ac_sync"
OUT = ROOT / "materials" / "课件索引" / "02_交流电机理论与同步电机.md"
BT = chr(96)
PDF_DIRS = [
    ROOT / "materials" / "课件" / "03_交流电机理论",
    ROOT / "materials" / "课件" / "04_同步电机",
]

def clean(value):
    if value is None:
        return ""
    return re.sub(r"\s+", " ", str(value)).strip()

def formula_clean(value):
    s = clean(value)
    return s.replace("\\\\", "\\")

def parse_description(text):
    s = str(text).strip()
    fence = BT * 3
    if s.startswith(fence):
        s = s[len(fence):]
        if s.startswith("json"):
            s = s[4:]
        s = s.strip()
    if s.endswith(fence):
        s = s[:-len(fence)].strip()
    try:
        obj = json.loads(s)
    except json.JSONDecodeError:
        start = s.find("{")
        end = s.rfind("}")
        if start < 0 or end <= start:
            raise
        obj = json.loads(s[start:end + 1])
    if not isinstance(obj, dict):
        raise ValueError("description is not an object")
    return obj

def as_list(value):
    if value is None:
        return []
    if isinstance(value, list):
        return [clean(x) for x in value if clean(x)]
    return [clean(value)] if clean(value) else []

def load_all():
    jobs = []
    pdfs = []
    for d in PDF_DIRS:
        for p in sorted(d.glob("*.pdf"), key=lambda x: x.name):
            rel = p.relative_to(ROOT).as_posix()
            pdfs.append((rel, p))
    import pymupdf
    for rel, p in pdfs:
        with pymupdf.open(p) as doc:
            for i in range(len(doc)):
                jobs.append({"path": rel, "page": i + 1})
    result_files = sorted(TMP.glob("result_*.json"), key=lambda p: int(p.name.split("_")[1]))
    meta_files = sorted(TMP.glob("meta_*.json"), key=lambda p: int(p.name.split("_")[1]))
    records_by_key = {}
    parse_failures = []
    for mf, rf in zip(meta_files, result_files):
        metas = json.loads(mf.read_text(encoding="utf-8"))
        payload = json.loads(rf.read_text(encoding="utf-8"))
        results = payload.get("results", []) if isinstance(payload, dict) else []
        if len(results) != len(metas):
            parse_failures.append(f"{mf.name}/{rf.name}: result count {len(results)} != meta count {len(metas)}")
        for idx, meta in enumerate(metas):
            key = (meta["path"], int(meta["page"]))
            item = results[idx] if idx < len(results) else None
            rec = dict(meta)
            rec["ok"] = False
            rec["reason"] = "未找到识别结果"
            if isinstance(item, dict) and item.get("success"):
                try:
                    desc = parse_description(item.get("description", ""))
                    rec.update({
                        "ok": True,
                        "title": clean(desc.get("title")) or "未命名页",
                        "keywords": as_list(desc.get("keywords")),
                        "summary": clean(desc.get("summary")),
                        "formulas": [formula_clean(x) for x in as_list(desc.get("formulas"))],
                        "figures": as_list(desc.get("figures")),
                        "blank": bool(desc.get("blank")),
                        "uncertain": bool(desc.get("uncertain")),
                        "reason": "",
                    })
                except Exception as e:
                    rec["reason"] = f"识别 JSON 解析失败：{e}"
            elif isinstance(item, dict):
                rec["reason"] = clean(item.get("error")) or "识别接口返回失败"
            records_by_key[key] = rec
    missing = [(j["path"], j["page"]) for j in jobs if (j["path"], j["page"]) not in records_by_key]
    for path, page in missing:
        records_by_key[(path, page)] = {"path": path, "page": page, "ok": False, "reason": "缺少识别批次"}
    if parse_failures:
        for msg in parse_failures:
            print("WARN", msg)
    ordered = [records_by_key[(j["path"], j["page"])] for j in jobs]
    return pdfs, jobs, ordered

def mark_duplicates(records):
    groups = defaultdict(list)
    for rec in records:
        if rec.get("sha256"):
            groups[rec["sha256"]].append(rec)
    duplicate_groups = []
    for sha, group in groups.items():
        if len(group) < 2:
            continue
        labels = [f"{r['path']} p{r['page']}" for r in group]
        duplicate_groups.append(labels)
        first = group[0]
        for rec in group:
            if rec is first:
                rec["duplicate"] = "重复页组基准；同组另有：" + "、".join(labels[1:])
            else:
                rec["duplicate"] = f"重复页（渲染图与 {first['path']} p{first['page']} 完全一致）"
    return duplicate_groups

def code_list(items):
    if not items:
        return "无"
    return "；".join(BT + x.replace(BT, "\\" + BT) + BT for x in items)

def render(pdfs, records, duplicate_groups):
    lines = []
    lines.append("# 交流电机理论与同步电机课件逐页索引")
    lines.append("")
    lines.append(f"> 范围：{BT}materials/课件/03_交流电机理论{BT} 与 {BT}materials/课件/04_同步电机{BT} 下全部 PDF。")
    lines.append(f"> 统计：13 份 PDF，194 页；页数以 PyMuPDF 实际打开结果为准（{BT}materials/清单.md{BT} 中两组标注合计 179 页，与本目录实际相差 15 页）。")
    lines.append(f"> 方法：PyMuPDF 逐页渲染 PNG，经 {BT}upload_temp_url{BT} 上传后由 {BT}connector__matrix__describe_images{BT} 识别；重复页按渲染图 SHA-256 完全一致判定。")
    lines.append(f"> 口径：摘要、公式、图示均来自页面图像识别；{BT}待核实{BT} 表示模型标记看不清或识别不完整，请回看原 PDF。")
    lines.append("")
    by_pdf = defaultdict(list)
    for rec in records:
        by_pdf[rec["path"]].append(rec)
    for rel, p in pdfs:
        rows = by_pdf[rel]
        lines.append(f"## {BT}{rel}{BT}（{len(rows)} 页）")
        lines.append("")
        for rec in rows:
            page = rec["page"]
            if not rec.get("ok"):
                title = "识别失败"
                keywords = ["待核实"]
                summary = f"本页未能完成识别：{rec.get('reason', '未知原因')}。"
                formulas, figures = [], []
                flags = ["识别失败"]
            else:
                title = rec.get("title") or "未命名页"
                keywords = rec.get("keywords", [])
                summary = rec.get("summary", "")
                formulas = rec.get("formulas", [])
                figures = rec.get("figures", [])
                flags = []
                if rec.get("blank"):
                    flags.append("空白页")
                    summary = "空白页，无正文内容。"
                    formulas, figures = [], []
                if rec.get("duplicate"):
                    flags.append(rec["duplicate"])
                if rec.get("uncertain"):
                    flags.append("部分内容待核实")
                if not flags:
                    flags.append("已识别")
            kw = "、".join(keywords) if keywords else "无"
            lines.append(f"- **p{page}｜{title}**｜路径：{BT}{rel}{BT}")
            lines.append(f"  - 关键词：{kw}｜摘要：{summary or '无'}")
            lines.append(f"  - 公式：{code_list(formulas)}｜图示：{code_list(figures)}｜标记：{'；'.join(flags)}")
        lines.append("")
    problems = [r for r in records if (not r.get("ok")) or r.get("uncertain")]
    lines.append("## 失败或未核实页码")
    lines.append("")
    if not problems:
        lines.append("无。")
    else:
        for rec in problems:
            if not rec.get("ok"):
                reason = rec.get("reason", "识别失败")
            else:
                reason = "模型标记部分内容看不清或无法核实"
            lines.append(f"- {BT}{rec['path']}{BT} p{rec['page']}：{reason}")
    lines.append("")
    lines.append("## 重复页组")
    lines.append("")
    if not duplicate_groups:
        lines.append("未发现渲染图完全一致的重复页。")
    else:
        for group in duplicate_groups:
            lines.append("- " + "；".join(f"{BT}{x}{BT}" for x in group))
    lines.append("")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("\n".join(lines), encoding="utf-8", newline="")
    return problems, duplicate_groups

def validate(pdfs, jobs, records, problems, duplicate_groups):
    errors = []
    if len(pdfs) != 13:
        errors.append(f"PDF count {len(pdfs)} != 13")
    if len(jobs) != 194 or len(records) != 194:
        errors.append(f"page count jobs={len(jobs)} records={len(records)} != 194")
    keys = [(r["path"], r["page"]) for r in records]
    if len(set(keys)) != len(keys):
        errors.append("duplicate path/page keys")
    expected = set((j["path"], j["page"]) for j in jobs)
    if set(keys) != expected:
        errors.append("page coverage mismatch")
    for mf in TMP.glob("meta_*.json"):
        if mf.read_bytes().startswith(b"\xef\xbb\xbf"):
            errors.append(f"BOM in {mf.name}")
    for rf in TMP.glob("result_*.json"):
        if rf.read_bytes().startswith(b"\xef\xbb\xbf"):
            errors.append(f"BOM in {rf.name}")
    if OUT.read_bytes().startswith(b"\xef\xbb\xbf"):
        errors.append("BOM in output markdown")
    text = OUT.read_text(encoding="utf-8")
    entry_count = len(re.findall(r"^- \*\*p\d+｜", text, flags=re.M))
    if entry_count != 194:
        errors.append(f"markdown entry count {entry_count} != 194")
    return {
        "output": OUT.relative_to(ROOT).as_posix(),
        "pdf_count": len(pdfs),
        "total_pages": len(records),
        "entry_count": entry_count,
        "failed_or_unverified": [{"path": r["path"], "page": r["page"], "reason": (r.get("reason") if not r.get("ok") else "uncertain")} for r in problems],
        "duplicate_groups": duplicate_groups,
        "errors": errors,
    }

if __name__ == "__main__":
    pdfs, jobs, records = load_all()
    duplicate_groups = mark_duplicates(records)
    problems, duplicate_groups = render(pdfs, records, duplicate_groups)
    report = validate(pdfs, jobs, records, problems, duplicate_groups)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    if report["errors"]:
        raise SystemExit(1)
