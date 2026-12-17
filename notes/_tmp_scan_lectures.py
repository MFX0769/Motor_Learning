import re, html, os
base=r'C:/Users/Tommy0769/Desktop/lectures'
for fn in os.listdir(base):
    if not fn.endswith('.html'): continue
    s=open(os.path.join(base,fn),encoding='utf-8').read()
    s=re.sub(r'data:image/[^;]+;base64,[A-Za-z0-9+/=]+','[IMAGE]',s)
    s=re.sub(r'<script[\s\S]*?</script>',' ',s,flags=re.I)
    s=re.sub(r'<style[\s\S]*?</style>',' ',s,flags=re.I)
    s=re.sub(r'<[^>]+>',' ',s)
    s=html.unescape(s)
    s=re.sub(r'\s+',' ',s)
    hits=[]
    for kw in ['机械特性','稳定性','工作点','简答2','异步','直流']:
        for m in re.finditer(kw,s):
            hits.append(s[max(0,m.start()-80):m.start()+180])
    print('\n###',fn)
    for h in hits[:12]: print('-',h)