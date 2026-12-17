import io,re
from bs4 import BeautifulSoup
p=r'C:/Users/Tommy0769/.minimax/v2/assets/2026/12/17/18-13-20-718-asset_20261217-181320-718_6a47810dab64_a7f30e11-01 电机学期末复习（离线版）.html'
soup=BeautifulSoup(io.open(p,encoding='utf-8').read(),'html.parser')
for cls in ['examq','testq','mock','simulation']:
    xs=soup.select('.'+cls)
    print('CLASS',cls,len(xs))
    for q in xs[:30]:
        print(q.get_text(' ',strip=True)[:260])
print('H2_AFTER_MOCK')
h2s=soup.find_all('h2')
for h in h2s:
    if '模拟' in h.get_text():
        print('FOUND',h.get_text(' ',strip=True))
        par=h.parent
        print(par.get_text(' ',strip=True)[:5000])
