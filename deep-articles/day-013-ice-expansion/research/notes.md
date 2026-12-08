# Day 13 工作笔记

## 反直觉点（counter-intuition，必须在文章中出现）

**第一个反直觉**：你以为"冷下来分子靠得更近"是普遍真理——错。从 4°C 冷到 0°C，
液态水**继续膨胀**，密度从 999.97 滑回 999.84 kg/m³，还没相变就已经反规律。

**第二个反直觉**：你以为冰膨胀是因为分子"乱了变松散"。**恰好相反**：冰比液态水
更**整齐**（每个 O 恰好 4 个氢键满足），但整齐的代价是必须保留大量空腔。**整齐≠致密**。

## 数学关键

- sp³ 杂化的几何角是 arccos(-1/3) = 109.47°——四面体角，cube 体对角线之间的夹角
- packing fraction of diamond cubic = π√3/16 ≈ 0.3401（八个原子在 conventional cell，
  原子半径 = a√3/8，所以 V_atoms/V_cell = 8·(4π/3)(a√3/8)³ / a³ = π√3/16）
- Pauling 残余熵：每个 O 在六种 H 占据中选一种 (C(4,2)=6)，每条 O–O 边上 H 要满足
  "恰好一个"约束概率 1/4（4 种局部组合中只有 2 种合规），总组合数  ≈ 6^N · (1/4)^{2N}
  · ... 化简到 (3/2)^N，所以 S_0 = N_A k_B ln(3/2) = R ln(3/2) ≈ 3.371 J/(mol·K)

  更精细的推导见 Pauling 1935：N 个氧每个有 6 种 H 占据 → 6^N。每条 O–O 边上 4 种
  局部组合中只有 2 种满足 ice rules，所以独立约束概率 1/2。共 2N 条 O–O 边（每个 O
  贡献 2 条独立边，因为每条边由两个 O 共享），所以约束因子 (1/2)^{2N} = (1/4)^N。
  总 Ω = 6^N · (1/4)^N · (修正因子)... 实际 Pauling 的近似简化为
  Ω = (6 · (1/2)²)^N = (6/4)^N = (3/2)^N，因此 S_0 = R ln(3/2)。

- 冰 Ih 体积模量 K_ice ≈ 8.9 GPa；约束体积膨胀 9% 给压强
  P = K · (ΔV/V) = 8.9 GPa × 0.09 = 0.8 GPa
  但在 251 K 处 Ih→III 相变在 209.9 MPa 处触发，**所以最大膨胀压封顶 ~210 MPa**

- Clausius-Clapeyron 在 Ih↔water 边界：
  dP/dT = ΔS / ΔV = L_fus / (T · ΔV)
  ΔV = V_water - V_ice < 0（液态更密！），L > 0，所以 dP/dT < 0
  → 加压降低熔点（regelation）。算：dP/dT = -13.4 MPa/K。
  实测 1 atm 处约 -13.5 MPa/K（Bridgman）。

## 已知 corner cases

- 4.0°C 密度极大值实际是 3.984°C（IAPWS-95 精确值）
- 0°C 水的密度有两个：液态 999.84，固态 916.7。差 ΔV = (1/916.7 - 1/999.84) ×
  ρ_ice 的体积——更直接：V_ice/V_water = ρ_water/ρ_ice = 999.84/916.7 = 1.0907
  → 涨 9.07%

- Pauling 1935 的 R ln(3/2) ≈ 3.371 J/(mol·K)；Giauque 1936 实测约 3.41 ±
  0.20。修正项（next-nearest neighbor correlations）≈ 0.034 J/(mol·K)，让 Nagle
  1966 给出更精确的 ~3.41 J/(mol·K)。Pauling 一步近似 1% 内。

## 跨现象

- spin ice (Dy₂Ti₂O₇, Ho₂Ti₂O₇) → 同 R ln(3/2) 残余熵，磁单极有效激发
- Anderson 1956 已经将 ice rules 推广到 spin ice 模型
- amorphous ice (LDA / HDA), Mishima 1985；polyamorphic transition
- supercooled water 2nd critical point hypothesis (Poole-Sciortino-Essmann-Stanley
  1992 *Nature* 360:324) — 仍未定论
- silicon / GaAs / diamond / GaN 共享四面体几何，packing fraction 都是 0.34
