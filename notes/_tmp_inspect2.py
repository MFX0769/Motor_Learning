
import glob, io, os, re
base = r'C:/Users/Tommy0769/Desktop/lectures'
keys = ['磁滞','涡流','铁耗','铁心损耗','硅钢','圆形旋转磁场','相序','转向','n1=60f','60f','磁动势','电磁感应','洛伦兹','电磁力','电抗','Xd','X_d','90°','稳定','工作点','A、B、C','调速','串电阻','电枢串电阻','起动','换向','电枢反应','单叠','变压器','双反应','磁阻转矩','V 形','u形','ψ','视在功率','功率因数']
for f in sorted(glob.glob(base+'/*.html')):
    s = io.open(f, encoding='utf-8', errors='ignore').read()
    # strip scripts? no, count in whole
    print('='*10, os.path.basename(f)[:30])
    out=[]
    for k in keys:
        c = s.count(k)
        if c: out.append(f'{k}:{c}')
    print('  ' + ' '.join(out))
