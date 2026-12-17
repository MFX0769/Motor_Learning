import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch

plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei', 'Noto Sans CJK SC']
plt.rcParams['axes.unicode_minus'] = False

# ---------- 异步 n-T 四点识读 ----------
fig, ax = plt.subplots(figsize=(11, 7), facecolor='white')
sm = 0.1
s = np.linspace(0.001, 1.0, 800)
T = 2.5 * 2 / (s/sm + sm/s)
n = 1500 * (1-s)
ax.plot(T, n, color='#1565C0', lw=4)
ax.axhline(1500, color='#90A4AE', ls='--', lw=1.5)
ax.axvline(2.5, color='#90A4AE', ls='--', lw=1.5)
ax.axvspan(0, 2.5, ymin=0.84, ymax=1.0, color='#E8F5E9', alpha=0.6)
pts = {
    '同步转速点': (0,1500,'n = $n_1$，s = 0'),
    '额定点': (1.0,1470,'T_N，n_N，s_N = 0.02'),
    '最大转矩点': (2.5,1350,'T_max，s_m = 0.1'),
    '起动点': (float(2.5*2/(1/sm+sm/1)),0,'s = 1，n = 0')
}
for name,(x,y,label) in pts.items():
    ax.scatter([x],[y],s=90,color='#C62828',zorder=5)
    off = (18,18) if name!='起动点' else (18,18)
    ax.annotate(name+'\n'+label,(x,y),xytext=off,textcoords='offset points',fontsize=13,color='#C62828',fontweight='bold',arrowprops=dict(arrowstyle='->',color='#C62828',lw=1.5))
ax.text(0.15, 1100, '稳定运行区\n0 < s < s_m', fontsize=15, color='#2E7D32', fontweight='bold')
ax.text(1.55, 500, '起动段\ns_m < s ≤ 1', fontsize=15, color='#C62828', fontweight='bold')
ax.set_xlim(-0.15,3.2); ax.set_ylim(-80,1600)
ax.set_xlabel('电磁转矩 T（N·m）', fontsize=15)
ax.set_ylabel('转速 n（r/min）', fontsize=15)
ax.set_title('三相异步电动机 n–T 机械特性：先认四个点', fontsize=21, fontweight='bold', pad=16)
ax.grid(alpha=0.25)
fig.tight_layout()
fig.savefig(r'F:/电机复习_20261221/notes/备课_异步_nT四点识读.png',dpi=180,bbox_inches='tight',facecolor='white')
plt.close(fig)

# ---------- 三类电机总览 ----------
fig, axs = plt.subplots(2,2,figsize=(14,10),facecolor='white')
fig.suptitle('三类电机特性曲线总览：不是所有电机都看 n–T',fontsize=24,fontweight='bold',y=0.98)

# DC
ax=axs[0,0]
x=np.linspace(0,2.5,100); y=1600-90*x
ax.plot(x,y,color='#F9A825',lw=4)
ax.scatter([0,1.25],[1600,1487.5],color='#C62828',zorder=5)
ax.annotate('理想空载点 $n_0$',(0,1600),xytext=(20,-30),textcoords='offset points',fontsize=13,arrowprops=dict(arrowstyle='->'))
ax.annotate('额定工作点',(1.25,1487.5),xytext=(20,20),textcoords='offset points',fontsize=13,arrowprops=dict(arrowstyle='->'))
ax.set_title('直流：n–T 是一条直线',fontsize=18,fontweight='bold',color='#F9A825')
ax.set_xlabel('电磁转矩 T'); ax.set_ylabel('转速 n'); ax.grid(alpha=0.25)

# Induction
ax=axs[0,1]
ax.plot(T,n,color='#1565C0',lw=4)
for x0,y0 in [(0,1500),(1,1470),(2.5,1350),(float(2.5*2/(1/sm+sm/1)),0)]:
    ax.scatter([x0],[y0],s=55,color='#C62828',zorder=5)
ax.text(0.08,1515,'$n_1$',fontsize=13,color='#C62828')
ax.text(1.05,1490,'额定点',fontsize=12,color='#C62828')
ax.text(2.55,1360,'T_max',fontsize=12,color='#C62828')
ax.text(0.15,80,'起动点',fontsize=12,color='#C62828')
ax.set_title('异步：n–T 是“先平后陡”的曲线',fontsize=18,fontweight='bold',color='#1565C0')
ax.set_xlabel('电磁转矩 T'); ax.set_ylabel('转速 n'); ax.grid(alpha=0.25)

# Sync power angle
ax=axs[1,0]
d=np.linspace(0,180,400); p=np.sin(np.deg2rad(d))
ax.plot(d,p,color='#2E7D32',lw=4)
ax.axvline(90,color='#C62828',ls='--',lw=1.5)
ax.axvspan(0,90,color='#E8F5E9',alpha=0.7)
ax.text(35,0.75,'稳定区',fontsize=15,color='#2E7D32',fontweight='bold')
ax.text(105,0.75,'不稳定区',fontsize=15,color='#C62828',fontweight='bold')
ax.scatter([90],[1],s=70,color='#C62828',zorder=5)
ax.text(92,1.03,'隐极机极限 90°',fontsize=12,color='#C62828')
ax.set_title('同步：看功角特性 P–δ',fontsize=18,fontweight='bold',color='#2E7D32')
ax.set_xlabel('功角 δ（°）'); ax.set_ylabel('电磁功率 P'); ax.grid(alpha=0.25)

# Sync V curve
ax=axs[1,1]
f=np.linspace(0.2,1.8,400); i=0.25+1.6*(f-1)**2
ax.plot(f,i,color='#6A1B9A',lw=4)
ax.axvline(1,color='#90A4AE',ls='--',lw=1.5)
ax.text(0.25,1.35,'欠励',fontsize=15,color='#C62828',fontweight='bold')
ax.text(1.45,1.35,'过励',fontsize=15,color='#1565C0',fontweight='bold')
ax.text(0.92,0.12,'正常励磁\n电流最小',fontsize=12,color='#2E7D32',fontweight='bold')
ax.set_title('同步：再看 V 形曲线 I_s–I_f',fontsize=18,fontweight='bold',color='#6A1B9A')
ax.set_xlabel('励磁电流 I_f'); ax.set_ylabel('电枢电流 I_s'); ax.grid(alpha=0.25)

plt.tight_layout(rect=[0,0,1,0.95])
fig.savefig(r'F:/电机复习_20261221/notes/备课_三类电机特性曲线总览.png',dpi=180,bbox_inches='tight',facecolor='white')
print('created 2 diagrams')
