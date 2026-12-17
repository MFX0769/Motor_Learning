from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import RecordingPen
def sig(font,gname):
    pen=RecordingPen(); font.getGlyphSet()[gname].draw(pen)
    return tuple((op,tuple(tuple(p) if isinstance(p,(tuple,list)) else p for p in args)) for op,args in pen.value)
cf=TTFont(r'F:/电机复习_20261221/notes/_tmp_course_scope/exam_font2.ttf')
nf=TTFont(r'C:/Windows/Fonts/NotoSansSC-VF.ttf')
cmap=cf.getBestCmap(); ncmap=nf.getBestCmap()
# candidate real chars = same 882 codepoints
chars=[chr(cp) for cp in cmap if cp in ncmap]
cipher_glyph=cmap[ord('负')]
s=sig(cf,cipher_glyph)
matches=[]
for ch in chars:
    if sig(nf,ncmap[ord(ch)])==s: matches.append(ch)
print('matches for 负:',matches)
print('count candidates',len(chars))