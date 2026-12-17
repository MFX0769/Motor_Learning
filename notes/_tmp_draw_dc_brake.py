import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, FancyArrowPatch, Arc
from matplotlib.lines import Line2D

plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei', 'Noto Sans CJK SC']
plt.rcParams['axes.unicode_minus'] = False

fig, axes = plt.subplots(1, 2, figsize=(15, 9), facecolor='white')
fig.suptitle('他励直流电动机：电动运行 → 能耗制动瞬间', fontsize=24, fontweight='bold', y=0.97)

blue = '#1565C0'
red = '#C62828'
green = '#2E7D32'
gray = '#9E9E9E'
dark = '#263238'

def wire(ax, x1, y1, x2, y2, color=dark, lw=3):
    ax.plot([x1, x2], [y1, y2], color=color, lw=lw, solid_capstyle='round')

def arrow(ax, x1, y1, x2, y2, color, lw=3, style='-|>', ms=18):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle=style,
                                 mutation_scale=ms, color=color, lw=lw))

def source(ax, x, y, label, active=True):
    c = blue if active else gray
    ax.add_patch(Circle((x, y), 0.55, fill=False, ec=c, lw=3))
    ax.text(x-0.18, y+0.12, '+', color=c, fontsize=22, ha='center', va='center', fontweight='bold')
    ax.text(x-0.18, y-0.22, '−', color=c, fontsize=22, ha='center', va='center', fontweight='bold')
    ax.text(x, y-0.95, label, ha='center', va='top', fontsize=16, color=c, fontweight='bold')

def motor(ax, x, y):
    ax.add_patch(Circle((x, y), 0.72, fill=False, ec=dark, lw=3))
    ax.text(x, y, 'M', ha='center', va='center', fontsize=30, fontweight='bold', color=dark)
    ax.text(x, y+0.95, '电枢绕组', ha='center', va='bottom', fontsize=16, color=dark)

def resistor(ax, x, y, label='R_a = 0.7 Ω'):
    ax.add_patch(Rectangle((x-0.75, y-0.28), 1.5, 0.56, facecolor='#FFF8E1', edgecolor=dark, lw=2.5))
    ax.text(x, y+0.48, label, ha='center', va='bottom', fontsize=15, color=dark)

def field_circuit(ax, y=2.0):
    wire(ax, 1.5, y, 2.5, y, blue)
    source(ax, 2.5, y, 'I_f = I_fN', True)
    wire(ax, 3.05, y, 5.2, y, blue)
    # coil
    for i in range(4):
        ax.add_patch(Arc((5.35+i*0.32, y), 0.34, 0.55, theta1=90, theta2=270, ec=blue, lw=2.5))
    wire(ax, 6.45, y, 8.5, y, blue)
    ax.text(6.0, y+0.55, '励磁绕组 F', ha='center', fontsize=16, color=blue, fontweight='bold')
    ax.text(6.0, y-0.55, '磁通 Φ = Φ_N 保持不变', ha='center', fontsize=15, color=blue)
    arrow(ax, 3.7, y+0.18, 4.7, y+0.18, blue, lw=2.5, ms=15)

# 左图：电动运行
ax = axes[0]
ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis('off')
ax.set_title('制动前：电动运行', fontsize=22, color=blue, fontweight='bold', pad=16)
# main loop
wire(ax, 1.5, 6.0, 1.5, 7.6)
wire(ax, 1.5, 7.6, 4.3, 7.6)
wire(ax, 5.7, 7.6, 8.5, 7.6)
wire(ax, 8.5, 7.6, 8.5, 6.0)
wire(ax, 8.5, 6.0, 1.5, 6.0)
source(ax, 1.5, 6.0, '电源 U_N = 220 V', True)
motor(ax, 5.0, 7.6)
resistor(ax, 8.5, 6.0)
arrow(ax, 2.4, 7.85, 3.8, 7.85, blue, lw=3, ms=18)
ax.text(3.1, 8.18, 'I_a', color=blue, fontsize=18, fontweight='bold', ha='center')
ax.text(5.0, 5.05, 'n = 1400 r/min', ha='center', fontsize=18, color=dark, fontweight='bold')
ax.text(5.0, 4.45, '转子正在旋转', ha='center', fontsize=15, color=dark)
field_circuit(ax, 2.0)
ax.text(5.0, 0.45, '电源向电枢供电，电机输出电磁转矩', ha='center', fontsize=16, color=blue)

# 右图：能耗制动瞬间
ax = axes[1]
ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis('off')
ax.set_title('能耗制动瞬间：电源断开，电枢自成闭合回路', fontsize=22, color=red, fontweight='bold', pad=16)
# closed loop
wire(ax, 1.5, 6.0, 1.5, 7.6)
wire(ax, 1.5, 7.6, 4.3, 7.6)
wire(ax, 5.7, 7.6, 8.5, 7.6)
wire(ax, 8.5, 7.6, 8.5, 6.0)
wire(ax, 8.5, 6.0, 1.5, 6.0)
motor(ax, 5.0, 7.6)
resistor(ax, 8.5, 6.0)
# disconnected source and open switch
source(ax, 1.5, 4.55, '原电源已断开', False)
wire(ax, 1.5, 5.1, 1.5, 5.55, gray, lw=2)
ax.plot([1.5, 2.05], [5.55, 5.95], color=gray, lw=3)
ax.plot(1.5, 5.55, 'o', color=gray, ms=7)
ax.plot(1.5, 6.0, 'o', color=gray, ms=7)
ax.text(2.25, 5.65, '开关断开', color=gray, fontsize=15, va='center')
# braking current reverse
arrow(ax, 3.8, 7.85, 2.4, 7.85, red, lw=3, ms=18)
ax.text(3.1, 8.18, 'I_c（制动电流，反向）', color=red, fontsize=17, fontweight='bold', ha='center')
ax.text(5.0, 5.05, 'n = 1400 r/min（瞬间不变）', ha='center', fontsize=18, color=dark, fontweight='bold')
ax.text(5.0, 4.45, 'E_a = C_e Φ_N n 也瞬间不变', ha='center', fontsize=15, color=dark)
field_circuit(ax, 2.0)
ax.text(5.0, 0.45, '电枢电动势 E_a 推电流流过 R_a，产生制动转矩', ha='center', fontsize=16, color=red)

plt.tight_layout(rect=[0, 0, 1, 0.93])
out = r'F:/电机复习_20261221/notes/综合4_第2问_电枢回路切换.png'
plt.savefig(out, dpi=180, bbox_inches='tight', facecolor='white')
print(out)
