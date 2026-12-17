import io,re,html
try:
    from bs4 import BeautifulSoup
except Exception as e:
    print('NO_BS4',e); raise SystemExit
p=r'C:/Users/Tommy0769/.minimax/v2/assets/2026/12/17/18-13-20-718-asset_20261217-181320-718_6a47810dab64_a7f30e11-01 电机学期末复习（离线版）.html'
s=io.open(p,encoding='utf-8').read()
soup=BeautifulSoup(s,'html.parser')
qs=soup.select('.question')
print('QUESTIONS',len(qs))
for i,q in enumerate(qs[:12]):
    head=q.select_one('.qhead')
    stem=q.select_one('.stem')
    ref=q.select_one('.ref')
    trace=q.select_one('.trace')
    print('---',i+1)
    print('HEAD',head.get_text(' ',strip=True)[:300] if head else '')
    print('STEM',stem.get_text(' ',strip=True)[:500] if stem else '')
    print('REF',ref.get_text(' ',strip=True)[:500] if ref else '')
    print('TRACE',trace.get_text(' ',strip=True)[:500] if trace else '')
print('SOURCE_WORDS')
text=soup.get_text(' ',strip=True)
for kw in ['来源','资料组','截图','教师','课件','原题','模拟','AI','勘误','差异','真题','家庭作业','作业']:
    idxs=[m.start() for m in re.finditer(kw,text)]
    print(kw,len(idxs))
    for i in idxs[:3]: print(text[max(0,i-120):i+260])
