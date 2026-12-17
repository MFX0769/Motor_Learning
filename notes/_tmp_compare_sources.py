from bs4 import BeautifulSoup
from pathlib import Path
import re
p=Path(r'F:/电机复习_20261221/materials/同学复习资料/01_电机学期末复习（离线版）.html')
s=BeautifulSoup(p.read_text(encoding='utf-8'),'html.parser')
for src in ['作业','章测']:
 vals=[]
 for q in s.select('.question.webq'):
  if q.get('data-s')!=src: continue
  tr=q.select_one('.trace').get_text(' ',strip=True) if q.select_one('.trace') else ''
  m=re.search(r'来源\s*(.+?)\s*·\s*第\s*(\d+)\s*题',tr)
  vals.append((m.group(1).strip() if m else '',int(m.group(2)) if m else None,q.get('data-n')))
 print('\n',src,'unmatched trace',sum(1 for a,b,c in vals if not a))
 from collections import Counter
 print(Counter(a for a,b,c in vals))
