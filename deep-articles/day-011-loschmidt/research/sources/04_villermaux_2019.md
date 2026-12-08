# Source 04: Villermaux 2019, "Mixing Versus Stirring"

## 引用
Villermaux, E. *Mixing Versus Stirring*. Annual Review of Fluid Mechanics **51**, 245–273 (2019).
DOI: 10.1146/annurev-fluid-010518-040306
HAL (open access): https://hal.science/hal-02538304

## 物理要点（基于摘要）
- 区分 **stirring** (advective stretching, kinematic) 与 **mixing** (concentration field 均匀化, requires D > 0)
- Lamellar 表示：把混合物视为一组被拉伸的薄片 (lamellae / sheets)，可能相互作用
- Near-exact Fourier 方程在 moving substrate 上的表述
  → 浓度场的 PDF 演化可由 lamella 拉伸率统计直接导出
- 关键公式：单 lamella 在应变率 γ 下，浓度场满足

  c(x,t) = (c₀/√(1+4Dt/s²)) · exp(-x²/(s²+4Dt))

  其中 s(t) = s₀ exp(-γt) 是 lamella 厚度（按 Lyapunov 指数指数衰减）
  → 混合时间 τ_mix 由 s² ~ D t 给出：τ_mix = (1/2γ) ln(γs₀²/D) = (1/2γ) ln(Pe_local)

- 多 lamella 聚合 (coalescence-of-lamellae)：混合物浓度 PDF 经 random aggregation 演化

## 用在文章哪里
- Layer 3 推导：lamellar mixing 是从严格 advection-diffusion 推 τ_mix 公式的标准方法
- Layer 4：用 Pe = U L / D ~ (0.2)(0.03)/10⁻⁹ ~ 6×10⁶ 算具体混合时间
- Layer 6 跨现象：lamellar mixing 适用范围（地下水污染输运、海洋盐度、化学反应器）

## 待补
- 若需精确 lamella 拉伸率 PDF，需读 HAL 全文（48 页 PDF）

## 访问日期
2026-05-26（仅访问 Annual Reviews abstract + HAL listing）
