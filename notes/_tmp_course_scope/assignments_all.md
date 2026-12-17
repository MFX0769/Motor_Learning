# 雨课堂作业 31 项：题干、选项、答案与解析

> 来源：雨课堂 · 电机学（杨秀丽，2026秋-24机器人工程1-2，classroom_id=32700362）学习日志 type=19 学习单元/作业，共 31 项。
> 获取时间：2026-12-17。31 项均“已截止考核”；数据来自作业接口同一响应中的题面、选项、作答/答案与解析。
> 说明：题干与选项中的 xuetangx-com-encrypted-font 已按同响应字体解码（字形轮廓比对思源黑体/Noto Sans SC），共 226 题；填空题的空白答案接口未给出时保留“[填空]”占位；主观题参考答案来自 user.explain，可能为平台参考答案而非官方评分标准。
> 章节顺序：基础原理 → 直流电机 → 交流电机理论 → 同步电机 → 感应电机。

## 目录

- 基础原理｜磁场、磁链与磁能（6 题 / 12 分）
- 基础原理｜机电能量转换原理（6 题 / 20 分）
- 基础原理｜电磁转矩的生成（9 题 / 36 分）
- 基础原理｜空间矢量（9 题 / 54 分）
- 基础原理｜空间矢量与转矩生成（9 题 / 36 分）
- 直流电机｜直流电动机基本结构和工作原理（6 题 / 8 分）
- 直流电机｜直流电枢绕组（4 题 / 6 分）
- 直流电机｜直流电机磁场（9 题 / 31 分）
- 直流电机｜直流电机的感应电动势和电磁转矩（2 题 / 4 分）
- 直流电机｜直流电动机的基本方程（5 题 / 7 分）
- 直流电机｜直流电动机的运行特性（4 题 / 5 分）
- 直流电机｜直流电动机稳定运行的条件（7 题 / 28 分）
- 交流电机理论｜交流绕组的构成（3 题 / 5 分）
- 交流电机理论｜交流绕组的电动势（5 题 / 8 分）
- 交流电机理论｜单相绕组的磁动势（4 题 / 5 分）
- 交流电机理论｜三相绕组磁动势、电动势作业（3 题 / 30 分）
- 交流电机理论｜三相绕组的电流、磁链、电动势和电压矢量（9 题 / 12 分）
- 交流电机理论｜坐标变换与矢量变换（11 题 / 32 分）
- 交流电机理论｜交流电动机的电磁转矩及其控制（9 题 / 29 分）
- 同步电机｜同步电机的基本结构、励磁方式和额定值（4 题 / 5 分）
- 同步电机｜隐极同步电机的定子电压矢量和相量方程、相矢图和等效电路（8 题 / 10 分）
- 同步电机｜凸极同步电动机的定子电压矢量和相量方程、相矢图和等效电路（7 题 / 19 分）
- 同步电机｜同步电动机的电磁功率和功率方程、电磁转矩和转矩方程（8 题 / 11 分）
- 同步电机｜同步电动机的运行特性（11 题 / 32 分）
- 同步电机｜永磁同步电动机（6 题 / 7 分）
- 感应电机｜感应电动机的结构和工作原理（10 题 / 30 分）
- 感应电机｜三相感应电动机的电压方程和等效电路（8 题 / 28 分）
- 感应电机｜三相感应电动机的功率方程和转矩方程（9 题 / 39 分）
- 感应电机｜三相感应电动机的转矩-转差率特性（10 题 / 31 分）
- 感应电机｜三相感应电动机的工作特性（9 题 / 38 分）
- 感应电机｜三相感应电动机的运动方程（16 题 / 100 分）

**合计：31 项，226 题，718 分。**


# 基础原理


## 磁场、磁链与磁能

> leaf=89060769｜6 题

### 1. 单选题（2 分）

根据安培环路定律，分段磁路计算中，各段磁路Hl的代数和等于（）.
- **A** 磁感应强度
- **B** 磁动势
- **C** 磁通量
- **D** 磁阻
- **答案**：B

### 2. 单选题（2 分）

铁磁材料磁化曲线的膝点作为电机设计工作点，主要工程目的是（）
- **A** 充分利用铁磁材料，避免深度饱和
- **B** 增大漏磁通
- **C** 提升铁芯损耗
- **D** 增大励磁电流
- **答案**：A

### 3. 填空题（2 分）

磁阻计算公式为Rm=[填空1]。

### 4. 填空题（2 分）

无分支磁路中，铁芯和气隙当中[填空1]保持连续。

### 5. 判断题（2 分）

虽然电机气隙几何尺寸很小，但空气磁导率远小于铁磁材料，气隙磁阻在总磁阻中占主导地位。
- **答案**：正确

### 6. 判断题（2 分）

磁场强度H不仅与励磁源、磁路几何有关，还完全由介质磁导率决定。
- **答案**：错误
- **解析/参考答案**：磁场强度H仅由励磁源与磁路几何决定，与介质磁导率无关。


## 机电能量转换原理

> leaf=89060770｜6 题

### 1. 单选题（2 分）

在机电能量转换装置中，实现电能‑机械能相互转换的耦合场是（ ）
- **A** 绕组电场
- **B** 气隙磁场
- **C** 转子静电场
- **D** 定子涡流场
- **答案**：B

### 2. 填空题（2 分）

机电系统中，[填空1]电动势是依靠耦合磁场实现机电能量转换的关键电动势。

### 3. 填空题（2 分）

虚位移法常电流约束条件下，计算电磁转矩需要对[填空1]求角度的偏导数。

### 4. 判断题（2 分）

线性磁路条件下，采用虚位移法由常磁链约束与常电流约束求得的电磁转矩数值相等。（）
- **答案**：正确

### 5. 判断题（2 分）

变压器（自感、互感）电动势是实现机电能量转换的关键。（）
- **答案**：错误
- **解析/参考答案**：运动电动势才是机电能量转换的关键，变压器电动势只改变磁场储能，不实现机电能量转换。

### 6. 主观题（10 分）

简述机电能量转换装置当中，变压器电动势与运动电动势的物理区别。
- **解析/参考答案**：变压器电动势：绕组位置不动，绕组磁链随时间变化产生，仅改变磁场储能，不参与机电能量转换； 
运动电动势：转子发生机械运动，绕组切割气隙磁场产生，是实现电能与机械能相互转换的关键。


## 电磁转矩的生成

> leaf=89060771｜9 题

### 1. 单选题（2 分）

隐极（气隙均匀）机电装置，电磁转矩产生的根源是（）
- **A** 定、转子基波磁场之间的相互作用
- **B** 磁路磁阻随转子位置变化
- **C** 铁芯涡流效应
- **D** 漏磁通变化
- **答案**：A

### 2. 单选题（2 分）

凸极机电装置会产生磁阻转矩，其根本原因为（）
- **A** 绕组通入交流电流
- **B** 直轴、交轴磁路磁阻不相等，自感随转子角度变化
- **C** 气隙磁场为矩形波
- **D** 存在互感漏磁链
- **答案**：B

### 3. 单选题（2 分）

“Bli 观点” 求取电磁转矩，其物理出发点是（）
- **A** 磁场储能对角度求偏导
- **B** 载流导体在磁场中受到电磁力
- **C** 转换功率除以机械角速度
- **D** 磁共能对电流求导
- **答案**：B

### 4. 填空题（2 分）

凸极电机总电磁转矩包含两部分：励磁转矩和[填空1]。

### 5. 填空题（2 分）

利用转换功率求取电磁转矩，公式为 Te=[填空1]。

### 6. 填空题（2 分）

磁阻转矩的大小与转子绕组励磁电流[填空1]（填有关 / 无关）。

### 7. 判断题（2 分）

由转换功率求电磁转矩，转换功率来源于变压器电动势对应的电功率。（）
- **答案**：错误
- **解析/参考答案**：转换功率来自运动电动势对应的电功率，变压器电动势不参与机电能量转换。

### 8. 判断题（2 分）

磁阻转矩是由于定转子两个基波磁场空间存在夹角产生。（）
- **答案**：错误
- **解析/参考答案**：励磁转矩由定转子磁场夹角产生；磁阻转矩来源于磁路磁阻随位置变化，不需要转子励磁磁场。

### 9. 主观题（20 分）

简述场的观点下，隐极电机与凸极电机电磁转矩来源的区别。
- **解析/参考答案**：隐极电机气隙均匀，只有励磁转矩，由定子基波磁场和转子基波磁场相互作用产生；
 凸极电机气隙不均匀，总电磁转矩 = 励磁转矩 + 磁阻转矩；磁阻转矩来源于直、交轴磁阻不同，磁路磁阻随转子位置发生变化。


## 空间矢量

> leaf=89060772｜9 题

### 1. 单选题（2 分）

相绕组磁动势波的波形（矩形波、阶梯波、正弦波）主要由什么决定（）
- **A** 相电流的时间波形
- **B** 电源电压大小
- **C** 绕组结构形式（整距集中 / 短距分布 / 正弦分布）
- **D** 转子转速
- **答案**：C

### 2. 单选题（2 分）

电流矢量能够建立的前提条件是（）
- **A** 绕组磁动势按正弦分布
- **B** 通入直流电流
- **C** 电机为凸极结构
- **D** 气隙磁阻等于零
- **答案**：A

### 3. 填空题（2 分）

相绕组基波磁动势的幅值与方向，仅取决于相电流的[填空1]。

### 4. 填空题（2 分）

空间矢量主要包含磁动势矢量、电流矢量、[填空1]、电压（电动势）矢量四大类。

### 5. 填空题（2 分）

电压矢量具备空间矢量含义，需要将电压、电动势与绕组的[填空1]和磁场建立联系。

### 6. 判断题（2 分）

只要绕组通入交流电流，就一定可以定义电流空间矢量。（）
- **答案**：错误
- **解析/参考答案**：电流矢量成立前提是磁动势按正弦分布，不是只要通交流电就可以。

### 7. 判断题（2 分）

磁动势波的波形由相电流的波形决定，和绕组结构无关。（）
- **答案**：错误
- **解析/参考答案**：磁动势波形由绕组结构决定，与相电流时间波形无关。

### 8. 主观题（20 分）

简述相绕组磁动势的时空双重特征。
- **解析/参考答案**：空间特征：磁动势在电机气隙空间上的分布波形由绕组结构决定；
 时间特征：绕组基波磁动势的幅值、方向，跟随相电流瞬时值（大小、正负）随时间发生变化。

### 9. 主观题（20 分）

什么条件下电压、电动势可以成为空间矢量？
- **解析/参考答案**：只有把外加电压、感应电动势和绕组产生的基波磁动势以及气隙磁场建立对应联系时，电压与电动势才具备空间矢量的物理含义。


## 空间矢量与转矩生成

> leaf=89060773｜9 题

### 1. 单选题（2 分）

要得到恒定的平均电磁转矩，定转子首先必须满足的条件是（）
- **A** 定转子绕组电阻相等
- **B** 定、转子极对数相等
- **C** 定转子电感数值相等
- **D** 电机必须为隐极结构
- **答案**：B

### 2. 单选题（2 分）

从空间矢量角度，电磁转矩可以利用下面哪一种矢量运算得到（）
- **A** 矢量点积
- **B** 矢量叉积（矢量积）
- **C** 矢量标量相加
- **D** 矢量微分
- **答案**：B

### 3. 单选题（2 分）

关于电磁转矩的理解，下列说法错误的是（）
- **A** 可以看作定、转子基波磁场相互作用的结果
- **B** 可以看作转子电流处于定子基波磁场中产生
- **C** 只能依靠转子励磁磁场才能产生转矩
- **D** 可以看作定子电流处于转子基波磁场中产生
- **答案**：C

### 4. 填空题（2 分）

产生恒定平均电磁转矩，定、转子基波磁场轴线之间的空间相位角需要保持[填空1]。

### 5. 填空题（2 分）

转子绕组中，实现机电能量转换对应的是[填空1]电动势。

### 6. 填空题（2 分）

从磁链矢量视角，电磁转矩是定、转子[填空1]相互作用产生。

### 7. 判断题（2 分）

定转子基波磁场幅值恒定、空间夹角固定，是产生恒定电磁转矩的条件之一。（）
- **答案**：正确

### 8. 判断题（2 分）

电磁转矩只存在磁场相互作用这一种物理解释视角。（）
- **答案**：错误
- **解析/参考答案**：存在多种等价视角：磁场相互作用、电流置于磁场、磁链矢量叉积等。

### 9. 主观题（20 分）

简述电机产生恒定平均电磁转矩需要满足哪些条件？
- **解析/参考答案**：（1）定、转子极对数相等； 
（2）一个周期之内机电转换功率不为零； 
（3）定、转子两侧基波磁场幅值保持恒定，二者轴线之间的空间相位角维持固定不变。


# 直流电机


## 直流电动机基本结构和工作原理

> leaf=89340464｜6 题

### 1. 单选题（1 分）

直流电动机的基本工作原理是（ ）
- **A** 将直流电加到电刷上，线圈中有电流通过，根据电磁力定律，载流导体在磁场中受力，产生电磁转矩，驱动转子旋转。
- **B** 将交流电加到电刷上，线圈中有电流通过，根据电磁力定律，载流导体在磁场中受力，产生转动。
- **C** 将直流电加到电刷上，线圈中没有电流通过，根据电磁力定律，载流导体在磁场中受力，产生转动。
- **D** 将交流电加到电刷上，线圈中没有电流通过，根据电磁力定律，载流导体在磁场中受力，产生转动。
- **答案**：A

### 2. 多选题（2 分）

属于直流电动机定子组成部件的有（）
- **A** 主磁极
- **B** 电刷装置
- **C** 机座
- **D** 电枢绕组
- **答案**：A、B

### 3. 多选题（2 分）

下面关于直流电动机运行状态描述正确的是（）
- **A** 额定运行：电机所有物理量等于铭牌额定值
- **B** 欠载运行：运行电流小于额定电流，效率较低
- **C** 过载运行：运行电流大于额定电流，长期过载会缩短电机寿命
- **D** 电机最好长期处于过载状态工作，充分利用电机能力
- **答案**：A、B、C

### 4. 填空题（1 分）

直流电动机转子（电枢）主要由[填空1]、电枢铁心、换向器三部分组成。

### 5. 判断题（1 分）

直流电动机定子主要包含电枢铁心、电枢绕组和换向器。（）
- **答案**：错误
- **解析/参考答案**：电枢铁心、电枢绕组、换向器属于转子（电枢）部分；定子包含主磁极、机座、电刷装置等。

### 6. 判断题（1 分）

直流电动机工作时，电刷通入直流电，依靠换向器改变电枢绕组内部电流方向，从而产生持续方向的电磁转矩，让转子连续旋转。（）
- **答案**：正确
- **解析/参考答案**：外部输入直流电，换向器配合电刷，使绕组导体电流换向，保证电磁转矩方向不变，电机持续转动。


## 直流电枢绕组

> leaf=89341502｜4 题

### 1. 判断题（1 分）

单波绕组的并联支路对数 a 和电机极对数 p 相等。（）
- **答案**：错误
- **解析/参考答案**：单波绕组 \(a=1\)，与极对数无关；单叠绕组支路对数 \(a=p\)。

### 2. 单选题（1 分）

单叠绕组换向器节距yk的数值为（）
- **A** 1
- **B** p
- **C** 2
- **D** t
- **答案**：A
- **解析/参考答案**：单叠绕组yk=1，每串联一个元件前进 1 个虚槽。

### 3. 多选题（2 分）

下面属于单叠绕组特点的有（）
- **A** 并联支路对数等于极对数
- **B** 电刷对数等于极对数
- **C** 电枢电流为2a倍的支路电流
- **D** 支路对数恒等于 1，和极对数无关
- **答案**：A、B、C

### 4. 填空题（2 分）

电刷放置原则：空载时，保证正负电刷之间引出的[填空1]最大；元件端接对称时，电刷应放在[填空2]轴线下的换向片上。答案：感应电动势；主磁极


## 直流电机磁场

> leaf=89347480｜9 题

### 1. 判断题（1 分）

直流电机的主磁场是由励磁绕组通励磁电流产生的磁场。（）
- **答案**：正确

### 2. 判断题（1 分）

电枢反应只会使主磁场发生畸变，不会对主磁通大小产生任何影响。（）
- **答案**：错误
- **解析/参考答案**：电枢反应不仅造成磁场畸变，磁路饱和时存在去磁作用，会改变主磁通的大小。

### 3. 单选题（1 分）

直流电机中，主磁极产生的磁场轴线称为（）
- **A** 交轴 q‑q
- **B** 直轴 d‑d
- **C** 几何中性线
- **D** 物理中性线
- **答案**：B

### 4. 多选题（2 分）

直流电机负载时，电机内部磁场由哪些磁场共同合成（）
- **A** 主磁极励磁磁场
- **B** 电枢绕组的电枢磁场
- **C** 换向极磁场
- **D** 电刷磁场
- **答案**：A、B

### 5. 多选题（2 分）

下面关于电枢反应带来的影响，描述正确的是（）
- **A** 气隙磁场波形发生畸变
- **B** 物理中性线偏离几何中性线
- **C** 会产生去磁效果，改变每极磁通
- **D** 电枢反应不会对电机换向造成任何影响
- **答案**：A、B、C
- **解析/参考答案**：电枢反应畸变磁场，会恶化电机换向

### 6. 填空题（2 分）

直流电机空载时，电机内部只有[填空1]磁场；带上负载后，出现[填空2]磁场，二者叠加得到合成磁场。

### 7. 填空题（2 分）

几何中性线与主磁极轴线互相[填空1]；发生电枢反应之后，[填空2]中性线会发生偏移。

### 8. 主观题（10 分）

什么叫电枢反应？电枢反应会带来哪些主要影响？
- **解析/参考答案**：直流电机带负载后，电枢绕组流过电枢电流，产生电枢磁场。电枢磁场对主磁极励磁磁场的影响作用称为电枢反应。
主要影响：①气隙磁场波形发生畸变；②物理中性线相对几何中性线发生偏移；③存在去磁效应，改变每极总磁通。

### 9. 主观题（10 分）

简述几何中性线与物理中性线的区别。
- **解析/参考答案**：（1）几何中性线：空载无电枢电流时，气隙磁感应强度等于零的位置，与主磁极轴线垂直，位置固定不变。
（2）物理中性线：负载存在电枢电流，主磁场与电枢磁场合成后，气隙磁感应强度为零的位置；受电枢反应影响，物理中性线会发生偏移。


## 直流电机的感应电动势和电磁转矩

> leaf=89348863｜2 题

### 1. 多选题（2 分）

关于电动势常数Ce和转矩常数CT描述正确的有（）
- **A** Ce和CT由电机本身结构参数决定
- **B** 二者本质相同，仅单位不一样
- **C** 满足关系CT=9.55Ce
- **D** 和电机的电枢总导体数、极对数、并联支路对数无关
- **答案**：A、B、C

### 2. 多选题（2 分）

可以改变电枢感应电动势Ea大小的操作有（）
- **A** 改变励磁电流，从而改变每极磁通[图片 data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAEAAAAArCAYAAADIWo5HAAACa0lEQVR4AeyYS0gVURjHby/oTdCioqgWUVHratEqojZBL6hNbQoKgqBdtCgIIqKFC58b0YWC4lJw6cYHoq5cqCguxQfiQkVUFNHfH2ZARe7cC+d8DjNH/r/5ztw5zpzzn2/O/eYeLuT8LxiQ8wQohAwIGZBzB8IjkPMECItgeARS8AgcZwyX4ByYKw0Z8IRZT0MlmCsNBphPeucFD8qA8wziPdTBP5DesGmD73ATDoF3WRtwlhlVwzw0wxe4C9IJNm/hP4zDANwBr7I04Boz6YOvsASKl4kvQGpicwZewhDcA8XXRGfaeyIrA3R3a7i47nYP8RbUgha/LWKsZRrtcB8q4Bjo/24QvcjKgIeM/hko9ZX2s7SLaYODv6EL9BWp9YKme1kZ8Iiha1HrII5CKVI21EcdHxP1eBDcysqAK9Gwx4g7U57dolL/FXpchdPgXFYGOB+4qxNaGbAYDVirftQsKaj/SXrOwRo4l5UBndHIVfZeiNpJ4SgdnoM0zGYBnMvKgH5GPgK34Q/o641QVKoPPtBjHRqhnLWD7qXJygCl8EeGpLv4iaiSN14Y2d2lU+z9gFbQ+H4Re8GLdAEvJ97npIN8pipvkvgKFKeImiCh8JTNBKhKjN8PvrGvgsjL3efc5r8IqbBRFfiOi8uQi0SVvISC2qr4ZMxfPlDpXEXcBG+yzIB4Eqs0WuABHIF4odO7gIql63z2E2bAuw7CAO+TKucCaTBAKa+St7ucgbvqmwYD9Mr7mQk1gLnSYIDXSSedPBiQ5FDWj4cMyPodTppfyIAkh7J+PGRA1u9w0vxCBiQ5lPXjuc+AbQAAAP//phASzAAAAAZJREFUAwCZj05XB7Y/IQAAAABJRU5ErkJggg==]
- **B** 改变电机转速n
- **C** 只改变电枢电流Ia大小，保持[图片 data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAEAAAAArCAYAAADIWo5HAAACa0lEQVR4AeyYS0gVURjHby/oTdCioqgWUVHratEqojZBL6hNbQoKgqBdtCgIIqKFC58b0YWC4lJw6cYHoq5cqCguxQfiQkVUFNHfH2ZARe7cC+d8DjNH/r/5ztw5zpzzn2/O/eYeLuT8LxiQ8wQohAwIGZBzB8IjkPMECItgeARS8AgcZwyX4ByYKw0Z8IRZT0MlmCsNBphPeucFD8qA8wziPdTBP5DesGmD73ATDoF3WRtwlhlVwzw0wxe4C9IJNm/hP4zDANwBr7I04Boz6YOvsASKl4kvQGpicwZewhDcA8XXRGfaeyIrA3R3a7i47nYP8RbUgha/LWKsZRrtcB8q4Bjo/24QvcjKgIeM/hko9ZX2s7SLaYODv6EL9BWp9YKme1kZ8Iiha1HrII5CKVI21EcdHxP1eBDcysqAK9Gwx4g7U57dolL/FXpchdPgXFYGOB+4qxNaGbAYDVirftQsKaj/SXrOwRo4l5UBndHIVfZeiNpJ4SgdnoM0zGYBnMvKgH5GPgK34Q/o641QVKoPPtBjHRqhnLWD7qXJygCl8EeGpLv4iaiSN14Y2d2lU+z9gFbQ+H4Re8GLdAEvJ97npIN8pipvkvgKFKeImiCh8JTNBKhKjN8PvrGvgsjL3efc5r8IqbBRFfiOi8uQi0SVvISC2qr4ZMxfPlDpXEXcBG+yzIB4Eqs0WuABHIF4odO7gIql63z2E2bAuw7CAO+TKucCaTBAKa+St7ucgbvqmwYD9Mr7mQk1gLnSYIDXSSedPBiQ5FDWj4cMyPodTppfyIAkh7J+PGRA1u9w0vxCBiQ5lPXjuc+AbQAAAP//phASzAAAAAZJREFUAwCZj05XB7Y/IQAAAABJRU5ErkJggg==]、n不变
- **D** 调节电源电压改变电机转速
- **答案**：A、B、D
- **解析/参考答案**：Ea=Ce[图片 data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAEAAAAArCAYAAADIWo5HAAACa0lEQVR4AeyYS0gVURjHby/oTdCioqgWUVHratEqojZBL6hNbQoKgqBdtCgIIqKFC58b0YWC4lJw6cYHoq5cqCguxQfiQkVUFNHfH2ZARe7cC+d8DjNH/r/5ztw5zpzzn2/O/eYeLuT8LxiQ8wQohAwIGZBzB8IjkPMECItgeARS8AgcZwyX4ByYKw0Z8IRZT0MlmCsNBphPeucFD8qA8wziPdTBP5DesGmD73ATDoF3WRtwlhlVwzw0wxe4C9IJNm/hP4zDANwBr7I04Boz6YOvsASKl4kvQGpicwZewhDcA8XXRGfaeyIrA3R3a7i47nYP8RbUgha/LWKsZRrtcB8q4Bjo/24QvcjKgIeM/hko9ZX2s7SLaYODv6EL9BWp9YKme1kZ8Iiha1HrII5CKVI21EcdHxP1eBDcysqAK9Gwx4g7U57dolL/FXpchdPgXFYGOB+4qxNaGbAYDVirftQsKaj/SXrOwRo4l5UBndHIVfZeiNpJ4SgdnoM0zGYBnMvKgH5GPgK34Q/o641QVKoPPtBjHRqhnLWD7qXJygCl8EeGpLv4iaiSN14Y2d2lU+z9gFbQ+H4Re8GLdAEvJ97npIN8pipvkvgKFKeImiCh8JTNBKhKjN8PvrGvgsjL3efc5r8IqbBRFfiOi8uQi0SVvISC2qr4ZMxfPlDpXEXcBG+yzIB4Eqs0WuABHIF4odO7gIql63z2E2bAuw7CAO+TKucCaTBAKa+St7ucgbvqmwYD9Mr7mQk1gLnSYIDXSSedPBiQ5FDWj4cMyPodTppfyIAkh7J+PGRA1u9w0vxCBiQ5lPXjuc+AbQAAAP//phASzAAAAAZJREFUAwCZj05XB7Y/IQAAAABJRU5ErkJggg==]n，其大小由磁通、转速决定；电枢电流不直接决定感应电动势。


## 直流电动机的基本方程

> leaf=89833448｜5 题

### 1. 判断题（1 分）

直流电动机电磁功率PM=T[图片 data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAEAAAAArCAYAAADIWo5HAAACjklEQVR4AeyYTahNURSAr99C/kqS34QJIaYUAyUlA1MDURQjMvI3YkImDCQmEmVmYCgjTIjERKREoUSUIj/vve+7nfd679Z7+/W6a786Z9/Wt9c+d+979l5rr73O2Xdiq+Gf4oCGB0CrRECJgIZ7oGyBhgdASYJlC5QtMD4emMWwx+A5/IT/8AbOwhLIJrm3wAQs2wWf4AKshxngPFaiT8J7OAVTIFwcOHyQQQPspn4HpsMT2AxTYTLogCto5QzFJQh3Qk4HrMEgDXTMa9Q3wSP4C26Bt+jDsA964CDsgFBxMqEDVDc39A9Rnweu/HG0hqOGSC9Xt+AGOLcT6NnQNem8kYN0fhdxvZCb7gTlIsVXGE50zFUa/8AGWA1hkssBy7FgEXyDZ5CSV3R4AeaHdegwyeWAuVhgovuM/gIp+U6H16AstYgilwNWVQZo/O+qPpIyF/yrOiyudIjK5QBfcsZqwI+x/nA0v8vlgF9MxlU1F8yknhJfjswZ9ntnEUUuB/iM/4gRPg1WoFMyhw6+GLkNHlMPk1wO+IAFD8BEuA2dkrV0MPk9Rb+EMMnlAFfyMlb4bN+DHunAM432I+DL03V0LXIAdrQeUpwHQ/s0erj3/L20bYd7cBNCJVcEaIRJ0BPgfS4OwFFwlVED4mHJQ5BPDft4VB5ojKjkcIAZ/TaT95jrft5IXTlHsR/6ZQsV+xkZJktzhr9Rz6ctRHI4wFVewOzd9+JbIZdt8XDUrlD4J4nGU23pNPuKyXCSX0aQwwGG8VYmryM6MQpoastdys52r5fxvX+goLovORzQ/Vl38Y61d0DKV8UBKQ/Vvb1EQN1XOGVfiYCUh+reXiKg7iucsq9EQMpDdW9vfAT0AQAA//9+b4QTAAAABklEQVQDAON1UlddENSCAAAAAElFTkSuQmCC]，电磁功率属于机械功率，不能用电功率PM=Ea*Ia进行计算
- **答案**：错误
- **解析/参考答案**：电磁功率具有双重性质，既可以用机械形式PM=T[图片 data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAEAAAAArCAYAAADIWo5HAAACjklEQVR4AeyYTahNURSAr99C/kqS34QJIaYUAyUlA1MDURQjMvI3YkImDCQmEmVmYCgjTIjERKREoUSUIj/vve+7nfd679Z7+/W6a786Z9/Wt9c+d+979l5rr73O2Xdiq+Gf4oCGB0CrRECJgIZ7oGyBhgdASYJlC5QtMD4emMWwx+A5/IT/8AbOwhLIJrm3wAQs2wWf4AKshxngPFaiT8J7OAVTIFwcOHyQQQPspn4HpsMT2AxTYTLogCto5QzFJQh3Qk4HrMEgDXTMa9Q3wSP4C26Bt+jDsA964CDsgFBxMqEDVDc39A9Rnweu/HG0hqOGSC9Xt+AGOLcT6NnQNem8kYN0fhdxvZCb7gTlIsVXGE50zFUa/8AGWA1hkssBy7FgEXyDZ5CSV3R4AeaHdegwyeWAuVhgovuM/gIp+U6H16AstYgilwNWVQZo/O+qPpIyF/yrOiyudIjK5QBfcsZqwI+x/nA0v8vlgF9MxlU1F8yknhJfjswZ9ntnEUUuB/iM/4gRPg1WoFMyhw6+GLkNHlMPk1wO+IAFD8BEuA2dkrV0MPk9Rb+EMMnlAFfyMlb4bN+DHunAM432I+DL03V0LXIAdrQeUpwHQ/s0erj3/L20bYd7cBNCJVcEaIRJ0BPgfS4OwFFwlVED4mHJQ5BPDft4VB5ojKjkcIAZ/TaT95jrft5IXTlHsR/6ZQsV+xkZJktzhr9Rz6ctRHI4wFVewOzd9+JbIZdt8XDUrlD4J4nGU23pNPuKyXCSX0aQwwGG8VYmryM6MQpoastdys52r5fxvX+goLovORzQ/Vl38Y61d0DKV8UBKQ/Vvb1EQN1XOGVfiYCUh+reXiKg7iucsq9EQMpDdW9vfAT0AQAA//9+b4QTAAAABklEQVQDAON1UlddENSCAAAAAElFTkSuQmCC]计算，也可以用电枢电功率形式PM=Ea*Ia计算，二者数值相等。

### 2. 单选题（1 分）

直流电动机转矩平衡方程中，电磁转矩T的作用描述正确的是（）
- **A** 电磁转矩是制动转矩，阻碍电机转动
- **B** 电磁转矩是驱动转矩，克服空载转矩与负载转矩
- **C** 电磁转矩只和电源电压大小有关
- **D** 电磁转矩等于空载转矩
- **答案**：B

### 3. 多选题（2 分）

属于直流电动机基本方程的有（）
- **A** 电压平衡方程
- **B** 转矩平衡方程
- **C** 功率平衡方程
- **D** 绕组节距方程
- **答案**：A、B、C

### 4. 多选题（2 分）

关于直流电动机功率关系说法正确的是（）
- **A** 输入电功率 P1=U*Ia
- **B** 电磁功率 PM=Ea*Ia=T*[图片 data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAEAAAAAzCAYAAAAn3w6xAAACrElEQVR4AeyYTYhOURjHX5+FfJUknwkbQmwpFkpKFrYWoihWZOVrxYZsWEhsJMrOwlJW2BCJjUiJQolMTc0037/f251p5q2ZO/N2z5ne95zp+Z3n3Dnn3nPO/zzn3HvembXE/7IAiQdALUdAjoDEFchLIPEAyJtgXgJ5CSSuQF4CiQdAfgsktwQaIz4L0KhIatc5AqZpxhfR7jl4D53QD1/gKqyBaBY7AmYwskPwC27AdlgA9mMj/iJ8h0swB4KbDQdvZFQDh8k/gfnwBnbDXJgNCnAHr10huQXBRYgpwBYG5ABt8x75XfAKesEl8BV/Go7BAJyEAxDU7EzQBoqHG/qnyC8DZ/483oHjxtggV4/gAdi3C/jFEMxsJNjDRz14JfmDoN0k+QvjmcLcpbAHdsBmCGaxBFjPCFbBP3gHZfaJCh/A/WEbPpjFEmApI3Cj+43/A2X2nwqfQVtrEopYAmwqBuDgu4v8RM69oK+osLrwQVwsAfzIaXYAHc3eOJn7YgnQRWecVfeCheTLzI8j9wzrfTMJRSwBfMf/ZBC+DTbgy2wJFfwwchm8Jh/MYgnwgxG8ADfCffgy20oFN7+3+I/QtJXdGEsAZ/I2nfHdfgQ/0YFnHuVnwI+n+/i22AMYR+0lyXUwtC/jx/vOP0rZfngGDyGoxYoAB+Em6AnwORcn4Cw4y7gR87DkIci3hnU8Ko8UhsjEEMAd/TGd95jret5JXrtGchyGbQ8Z6xkZbpbuGd6jX05ZEIshgLO8gt677sWvQi7r5uGoniHxRxIHT7amaNYVN8NZ/jMEMQQwjPfSeYVoxCigqG5PSRvLvV7H//0BBVe9xRCg+l5X+MQsQIVituSjcgS05LRV2OkcARWK2ZKPyhHQktNWYafbLgKmqk0WYKqKtVv95CNgCAAA///z+c6fAAAABklEQVQDAOaiUmfE0TepAAAAAElFTkSuQmCC]
- **C** 输出机械功率 P2=PM‑p0，p0为空载损耗。
- **D** 输出功率等于电源输入功率，没有任何损耗
- **答案**：A、B、C

### 5. 单选题（1 分）

他励直流电动机电压平衡方程式正确的是（）
- **A** U=Ea-IaRa
- **B** U=Ea+IaRa
- **C** Ea=U+IaRa
- **D** U=IaRa-Ea
- **答案**：B


## 直流电动机的运行特性

> leaf=89834621｜4 题

### 1. 判断题（1 分）

他励直流电动机固有机械特性，是指电枢不串电阻、电源电压为额定电压、励磁磁通为额定磁通条件下的 n‑T 特性。（）
- **答案**：正确
- **解析/参考答案**：固有机械特性的定义：U=UN、[图片 data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAEAAAAArCAYAAADIWo5HAAACa0lEQVR4AeyYS0gVURjHby/oTdCioqgWUVHratEqojZBL6hNbQoKgqBdtCgIIqKFC58b0YWC4lJw6cYHoq5cqCguxQfiQkVUFNHfH2ZARe7cC+d8DjNH/r/5ztw5zpzzn2/O/eYeLuT8LxiQ8wQohAwIGZBzB8IjkPMECItgeARS8AgcZwyX4ByYKw0Z8IRZT0MlmCsNBphPeucFD8qA8wziPdTBP5DesGmD73ATDoF3WRtwlhlVwzw0wxe4C9IJNm/hP4zDANwBr7I04Boz6YOvsASKl4kvQGpicwZewhDcA8XXRGfaeyIrA3R3a7i47nYP8RbUgha/LWKsZRrtcB8q4Bjo/24QvcjKgIeM/hko9ZX2s7SLaYODv6EL9BWp9YKme1kZ8Iiha1HrII5CKVI21EcdHxP1eBDcysqAK9Gwx4g7U57dolL/FXpchdPgXFYGOB+4qxNaGbAYDVirftQsKaj/SXrOwRo4l5UBndHIVfZeiNpJ4SgdnoM0zGYBnMvKgH5GPgK34Q/o641QVKoPPtBjHRqhnLWD7qXJygCl8EeGpLv4iaiSN14Y2d2lU+z9gFbQ+H4Re8GLdAEvJ97npIN8pipvkvgKFKeImiCh8JTNBKhKjN8PvrGvgsjL3efc5r8IqbBRFfiOi8uQi0SVvISC2qr4ZMxfPlDpXEXcBG+yzIB4Eqs0WuABHIF4odO7gIql63z2E2bAuw7CAO+TKucCaTBAKa+St7ucgbvqmwYD9Mr7mQk1gLnSYIDXSSedPBiQ5FDWj4cMyPodTppfyIAkh7J+PGRA1u9w0vxCBiQ5lPXjuc+AbQAAAP//phASzAAAAAZJREFUAwCZj05XB7Y/IQAAAABJRU5ErkJggg==]=[图片 data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAEAAAAArCAYAAADIWo5HAAACa0lEQVR4AeyYS0gVURjHby/oTdCioqgWUVHratEqojZBL6hNbQoKgqBdtCgIIqKFC58b0YWC4lJw6cYHoq5cqCguxQfiQkVUFNHfH2ZARe7cC+d8DjNH/r/5ztw5zpzzn2/O/eYeLuT8LxiQ8wQohAwIGZBzB8IjkPMECItgeARS8AgcZwyX4ByYKw0Z8IRZT0MlmCsNBphPeucFD8qA8wziPdTBP5DesGmD73ATDoF3WRtwlhlVwzw0wxe4C9IJNm/hP4zDANwBr7I04Boz6YOvsASKl4kvQGpicwZewhDcA8XXRGfaeyIrA3R3a7i47nYP8RbUgha/LWKsZRrtcB8q4Bjo/24QvcjKgIeM/hko9ZX2s7SLaYODv6EL9BWp9YKme1kZ8Iiha1HrII5CKVI21EcdHxP1eBDcysqAK9Gwx4g7U57dolL/FXpchdPgXFYGOB+4qxNaGbAYDVirftQsKaj/SXrOwRo4l5UBndHIVfZeiNpJ4SgdnoM0zGYBnMvKgH5GPgK34Q/o641QVKoPPtBjHRqhnLWD7qXJygCl8EeGpLv4iaiSN14Y2d2lU+z9gFbQ+H4Re8GLdAEvJ97npIN8pipvkvgKFKeImiCh8JTNBKhKjN8PvrGvgsjL3efc5r8IqbBRFfiOi8uQi0SVvISC2qr4ZMxfPlDpXEXcBG+yzIB4Eqs0WuABHIF4odO7gIql63z2E2bAuw7CAO+TKucCaTBAKa+St7ucgbvqmwYD9Mr7mQk1gLnSYIDXSSedPBiQ5FDWj4cMyPodTppfyIAkh7J+PGRA1u9w0vxCBiQ5lPXjuc+AbQAAAP//phASzAAAAAZJREFUAwCZj05XB7Y/IQAAAABJRU5ErkJggg==]N、电枢回路不串外加电阻。

### 2. 判断题（1 分）

他励直流电动机电枢回路串联电阻调速，串入电阻越大，电机的理想空载转速n0随之减小。（）
- **答案**：错误
- **解析/参考答案**：电枢串电阻，理想空载转速保持不变，只改变特性斜率。

### 3. 单选题（1 分）

他励直流电动机，降低电枢电压调速，下面描述正确的是（）
- **A** 理想空载转速不变，特性变软
- **B** 理想空载转速降低，机械特性斜率不变
- **C** 理想空载转速升高，特性斜率变大
- **D** 理想空载转速降低，特性变软
- **答案**：B

### 4. 多选题（2 分）

他励直流电动机调速方法有（）
- **A** 电枢回路串联外加电阻
- **B** 降低电枢电源电压
- **C** 减弱励磁磁通（弱磁调速）
- **D** 改变电刷位置
- **答案**：A、B、C


## 直流电动机稳定运行的条件

> leaf=89836713｜7 题

### 1. 单选题（1 分）

起重机提升、下放重物属于哪一类负载（）
- **A** 反抗性恒转矩负载
- **B** 位能性恒转矩负载
- **C** 恒功率负载
- **D** 风机泵类负载
- **答案**：B

### 2. 单选题（1 分）

电力拖动系统稳定运行的充分必要条件是（）
- **A** 仅要求电机特性与负载特性相交
- **B** 交点处T=TL，且交点满足dT/dn<dTL/dn
- **C** 只要电磁转矩大于负载转矩
- **D** 只要转速保持不变即可
- **答案**：B

### 3. 多选题（2 分）

下面属于生产机械负载转矩特性分类的有（）
- **A** 恒转矩负载
- **B** 恒功率负载
- **C** 风机、泵类负载
- **D** 变磁通负载
- **答案**：A、B、C

### 4. 填空题（2 分）

恒转矩负载分为[填空1]恒转矩负载和[填空2]恒转矩负载两类。

### 5. 填空题（2 分）

恒功率负载的特点：负载功率基本不变，负载转矩与转速成[填空1]；风机泵类负载转矩与转速的[填空2]成正比。

### 6. 主观题（10 分）

简述电力拖动系统稳定运行的充要条件。
- **解析/参考答案**：①电动机机械特性与负载转矩特性要有交点，交点处满足静态平衡T=TL；②在该交点处满足微分判据：dT/dn<dTL/dn.
物理含义：受到扰动转速发生偏移后，系统能够自动回到原来的工作点。

### 7. 主观题（10 分）

简述反抗性恒转矩负载与位能性恒转矩负载的区别，并各举一例。
- **解析/参考答案**：(1)反抗性恒转矩负载：负载转矩方向总是与转速方向相反；转速改变方向，负载转矩同步换向。例子：皮带运输机、轧钢机。
(2)位能性恒转矩负载：由重力势能产生，负载转矩大小、方向均固定，不随转速转向改变。例子：起重机提升下放重物、电梯。


# 交流电机理论


## 交流绕组的构成

> leaf=91025972｜3 题

### 1. 多选题（2 分）

下列关于交流绕组基本概念说法正确的有（）
- **A** 电角度：一对磁极对应的磁场变化为 360° 电角度
- **B** 槽距角指相邻两个槽之间的电角度
- **C** 每极每相槽数，代表一个极距内每相绕组所占槽数
- **D** 机械角度永远等于电角度
- **答案**：A、B、C

### 2. 多选题（2 分）

关于三相双层叠绕组，描述正确的是（）
- **A** 合成节距等于 1
- **B** 每相线圈组数等于极数2p
- **C** 最大并联支路数为2p（p为极对数）
- **D** 双层绕组只能采用整距线圈
- **答案**：A、B、C

### 3. 判断题（1 分）

60° 相带绕组，代表一个极距范围内每相绕组占 60° 电角度。
- **答案**：正确
- **解析/参考答案**：60° 相带法是三相交流绕组最常用的分相方法。


## 交流绕组的电动势

> leaf=91050468｜5 题

### 1. 多选题（2 分）

关于交流绕组短距系数kp，下列说法正确的有（）
- **A** 短距系数是短距线圈电动势与整距线圈电动势之比
- **B** 短距系数数值小于等于 1
- **C** 采用短距绕组可以削弱高次谐波电动势
- **D** 整距绕组的短距系数等于 0
- **答案**：A、B、C

### 2. 多选题（2 分）

对于分布绕组与绕组系数，描述正确的是（）
- **A** 分布系数kd来源于多个线圈电动势之间存在槽距角相位差
- **B** 绕组系数为分布系数与短距系数乘积
- **C** 线圈集中布置时，分布系数小于 1
- **D** 绕组系数综合反映短距和分布对电动势的折减作用
- **答案**：A、B、D

### 3. 多选题（2 分）

关于交流绕组高次谐波电动势，下列说法正确的有（）
- **A** 短距绕组可以针对性削弱某次谐波电动势
- **B** 短距、分布会在削弱谐波的同时，基波电动势完全不受损失
- **C** 绕组分布可以削弱谐波电动势
- **D** 谐波绕组系数同时包含该次谐波的短距系数和分布系数
- **答案**：A、C
- **解析/参考答案**：短距与分布在削弱谐波时，基波电动势也会有少量折减

### 4. 判断题（1 分）

交流相绕组基波感应电动势有效值公式[图片 data:image/png;base64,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]。（）
- **答案**：正确

### 5. 判断题（1 分）

同步电机感应电动势频率满足f=pn/60，p为极对数，n转子转速 r/min。
- **答案**：正确
- **解析/参考答案**：转子旋转切割磁场，电动势频率由极对数和转速共同决定。


## 单相绕组的磁动势

> leaf=91050880｜4 题

### 1. 多选题（2 分）

关于单相绕组通入正弦交流电流产生的磁动势，说法正确的有（）
- **A** 单相绕组可以产生旋转磁动势
- **B** 空间上位置固定，幅值随时间交变，属于脉振磁动势
- **C** 脉振磁动势的脉振频率等于绕组电流的频率
- **D** 整距集中单相绕组磁动势原始波形为矩形波
- **答案**：B、C、D
- **解析/参考答案**：单相绕组只能产生脉振磁动势，不能直接产生旋转磁动势

### 2. 判断题（1 分）

单相基波脉振磁动势，空间轴线固定不动，磁动势的大小随时间做正弦交变。（）
- **答案**：正确
- **解析/参考答案**：脉振磁动势是驻波，空间位置不变，幅值随电流时间交变。

### 3. 判断题（1 分）

整距分布绕组，各个线圈的矩形磁动势在空间上互相错开一个槽距角电角度。（）
- **答案**：正确
- **解析/参考答案**：分布绕组各个线圈在定子不同槽位，磁动势空间相差槽距角。

### 4. 判断题（1 分）

短距集中绕组的磁动势仍然是标准对称矩形波，和整距集中绕组波形完全一致。（）
- **答案**：错误
- **解析/参考答案**：线圈短距后，磁动势正负部分宽度不等，不再是标准对称矩形波。


## 三相绕组磁动势、电动势作业

> leaf=89026151｜3 题

### 1. 主观题（10 分）

单相交流绕组的磁动势具有什么性质，试写出计算其振幅的表达式？
- **解析/参考答案**：单相交流绕组的磁动势是空间位置固定、幅值随时间按正弦规律变化的磁动势。其幅值表达式为：[图片 https://rain-oplat.xuetangx.com/ue/2025-10-11/27184826/1760157023610-%E5%9B%BE%E7%89%8711.png] 。

### 2. 主观题（10 分）

圆形旋转磁场产生的条件是什么？如何改变旋转磁场的转向？
- **解析/参考答案**：答：旋转磁场产生的条件是：多相绕组通入多相交流电流，二者相数要相同。。
圆形旋转磁场产生的条件：当在空间对称的两相对称绕组或三相对称绕组中通入两相或三相对称交流电。
可通过改变通入电流的相序改变旋转磁场的转向。

### 3. 主观题（10 分）

某三相异步电动机接于电网工作时，每相感应电动势E=350V，定子绕组每相串联匝数N1=312，基波绕组系数kw1=0.96，试求每极磁通Φm。
- **解析/参考答案**：[图片 https://rain-oplat.xuetangx.com/ue/2025-10-11/27184826/1760157152199-%E5%9B%BE%E7%89%8711.png]


## 三相绕组的电流、磁链、电动势和电压矢量

> leaf=91060998｜9 题

### 1. 单选题（1 分）

三相对称绕组通入对称正序正弦电流时，定子电流空间矢量的运动轨迹为（）
- **A** 椭圆
- **B** 圆形
- **C** 直线
- **D** 静止不动
- **答案**：B
- **解析/参考答案**：对称正序正弦电流，定子电流矢量幅值恒定，以电流角频率恒速正向旋转，轨迹为圆形。

### 2. 单选题（1 分）

动态运行条件下，定子自感电动势矢量包含两项，其中由磁场旋转切割产生的是（）
- **A** 感生电动势
- **B** 变压器电动势
- **C** 旋转（动生）电动势
- **D** 漏磁电动势
- **答案**：C

### 3. 单选题（1 分）

三相两电平电压型逆变器，开关状态111与000对应的电压矢量称为（）
- **A** 有效矢量
- **B** 非零矢量
- **C** 零电压矢量
- **D** 扇区矢量
- **答案**：C
- **解析/参考答案**：111、000输出电压为零，属于零矢量；其余 6 种状态为非零有效开关电压矢量。

### 4. 多选题（2 分）

关于三相对称系统下定子电流空间矢量，描述正确的有（）
- **A** 可以等效代替三相绕组产生的基波合成磁动势效果
- **B** 对称正弦正序电流下矢量幅值恒定
- **C** 电流矢量旋转角速度等于定子电流角频率
- **D** 电流矢量和三相瞬时电流没有数学对应关系
- **答案**：A、B、C
- **解析/参考答案**：定子电流矢量由三相瞬时电流经过空间矢量变换得到，和三相瞬时电流存在严格数学映射

### 5. 多选题（2 分）

关于三相绕组电动势矢量，下列说法正确的有（）
- **A** 动态运行电动势包含感生电动势与动生电动势两部分
- **B** 稳态运行时，定子电流矢量幅值、转速均保持不变
- **C** 稳态下时域的相量和空间矢量物理含义完全等同
- **D** 磁链发生变化才会感应出绕组电动势
- **答案**：A、B、D
- **解析/参考答案**：时域相量描述时间正弦量；空间矢量描述空间分布，二者物理含义不相同

### 6. 多选题（2 分）

两电平三相逆变器电压空间矢量，下面描述正确的是（）
- **A** 一共存在 8 种开关组合，6 个非零矢量、2 个零矢量
- **B** 6 个非零矢量将复平面划分为 6 个扇区
- **C** 期望合成电压矢量，由所在扇区的两个相邻有效矢量加零矢量组合实现
- **D** 零电压矢量可以输出非零幅值的定子电压
- **答案**：A、B、C
- **解析/参考答案**：零矢量输出电压幅值为 0

### 7. 判断题（1 分）

三相绕组的磁链矢量，综合反映三相绕组的全磁链，包含自感磁链与互感磁链贡献。（）
- **答案**：正确
- **解析/参考答案**：绕组全磁链由本相自感磁链加上其余两相带来的互感磁链共同构成，可以写成空间磁链矢量形式。

### 8. 判断题（1 分）

三相绕组施加对称正序正弦电压，定子电压空间矢量幅值随时间做脉振变化。（）
- **答案**：错误
- **解析/参考答案**：对称正序正弦电压，电压矢量幅值恒定，恒速旋转，轨迹为圆形，不是脉振。

### 9. 判断题（1 分）

空间矢量理论中，可以使用一个等效单轴绕组来等效三相绕组基波磁场效应。（）
- **答案**：正确
- **解析/参考答案**：空间矢量方法核心思想，用等效单轴绕组等效三相绕组的基波合成磁动势、磁链效果。


## 坐标变换与矢量变换

> leaf=91061639｜11 题

### 1. 单选题（1 分）

Clarke（3s‑2s）坐标变换的作用是（）
- **A** 将三相静止 ABC 坐标系变换到两相旋转 dq 坐标系
- **B** 将三相静止 ABC 坐标系变换到两相静止 αβ 坐标系
- **C** 将两相静止 αβ 坐标系变换到两相旋转 dq 坐标系
- **D** 将两相旋转 dq 坐标系变换到三相静止 ABC 坐标系
- **答案**：B
- **解析/参考答案**：Clarke 变换：三相静止 ABC → 两相静止 αβ；Park 变换：两相静止 αβ → 两相旋转 dq或三相静止 ABC → 两相旋转 dq。

### 2. 单选题（1 分）

Park 变换所对应的参考坐标系 αβ‑dq，d、q 坐标轴是（
- **A** 静止于定子的两相正交坐标系
- **B** 随转子同步旋转的两相正交坐标系
- **C** 随定子磁动势脉振的坐标系
- **D** 三相静止坐标系
- **答案**：B
- **解析/参考答案**：dq 坐标系与转子（转子磁链）同步旋转，属于旋转正交坐标系。

### 3. 单选题（1 分）

交流电机采用 Park 坐标变换的主要目的是（）
- **A** 增大电机输出功率
- **B** 消除电机绕组漏感
- **C** 将交流量变换为直流量，简化电机数学模型
- **D** 提高电机绝缘性能
- **答案**：C
- **解析/参考答案**：同步旋转 dq 坐标系中，稳态下定子交流电流、磁链变换为直流，实现交流电机模型解耦简化。

### 4. 多选题（2 分）

关于电机的坐标变换，说法正确的有（）
- **A** 功率不变约束下，坐标变换矩阵为正交矩阵
- **B** Clarke 变换实现三相静止向两相静止的映射
- **C** Park 变换是旋转变换，和转子位置角有关
- **D** 坐标变换会改变电机内部实际的电磁物理过程
- **答案**：A、B、C
- **解析/参考答案**：坐标变换仅改变数学描述方式，不会改变电机内部真实电磁物理过程

### 5. 多选题（2 分）

下面关于各坐标系变量特点描述正确的有（）
- **A** ABC 坐标系：变量为三相时变交流量，存在绕组间互感耦合，模型复杂
- **B** αβ 两相静止坐标系：变量仍然是交流量，消除三相之间的耦合
- **C** dq 同步旋转坐标系：稳态时各物理量表现为直流量
- **D** dq 坐标系下一定完全消除所有交叉耦合项
- **答案**：A、B、C
- **解析/参考答案**：凸极电机 d、q 轴磁路不对称，dq 坐标系仍可能存在部分耦合项，不能保证全部耦合消除

### 6. 多选题（2 分）

三相 ABC 坐标系变换到同步旋转 dq 坐标系，下列说法正确的是（）
- **A** 可以先 Clarke 变换到 αβ，再 Park 变换得到 dq
- **B** 可以直接采用 ABC‑dq 变换矩阵一步完成变换
- **C** 变换过程需要实时获取转子的空间位置角度
- **D** 不需要转子角度，仅由三相电流即可完成变换
- **答案**：A、B、C
- **解析/参考答案**：Park 旋转变换依赖转子位置角，缺少转子角度无法完成向旋转 dq 坐标系变换

### 7. 判断题（1 分）

Clarke 变换前后，两相静止 αβ 坐标系的绕组总功率与原三相 ABC 绕组总功率保持不变（功率不变型变换）。（）
- **答案**：正确
- **解析/参考答案**：工程常用恒功率 Clarke 变换，保证变换前后系统总功率相等。

### 8. 判断题（1 分）

Park 逆变换，作用是把 dq 旋转坐标系的直流量，还原回 αβ 静止坐标系的交流量。（）
- **答案**：正确
- **解析/参考答案**：Park 为正变换（αβ→dq）；Park 逆变换（dq→αβ），将直流变量还原为交流。

### 9. 判断题（1 分）

对于隐极同步电机，经过 Park 变换后，d 轴电感与 q 轴电感数值不相等。（）
- **答案**：错误
- **解析/参考答案**：隐极电机气隙均匀，Ld=Lq；凸极电机磁路不对称，才有Ld≠Lq。

### 10. 主观题（10 分）

简述 Clarke 变换与 Park 变换各自的作用，以及从三相 ABC 坐标系变换到 dq 同步旋转坐标系的实现过程。
- **解析/参考答案**：参考答案：
Clarke 变换：实现三相静止 ABC 坐标系 → 两相静止 αβ 坐标系的变换，将三相变量等效为两相正交静止坐标系下的变量，消除三相之间的耦合，变量依旧是交流量。
Park 变换：实现两相静止 αβ 坐标系 → 两相旋转 dq 坐标系的旋转变换，变换需要实时转子位置角。
变换过程：先通过 Clarke 变换，把 ABC 三相变量变换到 αβ 两相静止坐标系；再利用 Park 变换，结合转子空间位置角，将 αβ 交流量变换到与转子同步旋转的 dq 坐标系，稳态时 dq 侧物理量变为直流量。也可以采用 ABC‑dq 直接变换矩阵一步完成该变换。

### 11. 主观题（10 分）

交流电机为什么要做 Park 坐标变换？坐标变换会不会改变电机内部真实电磁物理过程，并说明原因。
- **解析/参考答案**：参考答案：
Park 变换目的：ABC、αβ 坐标系中电机方程是时变交流方程，绕组之间存在复杂耦合；经过 Park 变换到同步旋转 dq 坐标系后，稳态下交流变量转化为直流量，实现模型解耦，大大简化电机数学模型，方便控制系统设计分析。
坐标变换不会改变电机内部真实电磁物理过程。
原因：坐标变换仅仅是数学上的变量映射，只是改变观察、描述物理量的参考坐标系；电机内部磁场、电流、转矩等实际电磁现象保持不变。


## 交流电动机的电磁转矩及其控制

> leaf=91062033｜9 题

### 1. 单选题（1 分）

隐极同步电动机，转子励磁保持恒定，主要依靠哪个电流分量实现电磁转矩的控制（）
- **A** 直轴电流id
- **B** 交轴电流iq
- **C** 励磁电流if
- **D** 零序电流i0
- **答案**：B
- **解析/参考答案**：隐极机只有交轴电流iq和转子励磁磁场相互作用产生电磁转矩，励磁不变时，控制iq即可控制转矩。

### 2. 单选题（1 分）

凸极同步电动机产生磁阻转矩的根本原因是（）
- **A** 转子存在励磁绕组
- **B** 定子通入三相交流电流
- **C** d 轴与 q 轴磁路不对称，Ld≠Lq
- **D** 定转子磁场存在转矩角
- **答案**：C
- **解析/参考答案**：磁阻转矩来源于直轴、交轴电感不相等，气隙磁阻随转子位置变化，不需要转子励磁也可以产生磁阻转矩。

### 3. 单选题（1 分）

交流电动机想要获得恒定的电磁转矩，定、转子基波磁动势需要满足（）
- **A** 幅值变化，转速不等
- **B** 幅值恒定，同速同向旋转，无相对运动
- **C** 幅值恒定，转向相反
- **D** 其中一个磁动势静止不动
- **答案**：B
- **解析/参考答案**：恒定转矩条件：定转子极数相等；定转子基波磁动势幅值恒定，同速同向旋转，二者无相对运动。

### 4. 多选题（2 分）

关于凸极同步电动机的电磁转矩说法正确的有（）
- **A** 励磁转矩，由转子励磁磁场与定子磁场相互作用产生
- **B** 磁阻转矩，由 d、q 轴磁路不对称引起
- **C** 漏磁转矩，仅由定子漏磁产生
- **D** 磁阻转矩的大小和转子励磁无关
- **答案**：A、B、D
- **解析/参考答案**：凸极电机转矩 = 励磁转矩 + 磁阻转矩；磁阻转矩只和电感差、转矩角有关，不依赖转子励磁，不存在漏磁转矩这一分量

### 5. 多选题（2 分）

可以用来求解交流电机电磁转矩的方法有（）
- **A** 由 Bli 电磁力公式求取
- **B** 由定转子磁场相互作用求取
- **C** 由机电能量转换原理求取
- **D** 由电磁功率转换求取
- **答案**：A、B、C、D

### 6. 判断题（1 分）

磁阻转矩的存在，要求电机转子上必须施加励磁。（）
- **答案**：错误
- **解析/参考答案**：磁阻转矩由 d、q 轴磁阻差异产生，不需要转子励磁。

### 7. 判断题（1 分）

交流电机产生恒定电磁转矩，定、转子极数可以不相等。（）
- **答案**：错误
- **解析/参考答案**：产生恒定转矩必要条件之一：定、转子极数必须相等。

### 8. 主观题（10 分）

简述凸极同步电动机电磁转矩由哪两部分组成，并分别说明两部分转矩产生的物理原因。
- **解析/参考答案**：凸极同步电机电磁转矩分为励磁转矩和磁阻转矩两部分。
励磁转矩：转子励磁建立磁场，与定子侧基波磁场相互作用产生；与转子励磁大小、转矩角相关。
磁阻转矩：由于直轴、交轴磁路不对称(Ld≠Lq），转子趋向磁阻最小位置，不需要转子励磁即可产生，仅和电感差值、转矩角有关。

### 9. 主观题（10 分）

交流电动机获得恒定电磁转矩需要满足哪两个核心条件？恒定转矩对电机运行有什么好处？
- **解析/参考答案**：条件：① 定子与转子的基波磁场极数相等；② 定、转子基波磁动势幅值恒定，二者同速同向旋转，不存在相对运动。
好处：电磁转矩无脉动，可以减小电机振动、噪声，降低功率波动，使电机平稳运行。


# 同步电机


## 同步电机的基本结构、励磁方式和额定值

> leaf=91064600｜4 题

### 1. 单选题（1 分）

工业上绝大多数同步电动机采用的结构形式是（）
- **A** 旋转电枢式
- **B** 旋转磁极式
- **C** 旋转换向器式
- **D** 静止磁极式
- **答案**：B
- **解析/参考答案**：旋转磁极式，转子为磁极、定子安放电枢绕组，是同步电机主流结构；旋转电枢式极少使用。

### 2. 多选题（2 分）

关于凸极与隐极同步电动机转子，描述正确的有（）
- **A** 凸极转子具有明显突出的磁极，气隙不均匀
- **B** 隐极转子为圆柱形结构，气隙近似均匀
- **C** 高速同步电机多采用隐极转子
- **D** 低速同步电机多采用隐极转子
- **答案**：A、B、C

### 3. 判断题（1 分）

旋转整流器励磁（无刷励磁）取消了电刷‑滑环结构，提高运行可靠性。（）
- **答案**：正确
- **解析/参考答案**：旋转整流器跟随转子一起旋转，省去电刷滑环，实现无刷励磁。

### 4. 判断题（1 分）

同步电动机的同步转速只由电网电压大小决定。（）
- **答案**：错误
- **解析/参考答案**：同步转速由电网频率和极对数共同决定，与电压大小无关。


## 隐极同步电机的定子电压矢量和相量方程、相矢图和等效电路

> leaf=91067295｜8 题

### 1. 单选题（1 分）

同步电机空载特性E0=f(If))，其中气隙线代表的物理含义是（）
- **A** 考虑铁芯饱和时的磁化曲线
- **B** 不计铁芯饱和、磁路线性时的磁化关系
- **C** 负载工况下电动势与励磁电流关系
- **D** 电枢反应作用下的磁化曲线
- **答案**：B
- **解析/参考答案**：气隙线是空载特性的切线，代表不计铁心饱和，磁路线性条件下，空载电动势与励磁电流成正比。

### 2. 单选题（1 分）

隐极同步电动机同步电抗Xs的正确组成是（）
- **A** 仅等于电枢反应电抗Xm
- **B** Xs=Xρs+Xm（漏电抗 + 电枢反应电抗）
- **C** 仅等于定子漏电抗Xρs
- **D** Xs等于定子电枢电阻
- **答案**：B

### 3. 单选题（1 分）

下面关于隐极同步电动机空间矢量图与时间相量图说法正确的是（）
- **A** 空间矢量图用于稳态电路功率计算
- **B** 时间相量图反映各物理量空间位置关系，用于暂态分析
- **C** 空间矢量图反映磁链、电流在电机内部的空间位置关系
- **D** 二者坐标轴参考轴完全一样，没有任何区别
- **答案**：C
- **解析/参考答案**：空间矢量图描述电机内部磁链、电流的空间位置，适合暂态；时间相量图用于稳态电路、功率因数计算，二者参考轴物理意义不同。

### 4. 多选题（2 分）

关于隐极同步电动机电枢反应，描述正确的有（）
- **A** 交轴电枢反应主要使气隙磁场发生畸变，产生电磁转矩
- **B** 直轴电枢反应可以对主磁场起到增磁或者去磁作用
- **C** 电枢反应是负载时电枢基波磁动势对主极磁动势的影响
- **D** 电机空载运行时电枢电流不为零，存在强烈电枢反应
- **答案**：A、B、C
- **解析/参考答案**：空载运行电枢电流Is=0，不存在电枢反应

### 5. 多选题（2 分）

不计磁饱和，隐极同步电动机稳态时间相量等效电路中包含的参数有（）
- **A** 定子电枢电阻Rs
- **B** 定子漏电抗Xρs
- **C** 电枢反应电抗Xm
- **D** 转子转动惯量J
- **答案**：A、B、C
- **解析/参考答案**：转子转动惯量属于机械运动参数，不在定子稳态相量等效电路内

### 6. 判断题（1 分）

隐极同步电动机空载运行，转子通入直流励磁、电枢绕组开路，电枢电流等于 0。
- **答案**：正确
- **解析/参考答案**：空载定义：拖至同步转速，励磁绕组通直流，电枢开路，电枢电流Is=0。

### 7. 判断题（1 分）

电枢反应电抗Xm表征电枢反应磁场的效应；定子漏电抗Xρs表征电枢漏磁场效应。
- **答案**：正确
- **解析/参考答案**：电枢反应电抗对应电枢反应气隙磁场，漏电抗对应仅交链电枢绕组的漏磁场。

### 8. 判断题（1 分）

时间相量等效电路适合暂态动态过程分析；空间矢量等效电路专门用于稳态功率计算。（）
- **答案**：错误
- **解析/参考答案**：空间矢量等效电路适合暂态动态分析；时间相量等效电路用于稳态电路、功率计算。


## 凸极同步电动机的定子电压矢量和相量方程、相矢图和等效电路

> leaf=91097837｜7 题

### 1. 单选题（1 分）

电励磁凸极同步电动机，直轴同步电抗Xd与交轴同步电抗Xq大小关系正确的是（）
- **A** Xd<Xq
- **B** Xd>Xq
- **C** Xd=Xq
- **D** 无固定大小关系
- **答案**：B
- **解析/参考答案**：凸极电机 d 轴气隙小、磁阻小，所以直轴同步电抗大于交轴同步电抗 Xd>Xq

### 2. 单选题（1 分）

凸极同步电动机电枢电流 Is分解为直轴分量 Id、交轴分量 Iq，其中 Id的空间位置是（）
- **A** 与 q 轴重合
- **B** 与 d 轴重合
- **C** 超前 d 轴 90° 电角度
- **D** 超前 q 轴 90° 电角度
- **答案**：B

### 3. 多选题（2 分）

不计铁心磁饱和，凸极同步电动机定子时间相量电压方程，描述正确的有（）
- **A** [图片 https://rain-oplat.xuetangx.com/ue/2026-09-30/27184826/1790734913283-image.png]
- **B** 直轴电流对应直轴同步电抗Xd
- **C** 交轴电流对应交轴同步电抗Xq
- **D** 可以直接统一使用同一个同步电抗Xs进行全部计算
- **答案**：A、B、C
- **解析/参考答案**：凸极电机Xd≠Xq，d、q 轴要分别使用各自电抗，不能直接用单一同步电抗Xs

### 4. 多选题（2 分）

关于凸极同步电动机时间相量图与空间矢量图，说法正确的有（）
- **A** 时间相量图用于稳态电路计算，参考轴为时间参考轴
- **B** 空间矢量图反映电机内部各物理量空间位置关系，适合动态分析
- **C** 时间相量图里[图片 https://rain-oplat.xuetangx.com/ue/2026-09-30/27184826/1790735053122-image.png] 位于 q 轴正方向
- **D** 二者坐标轴物理含义完全相同，可以不加区分混用
- **答案**：A、B、C
- **解析/参考答案**：时间相量是时间正弦量，空间矢量描述空间分布，物理意义不同，不能直接混用

### 5. 多选题（2 分）

凸极同步电动机直轴同步电抗Xd、交轴同步电抗Xq，下面描述正确的有（）
- **A** Xd包含定子漏电抗与直轴电枢反应电抗
- **B** Xq包含定子漏电抗与交轴电枢反应电抗
- **C** 定子漏电抗是 d、q 轴电抗共有的组成部分
- **D** Xd、Xq数值不受磁饱和的任何影响
- **答案**：A、B、C
- **解析/参考答案**：铁心饱和会使电枢反应电抗下降，Xd、Xq会随饱和程度变化

### 6. 判断题（1 分）

凸极同步电动机因为Xd≠Xq，不能直接套用隐极机单一同步电抗的相量方程。（）
- **答案**：正确
- **解析/参考答案**：隐极Xd=Xq=Xs；凸极 d/q 轴电抗不等，必须把电枢电流分解为Id、Iq分别计算电抗压降。

### 7. 主观题（10 分）

凸极同步电动机为什么要将电枢电流分解为直轴分量Id和交轴分量Iq？写出不计磁饱和、考虑定子电阻的凸极同步电动机稳态时间相量电压方程（电动机惯例）。
- **解析/参考答案**：参考答案：
凸极电机 d 轴、q 轴气隙不同，磁路不对称，直轴同步电抗Xd和交轴同步电抗Xq不相等，不能像隐极电机那样使用同一个同步电抗，因此要把电枢电流分解为沿 d 轴的Id和沿 q 轴的Iq，分别计算直轴、交轴的电抗压降。
相量方程[图片 https://rain-oplat.xuetangx.com/ue/2026-09-30/27184826/1790735347129-image.png]


## 同步电动机的电磁功率和功率方程、电磁转矩和转矩方程

> leaf=91093741｜8 题

### 1. 单选题（1 分）

凸极同步电动机的电磁功率，除基本电磁功率外还有附加电磁功率（磁阻功率），产生附加电磁功率的根源是（）
- **A** 转子励磁电流不为零
- **B** 直轴、交轴电感不相等 Ld[图片 data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAEYAAAArCAYAAADFRP4AAAAB4klEQVR4AeyXr0tEQRDHnwqCGrQIarCYTQaTYDCYLP74C0wWg2gxG9Rk8T8wqQgmo00MIiIIVoMKFgWbiH4mDJzLzpMLu28P5vh+b9iZub03H/aO97orf0UJOJgolqpyMA7GIGCk/cQ4GIOAkfYT42AMAkbaT4yDMQgYaT8xHQamj+udwQO4EZV6YiagcY53cRfOrlLBLEGiHx/hH5xdJYIZhMI8vsUPFW9NqEQwk4CYwmf4Azei3GCmmVJ+JnXepEf+V3qIsT7Zg1Ja5QazxjjH/3iBukDZIcZ6ZQ9KaZUbzDrjjNV4lZpoizerT/agnFa5wbwzzovhN/Jz+BWfYqtP9qCcVrnB1E0zTnEWX+In3Khygxli2lHDi+RH8BUexlaf7EE5rXKDOWCcZ8N75EV1PfJZqUtfUucGc8g0yxFvk/vG8hgQq7fmZA9a0yo3mGvGOYm4l5zc+u8TY/XWnOxBW1rlBhObRh8Bbije4yJUAhh9BLiASGOPAHz3H5UAZoUr+sTycyGUoRLAbIBC7l8eicWoDTDJrvmLne+wREIZKgFMGSSCq3AwARBdOhglEUQHEwDRpYNREkF0MAEQXToYJRFEBxMA0aWDURJBdDABEF06GCURRAcTANGlg1ESQfwFAAD//+xTNmQAAAAGSURBVAMArgxaV6eXjbUAAAAASUVORK5CYII=]Lq
- **C** 定子存在电枢电阻
- **D** 功角δ大于 90°
- **答案**：B
- **解析/参考答案**：附加电磁功率（磁阻功率）来源于 d、q 轴磁路不对称，(Ld≠Lq)，不需要转子励磁也可以存在。

### 2. 单选题（1 分）

隐极同步电动机接电网稳态运行，不计定子电阻，静态稳定的极限功角为（）
- **A** δ=0°
- **B** δ=45°
- **C** δ=90°
- **D** δ=180°
- **答案**：C
- **解析/参考答案**：隐极同步电动机δ=90°达到最大电磁功率，是静态稳定临界点；δ＞90°将失步。

### 3. 单选题（1 分）

同步电动机功率传递关系中，从定子输入电功率扣除定子铜耗之后得到（）
- **A** 轴上输出机械功率
- **B** 电磁功率
- **C** 空载损耗功率
- **D** 机械损耗功率
- **答案**：B
- **解析/参考答案**：输入电功率减去定子铜耗，转化为电磁功率，再通过气隙传到转子侧。

### 4. 多选题（2 分）

关于凸极同步电动机电磁功率，描述正确的有（）
- **A** 基本电磁功率与励磁电动势E0有关
- **B** 附加电磁功率（磁阻功率）与励磁电动势E0无关
- **C** 附加电磁功率是关于2δ的函数（δ为功率角）
- **D** 凸极机不存在附加电磁功率
- **答案**：A、B、C

### 5. 多选题（2 分）

同步电动机运行时，下列属于电机内部损耗的有（）
- **A** 定子绕组铜耗
- **B** 定子铁心铁耗
- **C** 转子机械摩擦、风阻损耗
- **D** 电网侧输电线路损耗
- **答案**：A、B、C

### 6. 多选题（2 分）

下面关于同步电动机稳定运行和过载能力说法正确的有（）
- **A** 过载系数是最大电磁转矩与额定电磁转矩之比
- **B** 工程一般要求过载系数取 2~3
- **C** 若负载扰动后电磁转矩变化能够抵消负载扰动，则系统可以稳定
- **D** 功角越大，运行稳定性一定越好
- **答案**：A、B、C

### 7. 判断题（1 分）

同步电动机励磁不变，降低电网端电压，电机的最大电磁输出功率会随之降低。（）
- **答案**：正确
- **解析/参考答案**：最大电磁功率与端电压成正比，电压下降，极限输出能力下降，严重时会失步。

### 8. 判断题（1 分）

同步电动机稳态运行时，电磁转矩等于输出转矩加上空载转矩。（）
- **答案**：正确
- **解析/参考答案**：稳态转矩平衡方程：Te=T2+T0；T2为输出转矩，T0为空载转矩。


## 同步电动机的运行特性

> leaf=91101967｜11 题

### 1. 单选题（1 分）

同步电动机 V 形曲线，在同一电磁功率条件下，电枢电流最小的工作点称为（）
- **A** 过励点
- **B** 欠励点
- **C** 正常励磁点
- **D** 稳定极限点
- **答案**：C
- **解析/参考答案**：正常励磁时cosφ=1，无功分量为零，定子电枢电流达到该功率下最小值，对应 V 形曲线谷底。

### 2. 单选题（1 分）

同步电动机带恒定有功负载，增大励磁电流使之处于过励状态，此时电机对电网呈现（）
- **A** 感性，吸收感性无功
- **B** 容性，向电网输出感性无功
- **C** 纯电阻性，无无功交换
- **D** 纯电感性，只消耗有功
- **答案**：B
- **解析/参考答案**：过励运行，励磁电动势E0大，电枢电流超前端电压，电机向电网输出感性无功，用来改善电网功率因数。

### 3. 单选题（1 分）

同步电动机 V 形曲线欠励一侧存在虚线的稳定极限边界，励磁过低会发生（）
- **A** 定子绕组短路
- **B** 电机失步，失去同步运行
- **C** 转子直接烧毁
- **D** 转速无限升高
- **答案**：B
- **解析/参考答案**：欠励，励磁电动势下降，功角增大，越过稳定极限后同步电动机发生失步。

### 4. 多选题（2 分）

同步电动机的工作特性，在额定电压、额定励磁条件下，包含哪些关系曲线（）
- **A** 电磁转矩Te=f(P2)
- **B** 励磁电流If=f(P2)
- **C** 电枢电流Is=f(P2)
- **D** 效率η=f(P2)
- **答案**：A、C、D
- **解析/参考答案**：工作特性条件是励磁电流保持额定不变，励磁电流不随输出功率变化

### 5. 多选题（2 分）

关于同步电动机 V 形曲线，描述正确的有（）
- **A** 过励区域，电枢电流滞后端电压，吸收感性无功
- **B** 关于同步电动机 V 形曲线，描述正确的有（）
- **C** 输出有功功率越大，V 形曲线整体位置向上移动
- **D** 欠励区域，电枢电流滞后端电压，电机吸收感性无功
- **答案**：B、C

### 6. 多选题（2 分）

同步电动机有功负载保持不变，只调节励磁电流，下面说法正确的有（）
- **A** 改变励磁，主要改变电机和电网之间无功功率的交换
- **B** 改变励磁，不会改变电机输出的有功功率
- **C** 欠励运行，励磁过小容易触及静态稳定极限
- **D** 增大励磁，会直接增大电机输出机械有功功率
- **答案**：A、B、C
- **解析/参考答案**：有功大小由原动机 / 负载决定，单纯调节励磁不能改变输出有功功率

### 7. 判断题（1 分）

同步电动机正常励磁工况，功率因数cosφ=1，电机只从电网吸收有功功率。（）
- **答案**：正确
- **解析/参考答案**：正常励磁，无功分量为零，仅和电网进行有功功率交换。

### 8. 判断题（1 分）

同步电动机 V 形曲线，电磁功率等于零（空载）时，V 形曲线的谷底对应的电枢电流等于零。（）
- **答案**：错误
- **解析/参考答案**：空载时仍然需要电流建立磁场补偿空载损耗，谷底电枢电流不为 0。

### 9. 判断题（1 分）

工程上同步电动机常运行在过励状态，目的是改善电网的功率因数。（）
- **答案**：正确
- **解析/参考答案**：过励输出容性无功，可以补偿电网中大量感性负载，提高电网功率因数。

### 10. 主观题（10 分）

什么是同步电动机的 V 形曲线？说明正常励磁、过励、欠励三种工况下功率因数、无功交换的特点。
- **解析/参考答案**：参考答案：
V 形曲线定义：定子电压保持额定不变，电磁功率为恒定值时，电枢电流\(I_s\)随励磁电流\(I_f\)变化的关系曲线，因形状类似字母 V，称为 V 形曲线。
三种工况：
正常励磁：cosφ=1，电枢电流最小；电机只吸收有功，和电网之间无无功功率交换。
过励：励磁电流大于正常励磁；电枢电流超前端电压，电机向电网输出感性无功。
欠励：励磁电流小于正常励磁；电枢电流滞后端电压，电机从电网吸收感性无功；励磁过低容易失步。

### 11. 主观题（10 分）

同步电动机有功负载恒定，为什么调节励磁电流不能改变输出有功功率？调节励磁的主要作用是什么？
- **解析/参考答案**：同步电动机的有功功率大小由负载以及原动机输入决定；当机械负载不变时，电磁功率、输出机械功率固定。调节励磁只改变电动势大小，不会改变功角对应的有功输出，因此不能改变输出有功功率。
调节励磁的主要作用：改变同步电动机与电网之间无功功率的交换，调节功率因数；过励可以向电网发出容性无功，补偿感性负载，改善电网功率因数；同时励磁不能过低，要避开欠励侧的稳定极限，保证同步电动机不失步稳定运行。


## 永磁同步电动机

> leaf=91102707｜6 题

### 1. 单选题（1 分）

面装式永磁同步电动机，磁路特点等效于（）
- **A** 凸极电励磁同步电动机
- **B** 隐极电励磁同步电动机
- **C** 异步电动机
- **D** 磁阻电动机
- **答案**：B
- **解析/参考答案**：面装式永磁体外贴转子表面，d、q 轴磁路对称，等效隐极同步电机。

### 2. 单选题（1 分）

插入式、内装式永磁同步电动机，不计饱和，直轴、交轴电枢反应电抗关系为（）
- **A** Lmd>Lmq
- **B** Lmd<Lmq
- **C** Lmd=Lmq
- **D** 无确定关系
- **答案**：B
- **解析/参考答案**：永磁体磁导率近似等于空气，d 轴磁路穿过永磁体磁阻大，故Lmd<Lmq

### 3. 单选题（1 分）

永磁同步电动机相比于电励磁同步电动机最主要缺点是（）
- **A** 结构复杂、维护量大
- **B** 效率低
- **C** 可靠性差
- **D** 励磁磁场不可调节
- **答案**：D
- **解析/参考答案**：永磁体提供励磁，无法像电励磁电机那样调节励磁电流改变主磁场。

### 4. 判断题（1 分）

面装式永磁同步电动机，d 轴与 q 轴磁路对称，直轴、交轴电枢反应电抗相等。（）
- **答案**：正确
- **解析/参考答案**：永磁体贴于转子表面，气隙均匀，等效隐极电机，Lmd=Lmq。

### 5. 判断题（1 分）

永磁同步电机分析假设中，永磁材料内部磁导率近似等于空气磁导率。（）
- **答案**：正确
- **解析/参考答案**：硬磁永磁材料磁导率接近空气，d 轴磁阻显著增大。

### 6. 多选题（2 分）

下面属于永磁同步电动机优点的有（）
- **A** 取消电刷滑环，结构简单可靠
- **B** 运行效率较高
- **C** 不需要转子励磁电源
- **D** 励磁磁场可以随意调节
- **答案**：A、B、C


# 感应电机


## 感应电动机的结构和工作原理

> leaf=91843138｜10 题

### 1. 单选题（1 分）

关于转差率s，三相感应电动机正常电动运行时取值范围为（）
- **A** s<0
- **B** 0<s<1
- **C** s=1
- **D** s>1
- **答案**：B

### 2. 单选题（1 分）

相笼型感应电动机，电机磁路中磁阻最大的部分是（）
- **A** 气隙
- **B** 定子铁芯
- **C** 转子铁芯
- **D** 定子齿部
- **答案**：A

### 3. 单选题（1 分）

下面关于笼型转子和绕线转子说法正确的是（）
- **A** 笼型转子绕组可以外接电阻实现调速
- **B** 绕线转子通过集电环、电刷与外部电路相连
- **C** 铸铝型笼型转子需要焊接铜导条与端环
- **D** 笼型转子结构复杂，维护成本高
- **答案**：B

### 4. 多选题（2 分）

三相感应电动机定子部分主要包含哪些构件（）
- **A** 定子铁芯
- **B** 定子绕组
- **C** 机座
- **D** 集电环
- **答案**：A、B、C

### 5. 多选题（2 分）

三相感应电动机负载运行时，下面描述正确的有（）
- **A** 存在转差，转子绕组才会感应出电动势与电流
- **B** 转子磁动势与气隙旋转磁场相对静止
- **C** 转子磁动势转速等于转子机械转速
- **D** 定子电流包含励磁分量与负载分量
- **答案**：A、B、D

### 6. 判断题（1 分）

感应电动机理想空载运行时，转差率s≈0，转子几乎没有感应电流。
- **答案**：正确

### 7. 判断题（1 分）

绕线式感应电动机转子运行时，转子磁动势相对于转子本体的转速等于同步转速。
- **答案**：错误
- **解析/参考答案**：转子磁动势相对转子转速为s*ns，不是同步转速

### 8. 判断题（1 分）

感应电机机电能量转换发生在转子侧，转子电流作用于气隙磁场产生电磁转矩。
- **答案**：正确

### 9. 主观题（10 分）

请写出转差率s定义公式，并说明正常电动运行工况下转差率的物理意义。
- **解析/参考答案**：定义公式：s=(ns-nr)/ns，ns：气隙旋转磁场同步转速；nr：转子实际转速。
物理意义：转差率表征转子转速滞后旋转磁场转速的相对程度；正是存在转差，磁场切割转子绕组，转子产生感应电动势、电流，进而产生电磁转矩驱动电机旋转。

### 10. 主观题（10 分）

简述感应电机负载运行时：为什么转子磁动势和气隙旋转磁场能够保持相对静止。
- **解析/参考答案**：参考答案：
①气隙磁场相对于定子以同步转速ns旋转； 
②转子本体机械转速为nr；气隙磁场相对于转子的相对转速为 ns-nr=s *ns； 
③转子感应电流频率fr=sfs，转子磁动势相对于转子本体转速为s*ns；
 ④转子本体本身以nr转动；转子磁动势相对定子转速：nr+ s*ns = nr+(ns-nr)=ns；
 因此转子磁动势与气隙磁场都以同步转速ns相对定子旋转，二者保持相对静止。


## 三相感应电动机的电压方程和等效电路

> leaf=91844621｜8 题

### 1. 单选题（1 分）

感应电机频率归算的物理本质，是用静止转子代替旋转转子，转子回路新增等效附加电阻为
- **A** Rr'
- **B** （1-s)Rr'/s
- **C** Rr'/s
- **D** sRr'
- **答案**：B

### 2. 单选题（1 分）

绕组归算过程中，进行电动势、电流、阻抗归算的核心约束条件是
- **A** 保持转子磁动势不变
- **B** 保持转子绕组电压不变
- **C** 保持转子实际电流不变
- **D** 保持转子实际频率不变
- **答案**：A

### 3. 多选题（2 分）

关于感应电机归算，下面说法正确的有
- **A** 频率归算：把旋转转子等效为静止转子，转子侧频率变为定子频率
- **B** 绕组归算：将转子等效为与定子相数、有效匝数相同的绕组
- **C** 归算之后，电机内部实际物理过程发生改变
- **D** 带上标 ' 的参数代表转子向定子侧的归算值
- **答案**：A、B、D

### 4. 多选题（2 分）

在 T形等效电路中，转子支路总电阻包含哪两部分
- **A** 转子折算电阻Rr'
- **B** 励磁电阻Rm
- **C** 模拟总机械功率的等效电阻(1-s)Rr'/s
- **D** 定子电阻Rs
- **答案**：A、C

### 5. 判断题（1 分）

绕组归算改变转子实际的电压、电流、阻抗，但不改变电机内部磁动势与功率平衡关系。
- **答案**：正确

### 6. 判断题（1 分）

T‑形等效电路中，励磁电抗Xm主要用来反映定子绕组的漏磁通效应。
- **答案**：错误
- **解析/参考答案**：励磁电抗Xm对应主磁通；漏磁通由定、转子漏抗Xσs、Xσr'反映。

### 7. 主观题（10 分）

简述感应电动机为什么要做频率归算与绕组归算，两项归算分别实现什么目的？
- **解析/参考答案**：参考答案：
①感应电机运行时，定子侧频率为电源频率fs；旋转转子侧感应频率为fr=sfs，定、转子频率不相等；同时定、转子绕组相数、匝数不同，无法直接列写统一电路方程，所以需要做频率归算和绕组归算。
 ②频率归算：把旋转转子等效为静止转子，转子侧等效频率等于定子频率fs，实现定转子频率统一。
 ③绕组归算：把转子等效成与定子相数、有效匝数一致的虚拟绕组，归算前后保证转子磁动势不变；实现定、转子绕组参数统一，最终得到统一的 T形等效电路，方便电路分析计算。

### 8. 主观题（10 分）

某同学使用 T形等效电路仿真笼型感应电机驱动轮式 AGV，当 AGV 负载变大，转差s上升。请分析转子支路等效电阻Rr'/s如何变化，从等效电路角度解释负载增大后定子电流上升的原因。
- **解析/参考答案**：参考答案：
负载增大，电动机转速降低，s增大，Rr'/s减小，转子支路阻抗减小，和励磁支路并联之后再串定子阻抗，电动机总等效阻抗下降，定子侧输入电流增大，从电源吸取更大电功率，输出更大电磁转矩带动负载。


## 三相感应电动机的功率方程和转矩方程

> leaf=91847179｜9 题

### 1. 单选题（1 分）

三相感应电动机中，转子铜耗和电磁功率的关系为
- **A** pCu2=(1-s)Pem
- **B** pCu2=sPem
- **C** pCu2=Pem/s
- **D** pCu2=(1-s)PΩ
- **答案**：B

### 2. 多选题（2 分）

三相感应电动机输入电功率P1，会消耗或转化为下面哪些部分
- **A** 定子铜耗 pCu1
- **B** 铁耗pFe
- **C** 电磁功率Pem
- **D** 机械损耗pm
- **答案**：A、B、C

### 3. 多选题（2 分）

属于转子侧的功率 、 损耗的有
- **A** 转子铜耗 pCu2
- **B** 总机械功率PΩ
- **C** 机械损耗pm
- **D** 定子铁耗pFe
- **答案**：A、B、C

### 4. 多选题（2 分）

关于转差功率（转子铜耗）说法正确的是
- **A** 转差率s越大，相同电磁功率下转子铜耗越大
- **B** 堵转时s=1，全部电磁功率变为转子铜耗
- **C** 理想空载s≈0，转子铜耗近似等于 0
- **D** 转差功率可以对外机械输出
- **答案**：A、B、C

### 5. 判断题（1 分）

感应电动机电磁功率减去转子铜耗，得到总机械功率。
- **答案**：正确

### 6. 判断题（1 分）

轴上输出的额定功率PN等于总机械功率减去机械损耗与杂散损耗。
- **答案**：正确

### 7. 主观题（10 分）

什么是转差功率？堵转工况下转差功率物理表现是什么？
- **解析/参考答案**：参考答案：
转子铜耗 pCu2=sPem，又称为转差功率，大小和转差率成正比。
 堵转时s=1，pCu2=Pem，可见，气隙传递过来的电磁功率全部变成转子铜损耗，以热量形式耗散，没有机械功率输出。

### 8. 主观题（10 分）

写出感应电机从输入电功率P1到轴输出功率PN完整的功率传递关系式，并说明电磁功率Pem的物理含义。
- **解析/参考答案**：参考答案：
功率传递关系：
P1 = pCu1+pFe+Pem；Pem= pCu2+PΩ； PΩ=PN+ pm+pΔ
物理含义：电磁功率Pem是通过气隙磁场，由定子传递到转子的全部电功率，一部分变为转子铜耗，另一部分转换为总机械功率。

### 9. 主观题（10 分）

一台感应电机驱动重载 AGV，爬坡时负载增大，转差率s变大。从功率角度分析，转子铜耗会如何变化，会带来什么工程影响？
- **解析/参考答案**：参考答案：
负载转矩增大，稳态时电磁转矩必须增大以平衡负载；电磁功率 Pem=Tem*Ωs，Ωs 为常数，电磁功率上升。同时负载增大使转子转速下降，转差率s增大，转子铜耗增加，转子发热严重；
如果负载过大，会逼近最大转矩，一旦超过最大转矩，s会急剧增大，电机失速堵转。


## 三相感应电动机的转矩-转差率特性

> leaf=91915625｜10 题

### 1. 单选题（1 分）

三相感应电动机的最大电磁转矩Tm 与定子端电压 Us 的关系是
- **A** [图片 data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAIUAAAAtCAYAAACAlai/AAAFCElEQVR4AeyaV6gdVRSGj71XBAt2BdEXxe6DInZRFBEfbCg2EAVBUR8E9dWOoqCCkpCQEJJAQgKpJCQhkAZpBJKQ3htppBeS7wsn4fTk5p6Zs/eZfVn/WXuvtWbuLv/sNnNmKf2lFqhpgUSKmgZJ2VIpkSKxoK4FEinqmiQZEikSB+paIJGirkmSIZEicaCuBRIp6pokO0Msd06kiKWncixnIkWOjR3Lv0qkiKWncixnXqS4gzr9Bf7tAd4nNkY5n0J/CazrPehWot84472uVWxuvrxIcTE1ehd82AM8RmyMcjaFfgFY1xvQrUS/ccZ7XavY3Hx5kWIeNboVXFcBn5J15JV3+Kn0mf4MW5IOtEBepDhI3TaC9RXYRPoQULbxU+kzvR1bkg60QF6kyLRqp3HzS7nmCzAHrALjwVvgItBItOs3zvilBP0EtKO6S4pIiifoQjv1Z/TtwLn8SXQ/4HT2IvoMoKjNa9dvnPFX4DwAdoOuk6KRQhL0pxf3Ajv4ErTrl3PRr4AdYAT4HJwFPgHDgXb9xhl/JbZvQFdK0UjxKr14DfgITABHgOKaZxiJB8EU8CNwZPgdPRVo128c2e6WopHiLrpzNZgLGskGjG8Dp5fXy9q8drLFkKKRohi92staFo0UjhAeGD3SpN2uxz4E3AYGArX5m0kXRopGiqH07BLwD3gOuJhElTxidsu5gMy9wIMzp403SJuXTPqNw3TK4tb3lINDCWxJilAK2cZyrORedjSqNIofD8/2o92NuLB0mylZfE9zGPsg4BZ2M1q/cXtI6/sT7ZYVVSVuU9eWLY485WRD5U5Gh/FeZ7rjiJEUl9Nq34JbgB02E+0hlDsLO8nF5EhsC8Gn4BxQKbPIOC18gJ4O1oAB4DVwIxgHju9KSJYm8XMneAkY52nrfNJbwIWgVrx2Rdn4ANpzDVSdWNaHy1bjva6cPaYcxazTNHIufCXqyUhGaO8lRlJcQLUd2vug3Tqqt5K2w35DDwZuN2ej/wCN3rbuxP4fsFMkyJukXTs4EpCsE7einl8YZ7zvbb4nqtnTPRGfnfw8+m7QSLzPsziMM55klUjSvlisz9doz0i+Q58HMpUYSWGD2ECLSLhg9AmSJD7B92F7FPwK3gNjwVOg2dOKKxPx6Z7MnR1J/kbXLlR94v/Hfi0wzniSVSKhPDizLhLWt6nC6a4qsN2ZWElhO/jk+gSb9sTRIXgZGUcNVMmn3pdwV5Hp6QKRS3olu7j6K+BLvfvRy4HTnN9OqD0rkbz6jTOekCrxzfLLWBydaqdAzNlJzKTIrlXac+cZ3OYhMBooksMnXW3etYt+48zXwqnP6UIiSfofCMhlN9NJUjjc30RFXXD51JPsOllMjZwGXAc5hbizUZt/Bp9+VENxFPwFz2XAHZMnrE4jfrCEKTvpJCmyq1V4d95HkdwOjylr8yQrpHlScvjexfc1jjJ+2tg8ug2eRIo2NGIGt3A0cHf0NPd2ayokhLumzN/DJFLQ6gGKh2Oes7j78IBN+HHvx5TVgy5UdhIjKY6vRSrXIa7eH6eZ/NYTdULMa9d/whhBwp2TX3b5vcfVlFf4DYensGSzlRhJkW2LhHV3Rwy/ZRWmcyldIkUuzRzXP0mkiKu/ciltIkUuzRzXP+l+UsTVH0GUNpEiiG4IqxCJFGH1RxClSaQIohvCKkQiRVj9EURpEimC6IawCpFIEVZ/BFGaowAAAP//3drgewAAAAZJREFUAwC0l9pbW0C5PwAAAABJRU5ErkJggg==]
- **B** [图片 data:image/png;base64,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]
- **C** Tm与Us无关
- **D** [图片 data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAIAAAABDCAYAAABUQg3RAAAFjklEQVR4Aeybaah1UxjHt3meZ5mHRJGhhCLhA5ESkikyJqL4opR8oEwR8cFURIZQRBFSEhFlSlHIlDlThsx+v9u76tzznrvfe+85e613n/Xcnv9+1rTP2utZ/732Ws9ad8Um/qq2QBCg6u5vmiBAEKByC1Te/BgBggCVW6Dy5scIEASo3AKVNj81O0aAZIlKdRCg0o5PzQ4CJEtUqoMAlXZ8anYQIFmiUh0EqLTjU7ODAMkSleogQGUdP9zcIMCwRSqLBwHyd/hKVHkAuAZsB4pKECCv+Xenui/BS+ACsBEoKkGAvOZ/j+okweHoH0BxCQLk7YK/qO5r8B34FxSXIEDxLij7AEGAsvYvXnsQoHgX5HmAuWoJAsxlme7T16aKDUBRCQKUM/9qVL0GKCq5CLALrbwV3L4AnEnZkI4tkIsADnen05azF4CDKDtNsgKN0fGzBXpjYNxPgPH1iReRXAR4m9btALYcwJ6EvwDKaVwG8wxfRNo0yVo05lFgm59GO/zfgzZ+E7qI5CJAcoDoBk34hhb/DRS9Yik96R/NmCL8QlsOBr75w/AFICu/5CJA/pa117gu2ZeAN8Gn4DlwCvAtRS0lpptvOct/SInrgOmo/kqNBDiE7rIDr0fvBFYGh4J7gcPxUWjfUFSjNm66+ZazvN/uPynwK1iuZVkPVxsB7PD7MMrvwM5cB+18Y1X0MeAn8AS4GLhtez76cWC6+Zaz/IakXQYGRaJ0gcE6Jh6ujQDHYsHNwTngefAfUJyjPEZgX/AiuBb4xjs5c+vWdPMtR9ZI8dPQBUZWNqnE2giwG4b7DLwFRslXJJ4K/EScuEQbN51oq7jS6QKtlY6bWRsBxrXX1N1fGwF887emF/cHo2QrEh8BO4IHgNp48aNbPEsnUhsBdMR8gCVvA57KcaJHsFmdi8u8d9F7A51QDv0nETYuccy3HEnTI7UR4BO6zk5FNU9x0RH1B9pVgZM+l3YSw32Lf0h/CLhs/BZtvuV+I2zeLWiXiaj+Sm0EsKde5+LQfhb6VfA5uB8cD7YBz4K0OiDYvMBlV3A0sJyeyncIe6xrTfRyKfN9qD4SwI2Ty2ng9sC38zW0Hj2XeL6RzvSfJM0DmJ68XYXwsPxMwl1gPyAZTkb7rfcNJ7iUuPzTP2A5y7uPcQWl5nIEOWdwCWk5is0S864mRY0qK30kgJsofp/vxnSu19XfE/btvBH9MHCN/wb6ZlBiW9ldP0cYJ5w8wiwxz8+QelZGiUgfCaCd9Mi9T8DZvN9rCeHQvA9pB4IbwBngGXAY0H2LChm2QF8JYDsckh2aDeuq/ZjAR8DRANU4nHsE2733qZu928BJoCQBfGO3pRF+t+1MgiG5LVCSALnbGvWNsEAQYIRRakoKAkxZby+0OUGAhVpsfuWdfHrMzbMDw3dsSoLnEPRCEiwrfSRAmjwOThzTebvhs3XGPYdnfk5Le57RPQcPnQw6opzwHsmDmOfZAYIzsgdXzyHovDqBsOVQ3UsfCdC9VcavQcLdyc8cB/Ra6vRZj/Cl4FzwIHCEQDWeK/R00XlE9gKvgEFXNNHuJAjQnW3dTr6Qn/fwqfsGjgpXEteFrIeS4Iy4GWW+ZfVZuGE1k5HjEgTozsppx9Dv/WZU41E0HVJXEU4OLIKNcwE7X5f2HSRIjmyeyyAAFu9YJIL/A+HEcLDjU7V+7z2X8DIJurR3Rm8CskgQIIuZWyuxsz157KFTdyQ9fOL5g9abJpUZBJiUJRf/O44OR3C7J45cIThR9LNA0vxlsSWDAIu13OTvc+UgJv/LLb8YBGgxTg1ZQYAaermljUGAFuPUkBUEqKGXW9oYBGgxTg1ZQYAaermljUGAFuP0IWvcZwwCjGvBnt8fBOh5B477+EGAcS3Y8/v/BwAA//8LP5gFAAAABklEQVQDAAMy+ocet+rKAAAAAElFTkSuQmCC]
- **答案**：B

### 2. 单选题（1 分）

对于绕线式感应电动机，增大转子回路电阻时，临界转差率 sm 和最大转矩 Tm 的变化是
- **A** sm 增大、Tm 增大
- **B** sm 不变、Tm 增大
- **C** sm 增大、Tm 不变
- **D** sm 减小、Tm 减小
- **答案**：C

### 3. 单选题（1 分）

三相感应电动机稳态运行的稳定工作区位于 Te‑s 曲线的
- **A** s>sm区域
- **B** 0 < s < sm区域
- **C** s=1区域
- **D** s<0区域
- **答案**：B

### 4. 多选题（2 分）

关于感应电动机最大电磁转矩（过载能力），下列说法正确的有
- **A** 最大转矩决定电机的过载能力
- **B** 最大转矩与转子电阻大小无关
- **C** 最大转矩与定子端电压平方成正比
- **D** 最大转矩对应的转差率就是临界转差率sm
- **答案**：A、B、C、D

### 5. 多选题（2 分）

降低定子电源电压 Us 时，人为机械特性发生的变化有
- **A** 最大转矩Tm 随Us^2 下降
- **B** 起动转矩Tst 随Us^2 下降
- **C** 临界转差率sm 基本不变
- **D** 同步转速 ns 不变
- **答案**：A、B、C、D

### 6. 多选题（2 分）

绕线式感应电动机转子串入对称电阻时，正确的有
- **A** 最大转矩Tm 保持不变
- **B** 临界转差率sm 增大
- **C** 同步转速ns 不变
- **D** 起动转矩随串入电阻增大而一直单调增大
- **答案**：A、B、C

### 7. 判断题（1 分）

感应电动机的最大电磁转矩与转子电阻无关，但临界转差率随转子电阻增大而增大。
- **答案**：正确

### 8. 判断题（1 分）

起动转矩是指感应电动机接通电源、s=1（n=0）时的电磁转矩。
- **答案**：正确

### 9. 主观题（10 分）

在 Te‑s（或 T=f(n)）机械特性曲线上，标出四个特征点并说明各自对应状态。
- **解析/参考答案**：参考答案：
答：
①理想空载点：s=0，n=ns，T=0，转子感应电动势、电流均为 0，定子电流为励磁电流 Im0；
 ②额定运行点：n=nN，T=TN，P2=PN； 
③临界点：s=sm，T=Tm（最大转矩），对应电机过载极限；
 ④起动点：s=1，n=0，T=Tst，电流为起动电流Ist。

### 10. 主观题（10 分）

某重载自动导引车（AGV）采用三相笼型感应电机驱动，行驶途中电池电压跌落，电机定子端电压下降。结合T‑s机械特性分析：
1）电机最大转矩、临界转差率、同步转速分别如何变化？
 2）若此时 AGV 恰好遇到爬坡大负载，会发生什么现象？
- **解析/参考答案**：参考答案：
1）最大转矩Tm与电压平方成正比，电压跌落则Tm显著下降；临界转差率sm、同步转速ns和定子电压无关，保持不变。
 2）如果爬坡负载转矩大于降低之后的最大转矩，电机超出稳定工作区，转差率s急剧增大，电机失速堵转，AGV 爬坡失败，同时转子铜耗大幅上升，电机严重发热。


## 三相感应电动机的工作特性

> leaf=91922497｜9 题

### 1. 单选题（1 分）

感应电动机空载运行时，定子电流主要是
- **A** 负载电流
- **B** 励磁电流
- **C** 有功电流
- **D** 转子折算电流
- **答案**：B

### 2. 单选题（1 分）

感应电动机效率特性，随输出功率P2增大的变化规律是
- **A** 持续单调上升
- **B** 持续单调下降
- **C** 先升高，达到最大值后略有下降
- **D** 先下降后上升
- **答案**：C

### 3. 多选题（2 分）

关于感应电动机功率因数特性描述正确的是
- **A** 空载时功率因数很低
- **B** 随输出功率增大，功率因数逐渐上升
- **C** 空载时定子主要是无功励磁电流
- **D** 输出功率越大，功率因数一定越高
- **答案**：A、B、C

### 4. 多选题（2 分）

输出功率P2增大（负载加重），正常工作区间内会发生的现象
- **A** 转子转速略微下降
- **B** 定子电流增大
- **C** 电磁转矩增大
- **D** 同步转速下降
- **答案**：A、B、C

### 5. 判断题（1 分）

感应电动机的工作特性，是电源电压、频率任意变化条件下，各物理量和输出功率P2的关系。
- **答案**：错误
- **解析/参考答案**：必须在额定电压、额定频率条件下。

### 6. 判断题（1 分）

感应电动机空载时输出功率P2≈0，定子电流几乎全部用来提供励磁。
- **答案**：正确

### 7. 主观题（10 分）

为什么三相感应电动机空载运行时功率因数很低？
- **解析/参考答案**：空载时输出功率P2≈0，转子电流近似为 0；定子电流几乎全部为无功励磁电流，用来建立气隙主磁场；有功分量很小，无功占主导，因此功率因数很低。带上负载后定子有功分量增大，功率因数上升。

### 8. 主观题（10 分）

简述感应电动机效率随输出功率变化的规律，并解释为什么电机不宜长期轻载运行。
- **解析/参考答案**：输出功率由 0 逐步增大，效率先快速上升，在 0.7~1 倍额定负载附近达到最大值；负载继续增大，效率略有下降。
长期轻载运行：输出有功小，但铁耗、励磁无功损耗依然存在，效率、功率因数都很低，电能利用差，不经济。

### 9. 主观题（10 分）

某工厂自动导引车（AGV）采用笼型感应电机驱动，大部分时间处于轻载行驶状态。结合工作特性分析，长期轻载会带来哪些不利工程影响？
- **解析/参考答案**：参考答案：
①轻载时功率因数很低，电网无功占比大；
②电机效率低下，电能浪费；
③虽然负载小，但励磁损耗持续存在，运行经济性差；
工程选型时要避免电机功率选的过大，长期 “大马拉小车”。


## 三相感应电动机的运动方程

> leaf=91929631｜16 题

### 1. 单选题（2 分）

三相感应电动机ABC 三相轴系运动方程的主要缺点是
- **A** 物理概念完全不直观
- **B** 方程为变系数微分方程，仿真与控制中很少直接使用
- **C** 无法写出电压方程
- **D** 不能描述电机动态过程
- **答案**：B

### 2. 单选题（2 分）

定子静止 DQ 轴系，D 轴的空间位置规定为
- **A** 跟随转子磁场同步旋转
- **B** 与定子 A 相绕组轴线重合
- **C** 与转子 M 轴重合
- **D** 与转子 T 轴重合
- **答案**：B

### 3. 单选题（2 分）

转子磁场定向 MT 轴系的约束条件是
- **A** 转子 M 轴磁链等于 0
- **B** 转子 T 轴磁链ψrt=0
- **C** 定子 T 轴磁链等于 0
- **D** 转差速度等于 0
- **答案**：B

### 4. 单选题（2 分）

转子磁场定向成功之后，定子电流可以实现解耦，这两个分量是
- **A** 励磁电流iM、转矩电流iT
- **B** 有功电流、无功电流
- **C** 定子电流、转子电流
- **D** 磁化电流、漏电流
- **答案**：A

### 5. 多选题（3 分）

关于三相感应电动机不同轴系特点描述正确的有
- **A** ABC 轴系：物理直观，方程系数随转子位置变化
- **B** DQ 静止轴系：由 3‑2 坐标变换得到，励磁转矩未解耦
- **C** MT 任意旋转轴系：坐标轴旋转角速度ωk可以自由设定
- **D** 转子磁场定向 MT 轴系：实现励磁分量、转矩分量完全解耦
- **答案**：A、B、C、D

### 6. 多选题（3 分）

转子磁场定向之后，下面说法正确的是
- **A** M 轴对准转子磁链矢量ψr方向
- **B** 转子 T 轴磁链ψrt=0
- **C** 定子励磁分量iM主要用来控制转子磁场幅值
- **D** 定子转矩分量iT主要用来产生电磁转矩
- **答案**：A、B、C、D

### 7. 多选题（3 分）

转子磁场定向矢量控制相比感应电机固有开环特性带来哪些改变
- **A** 实现励磁与转矩解耦控制
- **B** 将原本非线性 T‑s 特性改造为近似线性转矩特性
- **C** 可以独立调节磁场强弱与输出转矩
- **D** 消除电机本体固有的最大转矩物理上限
- **答案**：A、B、C

### 8. 多选题（3 分）

在 MT 任意旋转轴系中，电压方程里面会出现旋转电动势项，关于旋转电动势说法正确的有
- **A** 由 MT 坐标轴本身旋转带来
- **B** 坐标轴旋转角速度越大，旋转电动势项影响越大
- **C** 静止 DQ 轴系不存在旋转电动势项
- **D** 旋转电动势仅存在于定子绕组
- **答案**：A、B、C
- **解析/参考答案**：定转子都可能出现旋转电动势项。

### 9. 多选题（3 分）

转子磁场定向之后，异步电机等效表现类似他励直流电机，体现在
- **A** 励磁和转矩可以独立控制
- **B** M 轴等效直流励磁绕组，T 轴等效直流电枢绕组
- **C** 转子短路绕组等效为伪静止换向器绕组
- **D** 转子实际变成有刷直流电机物理结构
- **答案**：A、B、C
- **解析/参考答案**：物理本体仍然是异步电机，只是数学等效。

### 10. 判断题（1 分）

转子磁场定向的核心约束条件是转子 M 轴磁链等于零。
- **答案**：错误
- **解析/参考答案**：约束条件是转子 T 轴磁链ψrt=0，M 轴承载全部转子磁链。

### 11. 判断题（1 分）

转子磁场定向实现解耦后，定子励磁电流iM用来调节转子磁场的幅值。
- **答案**：正确

### 12. 主观题（15 分）

简述 ABC 轴系、定子 DQ 静止轴系、转子磁场定向 MT 轴系各自的主要优缺点。
- **解析/参考答案**：参考答案：
答：
①ABC 轴系：优点是物理直观，直接对应三相实际绕组；缺点是转子位置变化导致方程系数周期性变化，为变系数微分方程，不利于控制器设计。
 ②DQ 静止轴系：优点是通过 3‑2 变换消去三相，简化模型，适合仿真；缺点是励磁与转矩未解耦，不能直接实现独立控制。
③转子磁场定向 MT 轴系：优点实现励磁分量iM、转矩分量iT解耦，异步电机数学模型等效于他励直流电机，便于矢量控制器设计；缺点是需要准确磁场定向，对参数辨识有一定要求。

### 13. 主观题（15 分）

为什么异步电机转子本身是短路绕组，却可以只依靠定子侧就实现励磁与转矩的独立控制？
- **解析/参考答案**：参考答案：转子绕组短路，无法直接对转子施加控制电压；通过转子磁场定向坐标变换，把转子磁链全部放在 M 轴；通过调节定子侧 M 轴电流\(i_M\)控制转子磁场，调节定子 T 轴电流\(i_T\)控制电磁转矩；虽然转子物理不可控，但通过定子电流矢量的 M、T 分量间接完成励磁与转矩解耦控制。

### 14. 主观题（15 分）

机器人驱动采用感应电机转子磁场定向矢量控制。如果电机参数存在误差，导致没有严格满足ψrt=0约束，会带来什么后果？
- **解析/参考答案**：参考答案：
答：磁场定向失准，励磁分量与转矩分量发生耦合；调节转矩电流时会附带改变转子磁场；输出转矩和给定不再线性对应，转矩控制精度下降，动态响应变差，严重时系统振荡。

### 15. 主观题（15 分）

对比：未做矢量控制的开环变频 VVVF 驱动，和转子磁场定向 FOC 驱动，应用在重载 AGV 上，负载突然阶跃增大时，二者转速表现有什么差异，从 MT 轴系解耦角度简单解释。
- **解析/参考答案**：参考答案：
VVVF 开环：沿用电机固有 T‑s 非线性特性，负载增大转速明显跌落；
 FOC 磁场定向：解耦得到硬等效机械特性，负载扰动下转速降落很小；本质 FOC 实时调节iT转矩电流，快速补偿负载转矩变化。

### 16. 主观题（15 分）

对比感应电机固有 T‑s 机械特性和转子磁场定向矢量控制下等效机械特性，两者最核心区别是什么？
- **解析/参考答案**：参考答案：
答：固有 T‑s 特性：转矩‑转差为强非线性，存在最大转矩、不稳定工作区； 
转子磁场定向控制：磁场恒定下转矩与转差速度近似呈线性关系，得到硬度很高的等效机械特性； 
矢量控制通过坐标变换和解耦改造等效特性，但不能改变电机本体物理最大转矩上限。
