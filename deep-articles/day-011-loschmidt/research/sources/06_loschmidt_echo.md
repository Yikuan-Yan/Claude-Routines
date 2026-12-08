# Source 06: Loschmidt echo 与量子混沌

## 主引用（鼻祖工作）
Jalabert, R. A. & Pastawski, H. M. *Environment-Independent Decay of the Loschmidt Echo*.
Physical Review Letters **86**, 2490–2493 (2001).
DOI: 10.1103/PhysRevLett.86.2490

**核心结果**：对于经典混沌系统对应的量子哈密顿量，做"前向演化 U(t) + 反向演化 U⁻¹(t) 但带微扰 V"，
回归忠诚度 M(t) = |⟨ψ| U†(t) e^{iVt} U(t) |ψ⟩|²。

两个区域：
- 弱微扰：M(t) ~ exp(-Γ t)，Γ 由 Fermi golden rule 决定（依赖微扰强度）
- 强微扰：M(t) ~ exp(-λ t)，λ = 经典 Lyapunov 指数（**独立于微扰强度**）

两区域转折由 Γ_FGR = λ 给出。

## 综述引用
Goussev, A., Jalabert, R. A., Pastawski, H. M. & Wisniacki, D. A. *Loschmidt echo*.
Scholarpedia **7**, 11687 (2012). [PMC4855404]

## 关键事实
- "Loschmidt echo" 名字直接致敬 Loschmidt 1876 年对 Boltzmann H-theorem 的反对意见
- echo 衰减率 = Lyapunov 指数 这一结论连接了**经典混沌**与**量子热化**
- 实验验证：NMR multi-spin systems（Pastawski/Levstein/Usaj 等 1990s-2000s）
- 近年冷原子 / Trapped-ion 实验：Sanchez et al. 2020 (PRX); Garttner et al. 2017 (Nature Physics)
  ——这些**真实存在**的实验，不是旧版 day-11 那个被 fact-check 删掉的 "Bakr 2024"

## 用在文章哪里
- Layer 6 跨现象（量子版本的咖啡反搅）
- 明确归属：Loschmidt echo 与 Lyapunov 衰减的连接由 Jalabert-Pastawski 2001 PRL 建立

## 旧版错误
旧版写 "冷原子实验（2024 年 Bakr 组）已经在偶极相互作用的多体自旋系统里观察到"
——fact-check 后改为模糊表述 "近年的冷原子和 NMR 多自旋实验"。新版可以引 Sanchez 2020 PRX
等真实存在的实验。

## 访问日期
2026-05-26
