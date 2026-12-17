import re, os
base=r'C:/Users/Tommy0769/Desktop/lectures'
for fn in ['02_直流电机_符号机械特性与制动_20261216.html','03_感应异步电机_转差T型功率流与制动_20261216.html']:
    s=open(os.path.join(base,fn),encoding='utf-8').read()
    s=re.sub(r'data:image/[^;]+;base64,[A-Za-z0-9+/=]+','[IMAGE]',s)
    print('\n###',fn)
    for pat in [r'title\s*:\s*[\"\x27]([^\"\x27]+)',r'headline\s*:\s*[\"\x27]([^\"\x27]+)']:
        vals=re.findall(pat,s)
        for v in vals[:30]: print(v)