from bs4 import BeautifulSoup
from pathlib import Path
from collections import Counter
p=Path(r'F:/电机复习_20261221/materials/同学复习资料/01_电机学期末复习（离线版）.html')
s=BeautifulSoup(p.read_text(encoding='utf-8'),'html.parser')
for src in ['作业','章测']:
 qs=[q for q in s.select('.question.webq') if q.get('data-s')==src]
 print(src,'n',len(qs),'data-c',Counter(q.get('data-c') for q in qs),'data-l',Counter(q.get('data-l') for q in qs))
 for q in qs[:5]:
  tr=q.select_one('.trace'); print(q.get('data-n'),q.get('data-c'),q.get('data-l'),tr.get_text(' ',strip=True) if tr else '')
