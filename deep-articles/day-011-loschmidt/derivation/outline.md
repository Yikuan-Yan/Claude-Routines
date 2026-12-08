# Day 011 推导大纲（内部工作笔记）

## 题目
为什么搅拌咖啡里的奶很容易，但"反搅"几乎不可能？

## Mode 与起点选择
- 复杂度评估：~10 major steps（advection-diffusion → Lyapunov → Batchelor scale → mixing time
  → Boltzmann entropy → Poincaré recurrence）→ **Standard tier**
- 起点：governing equations（advection-diffusion + 经典 Hamilton 力学 + Boltzmann 统计），
  每条简要说出处

## 7-Layer 大纲

### Layer 0: 直觉入口（500-1000 字）
- 场景：勺子顺时针搅 + 反搅
- 问题：每个分子的 Newton 方程都时间对称，凭什么宏观不可逆？
- Loschmidt 1876 → Boltzmann 的死敌

### Layer 1: 物理图像（1500-2000 字）
- 三个竞争效应：advection (拉细)、molecular diffusion (扩散平滑)、time reversal symmetry (微观可逆)
- 量纲分析：Reynolds 数 Re = UL/ν；Péclet 数 Pe = UL/D；Schmidt 数 Sc = ν/D
- 反直觉点：Heller 1960 演示——层流下 unmixing 确实能成立！这告诉你 "stirring ≠ irreversibility"
- 真正的不可逆性藏在分子扩散里
- **图 1: 几何示意（咖啡杯 + Heller Couette + baker's map）**

### Layer 2: 建模（1000-2000 字）
- Navier-Stokes（briefly, 不展开）
- 浓度场满足 advection-diffusion equation:
  ∂c/∂t + (u·∇)c = D ∇²c
- 三种 stirring regime:
  (a) Integrable laminar (pure Couette, Heller 1960): λ_Lyapunov = 0
  (b) Chaotic laminar (Aref blinking vortex 1984): λ > 0, Re 仍可 < 1
  (c) Turbulent: λ > 0 且 Re >> 1
- 真实咖啡：Re ~ 10⁴ 属于 (c)；甘油 Heller 实验属于 (a)
- 假设：Newtonian、incompressible、isothermal、无重力（足够搅拌速率）
- 最终问题：给定 Pe 和 λ，混合时间 τ_mix 多长？反搅恢复能多精确？

### Layer 3: 推导（6000-8000 字，因有多分支）

**3a. Lyapunov 指数定义与 lamella 拉细率**
- 邻近 fluid element 距离 δ(t) 满足 δ̇ = (∇u : ê) δ
- 沿 Lyapunov 方向：δ(t) = δ₀ exp(λt)
- lamella 厚度 s(t) = s₀ exp(-λt)

**3b. Pure advection 的可逆性（integrable 情形）**
- Pure Couette: u_φ = ω·r·f(r)，沿 streamline 流动，无 Lagrangian chaos
- 反演 u → -u 立即恢复初始浓度场（D=0 极限）
- 这就是 Heller 演示能成立的数学

**3c. Chaotic advection 引入指数拉细**
- Aref blinking vortex: 即便 NS 解光滑，Poincaré section 显示 chaos
- λ > 0 → 任何初始小扰动放大 ~ exp(λt)
- 反演 u → -u 在原则上仍可恢复，但要求初始速度场已知到精度 < e^{-λt}

**3d. Batchelor scale 出现**
- 微元应变率 γ ~ (ε/ν)^{1/2} （湍流情形）或 γ ~ λ （chaotic laminar）
- lamella 拉细到 s(t) 时，diffusion timescale ~ s²/D
- 当 s²/D ~ 1/γ 时 diffusion 追上 advection → s = η_B = (D/γ)^{1/2}
- 严格：**η_B = (νD²/ε)^{1/4} = η_K / √Sc**

**3e. 混合时间公式**
- 从初始 lamella 厚度 s₀ ~ L 拉到 η_B 所需时间：
  L exp(-γτ) = η_B  ⟹  τ_mix = (1/γ) ln(L/η_B) = (1/γ)[ln(L/η_K) + (1/2)ln Sc]
- 关键：**τ_mix 仅以 log Pe 增长**——这正是混合"看起来快"的根本原因
- 与 pure diffusion 时间 τ_diff = L²/D = Pe·(L/U) 对比：advective stirring 节省 ~ Pe/ln(Pe) 倍

**3f. Boltzmann 熵 + 相空间体积论证**
- S = k_B ln W
- 两个宏观态相空间体积之比 W_mixed / W_separated ~ exp(N_A)
- Newton 力学允许从 W_mixed 退回 W_separated，但 Lebesgue 测度 ~ exp(-N_A)

**3g. Poincaré recurrence 时间**
- 有限相空间 Hamilton 系统必然递归
- τ_R ~ τ_0 · exp(N_{dof})
- 与宇宙年龄比较：log(τ_R / t_universe) ~ N_{dof}

### Layer 4: 定量结论（2000-3000 字）
- **图 2: 混合时间 vs Pe（log-log）**
- 具体数值（咖啡杯）:
  - U = 0.2 m/s, L = 0.03 m, ν = 10⁻⁶ m²/s, D(小分子) = 10⁻⁹ m²/s
  - Re = 6×10³ → 转捩湍流
  - ε ~ U³/L = 0.27 W/kg
  - η_K = (ν³/ε)^{1/4} ≈ 40 μm
  - Sc_水 ≈ 1000, η_B = η_K/√Sc ≈ 1.3 μm
  - τ_mix = (1/γ) ln(L/η_B); γ ~ (ε/ν)^{1/2} ~ 500 s⁻¹
  - τ_mix ≈ (1/500) ln(0.03/1.3e-6) ≈ 0.002 × 10 ≈ 20 ms per stretching event
  - 累积 8 圈搅拌后基本均匀
- 对比 pure diffusion: τ_diff = L²/D = 9e-4/1e-9 = 9×10⁵ s ≈ 10 天
- 牛奶脂肪球（r=1μm, D~2e-13）: τ_diff_fat ≈ 10⁴ s ≈ 3 hr
- **图 3: τ_mix 与 τ_diff vs Pe 比较**
- 与实验对比：Lacaze et al. 2015、Souzy et al. 2018 实测值

### Layer 5: 实验设计（1500-2500 字）
- **目标**：验证 (a) advection 可逆性 + (b) diffusion 不可逆性
- **Level: 桌面实验**（Heller 风格）
- 装置：两个透明同心圆柱（外φ80mm、内φ60mm），间隙 10 mm
- 流体：玉米糖浆（90%甘油）或 Karo syrup，ν ~ 10⁻³ m²/s
- 染料：食用色素（罗丹明 B 或墨水），D ~ 4×10⁻¹⁰ m²/s
- 操作：手动转内圆柱 4 圈，停下，立即反转 4 圈
- **预期数值结果**：染料丝恢复精度 ~ √(D·t_total) = √(4e-10 × 60) ≈ 5 μm
  ；条纹间距 ~ (gap)/(4·2π) ≈ 0.4 mm
  → 反演后残留 blur 比例 ~ 5/400 = 1.25%（人眼可分辨）
- 误差源：(1) 旋转角度精度（相对误差 = ΔN/N，N=4 圈下 1° 误差 → 0.07% 残差）；
  (2) 流体不严格 Newtonian；(3) 温度梯度引起 ν 不均匀
- **图 4: 实验装置示意图**

### Layer 6: 回响（500-1500 字）
- 回到咖啡杯
- 三个跨现象桥接：
  - Spin echo (Hahn 1950): NMR 的可逆机制
  - Loschmidt echo (Jalabert-Pastawski 2001): 量子混沌 fidelity 衰减率 = λ
  - 生命 (Bianconi 2013 / Hatton 2023 PNAS): 9 个月 "反搅" 3.7×10¹³ 细胞，太阳能驱动
- 开放问题：弱-强微扰转折在多体量子系统的精确表征 (OTOC / scrambling 现代研究)
- 系列下一题：Day 12 冰箱怎么"逆熵"——付的关税是什么

## 图清单（4 张主图 + 1 张实验图）

| 编号 | 类型 | 内容 | 出现层 |
|------|------|------|--------|
| fig1 | Geometry | 咖啡杯 + Heller Couette + baker's map 拉细 | Layer 1 末 |
| fig2 | Physics curve | τ_mix vs Pe (log-log)；标 chaotic/turbulent/diffusive 三段 | Layer 4 |
| fig3 | Physics curve | τ_mix 与 τ_diff 对比；标常见物质点 | Layer 4 |
| fig4 | Phase diagram | (Re, Sc) 平面：integrable / chaotic-laminar / turbulent 三区 | Layer 3 末 |
| fig5 | Experiment | Heller Couette 实验装置 + 染料丝演化示意 | Layer 5 |

## 关键数字预填（all 待 manifest.md 验证）

| 量 | 估算 | 来源 |
|----|------|------|
| 咖啡杯 L | 3 cm | 直接 |
| 勺尖 U | 0.2 m/s | 直接 |
| ν_水 | 1.0×10⁻⁶ m²/s (20°C) | 教科书 |
| D_小分子(水) | 1×10⁻⁹ m²/s | 教科书 |
| D_脂肪球(水, r=1μm) | 2×10⁻¹³ m²/s | Stokes-Einstein |
| ν_甘油 | 1.2×10⁻³ m²/s | 教科书 |
| Re_咖啡 | UL/ν = 6×10³ | 本推导 |
| Pe_咖啡(小分子) | UL/D = 6×10⁶ | 本推导 |
| ε | U³/L = 0.27 W/kg | 本推导 (Kolmogorov 1941) |
| η_K | 40 μm | 本推导 |
| Sc_水 | 1000 | ν/D |
| η_B (水) | 1.3 μm | 本推导 |
| γ_应变率 | (ε/ν)^{1/2} = 500 s⁻¹ | 本推导 |
| τ_mix | 20 ms / lamella | 本推导 |
| τ_diff (L²/D) | 10 天 | 本推导 |
| τ_diff,fat | 3 hr | 本推导 |
| N_细胞 | 3.7×10¹³ | Bianconi 2013 |
| 太阳能流入地球 | 1.7×10¹⁷ W | NASA fact sheet（需查） |
| Poincaré 回归 | ~exp(N_A) × τ_0 | 本推导 |
