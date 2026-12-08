# Day 13 Research Manifest — 为什么水结冰时体积会膨胀？

工作目录：`deep-articles/day-013-ice-expansion/`

## 主题

水从液态降到 0°C 时，密度从 ρ_water = 999.84 kg/m³ 跳到 ρ_ice = 916.7 kg/m³，
体积涨 9.07%。这件事在自然界绝大多数液体里反着来。要解释 9% 这个数和它之前的
4°C 密度极大值，必须回到水分子的几何（sp³ 杂化 + 氢键方向性 → 四面体配位 →
ice Ih 开放骨架）。

derivation 起点：用户指定**强制从第一性原理出发**——sp³ 杂化几何由 Pauli 不相容
+ 静电斥力推得，ice rules 由几何约束推得，残余熵由组合学推得，膨胀压力上限
由 Clausius-Clapeyron 在 Ih↔III 边界推得。

## 引文清单

| ID | 文献 / 数据源 | 用途 | 文件 |
|---|---|---|---|
| 01 | Bernal & Fowler 1933, *J. Chem. Phys.* 1:515 — ice rules | Layer 1/2/3 几何 | sources/01_bernal_fowler_1933.md |
| 02 | Pauling 1935, *J. Am. Chem. Soc.* 57:2680 — residual entropy R ln(3/2) | Layer 3 branch B | sources/02_pauling_1935.md |
| 03 | Bridgman 1912, *Proc. Am. Acad.* 47:441 — ice II-VI phase diagram | Layer 3 branch C, Layer 4 phase diagram | sources/03_bridgman_1912.md |
| 04 | Petrenko & Whitworth 1999, *Physics of Ice* (Oxford Univ. Press) | Layer 1/2/3/4 综合 textbook | sources/04_petrenko_whitworth.md |
| 05 | CRC Handbook 2024 — ρ_water(T), ρ_ice, T_fus, L_fus | Layer 4 数值 | sources/05_crc_water_data.md |
| 06 | Feistel & Wagner 2006, *J. Phys. Chem. Ref. Data* 35:1021 — IAPWS-06 ice Ih EOS | Layer 4 ice EOS / bulk modulus | sources/06_feistel_wagner_iapws06.md |
| 07 | Ramirez et al. 1999, *Nature* 399:333 — Dy₂Ti₂O₇ spin ice residual entropy | Layer 6 跨现象 | sources/07_ramirez_spinice_1999.md |
| 08 | Castelnovo, Moessner, Sondhi 2008, *Nature* 451:42 — magnetic monopoles in spin ice | Layer 6 跨现象 | sources/08_cms_2008_monopoles.md |
| 09 | Mishima & Stanley 1998, *Nature* 396:329 — supercooled water polyamorphism | Layer 6 open question | sources/09_mishima_stanley_1998.md |

## 关键数字溯源

| 量 | 数值 | 来源 |
|---|---|---|
| ρ_water (3.984°C) | 999.972 kg/m³ | CRC / IAPWS-95 |
| ρ_water (0°C, liquid) | 999.84 kg/m³ | CRC |
| ρ_ice Ih (0°C) | 916.7 kg/m³ | CRC / Feistel-Wagner |
| ΔV/V at 273 K | +9.07% | 本推导 (Eq. fig3 / Layer 4) |
| ice Ih lattice a | 4.518 Å (at 263 K) | Petrenko-Whitworth Table 2.1 |
| ice Ih lattice c | 7.356 Å | Petrenko-Whitworth Table 2.1 |
| ice Ih c/a ratio | 1.628 | derived |
| O–O nearest neighbor | 2.76 Å | Petrenko-Whitworth |
| sp³ tetrahedral angle | 109.47° = arccos(-1/3) | derived from cube diagonal |
| H-bond energy (water) | 5.0 kcal/mol ≈ 21 kJ/mol | Suresh & Naik 2000 + CRC |
| O–H covalent (gas H₂O) | 110 kcal/mol ≈ 460 kJ/mol | NIST WebBook |
| Pauling residual entropy | R ln(3/2) = 3.371 J/(mol·K) | Pauling 1935 |
| measured residual entropy | 3.41 ± 0.20 J/(mol·K) | Giauque & Stout 1936 |
| L_fus water | 334 kJ/kg = 6.01 kJ/mol | CRC |
| ice III triple-point T | 251.165 K | IAPWS Wagner 1994 |
| ice III triple-point P | 209.9 MPa | IAPWS Wagner 1994 |
| ice Ih bulk modulus K | 8.9 GPa (0°C) | Gammon et al. 1983 *J. Glaciology* |
| diamond cubic packing | π√3/16 ≈ 0.3401 | derived |
| RCP packing fraction | 0.634-0.640 | Scott 1962 / Berryman 1983 |

## 搜索 audit 日志

见 `searches.jsonl`（append-only JSONL）。

## 未找到权威来源

（待填）
