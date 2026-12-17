from PIL import Image, ImageFilter
src=r'F:/电机复习_20261221/notes/综合3_原题截图_转正.png'
out=r'F:/电机复习_20261221/notes/综合3_图4_转正放大.png'
im=Image.open(src).convert('RGB')
W,H=im.size
x0,x1=0.325,0.660
y0,y1=0.255,0.690
c=im.crop((int(x0*W),int(y0*H),int(x1*W),int(y1*H)))
c=c.resize((c.width*3,c.height*3),Image.Resampling.LANCZOS)
c=c.filter(ImageFilter.UnsharpMask(radius=2,percent=130,threshold=3))
c.save(out)
print(out,c.size)