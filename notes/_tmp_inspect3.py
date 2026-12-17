
import io,re
s=io.open(r'C:/Users/Tommy0769/Desktop/lectures/01_同步电机原理_20261216.html',encoding='utf-8',errors='ignore').read()
i=s.find('第 1/6 步')
seg=s[i-100:i+2600]
seg=re.sub(r'data:image[^"]+','[img]',seg)
seg=re.sub(r'\s+',' ',seg)
print(seg[:2600])
