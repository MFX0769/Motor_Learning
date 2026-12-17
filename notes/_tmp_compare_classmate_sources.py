import io,re,collections
from bs4 import BeautifulSoup
p=r'F:/电机复习_20261221/materials/同学复习资料/01_电机学期末复习（离线版）.html'
soup=BeautifulSoup(io.open(p,encoding='utf-8').read(),'html.parser')
qs=soup.select('.question')
c=collections.Counter(); examples={}
for q in qs:
    h=q.select_one('.qhead')
    txt=h.get_text(' ',strip=True) if h else ''
    small=h.select_one('small') if h else None
    lab=h.select_one('label') if h else None
    st=small.get_text(' ',strip=True) if small else ''
    key='未知'
    for k in ['作业','章测','强化补充','模拟']:
        if k in st or k in txt:
            key=k; break
    c[key]+=1
    examples.setdefault(key,[]).append((txt,st,lab.get_text(' ',strip=True) if lab else ''))
print('COUNTS',c)
for k,v in examples.items():
    print('EX',k,v[:5])
