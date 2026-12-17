from PIL import Image, ImageFilter, ImageDraw, ImageFont
import os
src=r'F:/电机复习_20261221/materials/旧试卷/旧试卷_第3-4页.jpg'
outdir=r'F:/电机复习_20261221/notes'
im=Image.open(src).convert('RGB')
W,H=im.size
font=ImageFont.truetype(r'C:/Windows/Fonts/msyh.ttc',36)
def crop(name, box, scale=4, title=None):
    c=im.crop((int(box[0]*W),int(box[1]*H),int(box[2]*W),int(box[3]*H)))
    c=c.resize((c.width*scale,c.height*scale),Image.Resampling.LANCZOS)
    c=c.filter(ImageFilter.UnsharpMask(radius=2,percent=130,threshold=3))
    if title:
        top=70
        canvas=Image.new('RGB',(c.width+40,c.height+top+40),'white')
        canvas.paste(c,(20,top))
        ImageDraw.Draw(canvas).text((20,12),title,font=font,fill='#111')
        c=canvas
    p=os.path.join(outdir,name)
    c.save(p)
    print(p,c.size)
crop('简答2_原题与图2_放大.png',(0.140,0.050,0.460,0.460),4,'旧卷简答2（原题照片放大）')
crop('简答2_图2_放大.png',(0.165,0.150,0.395,0.345),5,'图2（原图放大）')