# -*- coding: utf-8 -*-
import re, json, unicodedata, html
from pathlib import Path
from bs4 import BeautifulSoup
from collections import defaultdict, Counter

ROOT=Path(r'F:/电机复习_20261221')
CLASSMATE=ROOT/'materials/同学复习资料/01_电机学期末复习（离线版）.html'
ASSIGN=ROOT/'materials/作业/作业31项_题干与答案解析.md'
CHAPDIR=ROOT/'materials/章测'
OUT=ROOT/'notes/_tmp_course_scope/compare_detail.json'

def norm(s):
    s=unicodedata.normalize('NFKC',s or '')
    s=html.unescape(s)
    s=re.sub(r'!\[[^\]]*\]\([^)]*\)','[IMG]',s)
    s=re.sub(r'<img[^>]*>','[IMG]',s,flags=re.I)
    s=re.sub(r'\s+','',s)
    return s.strip()

def clean_block(lines):
    out=[]
    for ln in lines:
        t=ln.strip()
        if not t: continue
        if re.match(r'^(本题得分|收起解析|展开解析|正确答案|参考答案|解析|答案)',t): break
        out.append(t)
    return '\n'.join(out).strip()

def parse_assign():
    text=ASSIGN.read_text(encoding='utf-8')
    # only after TOC; split on ## headings
    parts=re.split(r'^## (.+)$',text,flags=re.M)
    rows=[]
    for i in range(1,len(parts),2):
        title=parts[i].strip(); block=parts[i+1]
        if title=='目录': continue
        qparts=re.split(r'^### (\d+)\. (.+?)（(\d+(?:\.\d+)?)\s*分）$',block,flags=re.M)
        for j in range(1,len(qparts),4):
            num=int(qparts[j]); typ=qparts[j+1].strip(); score=qparts[j+2].strip(); qb=qparts[j+3]
            lines=qb.splitlines()
            stem=[]; opts=[]; cur=None; ans=''; exp=''; mode='stem'
            for ln in lines:
                t=ln.strip()
                if not t: continue
                m=re.match(r'^- \*\*([A-Z])\*\*\s*(.*)$',t)
                if m:
                    if cur: opts.append(cur)
                    cur=[m.group(1),m.group(2)]; mode='opt'; continue
                if t.startswith('- **答案**：'):
                    if cur: opts.append(cur); cur=None
                    ans=t.split('：',1)[1].strip(); mode='ans'; continue
                if t.startswith('- **解析/参考答案**：'):
                    if cur: opts.append(cur); cur=None
                    exp=t.split('：',1)[1].strip(); mode='exp'; continue
                if mode=='stem': stem.append(t)
                elif mode=='opt' and cur: cur[1]+='\n'+t
                elif mode=='ans': ans+='\n'+t
                elif mode=='exp': exp+='\n'+t
            if cur: opts.append(cur)
            rows.append({'source':'作业','title':title,'num':num,'type':typ,'score':score,'stem':'\n'.join(stem).strip(),'options':opts,'answer':ans,'explain':exp})
    return rows

def parse_chapter():
    rows=[]
    for p in sorted(CHAPDIR.glob('*.md')):
        text=p.read_text(encoding='utf-8')
        title=p.stem
        parts=re.split(r'^(\d+)\.(单选题|多选题|判断题|填空题|主观题)\s*\((\d+(?:\.\d+)?)\s*分\)\s*$',text,flags=re.M)
        for i in range(1,len(parts),4):
            num=int(parts[i]); typ=parts[i+1].strip(); score=parts[i+2].strip(); block=parts[i+3]
            lines=block.splitlines()
            stem=[]; opts=[]; cur=None; ans=''; exp=''; mode='stem'
            for ln in lines:
                t=ln.strip()
                if not t: continue
                m=re.match(r'^([A-D])\s*$',t)
                if m:
                    if cur: opts.append(cur)
                    cur=[m.group(1),'']; mode='opt'; continue
                if t.startswith('正确答案：'):
                    if cur: opts.append(cur); cur=None
                    ans=t.split('：',1)[1].strip(); mode='ans'; continue
                if t.startswith('参考答案：'):
                    if cur: opts.append(cur); cur=None
                    exp=t.split('：',1)[1].strip(); mode='exp'; continue
                if re.match(r'^(本题得分|收起解析|展开解析|代码语言|字数统计|文档将自动保存|添加附件|占位|我的答案|---|## AI 作答记录)',t):
                    if cur: opts.append(cur); cur=None
                    mode='skip'; continue
                if mode=='stem': stem.append(t)
                elif mode=='opt' and cur: cur[1]+='\n'+t
                elif mode=='ans': ans+='\n'+t
                elif mode=='exp': exp+='\n'+t
            if cur: opts.append(cur)
            rows.append({'source':'章测','title':title,'num':num,'type':typ,'score':score,'stem':'\n'.join(stem).strip(),'options':opts,'answer':ans,'explain':exp})
    return rows

def parse_classmate():
    s=BeautifulSoup(CLASSMATE.read_text(encoding='utf-8'),'html.parser')
    rows=[]
    for q in s.select('.question.webq'):
        src=q.get('data-s')
        if src not in ('作业','章测'): continue
        tr=q.select_one('.trace').get_text(' ',strip=True) if q.select_one('.trace') else ''
        m=re.search(r'来源\s*(.+?)\s*·\s*第\s*(\d+)\s*题',tr)
        if not m: continue
        title=m.group(1).strip(); num=int(m.group(2))
        stem_el=q.select_one('.stem')
        stem=stem_el.get_text(' ',strip=True) if stem_el else ''
        # preserve image presence
        if stem_el and stem_el.find('img'): stem += ' [IMG]'
        opts=[]
        for o in q.select('.options > div'):
            b=o.find('b'); sp=o.find('span')
            if not b: continue
            val=sp.get_text(' ',strip=True) if sp else ''
            if sp and sp.find('img'): val += ' [IMG]'
            opts.append([b.get_text(strip=True),val])
        ans_el=q.select_one('.ans')
        ans=ans_el.get_text(' ',strip=True) if ans_el else ''
        rows.append({'source':src,'title':title,'num':num,'qid':q.get('data-n'),'type':(q.select_one('.qhead b').get_text(strip=True) if q.select_one('.qhead b') else ''),'stem':stem,'options':opts,'answer':ans,'trace':tr})
    return rows

def alias(title):
    t=title.strip()
    mp={
      '磁场、磁链与链能':'磁场、磁链与磁能',
      '三相电机磁动势、电动势':'三相绕组磁动势、电动势作业',
      '三相电机磁动势、电动势作业':'三相绕组磁动势、电动势作业',
      '三相绕组磁动势、电动势作业':'三相绕组磁动势、电动势作业',
      '交流电机理论的基本问题':'交流电机理论的基本问题 章测',
    }
    return mp.get(t,t)

def ans_letter(a):
    if not a: return ''
    # assignment answers may be ['A'] or A、B; chapter/classmate may have 答案 A。...
    s=str(a)
    if '答案' in s:
        s=s.split('答案',1)[1]
    m=re.search(r'[A-D]',s)
    return m.group(0) if m else ''

def ans_bool(a):
    s=str(a or '')
    if '正确' in s and '错误' not in s: return '正确'
    if '错误' in s: return '错误'
    if 'true' in s.lower(): return '正确'
    if 'false' in s.lower(): return '错误'
    return ''

local=parse_assign()+parse_chapter()
mate=parse_classmate()
# index local
idx=defaultdict(list)
for r in local: idx[(r['source'],alias(r['title']),r['num'])].append(r)
# duplicates in local key?
local_key_dups=[(k,len(v)) for k,v in idx.items() if len(v)>1]
# match
matched=[]; unmatched=[]; seen=set()
for m in mate:
    key=(m['source'],alias(m['title']),m['num'])
    if key in idx:
        l=idx[key][0]
        exact=(norm(l['stem'])==norm(m['stem']) and [norm(x[1]) for x in l['options']]==[norm(x[1]) for x in m['options']] and norm(l['answer'])==norm(m['answer']))
        # answer semantic equality for objective
        same_ans=(ans_letter(l['answer'])==ans_letter(m['answer']) and ans_letter(l['answer'])!='') or (ans_bool(l['answer'])==ans_bool(m['answer']) and ans_bool(l['answer'])!='') or (not ans_letter(l['answer']) and not ans_letter(m['answer']) and norm(l['answer'])==norm(m['answer']))
        matched.append({'mate':m,'local':l,'exact':exact,'same_answer':same_ans,'stem_equal':norm(l['stem'])==norm(m['stem']),'options_equal':[norm(x[1]) for x in l['options']]==[norm(x[1]) for x in m['options']]})
        seen.add(key)
    else:
        unmatched.append(m)
local_only=[l for l in local if (l['source'],alias(l['title']),l['num']) not in seen]
# duplicates in mate keys
mate_keys=Counter((m['source'],alias(m['title']),m['num']) for m in mate)
summary={
 'local_total':len(local),'local_assign':sum(1 for x in local if x['source']=='作业'),'local_chapter':sum(1 for x in local if x['source']=='章测'),
 'mate_total':len(mate),'mate_assign':sum(1 for x in mate if x['source']=='作业'),'mate_chapter':sum(1 for x in mate if x['source']=='章测'),
 'matched':len(matched),'exact':sum(1 for x in matched if x['exact']),'same_diff':sum(1 for x in matched if not x['exact']),
 'stem_equal':sum(1 for x in matched if x['stem_equal']),'options_equal':sum(1 for x in matched if x['options_equal']),'same_answer':sum(1 for x in matched if x['same_answer']),
 'unmatched_mate':len(unmatched),'local_only':len(local_only),'local_key_dups':local_key_dups,'mate_key_dups':[(k,v) for k,v in mate_keys.items() if v>1],
 'local_only_by_source':Counter(x['source'] for x in local_only),
 'unmatched_mate_by_source':Counter(x['source'] for x in unmatched),
}
# detailed lists
detail={'summary':summary,'same_diff':[],'exact':[],'unmatched_mate':[],'local_only':[]}
for x in matched:
    rec={'source':x['mate']['source'],'title':x['mate']['title'],'num':x['mate']['num'],'qid':x['mate']['qid'],'stem_equal':x['stem_equal'],'options_equal':x['options_equal'],'same_answer':x['same_answer'],'local_stem':x['local']['stem'],'mate_stem':x['mate']['stem'],'local_options':x['local']['options'],'mate_options':x['mate']['options'],'local_answer':x['local']['answer'],'mate_answer':x['mate']['answer']}
    detail['exact' if x['exact'] else 'same_diff'].append(rec)
detail['unmatched_mate']=unmatched
detail['local_only']=local_only
OUT.write_text(json.dumps(detail,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(summary,ensure_ascii=False,indent=2))
print('local_only_list',[(x['source'],x['title'],x['num']) for x in local_only])
print('unmatched_list',[(x['source'],x['title'],x['num'],x['qid']) for x in unmatched])
