from PIL import Image, ImageFilter
src=r'F:/电机复习_20261221/notes/旧卷第5页_转正.png'
out=r'F:/电机复习_20261221/notes/综合4_原题截图_转正.png'
im=Image.open(src).convert('RGB')
W,H=im.size
c=im.crop((int(0.12*W),int(0.02*H),int(0.69*W),int(0.90*H)))
c=c.resize((c.width*3,c.height*3),Image.Resampling.LANCZOS)
c=c.filter(ImageFilter.UnsharpMask(radius=2,percent=120,threshold=3))
c.save(out)
print(out,c.size)