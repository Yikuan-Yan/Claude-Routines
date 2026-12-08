# 为什么湿了的头发会粘在一起？

## Layer 0：现场

浴室镜子前。刚关掉花洒，头发湿成一缕一缕。你试着用手指把一束分开，它们粘在一起；几秒钟后又重新合拢。再过半小时，头发干了，每根又彼此独立，散开如旧。

这是一个看上去毫无悬念的日常现象，但它至少有两件事不寻常。第一，"粘"和水的粘度无关——把湿头发浸到水里，发束反而散开；浸到油里，更散。粘性大小不是判据。第二，"粘"和水的总量也无关——一杯水浇下去，头发并没有多结成一团；倒掉一半，结团反而更紧。

那么什么是关键变量？头发集体行为里到底有一个什么物理量在 ON/OFF 之间切换？

## Layer 1：物理图像

入门版已经把答案的轮廓画出来了：液体在两根纤维之间形成 meniscus（弯月面），弯曲的界面带来 Laplace 压差，压差把两根纤维往一起吸。这一层把这个图像往下推一步：把"两根纤维"扩到"$N$ 根纤维"，看看从单根毛细桥到宏观发束之间隔着什么尺度。

[[FIG:fig1_geometry.png|图 1：两根平行圆柱（半径 $R$）之间的液桥。(a) 端面剖面：弯月面主曲率半径 $r_m \approx d/(2\cos\theta)$，液桥内压强 $\Delta P < 0$ 把两根纤维拉到一起。(b) 沿轴向看：液桥不会均匀铺满整条纤维，而是因 Plateau–Rayleigh 不稳定性断裂为一串 pendular pearls，间距 $\lambda \gtrsim 2\pi r_m$。]]

数一下场中互相竞争的能量与力。**界面能** $\gamma$（单位 N/m，水是 $72\times 10^{-3}$ N/m）想最小化液气界面，把水抱成 meniscus；**接触角** $\theta$（由 Young 方程决定）决定 meniscus 朝哪个方向弯；**纤维弯曲弹性** $B = EI$（$E$ 是杨氏模量，$I$ 是截面二阶矩，对圆柱 $I = \pi r^4/4$）抵抗形变。

另外**两个**机制不在静态平衡力里但塑造了实际现象，**必须从一开始就放在显微镜下**：**接触角 pinning**（cuticle 鳞片造成 advancing 与 receding 接触角差 $\Delta\theta\sim 30^\circ$，给 $\cos\theta$ 一个 $\sim 2\times$ 的内禀模糊）与**蒸发动力学**（湿头发 $\sim 30$ 分钟后干透，束 capillary unbinding 急停散开）。两者都被本文的 quasi-static + 理想 Young 接触角假设吸收到 $O(1)$ 系数里——主标度律 $N^*$ 不变，但绝对数字会随实验条件波动。

还有三个量在事件中"沉默地"参与：**重力**（对单个 meniscus 几乎无效，因为长度尺度小于毛细长度 $\ell_c = \sqrt{\gamma/\rho g} \approx 2.7$ mm）、**粘性** $\mu$（决定动力学时间尺度，对静态平衡力的大小没有贡献）、**热涨落** $k_B T$（液桥能量 $\gamma R d \sim 10^{-9}$ J 远大于 $k_B T \sim 4\times 10^{-21}$ J，所以热噪声完全可以忽略）。所以一旦时间足够长让头发达到力平衡，问题就只剩 $\gamma$、$\theta$、$B$、$r$、$w$（纤维间距）、$L$（纤维长度）这六个参数。

按 $\Pi$ 定理，从中能搭出两个无量纲组合：第一个是 $\cos\theta$ 自己就无量纲；第二个最有用的长度——所谓**弹性毛细长度（elasto-capillary length）**——必须由弹性和界面能凑出。对单根纤维，唯一量纲正确的搭配是

$$
L_{BC} = \sqrt{\frac{E r^3}{\gamma}} \quad\Big(\text{量纲: } \sqrt{\frac{\text{Pa}\cdot\text{m}^3}{\text{N/m}}}=\sqrt{\text{m}^2}=\text{m}\Big), \tag{1}
$$

也可以写作 $L_{BC} = \sqrt{B/(\gamma r)}$（用 $B = EI \sim E r^4$）。它是"界面能把弯曲弹性击败"的特征长度。意思是：长度比 $L_{BC}$ 长的纤维段，界面能足以让纤维显著变形；短于 $L_{BC}$ 的段，弹性占上风，几何被保住。这条线把"散乱的根"和"互相粘合的束"分开。

代水/人发的数：$E = 3.9$ GPa（实测值 $2$–$5$ GPa，取中位）、$r = 35\,\mu$m（典型发丝直径 $70\,\mu$m）、$\gamma = 0.072$ N/m，得

$$
L_{BC} = \sqrt{\frac{3.9\times 10^{9}\,\text{Pa} \cdot (3.5\times 10^{-5}\,\text{m})^3}{0.072\,\text{N/m}}} \approx 4.8\times 10^{-2}\,\text{m} = 4.8\,\text{cm}. \tag{2}
$$

意味着：一根 $5$ cm 长的湿发已经处在"被界面拉弯"的尺度上；一头 $20$ cm 长的湿发（$L/L_{BC} \approx 4$），界面能足以把几十到上百根头发统一拉成束。Layer 4 会把这条估算变成精确预测。

最后留一个尚未解释的事实：单根液桥能维持多长？把一段液体涂在两根纤维之间形成一条柱状液柱，**Plateau–Rayleigh 不稳定性**告诉我们任何长于周长（$\sim 2\pi r_m$）的圆柱液柱都会断成一串液珠。这意味着"长条液膜"在物理上无法存在——它会自发碎成图 1(b) 那样的 pendular pearls，每颗珠子就是一个独立的液桥。所以发束里实际的粘合力是"很多个小液桥"的累计，不是一整条液膜。这一点 Layer 3 会精确给出。

## Layer 2：建模

把整个系统的总自由能写出来，所有的物理就藏在变分里。考虑两组自由度：液体界面的形状（场）和 $N$ 根纤维的中心线坐标（曲线）。总自由能

$$
\mathcal{F} = \underbrace{\gamma\,A_{LV}}_{\text{液-气界面能}} + \underbrace{(\gamma_{SL}-\gamma_{SV})\,A_{SL}}_{\text{固-液 vs 固-气}} + \underbrace{\sum_{i=1}^{N}\frac{B}{2}\int \kappa_i^2\, ds}_{\text{纤维弯曲能}}, \tag{3}
$$

约束有两个：液体体积 $V$ 守恒（拉格朗日乘子 $\Delta P$），和纤维不可拉伸（沿弧长 $ds$ 不变）。我们关心的所有结论——Young-Laplace 方程、Young 接触角、Bico-Roman-Boudaoud 发束尺寸——都来自把 $\mathcal{F}$ 关于不同变量取变分。这一节不做计算，只列模型与假设：

**假设清单**（每条都会在 Layer 3 用上）：
1. **静态平衡**。粘性时间尺度 $\tau_\nu \sim \mu L/\gamma \sim 10^{-3} \cdot 10^{-3}/10^{-1} \sim 10^{-5}$ s 远短于观察时间秒级，所以求平衡而非动力学。粘度不进静态力。
2. **重力可忽略**。Bond 数 $\mathrm{Bo} = \rho g R^2/\gamma \sim 10^3 \cdot 10 \cdot (3.5\times 10^{-5})^2/0.07 \sim 1.7\times 10^{-4}$，重力对 meniscus 形状的修正 $\sim 10^{-4}$ 量级。
3. **纤维近似刚性圆柱**（在液桥的局部尺度上）。整体弯曲（在长度 $L$ 上）保留，但 meniscus 几何相对于 $R$ 不被纤维形变影响——meniscus 尺度 $r_m \sim \mu$m，弯曲尺度 $\sim L_{BC} \sim$ cm，分离 $10^4$ 倍。
4. **细间隙极限** $d \ll R$。允许把 meniscus 简化为单曲率（沿轴向 meniscus 几乎平直），把 $\Delta P$ 表达为 $\gamma/r_m$ 而不是 $\gamma(1/r_m + 1/r_\text{ax})$。
5. **均匀接触角**。沿接触线 $\theta$ 不变，pinning 效应（cuticle 鳞片造成）忽略。Layer 6 会回到 pinning 的修正。
6. **理想化的 array geometry**。$N$ 根纤维初始等间距 $w$ 平行排列，对称弯成一束。Bico-Roman-Boudaoud 的"半束模型"。
7. **inviscid energy balance**。在 N 根纤维形成束的过程中，能量耗散通过粘性，但最终态能量比较与耗散无关。
8. **小挠度极限**。每根纤维的偏离 $\delta \ll L$，所以 Euler-Bernoulli 梁理论（线性化弯曲）适用。挠度 $Nw/2$，要求 $N w \ll L$——对人发 $N \sim 100$，$w \sim 0.5$ mm，$Nw \sim 5$ cm，$L \sim 20$ cm，恰好 $Nw/L \sim 0.25$，挠度可以认为小但已经接近线性极限。
9. **接触角无 pinning**。实际头发 cuticle 鳞片厚度 $\sim 0.5\,\mu$m，meniscus 沿表面滑动时会被钉在鳞片台阶上，给接触角 hysteresis $\Delta\theta\sim 30^\circ$（advancing 比 receding 大）。本文取静态平衡 $\theta$，等价于忽略 pinning，会给 $\cos\theta$ 因子带来 $\sim 2\times$ 的内禀模糊度。Layer 6 回到 pinning 的修正。
10. **准静态、忽略干燥**。Layer 3 的能量平衡假设液体存量足够维持 meniscus 几何。实际上湿头发干燥时间 $\sim$ 半小时，结块尺寸 $N$ 随蒸发缓慢变化，最终在临界水量下 capillary unbinding 急停（Layer 3.8 详述）。本文 $N^*$ 是"刚出浴瞬间"的最大值，不是干燥全过程的稳态。

这套假设的物理后果是：**我们不需要解 Navier-Stokes**，整个推导是热力学/几何的。求解流程：

- 第 1 步：对界面形状 $h(x,y)$ 取变分 → Young-Laplace 方程（曲率与压力的代数关系）
- 第 2 步：对接触线位置取变分 → Young 方程（接触角的代数关系）
- 第 3 步：把两个代数关系代入"两圆柱+液桥"几何 → 单液桥的力 $F(d, \theta, R, L_b)$
- 第 4 步：用 Plateau-Rayleigh 给出 $L_b$ 的上限（pendular 化）
- 第 5 步：把 $N$ 根纤维写成弹性体+界面能的总自由能 → Bico 标度 $L_d^4 \sim N^3 w^2 L_{BC}^2$
- 第 6 步：边界条件 $L_d \le L$ 给出最大簇尺寸 $N^* \sim (L^2/(w L_{BC}))^{2/3}$

[[FIG:fig4_flowchart.png|图 4：推导链概览。三个独立的物理输入（Young-Laplace 方程、Young 接触角方程、Euler-Bernoulli 弯曲弹性）汇入两圆柱液桥几何与单桥力公式；Plateau-Rayleigh 不稳定性限制单桥长度；弹性毛细长度 $L_{BC}$ 把弹性引入能量平衡；最终得到簇尺寸标度 $N^* \sim (L^2/(w L_{BC}))^{2/3}$。]]

## Layer 3：推导

### 3.1 Young-Laplace 方程：从界面能变分到曲率-压力对应

考虑一团液体的界面 $\Sigma$，外法向单位向量 $\hat{\boldsymbol n}$。在固定体积 $V$ 约束下，平衡形状由 $\gamma A - \Delta P\, V$ 取极小决定，其中 $\Delta P$ 是体积约束的拉格朗日乘子，物理意义就是液气压差。给界面一个小位移 $\delta n(\boldsymbol{r})$（沿外法向），需要计算面积的一阶变化。

考虑曲面上的一小块面元 $dA$，沿外法向移动距离 $\delta n$。它扫过的体积是 $\delta n\, dA$（这正好就是 $\delta V$ 的局部贡献）。新面元相对原面元的面积变化由曲率决定：在主曲率方向 $\hat{\boldsymbol{e}}_i$ 上，曲面"看上去像"半径 $R_i$ 的球面，向外移 $\delta n$ 后线元长度从 $ds_i$ 变为 $ds_i(1 + \delta n/R_i)$。两个方向的乘积给出

$$
dA' = ds_1(1 + \delta n/R_1)\cdot ds_2(1+\delta n/R_2) = dA\,\big(1 + \delta n\,(1/R_1+1/R_2) + O(\delta n^2)\big).
$$

总面积变化是

$$
\delta A = \oint_\Sigma 2H\,\delta n\, dA, \quad 2H \equiv \frac{1}{R_1}+\frac{1}{R_2}. \tag{4}
$$

其中 $H$ 是平均曲率（约定：中心在液体内的方向为正）。体积变化 $\delta V = \oint \delta n\, dA$。能量驻定 $\delta(\gamma A - \Delta P V) = 0$ 对任意 $\delta n$ 成立：

$$
\oint_\Sigma (2\gamma H - \Delta P)\,\delta n\, dA = 0 \quad\forall\,\delta n,
$$

被积函数必恒等于零，得到

$$
\boxed{\;\Delta P = 2\gamma H = \gamma\Big(\frac{1}{R_1}+\frac{1}{R_2}\Big).\;} \tag{5}
$$

这就是 Young-Laplace 方程，但**它的物理是变分定理而不是 ad hoc 的"曲面压差"**。曲率符号约定：$R_i > 0$ 当中心在液体内（凸界面，例如水滴），$R_i < 0$ 当中心在液体外（凹界面，例如毛细管里上升的水）。对于湿发的 meniscus，典型 case 是 $\theta < 90^\circ$：液体填进两根纤维的缝里，meniscus 从液体一侧看是凹的（中心在气相），所以 $R_m < 0$，**$\Delta P < 0$**——液桥内的压强低于外部大气压。

**极限检验**。球形水滴 $R_1 = R_2 = R$ 给 $\Delta P = 2\gamma/R$，与 Laplace 1805 的原始结果一致。无限大平液面 $R_1 = R_2 = \infty$ 给 $\Delta P = 0$。圆柱液桥 $R_1 = a, R_2 = \infty$ 给 $\Delta P = \gamma/a$。三个极限都正确。

### 3.2 Young 方程：接触线处的水平力平衡

接触线是固-液-气三相交点，从能量看，移动接触线 $\delta x$（沿固体表面方向）会同时改变三个界面的面积：

- 固-液界面 $A_{SL}$ 扩大 $\delta x \cdot \ell$（$\ell$ 是接触线长度），多出能量 $\gamma_{SL}\delta x\,\ell$；
- 固-气界面 $A_{SV}$ 缩小 $\delta x \cdot \ell$，节省能量 $\gamma_{SV}\delta x\,\ell$；
- 液-气界面 $A_{LV}$ 沿接触角 $\theta$ 方向斜着伸出，投影到固体平面上的改变是 $\delta x \cos\theta\cdot\ell$（如果液体往外铺开，$A_{LV}$ 在固体平面上的投影区域减小这么多）。能量变化 $-\gamma\cos\theta\delta x\,\ell$。

总自由能驻定 $\delta\mathcal{F}/\delta x = 0$：

$$
\gamma_{SL} - \gamma_{SV} - \gamma\cos\theta = 0,
$$

即

$$
\boxed{\;\gamma_{SV} = \gamma_{SL} + \gamma\cos\theta\;} \tag{6}
$$

——Young 方程。$\theta$ 是**杨氏接触角**（Young's contact angle）。

对头发：cuticle（毛鳞片）最外层覆盖一层共价键固定的 18-甲基二十酸（18-MEA），是疏脂/疏水的单分子层。对干净健康头发，$\theta_\text{healthy} \approx 100^\circ$–$110^\circ$（疏水）。但日常使用——洗涤、热风、染烫、阳光——会逐步剥蚀 18-MEA 层，让底下的 keratin 蛋白质暴露。keratin 含大量极性残基（-OH, -NH₂, -COOH），是亲水的，$\theta_\text{damaged} \approx 30^\circ$–$60^\circ$。两个数值相差 $\sim 70^\circ$，对应 $\cos\theta$ 相差 $0.86$ vs $-0.17$，差不多 $5\times$。这就是后面定量结论里**受损头发结块更明显**的物理来源——受损头发把更多的 $\cos\theta$ 投入到 Laplace 压差中。

### 3.3 两圆柱液桥的几何：弯月面主曲率

把方程 (5)、(6) 代入"两根平行圆柱、间隙 $d$、半径 $R$、液体填进缝隙"这个几何（图 1a）。

在端面剖面里，meniscus 是一条平面曲线，记其曲率半径为 $r_m$（meridional radius，凹则数学上 $r_m < 0$，但本节用 $r_m > 0$ 标识其绝对值，符号通过 $\Delta P$ 的负号体现）。在轴向（图 1b），meniscus 沿纤维方向若变化缓慢，则轴向曲率 $1/r_\text{ax}$ 远小于 $1/r_m$。Young-Laplace 简化为单曲率（这是假设 4 的细间隙极限的直接后果）

$$
\Delta P \approx -\frac{\gamma}{r_m}\quad(\text{液体内压强低于气压})。 \tag{7}
$$

求 $r_m$ 需要 meniscus 几何。Meniscus 圆弧的端点分别贴在两根纤维的表面，接触线处与纤维表面成接触角 $\theta$（这是 Young 方程 (6) 隐含的几何条件——能量平衡的接触角）。

在 $d \ll R$ 极限下，meniscus 局部于纤维间窄缝里。把纤维表面在接触点附近线性化为平面（曲率半径 $R$ 远大于 meniscus 半径 $r_m \sim d/2$，平面近似很好）。问题简化为：在两块成 $180^\circ$ 平面（间隙 $d$）之间的二维 meniscus 形状。

接触角条件给出：meniscus 圆弧在两端与"等效平面"成 $\theta$ 角。两端关于中心线对称。设圆弧圆心位于中心线上偏外侧距离 $c$，圆弧半径 $r_m$，弧两端到中心线的垂直距离 $d/2$。三角形几何：

$$
\cos\theta = \frac{d/2}{r_m} \quad\Rightarrow\quad \boxed{\;r_m = \frac{d}{2\cos\theta}\;} \quad (d\ll R)。 \tag{8}
$$

代入 (7)：

$$
\Delta P \approx -\frac{2\gamma \cos\theta}{d}. \tag{9}
$$

对 $d = 10\,\mu$m, $\theta = 30^\circ$, $\gamma = 0.072$ N/m：$|\Delta P| \approx 1.25\times 10^4$ Pa $\approx 0.12$ atm。

**Checkpoint 1**：极限 $\theta \to 90^\circ$ 时 $r_m \to \infty$，$\Delta P \to 0$。意思是中性润湿纤维不产生 Laplace 压差，液桥不吸引——这与"接触角主导"的物理直觉一致。**Checkpoint 2**：极限 $\theta \to 0$（完全润湿）给最大压差 $\Delta P = -2\gamma/d$，与平行板的 Jurin's law 同形——这也与简化几何（平行板是 $d \ll R$ 的去掉 $R$ 后剩下的极限）一致。**Checkpoint 3**：$d \to 0$ 给 $|\Delta P| \to \infty$，被分子尺度（液体不再连续）的截断救场。Israelachvili 测的 SFA（Surface Forces Apparatus）数据显示，$d$ 小到 $\sim 1$ nm 时 Laplace 压差已经达到 $10^7$ Pa $= 100$ atm 量级，但液桥仍稳定。

### 3.4 单液桥的粘合力：压力贡献 + 表面张力直接拉力

在两根纤维之间，长度为 $L_b$ 的 pendular ring 对每根纤维施加两种力。

**贡献 A（压力）**：液桥内 $\Delta P < 0$ 作用在液-固接触面上。这块面是接触线包围的二维区域。在 $d\ll R$ 极限下，从端面看，接触线在每根纤维上张开角度 $2\phi$。几何：接触点到纤维中心的连线与纤维-纤维连线夹角 $\phi$ 满足 $R\sin\phi = $ (接触点到纤维-纤维中线的水平距离)。从 (8) 知 meniscus 端点到中线水平距离 $\approx \sqrt{r_m^2 - (d/2)^2} = r_m \sin\theta'$，其中 $\theta'$ 是 meniscus 圆心张开半角。但对小 $d/R$ 极限取最 leading order：水平距离 $\approx \sqrt{Rd}$（用 $R\sin\phi \approx R\phi$ 和接触点到中心 $\sim \sqrt{Rd}$），所以 $\sin\phi \approx \sqrt{d/R}$。

投影到吸引方向上（垂直于纤维连线），单位轴向长度的力为

$$
\frac{dF_A}{dL_b} = |\Delta P| \cdot 2R\sin\phi \approx \frac{2\gamma\cos\theta}{d}\cdot 2R\sqrt{\frac{d}{R}} = 4\gamma\cos\theta\sqrt{\frac{R}{d}}. \tag{10}
$$

**贡献 B（接触线张力）**：表面张力 $\gamma$ 沿接触线施加单位长度上 $\gamma$ 的力，方向沿液-气界面切线。在端面看，切线方向相对纤维表面成 $\theta$ 角（即接触角），有竖直分量 $\sin\theta$（朝向另一纤维）。两条接触线（左右各一）：

$$
\frac{dF_B}{dL_b} = 2\gamma\sin\theta. \tag{11}
$$

总单位轴向长度的吸引力

$$
\boxed{\;\frac{dF}{dL_b} \approx 4\gamma\cos\theta\sqrt{\frac{R}{d}} + 2\gamma\sin\theta.\;} \tag{12}
$$

对 $\theta < 60^\circ$（亲水/受损发主导情形），贡献 A 远大于 B：$\cos\theta\sqrt{R/d}\gg \sin\theta$（$d/R \sim 0.3$ 给 $\sqrt{R/d}\approx 1.8$，所以 A/B $\approx 2\cos\theta\sqrt{R/d}/\sin\theta \approx 6$）。$\theta\to 90^\circ$ 时 A 消失，只剩 B，但 B 也很小（$\sin 90^\circ = 1$ 给 $2\gamma$ 的力，量级 $10^{-1}$ N/m，乘以 mm 长度只有 $\sim 0.1$ mN）。

[[FIG:fig2_pressure_force.png|图 2：(a) 液桥内 Laplace 压差 $|\Delta P| = 2\gamma\cos\theta/d$ vs 无量纲间隙 $d/R$，水（$\gamma=72$ mN/m），四个接触角。$\theta < 60^\circ$ 时压差与 $\theta$ 几乎线性，$\theta\to 90^\circ$ 时压差消失。(b) 单液桥的吸引力 $F = (dF/dL_b)\cdot L_b$，取 $L_b = 1$ mm 作为 pendular ring 的轴向尺度。典型湿发工作点 $d/R\sim 0.3$ 给出 $F$ 几百 $\mu$N 的量级。]]

代入典型数：$R = 35\,\mu$m, $d = 10\,\mu$m, $\theta = 30^\circ$, $L_b = 1$ mm。
$$
F \approx (4\times 0.072 \times 0.866 \times \sqrt{3.5} + 2\times 0.072 \times 0.5)\times 10^{-3}
$$
$$
\approx (0.467 + 0.072)\times 10^{-3} \approx 5.4\times 10^{-4}\,\text{N} \approx 540\,\mu\text{N}.
$$

即单个 1 mm 长的液桥施加 $\sim 5\times 10^{-4}$ N 的力——比典型纸张克重在 1 mm × 1 mm 上的重量（$\sim 8\times 10^{-7}$ N）大三个量级。但 1 mm 长的液桥可能维持不了，原因是下一节的 Plateau-Rayleigh。

### 3.5 Plateau-Rayleigh 不稳定性：单液桥的最大轴向长度

把"两根纤维之间的液桥"想像成一段轴向均匀的圆柱液柱，半径 $a$（用 $a \approx r_m$ 作为有效横截面尺寸）。Plateau 在 1873 年定性指出、Rayleigh 在 1879 年定量分析：任何波长 $\lambda > 2\pi a$ 的扰动都使液柱总界面能降低，因此自发增长。这是 fluid dynamics 教科书的标准结果，但物理图像值得展开一秒。

考虑半径周期性扰动 $a(z) = a_0(1 + \epsilon \cos kz)$。表面积单位轴向长度

$$
\frac{dA}{dz} = 2\pi a\sqrt{1 + (\partial_z a)^2} \approx 2\pi a_0(1 + \epsilon\cos kz)\big(1 + \tfrac{1}{2}\epsilon^2 a_0^2 k^2\sin^2 kz\big).
$$

体积守恒约束 $\int (a^2/2)dz = \text{const}$ 给出对二阶修正 $a_0\to a_0(1 - \epsilon^2/4)$。代入面积，做周期平均，得每单位轴向长度的面积变化

$$
\langle dA/dz\rangle - 2\pi a_0 = \pi a_0\epsilon^2\big(a_0^2 k^2 - 1\big)/2 + O(\epsilon^4).
$$

面积增加（不稳定）当且仅当 $a_0 k > 1$，即 $\lambda < 2\pi a_0$；面积减小（不稳定，自发增长）当 $a_0 k < 1$，即 $\boxed{\;\lambda > 2\pi a_0\;}$。这就是 Plateau-Rayleigh 临界波长。

最不稳定波长（增长率最大的 $k$）来自完整线性稳定性分析（Rayleigh 1879），结果是 $k a_0 \approx 0.697$，即 $\lambda^* \approx 9.02 a_0$。

应用到我们的问题：$a_0 \approx r_m \approx d/(2\cos\theta)$。对 $d = 10\,\mu$m, $\theta = 30^\circ$，$r_m \approx 5.8\,\mu$m，最不稳定波长 $\lambda^* \approx 9\times 5.8 \approx 52\,\mu$m。

**单液桥的轴向长度被界面失稳卡在 $L_b \sim \lambda^* \sim 50\,\mu$m**，不是毫米。一段 1 mm 长的湿发段会自发碎成 $\sim 20$ 个独立的小液桥。

修正单桥力估算：$L_b = 50\,\mu$m, $R = 35\,\mu$m, $d = 10\,\mu$m, $\theta = 30^\circ$:
$$
F \approx 5.4\times 10^{-4}\times \frac{50}{1000}\,\text{N} \approx 27\,\mu\text{N}.
$$

这是单 pendular ring 的力。两根头发 1 mm 长的接触段上有 $\sim 20$ 个这样的液桥，每个独立但共同存在；总力是 $N_\text{bridge} \times F_\text{per bridge} \approx 20\times 27\,\mu$N $\approx 5\times 10^{-4}$ N——回到了用 $L_b = 1$ mm 直接估的同一个数。也就是说，**单桥力 $\times$ 桥数 = 每 mm 接触长度的总力**这件事在 Plateau-Rayleigh 限制下仍然成立，因为 pendular ring 的数密度与 $1/L_b$ 一致。

**Checkpoint 4**：单位接触长度的总力 $\sim \gamma\cos\theta\sqrt{R/d}$，独立于 pendular ring 数。这意味着图 2(b) 的力曲线，无论我们取 $L_b$ 是单桥还是整段累计，**只要按"每毫米接触长度的力"读**，结果一致。

**反直觉点**：你可能以为"水越多越粘"。但如果你把两根头发之间的液体从一个小液桥（$L_b \sim 50\,\mu$m）增加到一大坨液体（$L_b \sim 1$ mm），Plateau-Rayleigh 让它自动碎成一串小桥。**每个小桥的力之和** ≈ **一个大桥的力**，所以多加水并不增加粘合力——只是更多的小桥同时存在。再多加水，桥变得过分肥胖，液体充满整个纤维间空间，meniscus 几何丧失，$\Delta P \to 0$，粘合力反而急剧下降。这就是为什么湿头发不像浸在油里的头发——后者液体太多，meniscus 失效。

### 3.6 弹性纤维的弯曲能：Euler-Bernoulli 与 Bico-Roman-Boudaoud 几何

现在把单根纤维的弯曲能写下来。把头发当作均匀截面、各向同性的 Euler-Bernoulli 梁，杨氏模量 $E$，截面二阶矩 $I = \pi r^4/4$（圆形截面），弯曲刚度 $B = EI$。中心线 $y(x)$ 的弯曲能

$$
U_\text{el}[y] = \frac{B}{2}\int_0^L \big(y''(x)\big)^2\, dx. \tag{13}
$$

对于一根夹持端 $x=0$（根部固定 $y(0) = y'(0) = 0$），自由端 $x = L_\text{free}$ 被强制偏离 $y(L_\text{free}) = \delta$ 的悬臂梁，最小能量解（小挠度极限，零端剪力）是

$$
y(x) = \delta \frac{3x^2 L_\text{free} - x^3}{2 L_\text{free}^3}, \tag{14}
$$

直接验证：$y(0) = 0$ ✓，$y(L_\text{free}) = \delta(3L_\text{free}^3 - L_\text{free}^3)/(2L_\text{free}^3) = \delta$ ✓，$y'(0) = 0$ ✓。代入 (13)，计算 $y''(x) = \delta(3 L_\text{free} - 3x)/L_\text{free}^3$，平方积分：

$$
U_\text{el} = \frac{B}{2}\int_0^{L_\text{free}}\frac{9\delta^2 (L_\text{free}-x)^2}{L_\text{free}^6}\, dx = \frac{B}{2}\cdot \frac{9\delta^2}{L_\text{free}^6}\cdot\frac{L_\text{free}^3}{3} = \frac{3 B \delta^2}{2 L_\text{free}^3}. \tag{15}
$$

**Bico-Roman-Boudaoud 2004** [Nature 432, 690] 的关键设置：$N$ 根平行纤维（实验中是 PDMS lamellae），初始等间距 $w$。湿润后，从中央向两侧形成对称的束，束顶部（或外侧）纤维仍然分开（在某长度 $L_\text{bend}$ 上弯曲），从某处往下纤维相互接触并被 capillary 力维持（粘合段长 $L_d$），总长 $L = L_\text{bend} + L_d$（忽略可能有的"还在水里"段）。把这个对称束看作两半，每半 $N/2$ 根纤维，最外侧纤维必须向束中央方向偏离 $\delta_\text{max} \approx (N w)/2$ 才能让所有 $N$ 根头发挤在一起。

因为弯曲变形是线性的，第 $k$ 根纤维（$k = 1, 2, \ldots, N/2$，从外到内编号）的挠度 $\delta_k = k w$（实际上 $\delta_k = (k-1/2)w$，但取大-$N$ 极限的连续近似时可写成 $kw$），代入 (15) 求每根弹性能，总弹性能为

$$
U_\text{el}^\text{total} = 2\times \sum_{k=1}^{N/2} \frac{3B(k w)^2}{2 L_\text{bend}^3} = \frac{3 B w^2}{L_\text{bend}^3}\sum_{k=1}^{N/2} k^2 \approx \frac{B w^2 N^3}{8 L_\text{bend}^3}, \tag{16}
$$

用 $\sum_{k=1}^{M} k^2 \approx M^3/3$ 在 $M\gg 1$ 极限下，$M = N/2$ 给 $(N/2)^3/3 = N^3/24$，再乘前面的 $\times 2\times 3/2 = 3$ 给 $N^3/8$。这就是**为什么 $N^3$ 出现在 Bico 公式里**——它来自束中最外层纤维需要弯曲的距离正比于 $N$，能量正比于 $\delta^2 \propto N^2$，再求和遍及 $N/2$ 根纤维给出额外一个 $N$。所有 $N\cdot N^2 \to N^3$。

### 3.7 能量平衡：束尺寸 $N^*$ 的标度律

弹性能 (16) 已经清楚：$U_\text{el}\sim B w^2 N^3/L_\text{bend}^3$，三次方源自最外侧纤维偏离 $\sim Nw$ 加上对 $k^2$ 的求和。剩下的工作是把 capillary 写成能量泛函，与弹性能联合求极值。

Capillary 部分的精确处理在 Bico-Roman-Boudaoud 2004 论文中完成。它的核心几何观察是：$N$ 根 lamellae 形成束时，束底部 meniscus 的形状（沿浸润方向）由 Young-Laplace 自洽求解，其下凹深度本身正比于束宽 $\sim Nw$。结果是 capillary 自由能不只正比于 $N$（朴素的"$N$ 根独立纤维各自释放界面能"），而是带额外的 $N$ 因子：界面减少量随束尺寸非线性增长。Bico 的完整自由能泛函给出

$$
L_d^4 = \frac{9}{16}\, N^3\, w^2\, L_{EC}^2, \tag{21a}
$$

这里 $L_d$ 是束的**粘合段**（lamellae 紧贴的部分），$L_{EC}^2 = B_\text{plate}/\gamma$ 是**板**几何下的弹性毛细长度。

(21a) 是文献结果，我们不在本文重推；好的物理解读是 Bico 2018 综述（Annu. Rev. Fluid Mech. 50:629）。我用 (16) 的弹性部分加上朴素的 capillary "周长" 估计 $\Delta U_\text{surf}\sim -\gamma N w L_d$ 做一个量纲估算，**得到的标度指数会偏低一个 $N$ 幂**（give $L_d^4 \sim N^2 w r L_{BC}^2$ for fibers），与 (21a) 不符。这个差异说明朴素 surface energy 估计 (周长 $\sim Nw$ 单独乘 $L_d$) 不够——必须用 meniscus 的二维形状求解才能拿到 Bico 的 $N^3$。

把 (21a) 翻译到**纤维**几何：$L_{EC}^2$ 在板下定义为 $B_\text{plate}/\gamma$，量纲是 m²；纤维下，弹性毛细长度 $L_{BC}^2 = Er^3/\gamma = B_\text{fiber}/(\gamma r)$ 同样是 m²。Bico 公式对纤维的几何修正在 leading order 保持同一标度形式（系数 $9/16$ 替换为另一 $O(1)$ 几何因子，记为 $c_2\sim O(1)$）：

$$
\boxed{\;L_d^4 = c_2\, N^3\, w^2\, L_{BC}^2,\quad c_2\sim O(1)\;} \tag{21}
$$

物理约束 $L_d \le L$（粘合段不能超过纤维总长）。设 $L_d \to L$（"最大化粘合"，等价于"最大化 $N$"）：

$$
L^4 = c_2\, N^3 w^2 L_{BC}^2 \quad\Rightarrow\quad N^* = c_2^{-1/3}\Big(\frac{L^2}{w\, L_{BC}}\Big)^{2/3}.
$$

代入 Bico's $c_2 = 9/16$（板系数；纤维系数同量级）：

$$
\boxed{\;N^* \approx \Big(\frac{16}{9}\Big)^{1/3}\Big(\frac{L^2}{w\, L_{BC}}\Big)^{2/3} \approx 1.21\,\Big(\frac{L^2}{w\, L_{BC}}\Big)^{2/3}.\;} \tag{22}
$$

这是我们的核心定量结论：**最大簇尺寸正比于纤维长度的 $4/3$ 次方、反比于纤维间距和弹性毛细长度的 $2/3$ 次方**。对纤维 case，$L_{BC} = \sqrt{Er^3/\gamma}$。

Bico-Roman-Boudaoud 用 PDMS lamellae ($E\approx 1$ MPa，厚 $h = 200\,\mu$m) 测过这个标度，指数 $4/3$ 与理论符合在 $\pm 0.1$ 范围内。他们没有直接用人发做实验，但**同一标度律应当适用于纤维**——这是物理直觉的延伸，至今没有可靠的人发数据直接验证 $4/3$ 指数。我们 Layer 5 的实验设计就是为了填这个空白。

**Checkpoint 5**：$L_{BC} \to \infty$（弹性 $E \to \infty$ 或 $\gamma \to 0$）时 $N^* \to 0$：弹性太硬或界面能太弱无法形成束 ✓。$L \to 0$ 给 $N^* \to 0$：短纤维不结块 ✓。$L \to \infty$ 给 $N^* \to \infty$：很长纤维形成无限大簇（实际中被其他效应如分子层级粗糙截止）✓。$w \to 0$ 给 $N^* \to \infty$：紧密堆积下任何长度都能结成大束 ✓。

**Checkpoint 6**：$N=1$ 极限（一根孤立纤维）：$N^* = 1$ 要求 $L^2 = w L_{BC}\cdot O(1)$，即 $L \sim \sqrt{w L_{BC}}$。意思是单根纤维"自己"不结块——结块从 $N=2$ 开始。这是 Bico 的两板公式 $L_d^2 = (9/2)w L_{EC}$ 的内涵 ✓。

### 3.8 干燥动力学：为什么湿头发会重新散开

到这里所有的力都是静态的——平衡态计算。但日常观察告诉我们：湿头发结块大概 $30$ 分钟到 $1$ 小时就分开了。这个时间尺度从哪里来？

水从头发蒸发的速率受周围空气湿度和温度控制。简单的扩散模型给蒸发率（单位面积）

$$
J_\text{evap} = \frac{D_\text{vap}(c_\text{sat} - c_\infty)}{\delta_\text{bl}},
$$

其中 $D_\text{vap} \approx 2.5\times 10^{-5}$ m²/s 是水汽在空气中的扩散系数，$c_\text{sat} - c_\infty$ 是饱和水汽浓度与环境浓度之差（室温 $\sim 10^{-2}$ kg/m³，相对湿度 $50\%$ 给 $\Delta c \sim 5\times 10^{-3}$ kg/m³），$\delta_\text{bl}$ 是边界层厚度（自然对流 $\sim 1$ cm）。代数：

$$
J \approx \frac{2.5\times 10^{-5}\times 5\times 10^{-3}}{10^{-2}} \approx 1.25\times 10^{-5}\,\text{kg/(m²·s)} = 1.25\times 10^{-5}\,\text{m/s 蒸发速率(以水深算)}.
$$

每根头发湿润段约 $5$ cm × 周长 $\sim 200\,\mu$m，表面积 $\sim 3\times 10^{-5}$ m²，蒸发率 $\sim 4\times 10^{-10}$ m³/s = $4\times 10^{-13}$ m³/s。每根头发"携水量" $\sim 5$ cm × 平均水膜厚度 $20\,\mu$m × 周长 $200\,\mu$m $\sim 2\times 10^{-10}$ m³。蒸发时间 $\sim 2\times 10^{-10}/4\times 10^{-13} \approx 500$ s $\approx 8$ 分钟。

但实测干燥时间是 $30$–$60$ 分钟，所以蒸发模型低估了 $\sim 5\times$。原因：(i) 头发塌成束后，束内层蒸发受阻——必须先扩散到束外才能蒸发；(ii) 实际边界层比 $1$ cm 大（贴头皮处对流被抑制）；(iii) 头皮温度低于体温（凉），蒸发率比假设的更慢。

随着水从两侧蒸发，水量减少，但 capillary 力直到 meniscus 完全消失之前几乎不变（$\Delta P \sim 1/d$ 保持，因为 meniscus 在残余液体里调整形状保持几何）。**当水量低于某临界值时，meniscus 突然失去几何完整性，桥断裂，纤维瞬间弹回原位**。这就是为什么"刚干"的瞬间头发束突然散开——不是渐变，是急停。

这种"capillary unbinding 急停"现象在 Bico 2004 的实验里也观察到了（巨型 PDMS 束在水位下降到某阈值时整体解散）。

## Layer 4：定量

把所有公式带回真实人发，看预测出什么数。

**参数**（数据来源标注在文末）：
- 杨氏模量 $E = 3.9$ GPa（人发单丝拉伸实测 $2$–$5$ GPa，中位 $3.9$）
- 半径 $r = 35\,\mu$m（直径 $70\,\mu$m，亚洲人发偏粗的端）
- 水表面张力 $\gamma = 0.0720$ N/m（$25^\circ$C, NIST 标准值）
- 接触角 $\theta = 30^\circ$（受损/反复洗濯发；健康发约 $100^\circ$，但日常头发普遍受损）
- 纤维长度 $L = 0.20$ m（典型中等长度头发）
- 纤维间距 $w = 5\times 10^{-4}$ m（头皮发密度 $\sim 250$ 根/cm²，平均间距 $0.6$ mm）

**结果 1：弹性毛细长度**
$$
L_{BC} = \sqrt{\frac{Er^3}{\gamma}} = \sqrt{\frac{3.9\times 10^9 \cdot (3.5\times 10^{-5})^3}{0.072}} = \sqrt{\frac{1.67\times 10^{-4}}{0.072}} \approx 4.82\times 10^{-2}\,\text{m} \approx 4.8\,\text{cm}. \tag{23}
$$

**$L/L_{BC} \approx 4.2$**。人发处在"长得明显超过 $L_{BC}$"的区间，可以预期显著结束。

**结果 2：单液桥压差与力**

$\Delta P = -2\gamma\cos\theta/d$，取 $d = 10\,\mu$m（湿发邻近毛细级别）：
$$
|\Delta P| = \frac{2\times 0.072\times 0.866}{10^{-5}} \approx 1.25\times 10^4\,\text{Pa} \approx 12.5\,\text{kPa} \approx 0.12\,\text{atm}.
$$

单位 mm 接触长度的力（用 (12) 式 $\theta = 30^\circ$，$R = 35\,\mu$m，$d = 10\,\mu$m）：
$$
\frac{dF}{dL_b} \approx 4\times 0.072\times 0.866\times \sqrt{3.5} + 2\times 0.072\times 0.5 \approx 0.54\,\text{N/m}.
$$
对 $L_b = 1$ mm，总力 $\approx 540\,\mu$N $\approx 0.5$ mN。一根头发上常有几 mm 的湿接触段，所以一对头发之间总粘合力 mN 量级。

**结果 3：最大簇尺寸**

代入 (22)：
$$
N^* \approx 1.21\times \Big(\frac{(0.20)^2}{5\times 10^{-4}\cdot 0.0482}\Big)^{2/3} = 1.21\times \Big(\frac{0.04}{2.41\times 10^{-5}}\Big)^{2/3}.
$$

$0.04/2.41\times 10^{-5} = 1660$，$(1660)^{2/3} \approx 141$，$1.21\times 141 \approx 170$。

$$
\boxed{\;N^* \approx 170\;}\quad (\text{长发 }L = 20\,\text{cm}\text{ 完全浸泡 in idealised soak})
$$

这是上界：对应假想的"整根头发都被毛细液桥牵连"——这要求把头发完全浸到液体里，等价于游泳池场景，不是浴室场景。日常浴后的湿头发只有上端被毛巾擦过或自然滴干后剩有效湿长 $L_\text{wet} \approx 5$ cm（接近 $L_{BC}$）——把上式 $L\to L_\text{wet}$：

$$
N^*_\text{wet} = 1.21\times \Big(\frac{(0.05)^2}{5\times 10^{-4}\cdot 0.0482}\Big)^{2/3} = 1.21\times (104)^{2/3} \approx 27. \tag{24}
$$

**预测**：浴后的湿头发应当形成 $\sim 20$–$30$ 根头发组成的束；如果继续浸泡到完全湿透（游泳池出水），束可以涨大到 $\sim 100$–$200$ 根。日常观察的"湿发结块约 $\sim 10$–$30$ 根一束"与 (24) 吻合，与 boxed 上界 170 不矛盾——后者要求物理上更极端的浸泡条件。

[[FIG:fig3_phase_diagram.png|图 3：(a) 簇尺寸 $N^*$ vs $L/L_{BC}$，三种 $w/L_{BC}$ 值。黑色圆点：人发完全湿（$L = 20$ cm，$N^* \approx 170$）；橙色方块：局部湿（$L_\text{wet} = 5$ cm，$N^* \approx 27$）。两个数都落在中等簇范围，与日常观察一致。(b) 不同纤维材料的 $L_{BC}$。人发 $L_{BC} \approx 48$ mm 与典型发长 $200$ mm 之比给出 $L/L_{BC} \approx 4$，正落在弹性毛细可观察的区间。]]

**对照不同 case**：

| 情况 | $\theta$ | 修正因子 | $N^*$ 预测 |
|------|---------|----------|-----------|
| 受损头发 (亲水) | $30^\circ$ | 基准 | $\sim 27$ |
| 健康头发 (疏水) | $100^\circ$ | $\cos\theta < 0$ 让 meniscus 反弯，capillary 变排斥 | $\sim 0$（不结束，反弹散开）|
| 油浴 | $\theta\sim 70^\circ$, $\gamma_\text{oil}\sim 30$ mN/m | $L_{BC} \to 1.5 L_{BC}$ | $\sim 16$ |
| 童发（细 + 短）$r = 20\,\mu$m, $L = 5$ cm | 同 | $L_{BC} \to 0.43 L_{BC}$，$L/L_{BC} \to 2.5$ | $\sim 5$ |

第一行解释了"为什么受损头发更容易结块"——同样的水、同样的几何，接触角小四倍 $\cos\theta$ 就给 $4\times$ 更多结块。第二行解释为什么真正"干净健康"的头发——比如刚做过 keratin treatment 的头发——洗后不那么粘成块。第三行解释为什么把湿头发塞到油里反而散得更开（油的低 $\gamma$ 和大 $\theta$ 双重削弱）。

**注意**：公式 (22) 自身不含 $\cos\theta$（$L_{BC}$ 与 $\theta$ 无关），形式上对 $\theta > 90^\circ$ 给的还是非零 $N^*$。第二行 $\sim 0$ 来自更上游的能量平衡 (18) 失效——$\cos\theta < 0$ 让 (17) 的符号翻转，capillary 变成 unfavorable，束的基态变成"分开"而非"成束"。(22) 是有效结果仅当 $\cos\theta > 0$。

**Checkpoint 7（与实验对比）**：Bico-Roman-Boudaoud 2004 用 PDMS lamellae（$E\approx 1$ MPa，$h = 200\,\mu$m，长度 $L = 20$ mm，间距 $w = 1$ mm）。这给 $L_{EC} = \sqrt{B/\gamma} = \sqrt{Eh^3/(12\gamma)} = \sqrt{10^6\times (2\times 10^{-4})^3/(12\times 0.072)} \approx 3$ mm。$L/L_{EC} \approx 6.7$。代入 (22)：$N^* \approx 1.21\times (400/3)^{2/3} \approx 30$。Bico 实测每个束含 $\sim 5$–$30$ 根 lamellae 取决于实验参数，**与理论同一量级**。这是 (22) 标度律唯一的精密验证。

**反直觉点**：水的**粘度** $\mu \sim 10^{-3}$ Pa·s 完全没有出现在结果里。粘度决定了湿头发干燥时**多快**散开，不决定**散开多大**——平衡态是 $\gamma$、$B$、几何的事。这就是为什么浸到油（粘度十倍水）里头发更散：油的表面张力 $\sim 30$ mN/m 低于水的 $72$ mN/m，且接触角更大（疏油的头发反油），结果 $L_{BC}^\text{oil} \approx 1.5 L_{BC}^\text{water}$，$N^*$ 缩小到 $\sim 60\%$。

## Layer 5：实验设计

**目标**：验证 (22) 的标度 $N^* \sim L^{4/3}/(w L_{BC})^{2/3}$，特别是 $4/3$ 指数。Bico 已经做过 plates 的实验，但**纤维**的同种标度律至今没有定量验证。

**层级判断**：桌面实验。所有所需都是日常物件 + 普通游标卡尺 + 智能手机相机。

**方案**：
1. **纤维**：用尼龙鱼线（$E \approx 3$ GPa，与头发 $E$ 相近且测量重复性好；不像头发那样有 cuticle 变异）。准备四种长度 $L \in \{5, 10, 15, 20\}$ cm，每种 $\sim 100$ 根，全部从同一卷线裁出。直径 $d_\text{fiber} \approx 100\,\mu$m（钓鱼线 4 lb test 标准），用游标卡尺校验。$L_{BC} = \sqrt{(3\times 10^9)(5\times 10^{-5})^3/0.072} \approx 7.2\times 10^{-2}$ m $\approx 7.2$ cm，所以最长样品 $L/L_{BC} \approx 2.8$，落在 $N^*$ 可数的范围。
2. **梳子样夹具**：把所有 $\sim 100$ 根纤维一端固定在硬纸板上的等距孔里。用 1 mm 钻头在硬卡纸上钻 $10\times 10$ 网格，孔距 $w = 1$ mm。用 UV 胶或速干胶固定纤维根部。
3. **浸湿**：把"梳子"垂直浸入装水的浅碟（水深约 $L/2$），保持 5 秒，慢速抽出（$1$ cm/s）。让 capillary 力作用，自由端形成束。
4. **拍照与计数**：从顶视图（沿浸入方向）照梳子，用 macro lens 模式（或带微距的手机相机），距离 $\sim 10$ cm，光圈 f/8 保证景深覆盖整个束高。把照片放大到屏幕，数每个束含几根纤维。每个 $L$ 做 10 次重复（每次重置纤维：把它们浸到肥皂水里再用清水冲，让纤维散开后重做），取平均 $\bar N(L)$。
5. **数据处理**：把 $\log\bar N$ vs $\log L$ 画散点图，最小二乘拟合直线，斜率应为 $4/3$。

**预测**：
$$
\bar N(L) \approx 1.21 \times \Big(\frac{L^2}{w L_{BC}}\Big)^{2/3}.
$$
代入 $w = 1$ mm $= 10^{-3}$ m，$L_{BC} = 0.072$ m：
- $L = 5$ cm: $\bar N \approx 1.21\times (0.0025/7.2\times 10^{-5})^{2/3} \approx 1.21\times (34.7)^{2/3} \approx 13$
- $L = 10$ cm: $\bar N \approx 1.21\times (139)^{2/3} \approx 33$
- $L = 15$ cm: $\bar N \approx 1.21\times (313)^{2/3} \approx 56$
- $L = 20$ cm: $\bar N \approx 1.21\times (556)^{2/3} \approx 82$

**关键定量预测**：
- log-log 拟合 $\bar N$ vs $L$，**斜率 $= 4/3 \approx 1.33$**。
- 系数 $\bar N(L=10\text{ cm}) \approx 30$ 根。
- 单点应在理论值 $\pm 50\%$ 范围内。
- 簇尺寸应正比于 $L^{4/3}$ 且独立于浸入次数（一旦浸出，几何就锁定）。

**误差源（按重要性排序）**：
1. **纤维直径离散**（卷线时 $\Delta r/r \sim 10\%$）→ $L_{BC} \propto r^{3/2}$，给 $L_{BC}$ 不确定度 $\sim 15\%$ → $N^* \propto L_{BC}^{-2/3}$ 给 $\sim 10\%$。
2. **初始曲率**：尼龙线从卷上裁下来有残余卷曲，与 capillary 形变叠加。建议预先用 $80^\circ$C 热水拉直再冷却定型。残余曲率 $\sim 1/\text{cm}$ 会让短纤维（$L = 5$ cm）的束更小，**斜率偏低 $0.05$–$0.10$**。
3. **接触角变异**（尼龙线表面光洁度差异）→ 单液桥力变化 $\sim 30\%$，但 $N^*$ 标度律里 $\theta$ 进入只到 $O(1)$ 前因子，不影响指数。
4. **浸出方向**（垂直 vs 倾斜）影响 meniscus 几何 → 系数变化 $\sim 30\%$。
5. **边界效应**（最外侧 fibers 缺少邻居）→ 在小 $N$ 时（$L = 5$ cm 处）系数偏低 $\sim 20\%$。
6. **观察前束散乱**：拍照前不要触碰梳子；放置时间过长可能导致水蒸发，束自发分裂。建议在 30 秒内完成拍照。

**判读规则**：
- log-log 斜率在 $[1.1, 1.5]$ 区间则确认 $4/3$ 标度（含 $\sim 10\%$ 实验误差 + 系数变化）。
- 若斜率显著偏离（$<1$ 或 $>2$），先检查纤维是否有显著初始曲率（应当远小于 $L_{BC}$）；其次检查 $w$ 是否均匀；最后检查浸出速度是否一致。
- 系数与理论差 $2\times$ 之内为符合（前因子有 $O(1)$ 不确定，且 Bico 公式 $(9/16)$ 是平板的精确系数，对纤维只是 order-of-magnitude）。

**扩展实验**（如时间允许）：
- 改变 $w$（用不同孔距的卡纸：$0.5, 1, 2$ mm），检验 $N^* \propto w^{-2/3}$。
- 用不同 $E$ 的纤维（碳纤维 $E = 230$ GPa，玻璃纤维 $E = 70$ GPa，棉线 $E \sim 5$ GPa），检验 $N^* \propto L_{BC}^{-2/3} \propto E^{-1/3}$。
- 改变液体（水、乙醇、矿物油），$\gamma$ 跨越 $20$–$72$ mN/m，检验 $N^* \propto \gamma^{1/3}$。

每一类变化都给一个独立的标度律预测，所有四个一致命中是 $L_{BC}$ 公式的完整验证。

## Layer 6：回响

回到 Layer 0 的浴室。现在你知道：那把湿头发结成 $\sim 30$ 根一束、半小时后干透重新散开的这个日常动作，里面藏着一个 $4/3$ 次幂的标度律，标度律里的特征长度 $L_{BC} = 4.8$ cm 把"足够长能结束"和"短而不结"的纤维分开。**头发长度刚好处在能看见这个效应的尺度——再短一半就不结，再硬一倍也不结。**

这个标度律的应用远不止头发。任何**长细弹性结构遇到液体**的场合都按同样物理走：

- **mascara/睫毛膏**：睫毛的 $L\sim 1$ cm，$L_{BC}\sim 3$ mm（睫毛比头发细），$L/L_{BC}\sim 3$，正好在结块阈值——这是为什么湿睫毛膏总把睫毛粘成几根一束。卷睫毛器的物理是预先把睫毛"弯成"湿润后倾向于呆住的形状。
- **MEMS 制造的微柱阵列**：硅微柱（$E \approx 170$ GPa，$r \approx 1\,\mu$m，$L \approx 10\,\mu$m）湿润后塌陷成束。Tanaka et al. (J. Appl. Phys. 1993) 给出晶圆制造业里"stiction"问题的物理来源——是同一个 $L_{BC}$，被搬到 $\mu$m 尺度。
- **湿沙的内聚**：沙粒之间的水桥本质与发束液桥相同，沙堡的稳定靠 $\gamma R\cos\theta$ 这种力。Albert et al. (Phys. Rev. Lett. 1997) 测过湿沙的压缩强度与 $\gamma$ 的依赖。
- **昆虫脚尖**：水黾足底毛簇的拒水（Cassie-Baxter 态）也是 elastocapillary，但符号相反——毛足够硬使液面无法穿透。$L_{BC}$ 远小于足毛长度时，毛保持几何并支撑昆虫；$L_{BC}$ 接近足毛长度时（水太多或足毛太软），毛塌陷穿透。
- **生物自组装**：纤毛的同步拍打、神经突触的束化生长、甚至某些细胞器（如 stress fibers）的几何，都涉及 elastocapillary 的某种形式。一个 review：Bico, Reyssat, Roman (Annu. Rev. Fluid Mech. 2018)。

边界依然有未尽问题。Bico 公式假设 $L\gg L_{BC}$ 的渐近极限；当 $L\sim L_{BC}$（短头发 / 硬纤维）时怎么过渡？最近的工作显示有分形 hierarchies——束聚成更大的束聚成更大的束。Boudaoud, Bico, Roman (Phys. Rev. E 2007) 给了一个 mean-field 描述，但**每一层 hierarchy 的几何标度并不简单跟随 (22)**，因为束本身是"等效粗纤维"，弹性模量被 renormalize。完整 hierarchical clustering 的微观推导还没有共识。

更深的开放问题：**接触线 pinning** 的作用。头发 cuticle 表面是有鳞片的（鳞片厚度 $\sim 0.5\,\mu$m），meniscus 不能光滑地沿表面滑动——它被钉在鳞片台阶上。这给接触角加上 hysteresis $\Delta\theta_\text{hys} \sim 30^\circ$，让 capillary 力变成路径依赖。理论上 Bico 公式应该用"effective Young 角"修正，但**有效角是 advancing 角还是 receding 角，对结块过程谁主导，没有定论**。这可能解释为什么实验上同一头发在不同湿润历史下结块数差 $2\times$。

下一题：Day 7（树为什么能把水送到几十米高？）——同样是毛细，但几何换成单根竖直管，重力变成主要对手，Laplace 压差从"把两根头发吸到一起"变成"把水柱拽到上面"。物理动机一致，几何彻底不同。

---

**数据来源**

- $E_\text{hair}$：Robbins, *Chemical and Physical Behavior of Human Hair* (5th ed., Springer 2012)，单丝拉伸 $2$–$5$ GPa；Yang et al. *Cosmetics* 6:24 (2019)（DOI: 10.3390/cosmetics6020024）报告 $5.1\pm 0.5$ GPa。
- $\gamma_\text{water}$：NIST 标准物性数据库，$25^\circ$C 下 $71.97$ mN/m。
- $\theta_\text{hair}$：Lodge & Bhushan, *J. Cosmet. Sci.* 57:219 (2006)，健康发 $103^\circ$，受损发 $25$–$60^\circ$。
- Bico, Roman, Moulin, Boudaoud, "Adhesion: elastocapillary coalescence in wet hair," *Nature* 432, 690 (2004), DOI: 10.1038/432690a。
- Bico, Reyssat, Roman, "Elastocapillarity: When Surface Tension Deforms Elastic Solids," *Annu. Rev. Fluid Mech.* 50, 629 (2018), DOI: 10.1146/annurev-fluid-122316-050130。
- Boudaoud, Bico, Roman, "Elastocapillary coalescence: Aggregation and fragmentation with a maximal size," *Phys. Rev. E* 76, 060102(R) (2007), DOI: 10.1103/PhysRevE.76.060102。
- Princen, "Capillary phenomena in assemblies of parallel cylinders," *J. Colloid Interface Sci.* 30:69 (1969)。
- Plateau-Rayleigh 不稳定性：Rayleigh, *Proc. London Math. Soc.* 10:4 (1879)，经典综述见 de Gennes, Brochard-Wyart, Quéré, *Capillarity and Wetting Phenomena* (Springer 2004), Ch. 4。
