import re, html, os
base=r'C:/Users/Tommy0769/Desktop/lectures'
for fn in sorted(os.listdir(base)):
    if not fn.endswith('.html'): continue
    s=open(os.path.join(base,fn),encoding='utf-8').read()
    s=re.sub(r'data:image/[^;]+;base64,[A-Za-z0-9+/=]+','[IMAGE]',s)
    print('\n###',fn)
    vals=re.findall(r'title\s*:\s*[\"\x27]([^\"\x27]+)',s)
    for v in vals[:20]: print('TITLE',v)
    txt=re.sub(r'<script[\s\S]*?</script>',' ',s,flags=re.I)
    txt=re.sub(r'<style[\s\S]*?</style>',' ',txt,flags=re.I)
    txt=re.sub(r'<[^>]+>',' ',txt)
    txt=html.unescape(txt); txt=re.sub(r'\s+',' ',txt)
    for kw in ['简答1','简答 1','综合3','综合 3','综合4','综合 4','图4','反接制动','能耗制动']:
        m=txt.find(kw)
        if m>=0: print('HIT',kw,txt[max(0,m-100):m+260])