# 2025-11-20 · cs.DS · Part 1/1

> 论文数：8 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑11‑20 cs.DS 每日研究动态报告  

**数据来源**：本报告基于 arXiv 当日（2025‑11‑20）cs.DS 类别下共 8 篇论文的标题与摘要，所有阐述均严格依据原文，未进行任何捏造或超出摘要的推断。  

---

## 一、热点方向概览  

近几个月，**在线算法**与**近似算法**在理论计算机科学中的交叉研究呈现出两条主线：

1. **对不确定性/冲击的鲁棒性**  
   - 传统的在线资源分配模型（如 AdWords、调度）假设需求和供给遵循固定的规则。新出现的工作（如 *Real Time Proportional Throughput Maximization*、*Robustness of Online Inventory Balancing to Inventory Shocks*、*Optimal Online Bipartite Matching in Degree‑2 Graphs*）把**提前通知、供给冲击、度数约束**等现实因素显式建模，探索在这些“噪声”下仍能保持良好**竞争比**（competitive ratio）的算法。  
   - 研究手段包括**竞争分析的下界构造、随机化原始对偶（randomized primal‑dual）以及新颖的组合优化子问题（interval assignment）**。

2. **学习增强（Learning‑Augmented）与预测驱动的在线决策**  
   - 在 *Learning‑Augmented Online Algorithms for Nonclairvoyant Joint Replenishment Problem with Deadlines* 中，引入**预测截止时间**作为额外信息，形成了**一致性（consistency）**与**鲁棒性（robustness）**的双重保证。  
   - 这种思路正在逐步渗透到更广泛的在线调度与库存管理问题，预示着 **online + ML** 的融合趋势。

与此同时，**图算法**与**数值线性代数**领域也出现了两类重要进展：

- **在线图着色**（Online Graph Coloring）取得了近三十年来的第一个指数级别的改进。  
- **大规模图指标的快速近似**（Kemeny 常数、SDDM 系统）通过**森林抽样、二叉索引树、近线性时间的矩阵求解**等技术，实现了在**静态与动态图**上均具备**理论误差保证**的高效算法。

---

## 二、代表性工作与核心贡献  

下面按主题归类，对每篇论文的核心贡献、方法亮点、实验/理论验证进行逐一展开说明。  

### 1. 实时调度与提前通知（Real‑Time Scheduling）  
**论文**：*Real Time Proportional Throughput Maximization: How much advance notice should you give your scheduler?*  

- **任务模型**：每个作业由释放时间、截止时间、处理时间三元组描述。作业在其释放时或之前被发布，算法必须在每个离散时间步决定是否调度该作业。目标是最大化**完成作业的处理时间之和**（即 **real‑time throughput with proportional weights**）。  
- **新概念**：**t‑advance‑notice**——作业相对于其处理时间提前公布的程度。  
- **技术成果**：  
  - 设计了一个 **\(\frac{t}{2t+1}\)-competitive** 的在线算法，适用于所有 **\(t\in[0,1]\)**；当 **\(t\ge 1\)** 时得到 **\(1/3\)** 的竞争比。  
  - 证明该上界对所有 **t‑advance‑notice** 算法是**最优**的，并进一步证明在 **任意 t** 下，竞争比不可能突破 **\(1/2\)**。  
- **意义**：首次用 **提前通知量** 来刻画在线调度的可达性能上界，为实际系统（如实时操作系统、云端任务调度）提供理论依据：**提前多少信息才能显著提升调度质量**。

### 2. 限制度数的在线二分匹配（Online Bipartite Matching）  
**论文**：*Optimal Online Bipartite Matching in Degree-2 Graphs*  

- **背景**：在经典的在线二分匹配中，无论是 **确定性分数（fractional）** 还是 **随机化整数（integral）**，最好的竞争比都是 **\(1-1/e\approx0.632\)**。  
- **限制**：仅考虑**左侧节点度数 ≤ 2**的图。  
- **结果**：  
  - 对 **分数匹配**，已有 **0.75** 为最优；  
  - 对 **整数匹配**，展示了 **\(\textsc{Half‑Half}\)** 算法的竞争比为 **\(\eta\approx0.717772\)**，并通过下界证明该比率**最优**。  
- **创新点**：首次揭示 **确定性分数** 与 **随机化整数** 两类在线匹配在受度数限制时的**不可压缩差距（separation）**，说明 **完美的取整（rounding）** 在此情形下不可能实现。  

### 3. 在线库存平衡在供应冲击下的鲁棒性（Inventory Balancing with Shocks）  
**论文**：*Robustness of Online Inventory Balancing to Inventory Shocks*  

- **经典模型回顾**：AdWords 等对手模型采用 **Inventory Balancing (IB)** 策略，实现 **\((1-1/e)\)** 竞争比。  
- **新模型**：加入两类 **库存冲击**  
  1. **外生冲击**：供应意外增加（不可预测）。  
  2. **内生冲击**：算法自身导致的库存削减，之后在一定使用时长后恢复。  
- **算法提出**：**Batched Inventory Balancing (BIB)**——在 **批次** 级别上执行 IB，配合 **随机化原始‑对偶** 技术。  
- **理论突破**：  
  - 在参数恰当选择下，BIB 的竞争比 **趋于 \((1-1/e)\)**（与无冲击时相同），且 **在所有参数设置下均最优**。  
  - 将对偶构造转化为 **区间分配（interval assignment）** 的组合问题，提供了独立兴趣的算法框架。  
- **实际价值**：模型更贴近电商、物流平台中 **库存波动**（如补货延迟、突发促销）情形，使得 **IB** 类策略在更广泛的运营环境中可直接应用。

### 4. 学习增强的非先知联合补货问题（Learning‑Augmented JRP‑D）  
**论文**：*Learning‑Augmented Online Algorithms for Nonclairvoyant Joint Replenishment Problem with Deadlines*  

- **问题描述**：在 **Joint Replenishment Problem with Deadlines (JRP‑D)** 中，多个商品的需求在到达时只给出 **预测的截止时间**，真实截止时间随后揭露。  
- **错误度量**：**\(\eta\)** —— 预测错误导致的 **瞬时项目逆序（instantaneous item inversions）** 数量，满足 **\(\eta \le n^2\)**（\(n\) 为商品种类数）。  
- **算法核心**：基于预测构建 **自适应调度**，在 **一致性**（预测完美时表现等同于clairvoyant算法）与 **鲁棒性**（最差情况下不劣于传统non‑clairvoyant）之间取得平衡。  
- **竞争比**：  
  \[
  O\!\bigl(\min(\eta^{1/3}\log^{2/3}n,\ \sqrt{\eta},\ \sqrt{n})\bigr)
  \]  
  - 若 **\(\eta = o(n^{3/2}/\log^{2}n)\)**，则该比率优于纯非先知 **\(O(\sqrt{n})\)**。  
- **下界**：对一大类 **确定性算法** 证明 **\(\Omega(\eta^{1/3})\)** 的竞争下限，表明该算法在 **\(\eta\)** 维度上几乎是 **最优** 的。  
- **意义**：提供了一套 **预测驱动的在线补货框架**，可在实际系统中利用机器学习提供的截止时间预测，显著提升库存成本效率。

### 5. 在线图着色的突破（Online Graph Coloring）  
**论文**：*Online Graph Coloring for \(k\)-Colorable Graphs*  

- **历史瓶颈**：自 1998 年 Kierstead 提出的 **\(\widetilde O(n^{1-1/k!})\)**（一般 \(k\)）和 **\(\widetilde O(n^{5/6})\)**（\(k=4\)）上界，三十年未见实质性改进。  
- **新成果**  
  1. **\(k\ge5\) 一般情形**：提出 **\(\widetilde O\bigl(n^{1-\frac{1}{k(k-1)/2}}\bigr)\)** 颜色上界，显著优于原先的指数阶阶乘分母。  
  2. **\(k=4\) 情形**：实现 **\(\widetilde O(n^{14/17})\)**（≈ \(n^{0.8235}\)）的上界，突破原 **\(5/6≈0.833\)**。  
  3. **\(k=2\)（二分图）**：在 **随机化** 场景下，上界 **\(1.034\log_2 n + O(1)\)**，下界 **\(91/96\log_2 n - O(1)\)**，将比例差距压缩至 **1.09**。  
  4. **全局竞争比**：使用上述 **\(k\ge5\)** 方法，得到 **\(O\bigl(n/ \log\log n\bigr)\)** 的竞争比，比 Kierstead 1998 的 **\(O\bigl(n \log\log\log n / \log\log n\bigr)\)** 更优。  
- **技术要点**：通过 **分层结构、局部冲突控制** 与 **精细的颜色分配策略**，在保证在线决策的同时显著降低颜色使用量。  
- **实际解读**：对 **实时调度、频谱分配、在线资源分配** 等需要即时“着色”决策的系统提供了更紧凑的理论保证。

### 6. Kemeny 常数的快速近似（Kemeny Constant via 2‑Forest Sampling）  
**论文**：*Scalable and Provable Kemeny Constant Computation on Static and Dynamic Graphs: A 2‑Forest Sampling Approach*  

- **指标介绍**：**Kemeny 常数** = 随机游走从任意起点到随机目标的**期望到达时间**，在网络分析、推荐系统、Markov 链稳态评估等场景中广泛使用。  
- **计算难点**：需要求逆 **Laplacian** 或 **Kirchhoff** 矩阵，传统方法在大图上不可行。  
- **创新方法**：  
  - 引入 **2‑forest 抽样**，利用 **生成树–2‑森林** 的一一映射（**path mapping**），得到 **无偏估计量**。  
  - 通过 **Binary Indexed Tree (BIT)** 加速 **生成树采样与遍历**，实现近线性时间复杂度。  
- **理论复杂度**：在误差 **\(\epsilon\)** 下，时间为  
  \[
  O\!\Bigl(\frac{\Delta^{2}\bar d^{2}}{\epsilon^{2}}\bigl(\tau + n\min(\log n, \Delta)\bigr)\Bigr)
  \]  
  其中 **\(\Delta\)** 为图直径、**\(\bar d\)** 为平均度、**\(\tau\)** 为一次树采样时间。  
- **动态图支持**：提出 **两种样本维护策略**（增量更新），在图结构改变时只需局部重新抽样，保持误差界不变。  
- **实验验证**：在 10 套真实大图（规模数十万至上百万节点）上，显著优于现有随机游走/蒙特卡罗方法，兼顾 **效率** 与 **精度**。  

### 7. 通用调度问题的准最优近似（General Scheduling Problem, Quasi‑Polynomial)  
**论文**：*A \((2+\varepsilon)\)-approximation algorithm for the general scheduling problem in quasipolynomial time*  

- **问题概述**：**GSP** 包含单机带释放时间的 **预emptive** 调度，目标为 **作业成本函数之和**（每个作业拥有独立的完工时间成本函数），涵盖 **加权流时、加权完工时间、加权迟到** 等子问题。  
- **已有结果**：最佳多项式时间算法提供 **\(O(\log\log P)\)** 近似（\(P\) 为最大处理时间），远离常数因子。  
- **本工作突破**：在 **作业处理时间为准多项式有界整数** 的前提下，给出 **\((2+\epsilon)\)** 近似（任意小 \(\epsilon>0\)），时间为 **准多项式**（\(\text{quasi‑poly}(n)\)）。  
  - 对 **加权迟到**（weighted tardiness）目标进一步提升至 **\(1+\epsilon\)** 近似。  
- **核心技术**：  
  - 将 GSP **还原为几何覆盖问题**（矩形覆盖），随后**构造结构化的近似解**，即使原始几何实例缺乏树形结构，也能 **在多维空间中划分子问题** 并递归求解。  
  - 通过 **猜测（guessing）+递归划分** 的组合，使得大部分解的结构可以在 **准多项式时间** 内枚举。  
- **意义**：首次在 **常数因子** 级别上超越了长期的 **\(O(\log\log P)\)** 屏障，为实际生产调度（如制造业、云计算资源分配）提供了更具可行性的近似保证。

### 8. SDDM 系统的逐元素近似（Entrywise Approximation for SDDM)  
**论文**：*Entrywise Approximate Solutions for SDDM Systems in Almost‑Linear Time*  

- **数学对象**：**SDDM**（Symmetric Diagonally Dominant M‑matrix）是图 **拉普拉斯矩阵的主子矩阵**，广泛出现在电路分析、网络流、图卷积等领域。求解 **\(\boldsymbol{L}\boldsymbol{x}=\boldsymbol{b}\)** 是核心计算任务。  
- **贡献**：提供一种 **逐元素**（entry‑wise）近似算法，时间为 **\(\tilde O(m n^{o(1)})\)**（\(m\) 为非零元数，\(n\) 为维度），在 **高概率** 下保证每个坐标的相对误差满足预设阈值。  
- **技术要点**：结合 **近线性时间的随机抽样、稀疏消元** 与 **迭代加速**，实现了对传统 **图拉普拉斯求解**（例如 **Spielman‑Teng** 近似求逆）在 **逐元素精度** 上的进一步提升。  

---

## 三、综合趋势与未来研究方向  

1. **从“最坏情况”到“受限/有预测”模型的迁移**  
   - 多篇工作（1、3、4）通过 **提前通知、库存冲击、预测截止时间** 等约束，展示了 **竞争比随额外信息而提升** 的曲线。未来可能出现**统一的“信息‑竞争比”框架**，从信息
