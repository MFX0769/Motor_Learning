# -*- coding: utf-8 -*-
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
from matplotlib.lines import Line2D
import numpy as np

plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei', 'Arial Unicode MS']
plt.rcParams['axes.unicode_minus'] = False

O = (0.0, 0.0)
U = (1.0, 0.0)
I = (0.866, 0.5)
EQ = (1.5, -0.866)
E0 = (2.25, -1.299)
Id = (0.433, 0.75)
Iq = (0.433, -0.25)
P1 = (0.75, -0.433)
qdir = np.array([0.866, -0.5])
ddir = np.array([0.5, 0.866])
nrm = np.array([0.5, 0.866])

def arr(ax, p, q, color='k', lw=2.0, ls='-', ms=16):
    ax.annotate('', xy=q, xytext=p,
                arrowprops=dict(arrowstyle='-|>', color=color, lw=lw, linestyle=ls,
                                mutation_scale=ms, shrinkA=0, shrinkB=0))

def txt(ax, x, y, s, fs=16, color='k', ha='center', va='center'):
    ax.text(x, y, s, fontsize=fs, color=color, ha=ha, va=va)

def draw(ax, upto):
    arr(ax, O, U, 'tab:blue')
    txt(ax, 0.38, -0.15, r'$\dot{U}$', fs=19, color='tab:blue')
    arr(ax, O, I, 'tab:red')
    txt(ax, 1.03, 0.50, r'$\dot{I}$', fs=19, color='tab:red')
    ax.add_patch(Arc(O, 0.56, 0.56, theta1=0, theta2=30, color='k', lw=1.2))
    ang = np.deg2rad(15)
    txt(ax, 0.40*np.cos(ang), 0.40*np.sin(ang), r'$\varphi$', fs=16)
    ax.plot([0], [0], 'ko', ms=4)
    txt(ax, -0.10, -0.10, 'O', fs=14)
    if upto == 1:
        return
    ax.plot([0, qdir[0]*2.72], [0, qdir[1]*2.72], 'k--', lw=1.0)
    txt(ax, qdir[0]*2.72+0.14, qdir[1]*2.72+0.02, 'q \u8f74', fs=14)
    ax.plot([0, ddir[0]*1.30], [0, ddir[1]*1.30], 'k--', lw=1.0)
    txt(ax, ddir[0]*1.30+0.14, ddir[1]*1.30-0.02, 'd \u8f74', fs=14)
    arr(ax, U, EQ, 'tab:orange', lw=2.2)
    arr(ax, O, EQ, 'tab:green', lw=2.4)
    txt(ax, 1.42, -1.12, r'$\dot{E}_Q$', fs=19, color='tab:green')
    ax.add_patch(Arc(O, 1.0, 1.0, theta1=-30, theta2=0, color='k', lw=1.3))
    a = np.deg2rad(-24)
    txt(ax, 0.68*np.cos(a), 0.68*np.sin(a), r'$\theta$', fs=16)
    ax.plot([I[0], Id[0]], [I[1], Id[1]], 'k:', lw=1.0)
    ax.plot([I[0], Iq[0]], [I[1], Iq[1]], 'k:', lw=1.0)
    arr(ax, O, Id, 'tab:purple', lw=2.2)
    txt(ax, 0.28, 0.86, r'$\dot{I}_d$', fs=18, color='tab:purple')
    arr(ax, O, Iq, 'tab:brown', lw=2.2)
    txt(ax, 0.34, -0.42, r'$\dot{I}_q$', fs=18, color='tab:brown')
    ax.add_patch(Arc(O, 1.56, 1.56, theta1=-30, theta2=30, color='k', lw=1.2))
    a = np.deg2rad(13)
    txt(ax, 0.93*np.cos(a), 0.93*np.sin(a), r'$\psi$', fs=16)
    handles = [
        Line2D([0], [0], color='tab:orange', lw=2.4, label=r'$-j\dot{I}x_q$'),
        Line2D([0], [0], color='magenta', lw=4.5, alpha=0.55, label=r'$(x_d-x_q)I_d$'),
    ]
    if upto == 2:
        ax.legend(handles=handles, loc='lower left', fontsize=15, frameon=False, handlelength=1.8)
        return
    arr(ax, O, E0, 'tab:green', lw=2.4)
    txt(ax, 2.42, -1.42, r'$\dot{E}_0$', fs=20, color='tab:green')
    ax.plot([EQ[0], E0[0]], [EQ[1], E0[1]], color='magenta', lw=5, alpha=0.45)
    p0 = np.array(E0) + nrm*0.075
    p1 = np.array(P1) + nrm*0.075
    arr(ax, p0, p1, 'crimson', lw=2.2)
    arr(ax, P1, U, 'tab:olive', lw=2.4)
    ax.plot([P1[0]], [P1[1]], 'ko', ms=5)
    txt(ax, 0.60, -0.55, 'P', fs=13)
    handles += [
        Line2D([0], [0], color='crimson', lw=2.2, label=r'$j\dot{I}_d x_d$'),
        Line2D([0], [0], color='tab:olive', lw=2.2, label=r'$j\dot{I}_q x_q$'),
    ]
    ax.legend(handles=handles, loc='lower left', fontsize=15, frameon=False, handlelength=1.8)

def frame(ax, title, wide=False):
    if wide:
        ax.set_xlim(-0.40, 2.95)
        ax.set_ylim(-1.72, 1.18)
    else:
        ax.set_xlim(-0.25, 1.45)
        ax.set_ylim(-0.38, 1.00)
    ax.set_aspect('equal')
    ax.axis('off')
    ax.set_title(title, fontsize=17, pad=10)

base = r'F:/电机复习_20261221/notes/'
titles = [
    '\u2460 \u5b9a\u57fa\u51c6\uff1aU \u6c34\u5e73\u5411\u53f3\uff1b\u8fc7\u52b1\uff1aI \u8d85\u524d U \u89d2 \u03c6'.encode('unicode_escape').decode() if False else '\u2460 \u5b9a\u57fa\u51c6\uff1aU \u6c34\u5e73\u5411\u53f3\uff1b\u8fc7\u52b1\uff1aI \u8d85\u524d U \u89d2 \u03c6',
    '\u2461 \u4ece U \u5c16\u7aef\u8865 \u2212jI\u00b7xq \u5f97 E_Q\uff1bE_Q \u5b9a q \u8f74\uff0cd \u8f74\u22a5q \u8f74\uff1b\u62c6 I',
    '\u2462 \u6cbf q \u8f74\u5ef6\u957f (xd\u2212xq)Id \u5f97 E_0\uff1bE_0 \u52a0\u4e24\u4e2a\u538b\u964d\u6b63\u597d\u56de\u5230 U \u5c16\u7aef',
]
fig = plt.figure(figsize=(7.6, 16.4))
gs = fig.add_gridspec(3, 1, height_ratios=[1.0, 1.95, 1.95], hspace=0.22)
for i in range(3):
    ax = fig.add_subplot(gs[i])
    frame(ax, titles[i], wide=(i > 0))
    draw(ax, i + 1)
fig.savefig(base + '\u7b80\u7b541_\u76f8\u91cf\u56fe_\u4e09\u6b65.png', dpi=150, facecolor='white')
plt.close(fig)

fig, ax = plt.subplots(1, 1, figsize=(8.4, 7.4))
frame(ax, '\u51f8\u6781\u540c\u6b65\u7535\u52a8\u673a\u3000\u8fc7\u52b1\u76f8\u91cf\u56fe\uff08\u516d\u6b65\u5b8c\u6210\u56fe\uff1b\u793a\u610f\u53d6 \u03c6=30\u00b0\uff0cxd=2xq\uff09', wide=True)
draw(ax, 3)
fig.tight_layout()
fig.savefig(base + '\u7b80\u7b541_\u51f8\u6781\u540c\u6b65\u8fc7\u52b1\u76f8\u91cf\u56fe_\u5b8c\u6210\u56fe.png', dpi=150, facecolor='white')
plt.close(fig)
print('ok')