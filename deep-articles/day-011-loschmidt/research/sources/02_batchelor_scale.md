# Source 02: Batchelor scale & 1959 scalar mixing paper

## 主引用
Batchelor, G. K. *Small-scale variation of convected quantities like temperature in
turbulent fluid. Part 1. General discussion and the case of small conductivity.*
Journal of Fluid Mechanics **5**, 113–133 (1959).
DOI: 10.1017/S002211205900009X

## 关键公式（从 Wikipedia + 标准教科书核对）

Batchelor scale（scalar fluctuation 的耗散尺度）：

η_B = η_K / √Sc = (ν D² / ε)^{1/4}

其中：
- η_K = (ν³/ε)^{1/4} 是 Kolmogorov 尺度（动量耗散）
- Sc = ν / D 是 Schmidt 数（动量扩散 / 物质扩散）
- ν 运动黏度
- D 物质扩散系数
- ε 单位质量湍流动能耗散率 [W/kg]

物理意义：在 η_K 以下，速度场是 smooth（黏性主导），但仍有局部应变率
γ ~ (ε/ν)^{1/2}。这个应变把 scalar 继续拉细，直到分子扩散 D 在尺度 η_B 上
追上 advective stretching。下界由 D/η_B² ~ γ 给出，立刻解出 η_B = (D/γ)^{1/2}
= (νD/ε^{1/2})^{1/2} · ε^{-1/4} = (νD²/ε)^{1/4}。

## Batchelor k⁻¹ 谱
在 viscous-convective range（η_K > 1/k > η_B）：

E_θ(k) ~ (χ/γ) · k⁻¹

其中 χ 是 scalar variance dissipation rate。这是 Batchelor 1959 的核心预言，
1968 年 Gibson-Schwarz 在海洋温度起伏中确认。近年 Bedrossian-Blumenthal-Punshon-Smith
(2022) 给出了严格数学证明。

## 用在文章哪里
- Layer 3 推导核心：纠正旧 day-11 用 η_K 当 scalar cutoff 的错误
- Layer 4 数字代入：水 Sc=ν/D ~ 10⁻⁶/10⁻⁹ = 10³，η_B = η_K/√1000 ≈ 1.3 μm
  （旧版给的 40 μm 是 η_K，不是 η_B）
- 混合时间公式：τ_mix ~ (1/γ) ln(L/η_B) = (1/γ)[ln(L/η_K) + (1/2)ln Sc]

## 待补
- Villermaux 综述（lamellar mixing theory，2019 Annu Rev Fluid Mech 等）
- Gibson-Schwarz 1968 海洋观测原文（如能拿到）
- 严格数学：Bedrossian et al. CPAM 2022

## 访问日期
2026-05-26（仅访问 Wikipedia 与 PNAS perspective 摘要；Bedrossian et al. 仅看摘要）
