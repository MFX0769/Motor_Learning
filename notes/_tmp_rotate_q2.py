from PIL import Image, ImageFilter, ImageDraw, ImageFont
src=r'F:/电机复习_20261221/notes/简答2_图2_放大.png'
out=r'F:/电机复习_20261221/notes/简答2_图2_旋转放大.png'
im=Image.open(src).convert('RGB')
# 去掉顶部标题后旋转，避免标题侧倒；原图内容从 y=70 开始
content=im.crop((0,70,im.width,im.height))
content=content.rotate(90,expand=True)
content=content.filter(ImageFilter.UnsharpMask(radius=2,percent=120,threshold=3))
font=ImageFont.truetype(r'C:/Windows/Fonts/msyh.ttc',36)
canvas=Image.new('RGB',(content.width+40,content.height+110),'white')
canvas.paste(content,(20,70))
ImageDraw.Draw(canvas).text((20,12),'图2（已转正，原图放大）',font=font,fill='#111')
canvas.save(out)
print(out,canvas.size)