from PIL import Image, ImageFilter
src=r'F:/电机复习_20261221/materials/旧试卷/旧试卷_第5页.jpg'
rot=r'F:/电机复习_20261221/notes/旧卷第5页_转正.png'
out=r'F:/电机复习_20261221/notes/综合3_原题截图_转正.png'
im=Image.open(src).convert('RGB')
im=im.rotate(90,expand=True)
im.save(rot)
W,H=im.size
c=im.crop((int(0.02*W),int(0.05*H),int(0.47*W),int(0.72*H)))
c=c.resize((c.width*3,c.height*3),Image.Resampling.LANCZOS)
c=c.filter(ImageFilter.UnsharpMask(radius=2,percent=120,threshold=3))
c.save(out)
print('rot',im.size,'crop',c.size)