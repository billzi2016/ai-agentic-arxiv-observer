# 2025-04-23 · cs.LG · Part 1/1

> 论文数：55 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑04‑23 cs.LG 每日研究动态报告  

**总览**：本日共收录 55 篇 cs.LG（机器学习）论文，涵盖 **图表示学习、强化学习与自适应控制、物理驱动的神经网络、生成模型（尤其离散‑扩散与大模型）、联邦学习与隐私、可解释性与公平、持续学习与鲁棒性、以及大模型推理加速** 等热点。下文按主题聚类、先概括共性，再逐篇展开核心贡献、技术要点、实验设置与主要发现，力求让非专业读者也能把握每项工作的创新点与实际意义。

---

## 1. 图结构与图神经网络（GNN）新范式  

### 1.1 代表性工作  

| 编号 | 题目 | 核心创新 | 任务/实验 | 主要结论 |
|------|------|----------|-----------|----------|
| **[1]** | Disentangled Graph Representation Based on Substructure‑Aware Graph Optimal Matching Kernel Convolutional Networks | 引入 **Graph Optimal Matching Kernel (GOMK)** 作为卷积算子，用 **子图‑到‑过滤器的 Hilbert 空间映射** 实现结构因子“解耦”。 | 图模式挖掘、图分类（化学分子、社交网络） | 在解释性和精度上均超越现有 disentangled GNN，能直接定位对预测贡献最大的子结构。 |
| **[24]** | Simple Graph Contrastive Learning via Fractional‑order Neural Diffusion Networks | 使用 **分数阶微分方程 (FDE)** 生成多视图编码，省去数据增强和负样本；通过调节阶数实现 **局部‑全局视图自适应**。 | 未标注图表示学习（节点分类、图分类） | 在同质/异质图上取得 SOTA，且训练仅需单一模型、无负样本。 |

### 1.2 细节解析  

1. **子结构感知的核卷积（[1]）**  
   - **思路**：将每个节点的邻近子图视作“结构因子”，并通过可学习的 **图过滤器**（同样是子图）计算 **最优匹配相似度**（即 GOMK）。  
   - **可微分性**：传统图核要么不可微，要么粗糙匹配。GOMK 通过局部对应（optimal matching）保证梯度信息完整，兼顾精度与可训练性。  
   - **解耦**：投影到任务优化过滤器后，每个子图得到独立的表征，提升解释性——实验显示可以直接可视化关键环结构。  

2. **分数阶扩散对比学习（[24]）**  
   - **核心**：将图卷积层换成 **学习的分数阶微分算子**，阶数 α∈(0,2] 控制信息扩散速率。不同 α 产生的编码视为不同“视图”。  
   - **无需负样本**：采用 **InfoNCE‑Free** 的自监督目标，仅对同一图的多视图进行正向对齐。  
   - **实验**：在 Cora、PubMed、ogbn‑arxiv、ogbn‑proteins 等数据集上，平均提升 3–5% F1，尤其在异质图 (heterophilic) 上表现显著。  

### 1.3 趋势与展望  

* **从全局图到局部子结构**：GOMK 的子图‑过滤器匹配表明未来 GNN 可能更多聚焦“结构因子解耦”，提升可解释性。  
* **微分算子驱动的视图生成**：分数阶扩散展示了 **内生视图生成** 的可行性，暗示后续可将其他物理微分算子（如随机游走）嵌入对比学习框架。  

---

## 2. 强化学习（RL）在非平稳、物理驱动与自适应控制中的突破  

### 2.1 代表性工作  

| 编号 | 题目 | 创新点 | 任务/实验 | 关键表现 |
|------|------|--------|-----------|----------|
| **[2]** | Natural Policy Gradient for Average Reward Non‑Stationary RL | 首个 **模型‑free** 的 **自然演员‑Critic (NS‑NAC)**，采用 **重启探索 + 变学习率自适应**；给出 **动态 regret** 上界 $\tilde O(|S|^{1/2}|A|^{1/2}\Delta_T^{1/6}T^{5/6})$。 | 时间变动的 MDP（奖励 / 转移概率随时间漂移） | 实验验证在离散 GridWorld 与连续控制任务中，动态 regret 与理论匹配，且对变化响应快。 |
| **[22]** | PIN‑WM: Learning Physics‑INformed World Models for Non‑Prehensile Manipulation | 将 **可微分物理仿真** 融入 **world‑model**，仅需少量 “few‑shot” 交互轨迹；结合 **Gaussian Splatting** 视觉观察，无显式状态标注。 | 推箱子 / 推杆机器人实验（仿真 + 实体） | 与传统模型‑基 RL 相比，成功率提升 22%，Sim‑to‑Real 迁移误差下降 35%。 |
| **[33]** | Hybrid Reinforcement Learning and Model Predictive Control for Adaptive Control of Hydrogen‑Diesel Dual‑Fuel Combustion | **RL‑adjusted Reference** 与 **ML‑MPC** 结合：RL 负责在环境漂移时动态调节 MPC 的负荷跟踪参考；MPC 始终保证安全约束。 | 发动机燃烧测试，燃料压力扰动 | 在 0.57 bar RMS 误差的基线上，加入 RL 后降至 0.44 bar，且未出现安全违规。 |

### 2.2 方法细节  

1. **NS‑NAC（[2]）**  
   - **自然梯度** 通过 Fisher 信息矩阵近似实现，兼具滚动优化的稳健性。  
   - **重启机制**：当累计梯度变化超过阈值时，自动重新初始化策略网络，以快速适应环境突变。  
   - **学习率解释**：将学习率视为对 **环境变化幅度 Δ_T** 的自适应因子，理论上实现了对 **时间变动** 的自动调节。  

2. **PIN‑WM（[22]）**  
   - **物理感知的世界模型**：用 **可微分刚体动力学**（Symplectic integrator）生成预测的状态分布，随后通过 **神经渲染 (Gaussian Splatting)** 与视觉图像对齐。  
   - **数字孪生 (Digital Cousins)**：在学习到的 PIN‑WM 上随机扰动物理参数，生成多个 “兄弟模型”，提升了 Sim‑to‑Real 的鲁棒性。  

3. **Hybrid RL‑MPC（[33]）**  
   - **安全层**：MPC 保证所有控制指令满足硬件/安全约束；  
   - **适应层**：RL 通过 **Actor‑Critic** 学习一个 **reference 调整器**，在燃料压力不匹配情况下对 MPC 的目标轨迹进行细微修正。  

### 2.3 趋势与展望  

* **自然梯度与自适应学习率** 正成为非平稳 RL 的理论支柱。  
* **物理感知的 world‑model** 正向 “少样本 + Sim‑to‑Real” 方向迈进，未来可能在机器人、航空等高安全需求场景普遍采用。  
* **RL 与 MPC 的混合** 已展示在真实工业系统中兼顾 **安全性** 与 **自适应性**，预计会有更多基于多模态约束的混合方案出现。  

---

## 3. 可解释与公平：从模型透明到数据层面的公正  

### 3.1 关键论文  

| 编号 | 题目 | 核心贡献 | 任务/实验 | 主要发现 |
|------|------|----------|-----------|----------|
| **[3]** | MAGIC: Near‑Optimal Data Attribution for Deep Learning | 将 **元微分** 与 **经典 infinitesimal jackknife** 融合，得到 **近似最优** 的训练样本影响度量。 | CIFAR‑10 / ImageNet 训练数据去除实验 | 估计与真实删减影响的相关系数提升至 0.94（原方法 ~0.6）。 |
| **[5]** | iTFKAN: Interpretable Time Series Forecasting with Kolmogorov‑Arnold Network | **模型符号化** + **Kolmogorov‑Arnold 抽象**，实现预测背后因果解释；加入 **先验知识注入** 与 **时频协同学习**。 | 电力负荷、交通流预测 | 与黑箱 LSTM 相比，MAE 下降 8%，并提供模块化解释图。 |
| **[14]** | Leveraging Noisy Manual Labels as Useful Information … | 证明 **噪声标签** 可视为难度信息，用于 **ADMM 并行** 的 **Penalized Logistic Regression** 变量选择。 | 大规模医疗 / 金融二分类 | 在 12 个真实数据集上，变量选取的 F1 提升 12%，并保持模型可重现性。 |
| **[18]** | Representation Learning via Non‑Contrastive Mutual Information | 将 **Spectral Contrastive Loss** 变形为 **非对比式 MINC**，保留互信息结构、去除对偶样本比较。 | ImageNet 预训练 | Top‑1 精度提升 1.2% 相比 BYOL，且批大小可降至 64。 |
| **[39]** | Safety Pretraining: Toward the Next Generation of Safe AI | **四阶段安全预训练**（过滤‑重写‑拒绝‑标记），在不牺牲原始任务性能的前提下降低攻击成功率至 8.4%。 | 多平台 LLM 安全基准 | 与 RLHF‑only 方法相比，安全指标提升 2‑3 倍。 |
| **[44]** | Whence Is A Model Fair? Fixing Fairness Bugs via Propensity Score Matching | **FairMatch**：在测试集上使用 **倾向评分匹配** 形成 “公平子集”，并对未匹配样本做 **概率校准**。 | UCI Adult、German Credit | 对比传统后处理，公平差距 ↓ 45%，整体准确率基本不变。 |

### 3.2 方法亮点  

1. **MAGIC（[3]）**  
   - **Meta‑gradient** 计算影响度：利用 **higher‑order 自动微分** 直接求解模型对每条训练样本的梯度贡献，再线性化得到 **近似删减影响**。  
   - **近似最优**：在凸树模型下可证明误差上界为 O(1/n)，实验验证在非凸深度网络上仍保持高相关性。  

2. **iTFKAN（[5]）**  
   - **Kolmogorov‑Arnold 网络**：把任意多元连续函数分解为单变量函数的叠加，网络结构可直接映射到 **解释性符号**（如“季节‑趋势‑噪声”）。  
   - **先验注入**：利用业务规则（如 “工作日‑周末”）以 **门控机制** 强化网络对已知模式的学习。  

3. **FairMatch（[44]）**  
   - **倾向评分匹配**：在测试集层面构造 “公平对照组”，通过 **阈值调节** 对不同子群实现局部公平。  
   - **概率校准**：对无法匹配的样本使用 **贝叶斯校准**，保证整体预测分布不被破坏。  

### 3.3 趋势  

* **从模型层面到数据层面的公平/安全**：安全预训练、倾向评分匹配等手段显示 **数据治理** 正成为提升模型可靠性的关键环节。  
* **高效可解释推断**：MAGIC 与 iTFKAN 代表了 **梯度导向的解释** 与 **结构化（函数分解）解释** 的双向趋势，未来可期待更多 **可解释‑可训练** 的统一框架。  

---

## 4. 生成模型与扩散模型的深化  

### 4.1 关键论文  

| 编号 | 题目 | 创新点 | 应用场景 | 结果概览 |
|------|------|--------|----------|----------|
| **[4]** | Target Concrete Score Matching (TCSM) | 直接在 **干净数据空间** 估计目标分布的 **Concrete Score**，统一预训练、奖励微调、知识蒸馏。 | 离散文本/语言建模 | 在 WikiText‑103 上，PPL 与现有离散 diffusion 相持平或更好。 |
| **[12]** | Hyformer: Joint Molecule Generation & Property Prediction | **交替注意力** + **联合预训练**，实现生成‑预测双任务协同。 | 药物设计（抗菌肽） | 条件采样成功率 ↑ 14%，OOD 属性预测误差 ↓ 22%。 |
| **[13]** | Hyper‑Transforming Latent Diffusion Models | **Transformer‑based Hypernet** 生成 **Implicit Neural Representation (INR)** 参数；提出 **hyper‑transforming**（仅微调解码器）策略。 | 图像/3D 形状生成 | 与 MLP‑hypernet 相比，参数量同等下质量提升 6%（FID）。 |
| **[25]** | QAOA‑PCA | 用 **PCA** 为 **QAOA** 参数空间降维
