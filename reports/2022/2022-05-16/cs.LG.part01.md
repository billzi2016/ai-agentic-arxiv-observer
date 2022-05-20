# 2022-05-16 · cs.LG · Part 1/1

> 论文数：43 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022 年 5 月 16 日 cs.LG（机器学习）每日研究动态报告**  
（共 43 篇论文，全文基于摘要原文撰写，未进行任何推断或杜撰）

---

## 1. 本日热点方向概览  

| 方向 | 关键关键词 | 代表性论文（序号） |
|------|------------|-------------------|
| 训练方法与优化器 | Metropolis Monte‑Carlo、适应性 Monte‑Carlo、LM 与 BFGS、隐式网络、PINN 损失调节 | ①、⑤、⑧、⑩、③、④ |
| 可解释性 / 可信 AI | Trustworthy GNN、可解释模型、对抗提取、防御、层次化可视化 | ②、②4、②5、②8、②9、②0、②1、②4 |
| 强化学习新进展 | Munchausen、Primacy Bias、可达约束、攻击与防御、逻辑综合、一次性子目标、Tsallis‑KL、模仿学习 | ⑨、⑮、⑳、⑳1、⑳6、⑳2、⑳3、⑳4、⑳5 |
| 表征学习与理论分析 | 学习难度理论、Shapley 值收敛、Representation Manifold、\(\mathscr{H}\)‑一致性、二分类基本律 | ③、④、⑩、⑪0、⑬9 |
| 图神经网络 / 图学习 | Trustworthy GNN、Hyperdimensional Computing、化学 Transformer 压缩、DNA‑Encoded Library GNN | ②、②8、⑱8、④1 |
| 大规模 / 高维优化 | 高维贝叶斯优化、稀疏加性模型、分布式特征划分、联邦异常检测、物理‑感知网络 | ⑬、⑬6、⑬6、⑬9、⑭2 |
| 生成模型与对抗防御 | Diffusion‑Purify 对抗净化、Diffusion 逆过程梯度 | ⑦ |
| 时序预测 | 多尺度注意流、归一化流 | ⑪ |
| 其它应用 | Raman 放大、核物理数据增强、3D 点云持续学习、圆形数据 HDC、自动回归曲线拟合 | ⑬、⑳5、④0、⑰、⑳4、⑭1、⑭8、⑦5、⑦8 |

> **总体趋势**：本日论文呈现出 **“多元化 + 安全可信 + 高效训练”** 三大趋势：① 传统梯度下降之外的 **随机/二阶** 训练技术（Monte‑Carlo、LM、BFGS）得到系统性研究；② **可信 AI**（鲁棒性、可解释性、隐私、公平、能耗）从概念化走向方法论层面的综述和实证；③ **强化学习** 正在从 **安全/偏置**（Primacy Bias、可达约束）向 **新正则化**（Tsallis‑KL、q‑Munchausen）跨越。

下面分主题对每篇论文的核心贡献、方法要点、实验场景逐一展开。

---

## 2. 代表性工作按主题细分

### 2.1 训练方法与优化器  

| 序号 | 题目 | 核心贡献 / 方法特点 | 任务场景 / 实验 |
|------|------|----------------------|-----------------|
| **①** | **Training neural networks using Metropolis Monte Carlo and an adaptive variant** | - 将 **零温 Metropolis Monte Carlo** 视为最小化损失的优化器。<br>- 证明 MC 在参数规模大时并不必然失效，只在网络结构或激活极度异质时出现困难。<br>- 提出 **自适应 Monte Carlo (aMC)**：在采样步长上动态调节，以克服异质性导致的失败。<br>- aMC 能在梯度过小或过大（梯度消失/爆炸）时成功训练 **深度前馈网络** 与 **循环网络**。 | 与已有文献一致的实验表明：aMC 与 **梯度下降** 的最终精度相当，但收敛速度不一定更快。实验覆盖全连接网络、CNN、RNN。 |
| **⑤** | **Optimizing the optimizer for data driven deep neural networks and physics informed neural networks** | - 系统对比 **Adam、LM、BFGS、LBFGS** 四种优化器在 **小/中等规模网络**（参数数目从几百到上万）上的表现。<br>- 在 **sinc(10x)** 函数拟合任务中揭示：Adam、BFGS、LBFGS 对低振幅部分拟合困难。<br>- 在 **Burgers 方程** PINN 场景下，**Levenberg‑Marquardt (LM)** 能在机器精度内快速收敛，显著优于其他优化器。<br>- 进一步实验表明，要让 Adam 达到 LM 同等精度，需要网络深度与参数量 **约 26 倍**。 | 实验使用 **Keras/TensorFlow 2** 实现，函数拟合、1‑维PDE (Burgers) 以及若干小网络结构。 |
| **⑧** | **Gradient Descent Optimizes Infinite-Depth ReLU Implicit Networks with Linear Widths** | - 针对 **隐式网络**（层数无限、满足平衡方程的网络）提供 **收敛理论**。<br>- 引入 **标量缩放因子**，确保在训练全过程中隐式层权重矩阵处于 **良定** 状态。<br>- 在 **宽度 \(m = \Omega(N)\)**（线性随样本数）条件下，**梯度流 (GF)** 与 **梯度下降 (GD)** 均以 **线性速率** 收敛到全局最小点。 | 理论证明辅以合成数据实验，验证了收敛速率与宽度线性尺度的关系。 |
| **⑩** | **Manifold Characteristics That Predict Downstream Task Performance** | - 提出 **Representation Manifold Quality Metric (RMQM)**：通过对输入施加 **白噪声** 与 **PGD 对抗扰动**，记录每个样本在特征空间的移动距离与变化率。<br>- 对比 **自监督** 与 **完全监督** 预训练方法，发现前者的特征流 **变化幅度大且稳定**，对应更平滑的流形。<br>- 实验证明 **RMQM 与下游任务表现呈正相关**，可作为新型预训练评估指标。 | 在 CIFAR‑10 / ImageNet 预训练模型上执行噪声/PGD 实验，随后在线性分类、迁移学习任务上做相关性分析。 |
| **③** | **Exploring the Learning Difficulty of Data Theory and Measure** | - 从 **偏差‑方差** 视角给出 **学习难度** 的 **形式化定义**，并进一步定义 **easy / hard 样本**。<br>- 基于该定义推导出 **可计算的难度度量**，在实验中表现出对已有难度度量的 **显著优势**（在多因子对比实验中领先）。<br>- 探讨 **难度加权** 的性质，解释了若干经典 **样本加权** 方法的理论依据。 | 在多个公开数据集（图像、文本）上对比已有难度度量，显示新度量在 **提升模型鲁棒性** 与 **加速收敛** 方面的优势。 |
| **④** | **On the Convergence of the Shapley Value in Parametric Bayesian Learning Games** | - 将 **Shapley 值** 应用于 **参数化贝叶斯学习游戏**：特征是“参与者”，特征函数为 **后验‑先验 KL 散度**。<br>- 证明在正则条件下，两位玩家的 **Shapley 差值** 收敛到 **对数行列式 Fisher 信息矩阵** 的比例形式。<br>- 基于此提出 **在线协同学习框架**：只需 **Fisher 信息的一致估计** 即可实现 **渐近 Shapley 公平**，避免昂贵的 KL 计算。 | 在真实数据集上验证了框架的公平性与计算效率（对比传统 Shapley 计算成本）。 |

> **亮点**：① aMC 打通了 Monte‑Carlo 与深度网络的桥梁，为 **梯度不可得** 场景提供新解。② LM 在小网络 PINN 上的超高精度提示 **二阶优化器** 在物理感知学习中的潜在价值。③ 隐式网络的宽度线性要求为 **无限深度模型** 的理论设计提供了明确的尺度指引。

---

### 2.2 可解释性 / 可信 AI  

| 序号 | 题目 | 贡献要点 | 实验/评估 |
|------|------|----------|----------|
| **②** | **Trustworthy Graph Neural Networks: Aspects, Methods and Trends** | - 系统性 **六大维度**（鲁棒性、可解释性、隐私、公平、可追溯性、环境友好）综述 GNN 可信性研究。<br>- 解析六维之间的 **交叉关系**（如鲁棒性与公平性的冲突）。<br>- 给出 **研究路线图** 与工业落地方向。 | 综述论文，无新实验；提供大量文献表格、趋势图。 |
| **②4** | **Wasserstein t‑SNE** | - 用 **Wasserstein 距离** 替代传统欧氏距离，能够捕捉 **层级数据** 中单元内部分布形状。<br>- 单元层
