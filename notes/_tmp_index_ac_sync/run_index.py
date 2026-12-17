import argparse
import hashlib
import json
import shutil
import subprocess
import time
from pathlib import Path

import pymupdf

ROOT = Path.cwd()
TMP = ROOT / "notes" / "_tmp_index_ac_sync"
PDF_DIRS = [
    ROOT / "materials" / "课件" / "03_交流电机理论",
    ROOT / "materials" / "课件" / "04_同步电机",
]
PROMPT = (
    "请识别这张《电机学》课件页面，只依据图像，不要补写看不清的内容。"
    "用紧凑中文 JSON 输出且不要 Markdown 代码块，字段固定为："
    "title（页面标题或主题），keywords（关键词字符串数组），"
    "summary（1-2句内容摘要），formulas（关键公式字符串数组，无则空数组，可用LaTeX），"
    "figures（图示内容字符串数组，无则空数组），blank（是否空白页，布尔值），"
    "uncertain（是否存在看不清/无法核实，布尔值）。"
    "公式符号、下标和上下标尽量准确；不要输出解释性前后缀。"
)

def jobs():
    rows = []
    for d in PDF_DIRS:
        for p in sorted(d.glob("*.pdf"), key=lambda x: x.name):
            with pymupdf.open(p) as doc:
                for i in range(len(doc)):
                    rows.append({"path": p.relative_to(ROOT).as_posix(), "page": i + 1})
    return rows

def ps_call(args, timeout=180):
    exe = shutil.which("powershell") or "powershell"
    cmd = "& " + " ".join("'" + str(a).replace("'", "''") + "'" for a in args)
    return subprocess.run(
        [exe, "-NoProfile", "-NonInteractive", "-Command", cmd],
        capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout
    )

def parse_json_output(text):
    text = text.strip()
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        start = text.find("{")
        end = text.rfind("}")
        if start >= 0 and end > start:
            return json.loads(text[start:end + 1])
        raise

def find_url(obj):
    if isinstance(obj, dict):
        for k in ("temp_url", "url", "download_url"):
            if isinstance(obj.get(k), str) and obj[k].startswith("https://"):
                return obj[k]
        for v in obj.values():
            found = find_url(v)
            if found:
                return found
    elif isinstance(obj, list):
        for v in obj:
            found = find_url(v)
            if found:
                return found
    return None

def upload_with_retry(png):
    last = ""
    for attempt in range(3):
        r = ps_call(["mcode-tools", "upload_temp_url", str(png)], timeout=180)
        if r.returncode == 0:
            try:
                url = find_url(parse_json_output(r.stdout))
                if url:
                    return url
                last = "no HTTPS URL in output: " + r.stdout[:500]
            except Exception as e:
                last = f"parse error: {e}; stdout={r.stdout[:500]}"
        else:
            last = f"exit={r.returncode}; stderr={r.stderr[-1000:]}"
        if attempt < 2:
            time.sleep(2 + attempt * 3)
    raise RuntimeError("upload failed after 3 attempts: " + last)

def describe_with_retry(args_path, raw_path):
    last = ""
    for attempt in range(3):
        r = ps_call(["mcode-tools", "connector", "call", "connector__matrix__describe_images", "--args-file", str(args_path)], timeout=600)
        if r.returncode == 0:
            raw_path.write_text(r.stdout, encoding="utf-8", newline="")
            try:
                parse_json_output(r.stdout)
                return
            except Exception as e:
                last = f"invalid JSON output: {e}; stdout={r.stdout[:500]}"
        else:
            last = f"exit={r.returncode}; stderr={r.stderr[-1500:]}"
        if attempt < 2:
            time.sleep(3 + attempt * 5)
    raw_path.with_suffix(".err.txt").write_text(last, encoding="utf-8", newline="")
    raise RuntimeError("describe failed after 3 attempts: " + last)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--start", type=int, required=True)
    ap.add_argument("--end", type=int, required=True)
    ns = ap.parse_args()
    TMP.mkdir(parents=True, exist_ok=True)
    all_jobs = jobs()
    selected = all_jobs[ns.start:ns.end]
    if not selected:
        raise SystemExit("empty range")
    tag = f"{ns.start:03d}_{ns.end:03d}"
    result_path = TMP / f"result_{tag}.json"
    meta_path = TMP / f"meta_{tag}.json"
    args_path = TMP / f"args_{tag}.json"
    if result_path.exists() and result_path.stat().st_size > 0 and meta_path.exists():
        print(f"SKIP {tag}: result exists", flush=True)
        return
    if args_path.exists() and meta_path.exists():
        print(f"RESUME {tag}: reuse uploaded URLs", flush=True)
        describe_with_retry(args_path, result_path)
        print(f"DONE {tag}: {result_path.name}", flush=True)
        return
    image_info = []
    metas = []
    for offset, job in enumerate(selected):
        pdf = ROOT / job["path"]
        with pymupdf.open(pdf) as doc:
            page = doc[job["page"] - 1]
            pix = page.get_pixmap(matrix=pymupdf.Matrix(2, 2), alpha=False)
            png = TMP / "page.png"
            pix.save(png)
        raw = png.read_bytes()
        meta = dict(job)
        meta.update({
            "sha256": hashlib.sha256(raw).hexdigest(),
            "width": pix.width,
            "height": pix.height,
            "png_bytes": len(raw),
        })
        metas.append(meta)
        url = upload_with_retry(png)
        image_info.append({
            "url": url,
            "mime_type": "image/png",
            "prompt": f"文件：{job['path']}；PDF页码：{job['page']}。\n" + PROMPT,
        })
        print(f"UPLOAD {ns.start + offset + 1}/{len(all_jobs)} {job['path']} p{job['page']}", flush=True)
    args_path.write_text(json.dumps({"image_info": image_info}, ensure_ascii=False, indent=2), encoding="utf-8", newline="")
    meta_path.write_text(json.dumps(metas, ensure_ascii=False, indent=2), encoding="utf-8", newline="")
    describe_with_retry(args_path, result_path)
    print(f"DONE {tag}: {result_path.name}", flush=True)

if __name__ == "__main__":
    main()
