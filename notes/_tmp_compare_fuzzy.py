import json,re,unicodedata,html
from pathlib import Path
from difflib import SequenceMatcher
p=Path(r'F:/电机复习_20261221/notes/_tmp_course_scope/compare_detail.json')
d=json.loads(p.read_text(encoding='utf-8'))
def norm(s):
 s=unicodedata.normalize('NFKC',s or '')
 s=html.unescape(s)
 s=re.sub(r'!\[[^\]]*\]\([^)]*\)','[IMG]',s)
 s=re.sub(r'<img[^>]*>','[IMG]',s,flags=re.I)
 return re.sub(r'\s+','',s).strip()
local=[]
for x in d['same_diff']:
 local.append({'key':(x['source'],x['title'],x['num']),'stem':x['local_stem'],'options':x['local_options'],'answer':x['local_answer']})
for x in d['local_only']:
 local.append({'key':(x['source'],x['title'],x['num']),'stem':x['stem'],'options':x['options'],'answer':x['answer']})
# dedup keys
seen={}; 
for x in local: seen[x['key']]=x
local=list(seen.values())
res=[]
for x in d['same_diff']:
 mstem=norm(x['mate_stem']); best=None
 for l in local:
  r=SequenceMatcher(None,mstem,norm(l['stem'])).ratio()
  if best is None or r>best[0]: best=(r,l['key'])
 mapped=(x['source'],x['title'],x['num'])
 res.append({'qid':x['qid'],'mapped':mapped,'best':best[1],'score':best[0],'mapped_is_best':best[1]==mapped})
res.sort(key=lambda z:z['score'])
print('local',len(local),'mate',len(res))
print('mapped_is_best',sum(1 for z in res if z['mapped_is_best']),'of',len(res))
print('score_min',res[0]['score'],'score_median',res[len(res)//2]['score'],'score_max',res[-1]['score'])
print('below_0.6',sum(1 for z in res if z['score']<0.6),'below_0.5',sum(1 for z in res if z['score']<0.5))
print('worst20',json.dumps(res[:20],ensure_ascii=False,indent=2))
