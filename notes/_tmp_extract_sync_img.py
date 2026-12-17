import pymupdf
p=r'F:/电机复习_20261221/materials/课件/04_同步电机/1 同步电动机的基本结构、励磁方式和额定值.pdf'
d=pymupdf.open(p)
pg=d[3]
print('page',pg.rect)
for img in pg.get_images(full=True):
    xref=img[0]
    info=d.extract_image(xref)
    print('xref',xref,'w',info['width'],'h',info['height'],'ext',info['ext'],'bytes',len(info['image']))
    open(r'F:/电机复习_20261221/notes/_tmp_sync_p4_embed.'+info['ext'],'wb').write(info['image'])
d.close()