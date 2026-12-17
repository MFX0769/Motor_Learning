from pathlib import Path
import re
for p in sorted(Path(r'F:/电机复习_20261221/materials/章测').glob('*.md')):
 lines=p.read_text(encoding='utf-8').splitlines()
 cand=[(i+1,l) for i,l in enumerate(lines) if re.match(r'^\d+\.',l)]
 bad=[(i,l) for i,l in cand if not re.match(r'^(\d+)\.(单选题|多选题|判断题|填空题|主观题)\s*\((\d+)\s*分\)\s*$',l)]
 print(p.name,'candidates',len(cand),'bad',bad[:20])
