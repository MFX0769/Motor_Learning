import io
qa = "\n**2026-12-17 14:20 简答1 直接教学（用户：“直接进入教学，你来”；问有没有教学 SOP）**\n工作区原先没有会话内讲解 SOP（只有写 HTML 讲义的 lecture-sop 技能）；已建 notes/教学SOP.md（带练讲解版）。\n讲简答1（旧试卷 2021-2022-1 期末A卷·简答1，8分；原卷照片转录）凸极同步电动机过励相量图（双反应理论）。\n六步：① O 点水平向右 U̇，过励 İ 在 U̇ 上方超前 φ；② 从 U̇ 尖端画 −jİx_q（İ 顺时针 90°、长 Ix_q），O 连尖端得 Ė_Q=U̇−jİx_q；E_Q 方向即 q 轴，E_Q 与 U 夹角=功角 θ（E_Q 滞后 U）；③ 过 O 作 d 轴⊥q 轴，ψ=φ+θ，拆 İ：İ_d=I sinψ（沿 d）、İ_q=I cosψ（沿 q）；④ 沿 +q 从 E_Q 延长 (x_d−x_q)I_d 得 Ė₀（因 E₀=E_Q−jİ_d(x_d−x_q)，−jİ_d 沿 +q）；⑤ 回验：E₀ + jİ_d x_d + jİ_q x_q 正好落回 U 尖端（U̇=Ė₀+jİ_d x_d+jİ_q x_q）。\n大小：E_Q=U cosθ+Ix_q sinψ=√(U²+(Ix_q)²+2UIx_q sinφ)；E₀=E_Q+(x_d−x_q)I_d；I_d=I sinψ、I_q=I cosψ；tanθ=(Ix_q cosφ) 除以 (U+Ix_q sinφ)（横线分数）。\n图：notes/简答1_相量图_三步.png、notes/简答1_凸极同步过励相量图_完成图.png（matplotlib 自绘，示意取 φ=30°、x_d=2x_q；AI 推导，几何自洽，未逐字对照课件原图）。\n状态：先记 B（讲解），待用户闭卷重画/复述转 A。另：统筹消息称作业 31 项已补齐（materials/作业/作业31项_题干与答案解析.md），12-18 起每组旧卷题后配 2–4 道同模块作业题；今天旧卷安排不变。"
zk = "\n| 2026-12-17 | 旧卷简答 | 1 | 凸极同步电动机过励相量图（双反应理论：E_Q、I_d/I_q、E0、回验） | B | AI 直接讲解六步 + 配图；待闭卷重画/复述转 A |"
for path, add in [(r'F:/电机复习_20261221/notes/问答记录.md', qa), (r'F:/电机复习_20261221/notes/掌握情况.md', zk)]:
    s = open(path, encoding='utf-8').read()
    with open(path, 'a', encoding='utf-8') as f:
        if not s.endswith('\n'):
            f.write('\n')
        f.write(add + '\n')
    print(path, 'ok', len(s))
