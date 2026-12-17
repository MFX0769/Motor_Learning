from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
import os
src = r'F:/电机复习_20261221/notes/_tmp_sync_p4_embed.jpeg'
outdir = r'F:/电机复习_20261221/notes'
im = Image.open(src).convert('RGB')
W,H = im.size
font_path = r'C:/Windows/Fonts/msyh.ttc'
def font(sz):
    return ImageFont.truetype(font_path, sz)
def make(name, box, title, lines):
    crop = im.crop((int(box[0]*W),int(box[1]*H),int(box[2]*W),int(box[3]*H)))
    crop = crop.resize((crop.width*4, crop.height*4), Image.Resampling.LANCZOS)
    crop = crop.filter(ImageFilter.UnsharpMask(radius=2, percent=120, threshold=3))
    pad=40
    top=110
    bottom=70+len(lines)*52
    canvas = Image.new('RGB',(crop.width+pad*2,crop.height+top+bottom),'white')
    canvas.paste(crop,(pad,top))
    d=ImageDraw.Draw(canvas)
    d.text((pad,20),title,font=font(44),fill='#111111')
    y=top+crop.height+28
    for line in lines:
        d.text((pad,y),line,font=font(30),fill='#333333')
        y+=52
    d.rectangle((pad-3,top-3,pad+crop.width+2,top+crop.height+2),outline='#888888',width=3)
    path=os.path.join(outdir,name)
    canvas.save(path)
    print(path, canvas.size)
make('课件细节_隐极转子_放大.png',(0.500,0.545,0.800,0.895),'隐极式同步电动机转子（课件原图放大）',[
    '· 转子铁芯外圆基本呈完整圆柱形，表面平整',
    '· 励磁绕组嵌在转子表面槽内，未开槽部分形成大齿',
    '· 定、转子之间气隙近似均匀  →  x_d ≈ x_q',
])
make('课件细节_凸极转子_放大.png',(0.795,0.545,0.995,0.895),'凸极式同步电动机转子（课件原图放大）',[
    '· 磁极明显向外凸出，极间有凹陷',
    '· 励磁绕组集中绕在凸出的极身上',
    '· 极下气隙窄、极间气隙宽  →  x_d > x_q',
])