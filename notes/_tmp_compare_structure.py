from bs4 import BeautifulSoup
from pathlib import Path
from collections import Counter,defaultdict
p=Path(r'F:/电机复习_20261221/materials/同学复习资料/01_电机学期末复习（离线版）.html')
s=BeautifulSoup(p.read_text(encoding='utf-8'),'html.parser')
qs=s.select('.question')
print('question',len(qs),Counter(tuple(q.get('class',[])) for q in qs))
print('data-s',Counter(q.get('data-s') for q in qs))
print('raw',len(s.select('.question .raw')),'testq',len(s.select('.question.testq')))
for q in qs:
    if q.get('data-s') not in ('作业','章测',None):
        print('other sample',q.get('class'),q.get('data-s'),q.get('data-n'),q.select_one('.stem').get_text(' ',strip=True)[:100])
        if sum(1 for _ in [0]) and False: pass
print('parents',Counter((q.parent.name,tuple(q.parent.get('class',[]))) for q in qs))
