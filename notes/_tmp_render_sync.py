import pymupdf
jobs = [
 (r'F:/电机复习_20261221/materials/课件/04_同步电机/1 同步电动机的基本结构、励磁方式和额定值.pdf',3,'F:/电机复习_20261221/notes/课件原图_同步电机结构分类_p4.png'),
 (r'F:/电机复习_20261221/materials/课件/04_同步电机/3 凸极同步电动机的定子电压矢量和相量方程、相矢图和等效电路.pdf',3,'F:/电机复习_20261221/notes/课件原图_凸极双反应理论_p4.png'),
]
for path, idx, out in jobs:
    d = pymupdf.open(path)
    p = d[idx]
    p.get_pixmap(matrix=pymupdf.Matrix(1.8,1.8)).save(out)
    print(out, p.rect, p.get_text()[:1200].replace('\n',' | '))
    d.close()