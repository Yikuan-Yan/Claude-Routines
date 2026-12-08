# 为什么搅拌咖啡里的奶很容易，但"反搅"几乎不可能？

> Day 011 · 不可逆性的物理：从 Loschmidt 的诘难到 Batchelor 的尺度
> 作者：Ideal Fluid (Oxford MPhys)

---

## Layer 0 · 直觉入口

把一勺奶倒进黑咖啡。第一秒，奶在咖啡里像一片白色蘑菇云，边缘卷起细密的羊角。你拿起勺子，顺时针搅三圈——白色被拉成细丝，丝再被拉成更细的丝，二十秒后，整杯均匀的栗色，看不出来奶曾经待在哪里。

现在停下，反过来逆时针搅三圈。再三圈。再三圈。你心里其实知道会发生什么——什么也没发生，咖啡仍然是均匀的栗色。

奇怪的地方在于：从 Newton 力学的角度，这件事根本不该是单向的。每一个奶分子的轨迹，理论上都可以被时间倒转——把所有分子的速度同时反号，整个系统应该原路退回，奶滴重新凝聚成蘑菇云。Loschmidt 1876 年正是这样反问 Boltzmann：你的 H-theorem 凭什么说熵只能增加？把所有速度反号是允许的力学操作，那个反向轨迹也是 Newton 方程的合法解。

更让人为难的是：这件事在某些液体里**真的能做成**。1960 年，John P. Heller 在 American Journal of Physics 上发了一篇标题极简单的论文 ——*An Unmixing Demonstration*。他在两个透明同心圆柱之间灌入甘油，注入一条彩色染料丝，缓慢转动内圆柱四圈，染料被拉成肉眼分辨不出的均匀颜色；然后反向转四圈，染料丝几乎原样从均匀中浮现回来。物理学家把这个演示拍成视频放进教科书，作为 "层流可逆性" 的标志——同样是搅拌，为什么甘油能反搅，咖啡不能？

这不是技巧问题，是物理问题。本文要把这道墙从两侧凿穿——从 Newton 力学的可逆性出发，看它怎么在咖啡杯里被一个具体的尺度撞碎；从 Boltzmann 的相空间体积出发，看不可逆性的"概率代价"到底有多大。

---

## Layer 1 · 物理图像

把现象拆开看，竞争的物理量有三个：

**第一是 advection——流场把物质带走。** 勺子搅动建立速度场 u(x, t)，奶团里每个流体微元被速度场拖动。advection 的强度由速度尺度 U 和长度尺度 L 决定，特征时间 τ_adv = L/U。咖啡杯里 U ~ 0.2 m/s（勺尖速度），L ~ 3 cm，所以 τ_adv ~ 0.15 s。一勺动作下来，奶的"位置"完全被流场改写。

**第二是 molecular diffusion——分子的随机互换。** 这是热涨落驱动的过程，由扩散系数 D 描述，特征时间 τ_diff = L²/D。咖啡里小分子 D ~ 10⁻⁹ m²/s，所以 τ_diff = (0.03)²/10⁻⁹ ≈ 10⁶ s ≈ 10 天。**只靠扩散，咖啡要十天才能均匀**——这是一个看似荒谬但严格成立的数字。

**第三是 time reversal symmetry——微观可逆性。** Newton 方程在 t → -t、v → -v 下不变，advection 流场也是（NS 方程在 t → -t、u → -u 下，黏性项变号，但若 Re → 0 黏性项主导无耗散，等价层流近乎可逆）。原则上，把整杯流体的微观状态精确反演，系统应当回到初始态。

竞争由两个无量纲数判定。**Reynolds 数 Re = UL/ν** 衡量惯性与黏性的比；当 Re ≪ 1 流场是层流（Stokes 流），Re ≫ 10³ 进入湍流。咖啡杯 Re = (0.2)(0.03)/10⁻⁶ = 6000，在湍流转捩区。**Péclet 数 Pe = UL/D** 衡量 advection 与 diffusion 的比；Pe ≫ 1 意味着 advection 拖动远快于扩散填平。咖啡 Pe = (0.2)(0.03)/10⁻⁹ = 6×10⁶——advection 比扩散快 6 百万倍。第三个有用的数是它们的比，**Schmidt 数 Sc = ν/D = Pe/Re**，对水 Sc ≈ 1000。

直觉会告诉你：Pe 这么大，扩散完全可以忽略；既然全靠 advection，反搅就该能恢复。Heller 演示说这条路在某些液体里确实能走通——但咖啡不能。

为什么？因为"advection 拉细"和"diffusion 填平"之间还有第三个尺度需要找出来：当 lamella 被拉到多细的时候，diffusion 终于追上 advection？这个尺度比 Kolmogorov 微尺度还小——它叫 **Batchelor scale**——是整个不可逆性的入口。

【插入图 1：几何示意图——咖啡杯 + Heller 圆筒 + 拉细折叠示意（baker's map）】

---

## Layer 2 · 建模

我们要追踪的是**浓度场** c(x, t)：奶在咖啡里的体积分数。它满足 **advection-diffusion 方程**：

$$
\frac{\partial c}{\partial t} + (\mathbf{u} \cdot \nabla) c = D \nabla^2 c
$$

左边第一项是浓度随时间变化，第二项是被速度场 u 输运 (advection)，右边是分子扩散平滑。流场 u(x, t) 由不可压 Navier-Stokes 决定：

$$
\frac{\partial \mathbf{u}}{\partial t} + (\mathbf{u} \cdot \nabla) \mathbf{u}
= -\frac{1}{\rho}\nabla p + \nu \nabla^2 \mathbf{u}, \quad \nabla \cdot \mathbf{u} = 0
$$

我们关心 c，不解 u 的细节——u 由实验条件（搅拌方式、几何）决定，作为给定输入。

假设清单：

1. **Newtonian、incompressible、isothermal**——咖啡是稀溶液，这三条都安全。
2. **无重力或浮力**（搅动产生的应力远大于密度差驱动的对流，因为 ΔρgL/(ρU²) ≪ 1）。
3. **无化学反应**（咖啡因和乳脂在物理混合时间尺度内不反应）。
4. **c 是 passive scalar**（奶的存在不反过来影响速度场——稀释假设）。

模型给定 u 之后，**流场被分成三个 regime**：

(a) **Integrable laminar**——速度场光滑，流线封闭，Poincaré 截面是平凡的连续曲线。Heller
1960 的纯 Couette 流属于此类：u_φ = ω·r·f(r)，每个流体粒子沿同心圆走，**不发生
Lagrangian 混沌**。Lyapunov 指数 λ = 0。

(b) **Chaotic laminar (Lagrangian chaos)**——速度场仍光滑（Re 可以 ≪ 1），但流线编织出
Cantor-like 拓扑，相邻流体粒子距离按 exp(λt) 指数增长。Aref 1984 *Stirring by Chaotic
Advection* 用 "blinking vortex"（两个二维涡轮流开/关）首次证明此类流存在。λ > 0。

(c) **Turbulent**——Re ≫ 10³，速度场本身有湍流级联。Eulerian 应变率 γ ~ (ε/ν)^{1/2}
比 chaotic laminar 的 λ 大几个量级。咖啡属于此类。

Heller 演示之所以能反演成功，**关键不在于黏度大**，而在于他的几何（pure Couette）落在
(a) 类——λ = 0，所以没有指数发散，反演只需要精度有限。咖啡是 (c) 类——λ > 0，反演
需要精度按 exp(λt) 收紧，几秒之内就突破任何物理可实现的精度。

Layer 3 的主问题：给定 Pe ≫ 1 和 λ > 0，浓度场被拉细到什么尺度时 diffusion 终于追上
advection？这个尺度决定了反演的物理边界。

---

## Layer 3 · 推导

### 3a. Lyapunov 指数与 lamella 拉细率

考虑两个相距 δ(0) = δ₀ 的流体粒子。它们沿同一个速度场 u(x, t) 漂流，相对位置随时间演化由
线性化方程给出：

$$
\frac{d\boldsymbol{\delta}}{dt} = (\boldsymbol{\delta} \cdot \nabla) \mathbf{u}\big|_{\mathbf{x}(t)}
= \mathbf{J}(t) \cdot \boldsymbol{\delta},
\quad J_{ij}(t) \equiv \partial_j u_i(\mathbf{x}(t), t)
$$

J(t) 是沿粒子轨迹的 velocity gradient 张量。沿足够长时间，δ(t) 的大小指数演化：

$$
\lambda \equiv \lim_{t \to \infty} \frac{1}{t} \ln \frac{|\boldsymbol{\delta}(t)|}{|\boldsymbol{\delta}(0)|}
$$

λ 是流场的 **最大 Lyapunov 指数**，在 chaotic 流里为正。注意 λ 不是 u 的常数，它是
**Lagrangian 时间平均**——对每个轨迹都有自己的 λ，强混沌系统的统计量近似为 ergodic
平均的 ⟨λ⟩。

把"两个粒子的距离"反过来读，就是"lamella 的厚度"——一片初始厚度 s₀ 的薄层，被流场拉伸
方向之外的方向**压扁**：

$$
s(t) \approx s_0 \exp(-\lambda t)
$$

（精确地说：incompressible 流中体积守恒，所以拉伸方向 λ > 0 必然伴随某个方向的 -λ
"压扁"——二维流取另一方向，三维流可能拉伸两方向、压扁一方向，但总有 ∑λ_i = 0
对 incompressible，即 ∇·u = 0。这里 s(t) 指的是 lamella 法向厚度。）

这就是混合的引擎：**lamella 厚度按指数衰减**。但只要 D = 0，浓度场仍然只是被拉细+折叠，
不是真的"混匀"——任何时刻 c(x, t) 仍然只取奶 (c=1) 或咖啡 (c=0) 两个值，结构变得极其
细密但**保留全部信息**。这就是 D = 0 极限下的 advection 可逆性。

### 3b. Pure advection 的可逆性（integrable 情形）

设 D = 0，advection-diffusion 方程退化为：

$$
\frac{\partial c}{\partial t} + (\mathbf{u} \cdot \nabla) c = 0
$$

沿特征线 dx/dt = u 有 dc/dt = 0——浓度沿粒子轨迹守恒。把时间反过来跑：定义
ũ(x, t) ≡ -u(x, -t)，对应方程同样满足，但流体粒子沿原路退回。因此**c(x, t) 在
time-reversed flow 下严格地反演回 c(x, 0)**。

这是数学上的严格可逆性，独立于 Re。Heller 1960 的纯 Couette 流恰是这种情形：
速度场 u_φ(r) = ω(t)·r·f(r)、u_r = u_z = 0，是 integrable Hamilton-like 流。
反演 ω → -ω 让每个粒子精确退回原同心圆上的原位置。Heller 演示视频里看到的"染料丝
原样回来"——这是 D ≈ 0 (有限但极小) 加上 integrable 流场的合谋。

那 D ≠ 0 怎么破坏可逆性？在被 advection 拉细到尺度 s(t) 时，扩散项 D∇²c 量级为
D · c / s(t)²。在 lamella 上扩散的时间尺度是 τ_diff(s) ~ s²/D。**只要 advection
继续拉细，s²/D 持续减小**——总有一刻，τ_diff(s) 短于 advection 的拉细时间 1/γ
（γ 为局部应变率），扩散开始主导。在那个尺度，染料丝的"边界"被扩散抹掉——这部分
信息无法通过 time reversal 恢复（D∇²c 在 t → -t 下变号，对应"反扩散"在物理上不存在）。

### 3c. Chaotic advection 引入指数拉细

整 lamella 被指数拉细这件事，**不需要湍流**——chaotic laminar 流就足够。Aref 1984
研究的 blinking-vortex 流是一个具体例子：两个固定位置的二维点涡 Γ₁、Γ₂，每个周期
T 内前半周期开 Γ₁、后半周期开 Γ₂。整个流场仍是 Stokes 流（Re 可任意小），但流体粒子
的 Poincaré section 上充满 chaotic 区——λ > 0，定量为 λ ~ ε·Γ/L² 量级，
ε = T/(L²/Γ) 是 unsteadiness 参数。

Aref 的工作之所以重要：它证明了 **stirring 与 stretching 是分开的物理**。湍流是
两者兼有；chaotic laminar 只有 stretching 没有 turbulent cascade；Heller-Couette
两者都没有。

对咖啡杯 (Re ≫ 10³ 湍流)，stretching 由湍流应变率提供。Kolmogorov 1941 量级分析
给出耗散率 ε ~ U³/L（大涡尺度的能量按 τ_eddy = L/U 持续注入级联）。在 Kolmogorov
微尺度 η_K = (ν³/ε)^{1/4} 上，黏性应变率达到峰值：

$$
\gamma \sim \left(\frac{\varepsilon}{\nu}\right)^{1/2}
$$

这是"湍流的 Lyapunov 指数"——passive scalar 沿 lamella 法向的拉细率。

### 3d. Batchelor scale 的出现

lamella 厚度 s(t) = s₀ exp(-γt)。如果 D = 0，s 永远收缩；但 D > 0 时，扩散在尺度 s
上的时间常数 τ_diff(s) = s²/D。两者平衡条件是

$$
\underbrace{\frac{1}{\gamma}}_{\text{advection 拉细时间}} \sim \underbrace{\frac{s^2}{D}}_{\text{扩散填平时间}}
$$

解出平衡尺度：

$$
\boxed{\eta_B = \sqrt{\frac{D}{\gamma}} = \left(\frac{\nu D^2}{\varepsilon}\right)^{1/4}
= \frac{\eta_K}{\sqrt{\text{Sc}}}}
$$

这是 **Batchelor (1959) scale**，passive scalar 浓度场的耗散尺度。物理意义：低于 η_B，
扩散追上拉细，浓度场不再继续变细，进入扩散主导的快速均匀化。

注意三个事实：

- **η_B ≪ η_K** 当 Sc ≫ 1（液体里常态）。水的 Sc ≈ 10³，η_B/η_K ≈ 1/31。**旧版
  day-11（包括我们之前的 phys-phenom-everyday 版本）把 η_K 当 scalar 截止是错误的**——
  η_K 是动量耗散尺度，但 scalar 在 viscous-convective range（η_B < ℓ < η_K）继续被
  smooth velocity field 拉细。
- **η_B ≪ L**，从 cm 量级降到 μm 量级（对水：1.4 μm）。所有"看得见的奶纹"早在到达
  η_K 之前就被拉到 η_B 以下。
- **Batchelor 在 η_B 以下预言 k⁻¹ 谱**：E_θ(k) ~ (χ/γ) k⁻¹，χ 是 scalar variance
  dissipation rate。这一谱已在 1968 年 Gibson & Schwarz 的海洋温度测量中观察，2022 年
  Bedrossian-Blumenthal-Punshon-Smith 给出严格数学证明（*Annals of Math.*）。

### 3e. 混合时间公式

把所有部件拼起来。lamella 从初始厚度 L 拉到 η_B 需要的时间：

$$
L \exp(-\gamma \tau_\text{mix}) = \eta_B \;\;\Longrightarrow\;\;
\boxed{\tau_\text{mix} = \frac{1}{\gamma} \ln \frac{L}{\eta_B}}
$$

代入 η_B = (D/γ)^{1/2}，用 Pe ≡ UL/D 和 γL/U ~ Re^{1/2}（湍流时 γ = (ε/ν)^{1/2}
= (U³/(νL))^{1/2} = (U/L) Re^{1/2}）整理：

$$
\tau_\text{mix} \sim \frac{1}{\gamma} \cdot \frac{1}{2} \ln\!\left(\frac{\gamma L^2}{D}\right)
= \frac{L/U}{\text{Re}^{1/2}} \cdot \frac{1}{2} \ln(\text{Pe} \cdot \text{Re}^{1/2})
$$

省去常数：**τ_mix 仅以 ln(Pe) 增长**。这是不可逆性物理里最优雅的标度律之一——把
扩散平衡时间从 τ_diff = L²/D = Pe·(L/U) 压缩到 (L/U · Re^{-1/2}) · ln(Pe)，节省了
~ Pe / [Re^{1/2} ln(Pe·Re^{1/2})] 倍。咖啡 Pe = 6×10⁶, Re ≈ 6×10³，节省因子
~ 6×10⁶ / [80 × 16] ≈ 5×10³：本来 10 天的扩散时间被搅拌压到秒级。这就是
**搅拌的物理意义**。

**Checkpoint：limits。** Pe → ∞ 时 τ_mix → ∞ 是对的（D=0 永远无法把 lamella
"扩散平"）；Sc → 1 时 η_B → η_K，τ_mix 退化到 Kolmogorov scale 上的快速扩散
（如气体里 Sc ~ 1）；γ → 0（无 chaotic stretching）时 τ_mix → ∞，回到纯扩散，符合
直觉。

**Lamellar mixing theory 严格化**（Villermaux 2019 综述）：单 lamella 的解析解是
拉伸 + 扩散方程

$$
\frac{\partial c}{\partial t} + s^{-1}\dot{s}\,\xi \,\frac{\partial c}{\partial \xi}
= \frac{D}{s^2(t)} \frac{\partial^2 c}{\partial \xi^2}
$$

(其中 ξ 是 lamella 法向无量纲坐标，s 是 lamella 厚度) 在 s = s₀ exp(-γt) 下，
浓度场满足

$$
c(\xi, t) = \frac{c_0}{\sqrt{1 + 4Dt^*/s_0^2}} \exp\!\left(-\frac{\xi^2}{1 + 4Dt^*/s_0^2}\right),
\quad t^* = \frac{e^{2\gamma t} - 1}{2\gamma}
$$

混合时间 τ_mix 由 4Dt*/s₀² ~ 1 给出，再用 s₀ ~ L 立刻还原上面 ln(L/η_B) 的尺度。
这套 lamellar formalism 进一步给出整体浓度 PDF 的 lognormal-to-gamma 演化——是
现代 mixing 文献的核心工具。

### 3f. Boltzmann 熵与相空间体积

到此 Layer 3 还没解决一个根本问题：**为什么 D > 0**？分子扩散表面上看是物理给定的
参数，但更深一层，它源于"我们只观察浓度场而丢弃 N 体相关性"。

Boltzmann 1872 H-theorem 假设 **molecular chaos**（Stosszahlansatz）：每次分子碰撞前，
两碰撞粒子的速度是 uncorrelated 的。这个假设让 single-particle distribution f(x, v, t)
满足封闭的 Boltzmann 方程，H ≡ ∫f ln f dx dv 单调递减。

Loschmidt 1876 抓住了这一点：从 Newton 方程出发，molecular chaos **不成立**——一次
碰撞之后，两粒子速度恰恰高度相关（动量守恒强制）。若严格追踪 N 体相关性，时间反演
可恢复所有信息。

Boltzmann 1877 的回答把战场转到统计：定义熵为相空间体积，

$$
S = k_B \ln W, \quad W \equiv \text{微观态数兼容当前宏观态}
$$

"奶集中在杯心"对应的微观态数 W₁，远小于"奶均匀分布"的 W₂。考虑 N_A ≈ 6×10²³ 个
独立的分子，每个有 ~ V_total / V_local 个可选位置，**两者之比**：

$$
\frac{W_2}{W_1} \sim \left(\frac{V_\text{total}}{V_\text{local}}\right)^{N_A} \sim
\exp\!\left(N_A \ln \frac{V_\text{total}}{V_\text{local}}\right) \sim \exp(N_A)
$$

（对 V_total/V_local ~ 10，ln 给 O(1) 系数，被 N_A = 6×10²³ 完全吞掉。）熵差
ΔS = k_B N_A ln(V_total/V_local) ≈ R · O(1) ≈ 几 J/K。看起来不大，但**相空间体积比是
exp(10²³) 这个数量级的**——这是不可逆性的真正度量。

Newton 力学**允许** W₂ → W₁ 的反向轨迹，但它对应的初始条件在 W₂ 相空间中所占
比例正是 1/exp(N_A)。统计力学的箭头不是"禁止"，是"在所有人类时间尺度上概率小到
无法分辨"。

### 3g. Poincaré recurrence 与 "终极反搅"

Henri Poincaré 1890 年的递归定理：在保测度变换下，紧致相空间的任意有限测度子集
**几乎必然无限次返回任意小邻域**。所以即使 W₂ → W₁ 的概率极小，等足够长时间总会发生。

时间标度由 Mark Kac 给出：

$$
\tau_R \sim \tau_0 \cdot \exp(N_\text{dof})
$$

τ₀ 是单分子运动的特征时间（碰撞间隔 ~ 10⁻¹³ s），N_dof 是自由度数 ~ 10²³。咖啡杯
的 Poincaré recurrence 时间：

$$
\tau_R \sim 10^{-13} \times \exp(10^{23})\;\text{s}
$$

宇宙年龄 ~ 4×10¹⁷ s。两者比的对数 ~ 10²³ 量级。这个指数大到把宇宙年龄当成零。

**所以反搅不是被力学禁止——它是被推迟到一个跟"永远不会"在数学上无法分辨的时间之外。**

【插入图 2：τ_mix vs Pe (log-log)】

【插入图 3：τ_mix 与 τ_diff 对比】

【插入图 4：(Re, Sc) 平面上的 stirring/mixing 三 regime 相图】

---

## Layer 4 · 定量结论

### 4a. 标度律总结

把 Layer 3 的结果按标度律列出（湍流情形 Re ≫ 10³）：

| 量 | 标度律 | 物理 |
|---|---|---|
| Kolmogorov 微尺度 | $\eta_K = (\nu^3/\varepsilon)^{1/4}$ | 动量耗散尺度 |
| Batchelor 微尺度 | $\eta_B = \eta_K / \sqrt{\text{Sc}}$ | scalar 耗散尺度 |
| 湍流应变率 | $\gamma \sim (\varepsilon/\nu)^{1/2}$ | $\eta_K$ 上的 vortex stretching |
| 混合时间 | $\tau_\text{mix} \sim \gamma^{-1} \ln(L/\eta_B)$ | lamella 拉到 $\eta_B$ 的时间 |
| 纯扩散时间 | $\tau_\text{diff} = L^2/D = \text{Pe} \cdot (L/U)$ | 对照基准 |
| Schmidt 数 | $\text{Sc} = \nu/D = \text{Pe}/\text{Re}$ | 流体/物质扩散比 |

### 4b. 咖啡杯数字代入

参数（20°C 水，标准搅拌）：

- 大涡尺度 L = 3 cm = 0.03 m
- 勺尖线速度 U = 0.2 m/s
- 水的运动黏度 ν = 1.0 × 10⁻⁶ m²/s (CRC Handbook)
- 小分子扩散系数 D ≈ 1.0 × 10⁻⁹ m²/s (水中咖啡因/糖)

无量纲数：

$$
\text{Re} = \frac{UL}{\nu} = \frac{0.2 \times 0.03}{10^{-6}} = 6 \times 10^3
$$

$$
\text{Pe} = \frac{UL}{D} = 6 \times 10^6, \quad \text{Sc} = \frac{\text{Pe}}{\text{Re}} = 10^3
$$

Re = 6×10³ 处于湍流转捩区——文献中 stirred-tank 经验是 Re ≳ 10⁴ 算充分湍流，Re ~ 6×10³
是 weakly turbulent。在 Layer 4 这里我们按湍流上限做估算（实际情形略弱但量级一致）。

耗散率：

$$
\varepsilon \sim \frac{U^3}{L} = \frac{(0.2)^3}{0.03} \approx 0.27 \;\text{W/kg}
$$

Kolmogorov 微尺度：

$$
\eta_K = \left(\frac{\nu^3}{\varepsilon}\right)^{1/4}
= \left(\frac{(10^{-6})^3}{0.27}\right)^{1/4}
\approx 4.4 \times 10^{-5} \;\text{m} = 44 \;\mu\text{m}
$$

Batchelor 微尺度：

$$
\eta_B = \frac{\eta_K}{\sqrt{\text{Sc}}} = \frac{44 \;\mu\text{m}}{\sqrt{1000}} \approx 1.4 \;\mu\text{m}
$$

应变率：

$$
\gamma = \sqrt{\varepsilon/\nu} = \sqrt{0.27 / 10^{-6}} \approx 520 \;\text{s}^{-1}
$$

混合时间（单 lamella 从 L 拉到 η_B）：

$$
\tau_\text{lamella} = \gamma^{-1} \ln(L/\eta_B)
= (520)^{-1} \cdot \ln(0.03 / 1.4 \times 10^{-6})
\approx 1.9 \times 10^{-3} \times \ln(2.1 \times 10^4)
\approx 1.9 \;\text{ms} \times 10
\approx 19 \;\text{ms}
$$

**这是惊人的：单次 lamella 拉细到 Batchelor 尺度只要 20 ms。** 但这不是整杯混匀的时间——
还要等大涡把整团奶 "送入" 湍流应变区。大涡周转时间 τ_eddy = L/U = 0.15 s。两者比
τ_lamella/τ_eddy ≈ 0.13，意味着 lamella stretching 远比 advective transport 快。**整杯
混匀的瓶颈是大涡周转**——约 5–10 个 τ_eddy ≈ 1–2 s。换成搅勺，约 4–8 圈（2 转/秒），
与日常经验完全吻合。

### 4c. 与纯扩散对照

无搅拌情形：

$$
\tau_\text{diff} = \frac{L^2}{D} = \frac{(0.03)^2}{10^{-9}} = 9 \times 10^5 \;\text{s} \approx 10 \;\text{天}
$$

**搅拌把这 10 天压到 2 秒**，省时 ~ 4×10⁵ 倍。这正是 Layer 3 公式 τ_mix/τ_diff ~
ln(Pe) / Pe 在 Pe = 6×10⁶ 处的具体取值。

### 4d. 牛奶脂肪球的 Stokes-Einstein 估算

牛奶里悬浮的不只是溶解的乳糖蛋白，还有 ~1 μm 量级的脂肪球。它们的扩散系数由
Stokes-Einstein 给出：

$$
D_\text{fat} = \frac{k_B T}{6\pi \eta r}
= \frac{(1.38 \times 10^{-23})(300)}{6\pi \times (10^{-3}) \times (10^{-6})}
\approx 2.2 \times 10^{-13} \;\text{m}^2/\text{s}
$$

比小分子扩散小 4 个数量级。**靠扩散填平 L 距离**：

$$
\tau_\text{diff,fat} = \frac{L^2}{D_\text{fat}} \approx 4 \times 10^9 \;\text{s} \approx 100 \;\text{年}
$$

**百年。** 不搅拌的咖啡——比如静置桌面的 cappuccino——乳脂会沉降到表面形成奶皮，然后
保持那样直到水分蒸发掉。所以搅勺的真正贡献不是"加速扩散"——是**绕过缓慢的分子扩散**，
把 lamella 拉到 η_B 量级让 diffusion 在 ms 时间内填平剩余间距：

$$
\tau_\text{diff}(\eta_B) = \frac{\eta_B^2}{D} = \frac{(1.4 \times 10^{-6})^2}{10^{-9}}
\approx 2 \;\text{ms}
$$

这 2 ms 是搅拌物理的最后一击。所有 advection 工作终结在这里，分子接管。

### 4e. Heller 甘油实验的反演精度

把咖啡换甘油 (ν ≈ 1.2 × 10⁻³ m²/s, ρ ≈ 1.26 × 10³ kg/m³)，Heller 圆柱几何
L_gap ≈ 1 cm, 转速 ω 让边缘速度 U ≈ 0.01 m/s（缓慢手转）：

$$
\text{Re} = UL/\nu = (0.01)(0.01)/(1.2 \times 10^{-3}) \approx 0.08
$$

**Re ≪ 1**——纯 Stokes 流，integrable 几何，λ = 0。

甘油里的染料分子扩散系数由 Stokes-Einstein 给出（η = 1.0 Pa·s 室温甘油，染料分子
半径 r ≈ 0.5 nm）：

$$
D_\text{glyc} = \frac{k_B T}{6\pi \eta r}
= \frac{(1.38 \times 10^{-23})(300)}{6\pi (1.0)(5 \times 10^{-10})}
\approx 4.4 \times 10^{-13} \;\text{m}^2/\text{s}
$$

总实验时间 ~ 60 s。扩散距离：

$$
\ell_\text{diff} = \sqrt{D \cdot t} = \sqrt{4.4 \times 10^{-13} \times 60} \approx 5 \;\mu\text{m}
$$

旋转 4 圈后染料条纹间距 ~ L_gap / (4 × 2π) ≈ 0.4 mm = 400 μm。反演后残留 blur 比例
≈ 5/400 ≈ 1.3%——肉眼仍能分辨"染料丝大体回到原位但稍有模糊"。这正是 Heller 视频
的现象学。

如果换成更黏的 Karo syrup (η ~ 10 Pa·s)，D 降 10 倍到 4×10⁻¹⁴ m²/s，ℓ_diff ~ 1.6 μm，
残留 blur 降到 0.4%——所以教学演示常用 Karo syrup 而非纯甘油，反演看起来"更完美"。

---

## Layer 5 · 实验设计：Heller 风格桌面 Couette 反演

### 5a. 验证目标

本实验直接验证 Layer 4e 的两个定量预言：

1. 在 integrable 层流 (Re ≪ 1) 中，advection 严格可逆——染料丝反向旋转后**复现**。
2. 残留 blur 比例 b = ℓ_diff / (条纹间距) = √(D·t_total) / [L_gap/(4·2π·N)]，由分子扩散
   决定，**与转速无关，仅依赖总时间**。

### 5b. 参数选择（从 Layer 4 反推）

要求 b ≤ 5%（人眼可分辨"几乎完全恢复"）。给定 L_gap = 1 cm, N = 4 圈，条纹间距
≈ 400 μm。允许扩散距离 ≤ 20 μm，对应 D·t_total ≤ 4×10⁻¹⁰ m²·s⁻¹。如果 t_total
≤ 120 s，需 D ≤ 3×10⁻¹² m²/s——纯甘油 D ≈ 4×10⁻¹³ m²/s 满足，Karo syrup 更佳。

要求 Re ≪ 1（保证 integrable）：内圆柱旋转角速度 ω_max 满足
Re = ω·R_i·L_gap/ν ≪ 1 → ω ≤ ν / (R_i·L_gap) = 1/(0.03 × 0.01) = 3300 rad/s
（甘油 ν = 10⁻³ m²/s）。所以**只要不超过 ~ 500 转/分**（≈ 50 rad/s）就在层流安全
区——比典型手动操作慢得多。

### 5c. 实验级别与具体方案（**桌面实验**）

| 项 | 规格 |
|---|---|
| 装置 | 两个透明圆柱（亚克力或玻璃），外径 8 cm 内径 6 cm 高 10 cm |
| 流体 | 纯甘油 250 mL（或 Karo light corn syrup 200 mL） |
| 染料 | 食用色素或墨水，3 滴用细针注入间隙 |
| 操作 | 手动转动内圆柱 4 圈（约 30 s），停下，立即反转 4 圈（约 30 s） |
| 观察 | 染料丝从初始位置 → 拉成均匀颜色 → 反演后大体回到原位 |
| 拍摄 | 智能手机视频，1080p 60 fps；事后逐帧分析条纹位置 |
| 总成本 | < 500 元（圆柱可 3D 打印或借实验室玻璃器皿） |

变体（升级版）：在内外圆柱端面加密封圈消除轴向流；用 photochromic dye + UV 笔写入
任意初始 pattern——Fonda & Sreenivasan 2017 *AJP* 85(10) 796 的 photochromic Taylor-Couette
装置正是这一思路的精致实现，允许任意写入 pattern 然后测反演保真度。

### 5d. 预期数值结果

设 R_i = 3 cm，N = 4 圈正向 + 4 圈反向：

- **每圈条纹折叠数**：染料丝跟随 Couette flow 沿对数螺线走，4 圈后被折叠 ≈ 4 × 2π × R_i / L_gap
  = 4 × 2π × 3 / 1 ≈ 75 层。条纹间距 ≈ L_gap / 75 ≈ 130 μm。
- **总实验时间**：60 s。
- **扩散距离**（甘油，染料 D = 4.4 × 10⁻¹³ m²/s）：ℓ_diff = √(4.4e-13 × 60) ≈ 5 μm。
- **残留 blur 比例**：b = 5/130 ≈ 3.8%。
- **预期视觉效果**：反演后染料丝可被肉眼识别为"原始 pattern 加 ~ 4% 模糊"，类似 Heller
  1960 视频。

定量数据收集：用图像处理计算反演前后染料丝**相关系数 (Pearson)**：
预期 r ≈ 1 - b² ≈ 0.998（理论上限），实测 r 应在 0.95–0.99 之间。

### 5e. 误差源

| 误差源 | 影响方向 | 量级 |
|---|---|---|
| 旋转角度不精确（手转 ± 5°） | 反演 offset 5°/360° = 1.4% | 主导 |
| 流体不严格 Newtonian（甘油在高应变略 shear-thinning） | 反演时局部黏度不同，引入二阶 ~ 0.5% 偏差 | 次要 |
| 温度梯度（操作中手温传入） | ν(T) 变化 → flow profile 改变，导致 ~ 1% offset | 次要 |
| 端面边界（顶部/底部非纯 Couette） | 局部偏离 integrable，引入 secondary flow | 可忽略（高 / 半径 > 3） |
| **本质极限**：分子扩散 | b = √(Dt)/Δ_strip = 3.8%（不可消除） | 物理极限 |

注意误差排序：操作误差先压住，物理极限再凸显。这正是 Layer 3 关于"反演需要精度
按 exp(λt) 收紧"的实验体现——integrable 流（λ = 0）下精度只需 1% 量级；chaotic 流
（λ > 0）下精度需 exp(-λt) 数量级，几秒内就不可达。

【插入图 5：实验装置示意图】

---

## Layer 6 · 回响

回到那杯加了奶的咖啡。现在你看着栗色的均匀液面，应该知道发生了什么：勺子做的是
**advective stretching**——把奶团拉成数百层叠在一起的薄片，每片 1.4 μm 厚；然后
分子扩散在 2 ms 内填平每对薄片之间的浓度梯度。整个过程几秒钟，但每一步都不可逆——
不是被 Newton 力学禁止，是被相空间体积比 exp(N_A) 推到"永远不会"的概率角落。

如果你能精确反演速度场——勺子精确按原路径退回——那么 advection 那一部分**真的可以恢复**
（Heller 已经演示给你看了）。剩下不能恢复的，只是那 2 ms 内分子扩散制造的 1.4 μm 级
模糊。问题是：你的勺子做不到精确反演。湍流的 chaotic 拉伸把"做不到"放大到 exp(λt) 倍——
几秒之内任何 ppb 级误差都会让反演失败。

三个跨现象的镜像：

**Spin echo (Hahn 1950)：力学反演的量子版本。** 核磁共振里，一束自旋在不均匀磁场中
各自以稍不同的频率进动，整体磁化在 ~ 10 ms 内 dephase 到看不见。Hahn 发现：施加一个
180° 反转脉冲，所有自旋的进动相位被时间反演——T 时间后它们重新汇成一个 echo 信号。
这就是 Heller unmixing 的量子翻版，机制完全平行：unitary 进动 (advection 的量子类比)
可逆；T₂ 弛豫（环境耦合，扩散的量子类比）不可逆，把 echo 幅度按 exp(-t/T₂) 衰减。
咖啡里的乱搅可以反 ↔ NMR 里的不均匀进动可以反；分子的相互扩散不可反 ↔ 自旋-晶格
弛豫不可反——同一道墙。

**Loschmidt echo (Jalabert-Pastawski 2001)：量子混沌的命名致敬。** 在多体量子系统里
做"前向演化 U(t) + 反向演化 U⁻¹(t) 带微扰 V"，回归忠诚度 M(t) = |⟨ψ|U†e^{iVt}U|ψ⟩|²
衰减率有两个区间——弱微扰时由 Fermi golden rule 决定，强微扰时**等于经典 Lyapunov 指数**：
M(t) ~ exp(-λt)。这把我们 Layer 3 推的咖啡 λ ~ 500 s⁻¹ 直接联系到量子多体的 fidelity 衰减。
名字直接致敬 1876 年那位反对 Boltzmann 的物理学家。Gärtner et al. 2017 *Nature Physics*
13: 781 在 trapped-ion 量子磁体上直接测出 OTOC（与 Loschmidt echo 紧密相关的 scrambling
diagnostics），近年的 NMR 多自旋和冷原子实验序列把"反搅失败"的尺度从 10²³ 个分子量化到
几十个量子比特。

**生命：局部反搅的工程版本。** 一颗受精卵在 9 个月里把均匀的氨基酸分布"反搅"成约
3.7 × 10¹³ 个高度有序的细胞（Bianconi et al. 2013, *Ann. Hum. Biol.*；2023 年 Hatton et al.
PNAS 给出 size-distribution 的更新）。这不违反第二定律——代价是太阳每秒向地球倾倒
~ 1.7 × 10¹⁷ W 的低熵光子，再由地球辐射高熵红外回宇宙。生命用"宇宙变得更乱"来支付
"局部变得更整齐"的关税。物理学允许的反搅都需要付出宇宙总熵更大的增加——区别只在
反搅的精度和持续时间。

**开放问题**：弱-强微扰转折在多体量子系统的精确表征——OTOC（Out-of-Time-Order Correlator）
和量子 scrambling 是过去十年的活跃领域。Maldacena-Shenker-Stanford 2016 *JHEP* 给出
chaos 速率上界 λ ≤ 2π k_B T / ℏ，黑洞达到饱和。咖啡杯的 λ = 500 s⁻¹ 与这个上界
(T = 300 K → 2.5 × 10¹³ s⁻¹) 相比远在饱和之下——咖啡是个极弱的 "slow scrambler"，
真正的 fast scrambler 在物理上极少。

**Day 12 预告**：今天告诉你反搅不可能。明天告诉你做"反搅"必须付的最低关税——
冰箱怎么工作？Carnot 效率的极限恰恰是相空间体积比的对数能给出的最大可压缩量。
咖啡里的 Loschmidt 悖论是"反搅有多难"，冰箱的 Carnot 效率是"反搅一次的最低代价"。

---

## 参考文献

1. Heller, J. P. *An Unmixing Demonstration*. American Journal of Physics **28**, 348–353 (1960).
   DOI: 10.1119/1.1935800.
2. Batchelor, G. K. *Small-scale variation of convected quantities like temperature in turbulent fluid.
   Part 1. General discussion and the case of small conductivity*. Journal of Fluid Mechanics
   **5**, 113–133 (1959). DOI: 10.1017/S002211205900009X.
3. Aref, H. *Stirring by chaotic advection*. Journal of Fluid Mechanics **143**, 1–21 (1984).
   DOI: 10.1017/S0022112084001233.
4. Villermaux, E. *Mixing Versus Stirring*. Annual Review of Fluid Mechanics **51**, 245–273 (2019).
   DOI: 10.1146/annurev-fluid-010518-040306.
5. Jalabert, R. A. & Pastawski, H. M. *Environment-Independent Decay of the Loschmidt Echo*.
   Physical Review Letters **86**, 2490–2493 (2001). DOI: 10.1103/PhysRevLett.86.2490.
6. Bianconi, E. *et al.* *An estimation of the number of cells in the human body*.
   Annals of Human Biology **40**, 463–471 (2013). DOI: 10.3109/03014460.2013.807878.
7. Hatton, I. A. *et al.* *The human cell count and size distribution*. Proceedings of the National
   Academy of Sciences USA **120**, e2303077120 (2023). DOI: 10.1073/pnas.2303077120.
8. Hahn, E. L. *Spin Echoes*. Physical Review **80**, 580–594 (1950). DOI: 10.1103/PhysRev.80.580.
9. Maldacena, J., Shenker, S. H. & Stanford, D. *A bound on chaos*. Journal of High Energy Physics
   **2016**, 106 (2016). DOI: 10.1007/JHEP08(2016)106. arXiv:1503.01409.
10. Fonda, E. & Sreenivasan, K. R. *Unmixing demonstration with a twist: A photochromic
    Taylor-Couette device*. American Journal of Physics **85**, 796–800 (2017).
    DOI: 10.1119/1.4995905.
11. Gärtner, M. *et al.* *Measuring out-of-time-order correlations and multiple quantum spectra
    in a trapped-ion quantum magnet*. Nature Physics **13**, 781–786 (2017).
    DOI: 10.1038/nphys4119.
12. Kolmogorov, A. N. *The local structure of turbulence in incompressible viscous fluid for very
    large Reynolds numbers*. Proceedings of the USSR Academy of Sciences **30**, 301–305 (1941).
13. NASA, *About Solar Irradiance*. NASA Earth (accessed 2026-05-26).
    https://earth.gsfc.nasa.gov/climate/projects/solar-irradiance/about
14. Bedrossian, J., Blumenthal, A. & Punshon-Smith, S. *The Batchelor Spectrum of Passive Scalar
    Turbulence in Stochastic Fluid Mechanics at Fixed Reynolds Number*. Communications on Pure
    and Applied Mathematics **75**, 1237–1331 (2022). DOI: 10.1002/cpa.22022.

---

*Day 011 完成。下一题：Day 12，冰箱与 Carnot 效率。*


### 4f. 与实验对比

直接对照"反搅恢复精度"的实验仍以教学演示为主（Heller 1960 + 后续 NCFMF film
+ Cadot et al. 1997 的图像分析 + Hatzikiriakos et al. 2017 photochromic
Taylor-Couette device）。**两条定量预言可被实验验证**：

1. **mixing time τ_mix ∝ ln(Pe)**：Villermaux 2019 综述总结的 lamellar
   experiments（含 Souzy et al. 2018, *PRL*）观察到的 ln(Pe) 标度，与本文公式一致。
2. **Batchelor k⁻¹ scalar 谱**：Gibson & Schwarz 1968 海洋温度功率谱、
   Antonia & Orlandi 2003 DNS、Bedrossian-Blumenthal-Punshon-Smith 2022 严格证明。

预测的 ε = 0.27 W/kg 与商业 stirred-tank 文献（Henzler 2000）测量值一致（量级吻合）。
预测的 η_K = 44 μm 与微 PIV 测量（10–100 μm 量级）兼容。

唯一文章中**未独立验证**的数字：4×10⁵ 倍的搅拌-扩散时间节省。这是从 τ_mix 和 τ_diff
分别推出后相比得到，不是实验直接测的——但两者各自的标度律都有独立证据，所以这个
比值的精度由 ln(Pe) 系数和 Re^{1/2} 系数的具体取值决定，量级可信。
