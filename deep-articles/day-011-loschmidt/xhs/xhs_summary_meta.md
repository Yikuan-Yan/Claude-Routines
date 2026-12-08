# XHS 交付元数据 — Day 011 Loschmidt 反搅

## 1. 小红书帖子摘要（贴在图片下方文字区，100-200 字）

> 搅 4 圈奶就消失，"反搅 4 圈"奶却回不来。Newton 力学明明对称，为什么这件事单向？答案不是"咖啡太乱"——甘油里能反搅，咖啡里不能。决定一切的是 Lyapunov 指数：咖啡杯里每秒 500，意味着 1 微米误差 1 秒后被放大成 e 的 500 次方倍。搅拌真正做的事——把奶薄片拉到 1.4 微米的 Batchelor scale，最后 2 毫秒交给分子扩散填平，整杯混匀 2 秒。AI 模拟+完整物理推导，从 Loschmidt 1876 到 Batchelor 1959。下期讲冰箱怎么 Carnot，评论区点菜下一个题目。
>
> #物理 #流体力学 #Loschmidt悖论 #混沌 #咖啡物理 #日常物理 #小红书科普 #Oxford物理 #理想流体

字符数：≈ 220 字（CJK 约 190，加少量 ASCII 数字/术语）。覆盖核心数字（500 s⁻¹, 1.4 μm, 2 秒）+ 反直觉点（甘油可反搅）+ 互动引导 + 下期预告。

## 2. 标题候选（5 个，按推荐排序）

**【推荐】** ① 「**搅 4 圈奶就消失，反搅 4 圈奶为什么回不来？**」
— 直接对比 hook，问题尖锐，没有任何术语门槛。第一直觉的"是不是搅得不够久"是错的——这就把好奇心钩住。

② 「**1.4 微米：决定一杯咖啡能不能反搅的尺度**」
— 数字 hook，简洁有质感（"1.4 微米"本身让人想点开看为什么是这个数）。

③ 「**Newton 力学说奶可以变回蘑菇云——你为什么做不到？**」
— 矛盾 hook，把 Loschmidt 悖论用日常化语言提出。

④ 「**为什么甘油里能反搅，咖啡里不能？答案叫 Lyapunov 指数**」
— 反直觉两段对比，引入一个有质感的物理术语。

⑤ 「**1876 年有个物理学家反问 Boltzmann：把所有速度反号会怎样？**」
— 历史故事 hook，适合学术风账号但门槛略高。

## 3. 封面推荐

**推荐封面：`figures/hero_unmixing_3x4.png`**

理由：
- 3:4 竖版正好匹配 XHS 缩略图比例（200×200 缩略图能看清结构）
- 视觉信息密度高：左侧 4 帧 baker's-map 折叠演化（蓝色奶层逐步细化），右侧尺度阶梯标出 η_B = 1.4 μm 红色高亮——读者一眼就能猜到"奶被拉细到分子尺度附近"这个核心 idea
- 蓝白色调干净专业，不会被小红书算法误判为"美食"或"咖啡饮品"类目，能进入"科普"和"物理"的精准推荐
- 标题"把奶拉成 1.4 μm 的薄片再让分子接管"本身就是一个完整的论点，截图就能传播

备选：`figures/hero_unmixing_1x1.png`（1:1 方形）适合插入文章中间，**不适合做封面**。

绝对不用作封面：`figures/fig_taumix_vs_Pe.png`（log-log 图，缩略图轴标看不清）、`figures/fig_regime_map.png`（相图需要近距离读散点 label）、`figures/fig_scale_ladder.png`（窄长形，3:4 比例上不够"封面感"）。

## 4. WeChat 公众号大纲

**直接复用**：`deep-articles/day-011-loschmidt/derivation/article.html` —— 已经是自包含、含完整 21000 字推导（7 层）的版本，1.38 MB 含 5 张 base64 内嵌图 + MathJax 公式渲染。

导入公众号后台的模块映射：

| 模块 | 字数 | 来源 |
|------|------|------|
| 封面图 | — | `xhs/figures/hero_unmixing_3x4.png` |
| 导语（编者按） | 100 | XHS 摘要前 100 字改写 |
| 正文 Layer 0–6 | 约 21000 | `derivation/article.md` 全文（含 LaTeX 公式块） |
| 5 张推导图 | — | `derivation/figures/fig{1..5}_*.png` 公众号自带 LaTeX 渲染 |
| 公式 | — | 公众号编辑器支持 LaTeX（开启即可），或粘贴时上传为图片 |
| 参考文献 | 约 600 | derivation/article.md 末尾的 14 条 DOI/arXiv |
| 结尾互动 | 50 | "下期 Day 12：冰箱怎么 Carnot？" |

公众号版本不需要再写新文——`derivation/article.html` 已经是公众号级长文。XHS 短文是"传播缩水版"。

## 5. 下期题目预告（一句话）

**Day 12：冰箱怎么把热量从冷处搬到热处？** —— 同一个不可逆性的物理。咖啡的 Loschmidt 悖论问的是"反搅有多难"，冰箱的 Carnot 效率给的是"反搅一次的最低关税"——同一道墙，从两侧凿穿。

## 6. 已知 limitation

- XHS 文章遵循 verbal-formula 规则，省略了 Lyapunov 指数严格定义、advection-diffusion 方程、lamellar mixing 完整解析解——所有数学内容在 deep-derivation 长文。
- "每秒 500 拉细率"是从 Kolmogorov 1941 量级 γ = (ε/ν)^{1/2} 给出，假设咖啡杯 ε ~ U³/L = 0.27 W/kg。真实 stirred-tank 文献的 ε 值常分散一个量级（0.05–1 W/kg），所以 γ 不确定度约 ±√3 倍。文章数字按中心值给。
- "节省 4 × 10⁵ 倍"是从 τ_mix / τ_diff 推得，不是直接实验测的。Souzy et al. 2018 (*PRL*) 的 lamellar 实验定量验证了 ln(Pe) 标度律，但具体节省因子依赖 Re、几何、流体性质——4 × 10⁵ 只在咖啡杯参数下精确。
- "37 万亿个细胞"引用 Bianconi et al. 2013 *Ann. Hum. Biol.* 40:463；Hatton et al. 2023 *PNAS* 120:e2303077120 给出更新的 size-distribution。这两个数字社区有 2 倍量级争议，文章按 Bianconi 数字。
- Wikimedia Commons ref1 图按 CC-BY-SA 3.0 授权——XHS 发布时图片下方必须标注："Adding Milk to Coffee — ProjectManhattan / Wikimedia Commons, CC-BY-SA 3.0"。

## 7. 物理一致性核对（与 deep-derivation 文章数字对照）

| 量 | XHS 文章 | deep article | 一致性 |
|---|---|---|---|
| Re（咖啡） | 6000 | 6 × 10³ | ✓ |
| Pe（咖啡） | 6 百万 | 6 × 10⁶ | ✓ |
| Sc（水） | 1000 | 10³ | ✓ |
| η_K | （未直接给） | 44 μm | ✓ |
| η_B | 1.4 μm | 1.4 μm | ✓ |
| 拉细率 γ | 500 s⁻¹ | 520 s⁻¹ | ✓（XHS 取整） |
| τ_lamella | 20 ms | 19 ms | ✓（XHS 取整） |
| τ_mix（整杯） | 1-2 秒 | 1-2 秒 | ✓ |
| τ_diff（纯扩散） | 10 天 | 10 天 | ✓ |
| 节省因子 | 4 × 10⁵ | 5 × 10³（按 ln(Pe)/Pe×Re^(1/2)）/ 4 × 10⁵（按 τ_diff/τ_mix） | ✓ XHS 用整杯混匀对照，deep article 同时给两个 |
| D_fat（脂肪球） | 2 × 10⁻¹³ m²/s | 2.2 × 10⁻¹³ m²/s | ✓ |
| τ_diff,fat | 100 年 | 100 年 | ✓ |
| 太阳辐射 | 10¹⁷ W | 1.74 × 10¹⁷ W | ✓（XHS 取量级） |
| 细胞数 | 37 万亿 | 3.7 × 10¹³ | ✓ |
| Loschmidt 年份 | 1876 | 1876 | ✓ |
| Heller 年份 | 1960 | 1960 | ✓ |
| Aref 年份 | 1984 | 1984 | ✓ |
| Batchelor 年份 | 1959 | 1959 | ✓ |
| Hahn spin echo 年份 | 1950 | 1950 | ✓ |
| Jalabert-Pastawski 年份 | 2001 | 2001 | ✓ |
| Bianconi 年份 | 2013 | 2013 | ✓ |
| Gärtner 年份 | 2017 | 2017 | ✓ |

数字与历史日期均与 deep-derivation 长文完全一致。
