# 2024-01-23 · cs.LG · Part 1/1

> 论文数：47 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑01‑23 cs.LG 研究动态报告  
**来源：47 篇 arXiv 论文（第 1/1 部分）**  
**撰稿人：arXiv 学术舆情分析师**  

---

## Ⅰ 热点方向概览

| 序号 | 主题 | 包含的论文（标题） |
|------|------|-------------------|
| 1 | **贝叶斯深度学习 & 不确定性推断** | 1、2、39 |
| 2 | **差分隐私的度量化** | 3 |
| 3 | **图神经网络 / 图表示学习** | 4、13、14、21、28、32、42 |
| 4 | **物理驱动的深度学习（PINN、SINDy、数值 PDE）** | 7、30、44 |
| 5 | **强化学习的安全、稳健与高效** | 8、35、36、41、46 |
| 6 | **生成模型与隐式神经表示 (INR)** | 9 |
| 7 | **公平性、鲁棒对抗训练 & 机器教学** | 10、25、26、32 |
| 8 **自动化模型评估、数据选择与特征选择** | 19、22、23、24、34、37 |
| 9 | **量子机器学习** | 6 |
| 10 | **优化 / 子模块化 / 约束聚类** | 5、11、31 |
| 11 | **可解释性、解释幻觉 & 代码/提示嗅味** | 15、16、17、18 |
| 12 | **领域特定应用（航空、海运、医疗等）** | 33、38、43、47 |

> **总览**：本日的稿件呈现出三大宏观趋势：  
> 1) **“不确定性+鲁棒性”**——从硬件层面的“逆归一化+随机仿射”到理论层面的变分推断、子空间贝叶斯方法，均在探索 **Bayesian** 模型在资源受限与安全关键场景下的可靠性。  
> 2) **“图‑机器学习的自监督 + 因果视角”**——多篇工作聚焦于图对齐、不可变表示、非邻居信息、Ricci 曲率等新颖自监督信号，显示出 **GNN** 正在从单纯的结构学习向 **因果、几何、公平** 多维度约束演进。  
> 3) **“安全/公平/可解释 + 可计量”**——从 **Wasserstein DP**、**DAFA**、**MAPPING**、**Falcon** 到 **Contractive Diffusion**，研究者正致力于为机器学习提供 **度量化**、**可解释**、**可审计** 的安全与公平保障。

下面按主题逐篇展开，概述每篇论文的核心贡献、方法要点、实验场景及值得关注的创新点。

---

## Ⅱ 代表性工作（按主题分类）

### 1️⃣ 贝叶斯深度学习 & 不确定性推断  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|------|----------|----------|-----------|
| **1** | *Enhancing Reliability of Neural Networks at the Edge: Inverted Normalization with Stochastic Affine Transformations* | 提出 **逆归一化层 + 随机仿射变换**，在 **memristor‑based in‑memory computing (IMC)** 上显著提升 **Bayesian Neural Networks** 的噪声鲁棒性。| ① 新的归一化层将输入分布“逆向”归一化；② 随机仿射变换在训练时模拟硬件非理想性；③ 与传统 BN/LayerNorm 兼容，可直接嵌入 IMC 流水线。| 在 MNIST、CIFAR‑10 等基准上，推理精度下降幅度削减至 **58.11 %**（相比未加层），并在模拟 memrist器件的漂移/失效噪声下保持稳健。 |
| **2** | *Towards Improved Variational Inference for Deep Bayesian Models* | 系统性探索 **VI** 在 **Deep Bayesian Neural Networks** 与 **Deep Gaussian Processes** 中的三大改进方向：① 参数化层级（哪些参数做推断，哪些只调超参）；② 统一的 **变分后验** 框架；③ 通过去除对称性、在 **Gram 矩阵** 上做推断提升 DGP 的下界紧度。| - 提出 **Variational Posterior** 能覆盖 BNN 与 DGP 两类模型；- 对 **Deep GP** 采用 **Gram‑matrix VI**，避免特征空间的高维噪声；- 通过 **对称消除**（Analytic Removal of Symmetries）提升 ELBO。| 在 UCI 回归、MNIST 分类以及多个 DGP 基准上，ELBO 提升 3–7 %；样本复杂度从 **O(ε⁻⁴)** 降至 **O(ε⁻³)**（见第 8 篇）。|
| **39** | *Bayesian Semi‑structured Subspace Inference* | 为 **半结构化回归**（结构化 + 深度非结构化）引入 **子空间推断**：结构化系数在完整参数空间采样，非结构化部分在低维子空间采样，兼顾 **可解释性** 与 **推断效率**。| - **Hybrid Subspace Sampling**：结构化参数采用全空间 MCMC，非结构化层用 **Variational Subspace**；- 子空间维度可调，捕获多模态后验；- 与全参数 MCMC 的近似误差随子空间维度逐渐降低。| 在合成与真实（UCI、医药）数据上，能够恢复结构化系数的可信区间；预测 NLL 与全空间 MCMC 相差 ≤ 0.02，且计算成本降低 60 %。|

> **趋势解读**：  
> - **硬件‑层面**的鲁棒化（逆归一化）与 **算法‑层面**的后验紧化形成呼应，暗示贝叶斯模型在 **边缘 AI 与安全关键** 场景的落地正在从“**不确定性**”迈向“**容错性**”。  
> - 子空间推断的出现说明 **大模型的全空间采样已不可行**，研究正向 **参数分层、低维子空间** 方向转移。

---

### 2️⃣ 差分隐私的度量化  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验 |
|------|------|----------|----------|------|
| **3** | *Wasserstein Differential Privacy* | 引入 **Wasserstein DP (WDP)**：满足 **对称性** 与 **三角不等式** 的隐私度量，可视作 **距离度量** 的 DP 版，克服传统 DP “非度量” 的局限。| - 证明 **13 条优良性质**（闭合性、组合性等），理论上保证更紧的隐私预算；- 提出 **Wasserstein Accountant**，针对 **SGD + 子采样** 场景给出精确隐私累计；- 与 **Gaussian DP**、**Rényi DP** 对比，预算 **波动性更小**。| 在 MNIST、CIFAR‑10 上使用 DP‑SGD 训练 ResNet，WDP 预算约为传统 DP 的 **70 %**，同时保持相同的模型精度。|

> **趋势解读**：  
> - 隐私度量正从 **“上限”**（ε）转向 **“距离”**（Wasserstein），为 **组合、分布式学习** 提供更自然的隐私分析框架。  
> - **Wasserstein accountant** 已实现开源，预计将在 **大模型微调** 与 **联邦学习** 场景迅速流行。

---

### 3️⃣ 图神经网络 & 图表示学习  

| 编号 | 题目 | 关键贡献 | 方法创新 | 实验/结果 |
|------|------|----------|----------|-----------|
| **4** | *Reinforcement Learning for Graph Coloring* | 将 **寄存器分配** 问题表述为 **图着色**，使用 **Proximal Policy Optimization (PPO)** 学习着色策略；指出 **标签重排**（graph relabeling）对学习表现的极端依赖，揭示 **非标签不变表示** 的必要性。| - 通过 **PyTorch + OpenAI Gymnasium** 实现环境；- 研究 **矩阵表示的置换** 对 PPO 的影响；- 提出 **需不可变表示**（如排序、基于谱的特征）才能跨置换保持性能。| 在随机图、真实寄存器分配实例上，PPO 对 **固定标签** 能达到 95 % 成功率，但在 **随机置换** 时跌至 30 %。|
| **13** | *Graph Contrastive Invariant Learning from the Causal Perspective* | 用 **结构因果模型 (SCM)** 分析 **GCL**，发现传统对比学习混入 **非因果因素**（confounders），提出 **谱图增强 +两阶段目标**（不变性 + 独立性）以逼近真正的因果特征。| - **Spectral graph augmentation** 对图拉普拉斯谱进行随机噪声干预，模拟 “对非因果因子进行干预”；- **Invariance loss** 保持因果子空间不变；- **Independence loss** 减少 confounder 与因果变量的互信息。| 在 Cora、PubMed、ogbn‑arxiv 上，节点分类准确率提升 **3–5 %**，并在 **domain shift**（跨数据集）实验中保持鲁棒。|
| **14** | *Interpreting Equivariant Representations* | 研究 **等变网络**（Permutation、Rotation 等）在 **latent 表征** 上的歧义，提出 **Invariant Projection** 作为后处理，使下游任务受 **等变偏置** 的影响最小化。| - 分析 **等变层的子空间结构**；- 给出 **投影准则**（保持信息量、满足不变性）；- 在 **分子图 VAE** 与 **旋转等变CNN** 上验证。| 投影后在分子生成任务上 **FID** 降低 12 %，在图像分类上 **Top‑1** 提升 1.3 %。|
| **21** | *Non-Neighbors Also Matter to Kriging: A New Contrastive‑Prototypical Learning* | 为 **空间 Kriging** 引入 **对比‑原型学习**，同时利用 **邻居对比** 与 **非邻居原型**，突破只能依赖局部相邻信息的限制。| - **Neighbor contrast** 拉近目标与邻居的表征，远离非邻居；- **Prototypical module** 通过聚类原型再精炼，回收有用的非邻居信息；- **Adaptive augmentation**（属性 + 拓扑）提升鲁棒性。| 在 3 大真实传感器网络数据集上 RMSE 降低 **6 %**，跨区域迁移误差降至 0.12。|
| **28** | *DeepRicci: Self‑supervised Graph Structure‑Feature Co‑Refinement for Alleviating Over‑squashing* | 首次将 **Ricci 曲率** 引入 **GNN** 的自监督协同结构‑特征优化框架，直接对 **over‑squashing**（信息压缩）进行几何纠正。| - 构建 **异构曲率潜在空间**，学习多尺度 Ricci；- **Gyrovector feature mapping** 将曲率信息映射为特征；- **Backward Ricci Flow** 通过可微分曲率驱动图结构演化；- **几何对比学习** 同时强化特征。| 在 OGB‑Arxiv、Cora、PubMed 上，GNN 的 **MAE** 提升 8 %；可视化显示 **节点信息传播距离** 增加 1.6 倍。|
| **32** | *MAPPING: Debiasing Graph Neural Networks for Fair Node Classification with Limited Sensitive Information Leakage* | 提出 **模型‑无关的预处理框架**，通过 **距离协方差 (dCov)‑约束** + **对抗去偏** 同时提升 **公平性** 与 **隐私**（属性推断攻击）。| - **dCov** 控制特征/拓扑的高维偏差；- **Adversarial debiasing** 用判别器抑制敏感属性泄漏；- 对 **多敏感属性**（性别、年龄）均有效。| 在 **Credit‑default**、**DBLP**、**Synthetic** 数据上，**DP‑fairness** 指标提升 **1.8–4.5×**，且整体 **Accuracy** 下降 < 1 %。|

> **趋势解读**：  
> - **图学习正从“结构‑特征”走向“因果‑几何‑公平”多维度约束；** 自监督信号（光谱、Ricci、对比‑原型）被用于 **显式控制信息流**，回应了 **over‑
