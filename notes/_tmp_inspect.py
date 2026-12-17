
import re, glob, io, os
base = r'C:/Users/Tommy0769/Desktop/lectures'
for f in sorted(glob.glob(base + '/*.html')):
    s = io.open(f, encoding='utf-8', errors='ignore').read()
    print('='*15, os.path.basename(f))
    for pat in [r'headline\s*:\s*[\x27\x22]([^\x27\x22]{4,90})', r'\btitle\s*:\s*[\x27\x22]([^\x27\x22]{4,90})', r'\bname\s*:\s*[\x27\x22]([^\x27\x22]{4,60})']:
        hits = re.findall(pat, s)
        if hits:
            uniq = []
            for h in hits:
                if h not in uniq: uniq.append(h)
            print(' PAT', pat[:12], len(hits), '::', ' | '.join(uniq[:30])[:900])
