import json,re,unicodedata,html
from pathlib import Path
from difflib import SequenceMatcher
d=json.loads(Path(r'F:/电机复习_20261221/notes/_tmp_course_scope/compare_detail.json').read_text(encoding='utf-8'))
def norm(s):
 s=unicodedata.normalize('NFKC',s or '')
 s=html.unescape(s)
 s=re.sub(r'!\[[^\]]*\]\([^)]*\)','[IMG]',s)
 s=re.sub(r'<img[^>]*>','[IMG]',s,flags=re.I)
 return re.sub(r'\s+','',s).strip()
def optstr(opts): return '|'.join(norm(x[1]) for x in opts)
local=[]
for x in d['same_diff']:
 local.append({'key':(x['source'],x['title'],x['num']),'text':norm(x['local_stem'])+'||'+optstr(x['local_options'])+'||'+norm(x['local_answer'])})
for x in d['local_only']:
 local.append({'key':(x['source'],x['title'],x['num']),'text':norm(x['stem'])+'||'+optstr(x['options'])+'||'+norm(x['answer'])})
local=list({x['key']:x for x in local}.values())
res=[]
for x in d['same_diff']:
 mt=norm(x['mate_stem'])+'||'+optstr(x['mate_options'])+'||'+norm(x['mate_answer'])
 scores=sorted(((SequenceMatcher(None,mt,l['text']).ratio(),l['key']) for l in local),reverse=True)
 best=scores[0]
 mapped=(x['source'],x['title'],x['num'])
 mapped_score=next((s for s,k in scores if k==mapped),0)
 res.append({'qid':x['qid'],'mapped':mapped,'best':best[1],'best_score':best[0],'mapped_score':mapped_score,'mapped_is_best':best[1]==mapped})
res.sort(key=lambda z:z['best_score'])
print('mapped_is_best',sum(1 for z in res if z['mapped_is_best']),'of',len(res))
print('best_min',res[0]['best_score'],'best_median',res[len(res)//2]['best_score'])
print('below0.5',sum(1 for z in res if z['best_score']<0.5),'below0.4',sum(1 for z in res if z['best_score']<0.4))
print('worst25',json.dumps(res[:25],ensure_ascii=False,indent=2))
