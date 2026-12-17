from PIL import Image, ImageFilter
src=r'F:/电机复习_20261221/materials/旧试卷/旧试卷_第3-4页.jpg'
out=r'F:/电机复习_20261221/notes/简答2_原卷截图_原始方向.png'
im=Image.open(src).convert('RGB')
W,H=im.size
c=im.crop((int(0.14*W),int(0.05*H),int(0.46*W),int(0.46*H)))
c=c.resize((c.width*4,c.height*4),Image.Resampling.LANCZOS)
c=c.filter(ImageFilter.UnsharpMask(radius=2,percent=120,threshold=3))
c.save(out)
print(out,c.size)