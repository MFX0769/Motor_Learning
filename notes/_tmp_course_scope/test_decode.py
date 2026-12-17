from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import RecordingPen
def sig(font,gname):
    pen=RecordingPen(); font.getGlyphSet()[gname].draw(pen)
    return tuple((op,tuple(tuple(p) if isinstance(p,(tuple,list)) else p for p in args)) for op,args in pen.value)
cf=TTFont(r'F:/电机复习_20261221/notes/_tmp_course_scope/exam_font2.ttf')
nf=TTFont(r'C:/Windows/Fonts/NotoSansSC-VF.ttf')
cmap=cf.getBestCmap(); ncmap=nf.getBestCmap()
ref={}
for cp,g in ncmap.items():
    ch=chr(cp)
    if cp in cmap: ref[sig(nf,g)]=ch
mp={}
for cp,g in cmap.items():
    s=sig(cf,g)
    if s in ref: mp[chr(cp)]=ref[s]
print('mapped',len(mp),'of',len(cmap))
for text in ['备志南肿胎症往看楷填我月想','阴备志南句障南','负子措曲许得岁']:
    print(text,'=>',''.join(mp.get(ch,ch) for ch in text))