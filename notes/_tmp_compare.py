from bs4 import BeautifulSoup
from pathlib import Path
p=Path(r'F:/电机复习_20261221/materials/同学复习资料/01_电机学期末复习（离线版）.html')
s=BeautifulSoup(p.read_text(encoding='utf-8'),'html.parser')
for cls in ['raw','webq','testq']:
 q=s.select_one('.question.'+cls)
 print('\n###',cls, q.prettify()[:6000] if q else None)
