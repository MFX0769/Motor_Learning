import io,re,html,collections
p=r'C:/Users/Tommy0769/.minimax/v2/assets/2026/12/17/18-13-20-718-asset_20261217-181320-718_6a47810dab64_a7f30e11-01 电机学期末复习（离线版）.html'
s=io.open(p,encoding='utf-8').read()
print('SIZE',len(s))
print('TITLE',re.findall(r'<title>(.*?)</title>',s,re.S)[:1])
for tag in ['h1','h2','h3']:
    vals=[re.sub(r'<[^>]+>','',x) for x in re.findall(r'<'+tag+r'[^>]*>(.*?)</'+tag+r'>',s,re.S)]
    vals=[html.unescape(re.sub(r'\s+',' ',x)).strip() for x in vals]
    print(tag.upper(),len(vals),vals[:80])
for cls in ['question','lesson','day','sheet','sect','chap']:
    print('CLASS',cls,len(re.findall(r'class="[^"]*\b'+cls+r'\b',s)))
text=re.sub(r'<script.*?</script>|<style.*?</style>','',s,flags=re.S)
text=html.unescape(re.sub(r'<[^>]+>','\n',text))
text=re.sub(r'\n\s*\n+','\n',text)
print('TEXT_HEAD')
print(text[:7000])
