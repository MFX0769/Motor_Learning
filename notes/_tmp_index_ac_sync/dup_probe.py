import json
from pathlib import Path
import numpy as np
import pymupdf
from PIL import Image

ROOT = Path.cwd()
TMP = ROOT / "notes" / "_tmp_index_ac_sync"
metas = []
for f in sorted(TMP.glob("meta_*.json"), key=lambda p: int(p.name.split("_")[1])):
    metas.extend(json.loads(f.read_text(encoding="utf-8")))
vecs = []
for m in metas:
    with pymupdf.open(ROOT / m["path"]) as doc:
        pix = doc[m["page"] - 1].get_pixmap(matrix=pymupdf.Matrix(1, 1), alpha=False)
    im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples).convert("L").resize((128, 72), Image.Resampling.LANCZOS)
    vecs.append(np.asarray(im, dtype=np.float32).reshape(-1))
X = np.stack(vecs)
norms = np.linalg.norm(X, axis=1)
corr = (X @ X.T) / np.maximum(norms[:, None] * norms[None, :], 1e-9)
norm2 = np.sum(X * X, axis=1)
mse = (norm2[:, None] + norm2[None, :] - 2 * (X @ X.T)) / X.shape[1]
pairs = []
for i in range(len(metas)):
    for j in range(i + 1, len(metas)):
        if corr[i, j] > 0.98 and mse[i, j] < 15:
            pairs.append({
                "a": f"{metas[i]['path']} p{metas[i]['page']}",
                "b": f"{metas[j]['path']} p{metas[j]['page']}",
                "corr": round(float(corr[i, j]), 6),
                "mse": round(float(mse[i, j]), 4),
            })
print(json.dumps({"pages": len(metas), "candidate_pairs": pairs}, ensure_ascii=False, indent=2))
