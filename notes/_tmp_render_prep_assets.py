from pathlib import Path
import pymupdf

root = Path(r'F:/电机复习_20261221')
outdir = root / 'notes'
assets = [
    (root/'materials/课件/02_直流电机/5 直流电动机的基本方程.pdf', 3, '备课_直流_稳态电路_p3.png'),
    (root/'materials/课件/02_直流电机/6 直流电动机的运行特性.pdf', 14, '备课_直流_机械特性关键点_p14.png'),
    (root/'materials/课件/02_直流电机/6 直流电动机的运行特性.pdf', 18, '备课_直流_降压特性_p18.png'),
    (root/'materials/课件/02_直流电机/6 直流电动机的运行特性.pdf', 19, '备课_直流_弱磁特性_p19.png'),
    (root/'materials/课件/05_感应电机/5 三相感应电动机动转矩-转差率特性.pdf', 4, '备课_异步_转矩转差曲线_p4.png'),
    (root/'materials/课件/05_感应电机/5 三相感应电动机动转矩-转差率特性.pdf', 5, '备课_异步_最大转矩与转子电阻_p5.png'),
    (root/'materials/课件/05_感应电机/5 三相感应电动机动转矩-转差率特性.pdf', 8, '备课_异步_机械特性_p8.png'),
    (root/'materials/课件/04_同步电机/4 同步电动机的电磁功率和功率方程、电磁转矩和转矩方程.pdf', 5, '备课_同步_功角特性_p5.png'),
    (root/'materials/课件/04_同步电机/4 同步电动机的电磁功率和功率方程、电磁转矩和转矩方程.pdf', 14, '备课_同步_稳定运行_p14.png'),
    (root/'materials/课件/04_同步电机/6 同步电动机的运行特性.pdf', 11, '备课_同步_过励相量图_p11.png'),
    (root/'materials/课件/04_同步电机/6 同步电动机的运行特性.pdf', 13, '备课_同步_V形曲线_p13.png'),
    (root/'materials/课件/04_同步电机/3 凸极同步电动机的定子电压矢量和相量方程、相矢图和等效电路.pdf', 9, '备课_同步_凸极稳态相量图_p9.png'),
    (root/'materials/课件/04_同步电机/3 凸极同步电动机的定子电压矢量和相量方程、相矢图和等效电路.pdf', 13, '备课_同步_凸极EQ相量图_p13.png'),
]
for pdf, page_no, name in assets:
    doc = pymupdf.open(pdf)
    page = doc[page_no-1]
    pix = page.get_pixmap(matrix=pymupdf.Matrix(1.7, 1.7), alpha=False)
    out = outdir / name
    pix.save(out)
    print(name, pix.width, pix.height)
    doc.close()
