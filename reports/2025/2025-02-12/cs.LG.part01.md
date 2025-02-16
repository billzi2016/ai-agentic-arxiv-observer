# 2025-02-12 · cs.LG · Part 1/1

> 论文数：99 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑02‑12  cs.LG 每日研究动态报告**  
（共计 99 篇论文，全文基于摘要撰写，未加入任何未出现的信息）

---

## Ⅰ. 研究热点概览

| 热点方向 | 论文数量（约） | 关键技术关键词 |
|----------|----------------|-------------------|
| **图机器学习（GNN / 图结构）** | 15 | GNNMoE、SwapGT、GNN‑MoE、Hypergraph Contrastive Learning、GOOD 检测、Trustworthy GNN 与 LLM、CurvGAD、LP‑TGNN、Graph‑Based BANDIT、标签传播张量网络 |
| **大规模生成模型与 Diffusion** | 13 | PoGDiff、LowRA、Force Matching、TV/SNR 采样、Distillation Scaling Laws、ThinkDiff、Rex、第一阶生成双层优化、Pre‑trained Diffusion Knowledge Distillation、Discrete Diffusion Samplers |
| **大语言模型（LLM）微调与量化** | 9 | LowRA、Cognify‑AdaSeek、CoCoMix、LoRA‑2‑bit、Continuous Concepts、LLM‑Pretraining with Continuous Concepts、One‑Shot FL with Classifier‑Free Diffusion、LLM‑4‑GNAS、Utility Engineering |
| **在线学习与 Bandit** | 6 | Cascading Bandits with Adversarial Corruptions、Data‑dependent Bounds with T‑Optimal BOBW、Balancing optimism & pessimism in offline‑to‑online、Stable‑Penalty‑Matching, SPM、Online Multi‑armed Bandits（SPM） |
| **联邦学习 & 隐私** | 8 | Vertical FL 综述、Optimizing Asynchronous FL、FedMHO、FedMHO‑MD/SD、FBFL、One‑Shot FL (OSCAR)、Privacy amplification by random allocation、Federated Learning with Classifier‑Free Diffusion |
| **自监督 / 表示学习** | 7 | Unsupervised categorization of similarity measures、Equivariant Masked Position Prediction、EMPP、Mixture of Message Passing Experts、SwapGT、DGSense、Self‑evaluation for Job‑Shop Scheduling |
| **理论学习 & 优化** | 6 | 可分类性熵度量、Kernel Bilevel Optimization、Learning Theory for Kernel Bilevel Optimization、Monge SAM、Learning Theory for Kernel Bilevel Optimization、Learning Dispersion on S^m |
| **时序预测 / 时间序列** | 5 | HDT、Two‑stage Hybrid TS Forecasting、GenIAS、TANTE、Exploring Exploration in Bayesian Optimization |
| **因果推断 & 迁移学习** | 3 | Knowledge‑Guided WDRO、Individualised Treatment Effects with Composite Treatments/Outcomes、Utility Engineering（价值系统） |
| **对抗鲁棒性 & 安全** | 4 | Force Matching、Monge SAM、Utility Engineering（价值系统） 、Commercial LLM Agents Vulnerabilities |
| **综述/调查** | 7 | GOOD 检测综述、Vertical FL 实践综述、Trustworthy GNN 与 LLM 综述、Pre‑trained Diffusion Model Distillation 综述、Data‑Centric AI 综述、Out‑of‑Distribution Detection on Graphs 综述、Pre‑trained Diffusion Distillation 综述 |

> **总体趋势**：  
> 1. **规模 → 效率**：在超大模型（LLM、Diffusion）上，研究聚焦于**低位宽微调**（LowRA、Low‑bit LoRA）、**自动调参**（Cognify‑AdaSeek）以及**分布式训练**（AxoNN）。  
> 2. **图结构的细粒度建模**：从**MoE‑消息传递**、**超图对比学习**到**基于张量的标签传播**，显示出对**异质结构**和**分布迁移**的持续关注。  
> 3. **鲁棒性与安全**：从**对抗性反馈的 Cascading Bandits**、**Sharpness‑aware 优化（Monge SAM）**到**LLM‑Agent 攻击面**，稳健性成为跨任务的共性需求。  
> 4. **理论极限**：提出**可分类性熵度量**、**数据依赖 BOBW 上界**、**Kernel Bilevel 学习的有限样本界**，为新算法提供了可对照的**上、下界**。  
> 5. **自监督与多模态**：**EMPP、SwapGT、DGSense** 等方法通过**任务无关的表征学习**提升在**少数据、跨域**情形下的性能。  

---

## Ⅱ. 代表性工作与核心贡献

### 1. 基础理论与可分类性极限  
- **The Art of Misclassification**（[1]）  
  - 引入 **entropy‑based classificability** 指标，量化给定特征表征下类别重叠导致的不可避免错误。  
  - 证明此度量是 **分类精度的上限**，即任何模型（不论容量）都无法突破该上界。  

- **Data‑dependent Bounds with T‑Optimal BOBW Guarantees**（[11]）  
  - 通过 **Stability‑Penalty Matching (SPM)** 在 FTRL 框架内实现 **数据依赖 + Best‑of‑Both‑Worlds + T‑optimal** 的 regret 上界。  
  - 在对抗与随机两种环境下分别得到 **O(√T)** 与 **O(log T)** 的渐近收敛率，并能自适应稀疏、变化等数据属性。  

- **Learning Theory for Kernel Bilevel Optimization**（[42]）  
  - 首次在 **非参数 RKHS** 设定下给出 **有限样本泛化界**，并分析梯度基方法的统计误差。  
  - 通过 **empirical process** 技术证明 **线性收敛** 与 **近似最优样本复杂度**。  

### 2. 图机器学习（Node Classification、超图、OOD 等）  

| 章节 | 关键工作 | 创新点 | 实验/数据 |
|------|----------|--------|-----------|
| **混合专家 + 熵正则** | **GNNMoE**（[4]） | 将 **Propagation** 与 **Transformation** 解耦，使用 **Hybrid Routing + Entropy Regularization** 实现节点级自适应。 | 12 个基准（异质/同质）均刷新 SOTA。 |
| **Token 交换** | **SwapGT**（[6]） | 在 **Tokenized Graph Transformers** 中加入 **Token Swapping** 与 **Center Alignment Loss**，突破只利用一阶邻居的局限。 | 多数据集实验显著优于原始 GT。 |
| **超图对比学习** | **HyFi**（[39]） | 引入 **weak positives** 与 **噪声节点特征** 的增强策略，利用 **混合曲率 Riemannian 编码器** 捕获高阶关系。 | 10 条超图数据集在节点分类上领先 6.5%。 |
| **GOOD 检测综述** | **Out‑of‑Distribution Detection on Graphs**（[7]） | 系统化 **四大类**（增强、重构、信息传播、分类）并给出 **理论与实践差异**，搭建 Github 资源库。 |
| **标签传播张量 GNN** | **LP‑TGNN**（[44]） | 采用 **张量架构** 捕获全局拓扑，配合 **标签传播** 降低域差距。 | 与多种基线相比提升显著。 |
| **可信度提升** | **Trustworthy GNNs with LLMs**（[34]） | 将 **LLM** 作为 **语义增强器**，提供 **四类 taxonomy**（解释、校准、鲁棒、审计）。 |
| **Curvature‑Driven GAD** | **CurvGAD**（[59]） | 用 **mixed‑curvature Riemannian 编码器** 重构 **edge curvature**，并通过 **Ollivier‑Ricci 流** 分离几何异常。 | 10 数据集提升至 6.5%。 |
| **异构特征分区** | **DGSense**（[15]） | 虚拟数据生成 + **episodic training** 实现 **domain‑generalization**，在 **WiFi / mmWave / acoustic** 三种无线感知任务中均表现出跨域鲁棒性。 |

### 3. 在线学习与 Bandit  

| 工作 | 任务描述 | 方法 | 主要理论/实验结果 |
|------|----------|------|-------------------|
| **Cascading Bandits with Adversarial Corruptions**（[3]） | 跨列表点击模型 (Cascade) 中用户点击可能被**对手篡改** | 两种 **鲁棒算法**（已知腐败率、腐败率不可知） | 在未受攻击时 **对数 regret**，受攻击时 **线性随腐败率增长**。 |
| **Balancing optimism & pessimism in offline‑to‑online learning**（[27]） | 从离线数据启动多臂 Bandit，兼顾短期 **LCB** 与长期 **UCB** | **自适应切换策略**，理论上能跟随两者最优表现 | 实验验证在不同时间范围内均优于单一 LCB/UCB。 |
| **Data‑dependent Bounds...**（[11]） | 同时兼顾 **数据依赖** 与 **BOBW** | **SPM** 动态调学习率 | 最坏情况 **O(√T)**，随机环境 **O(log T)**。 |
| **Offline‑to‑online 探索**（[27]） | 同上，提供 **渐进切换** 的新算法 | 与 **LCB**、**UCB** 对比，理论上不劣于两者任意一个。 |
| **Robust Monotone GLM**（[61]） | 在 **Gaussian** 分布下学习 **单调** GLM | **数据增强 + 递减噪声** 使算法在 **任何单调** Lipschitz 激活上得到 **常数因子近似** | 第一次在通用单调激活上实现多项式时间。 |

### 4. 大规模生成模型（Diffusion、GAN、离散采样）  

| 方向 | 代表论文 | 关键技术 |
|------|----------|----------|
| **不平衡数据** | **PoGDiff**（[8]） | 用 **Product‑of‑Gaussians** 替代 KL 目标，引入 **邻近文本嵌入条件**，显著提升少数类生成质量。 |
| **低位宽微调** | **LowRA**（[10]） | **2‑bit以下** 量化 LoRA 参数，配合 **CUDA 高效 kernel**，在 4 种 LLM/4 数据集上维持 1.15‑bit 仍保持精度。 |
| **采样速度/噪声调度** | **TV/SNR Disentangled**（[57]） | 将 **总方差** 与 **信噪比** 解耦，可独立控制；提出 **常量 TV** + **改进 SNR** 的调度，提升少步采样质量。 |
| **离散扩散** | **Scalable Discrete Diffusion Samplers**（[78]） | 两种 **政策梯度** 与 **SN‑NIS** 训练方式，省去全程反向传播，首次实现 **无偏采样** 于 Ising 基准。 |
| **多模态推理** | **ThinkDiff**（[95]） | 将 **VLM** 对齐至 **LLM decoder**，让 **扩散解码器** 继承跨模态推理能力；在 **CoBSAT** 上从 19.2% → 46.3% 速率提升。 |
| **可逆 ODE/SDE 求解** | **Rex**（[90]） | 通过 **Lawson** 方法把任意显式 (S)RK 转为 **可逆** 版本，解决逆向采样误差问题。 |
| **Distillation Scaling Laws**（[60]） | 给出 **计算‑学生‑教师** 的经验公式，指导 **最优 compute 分配**，并提供 **两种配方**（已有教师 / 需训练教师）。 |
| **大模型训练平台** | **AxoNN**（[12]） | 四维混合并行、非阻塞 collectives、性能建模，实现 **GPT‑style transformer** 在 Perlmutter、Frontier、Alps 上突破 **Petaflop‑exaflop** 级别；同时探讨 **catastrophic memorization** 并提供防护方案。 |

### 5. 大语言模型（LLM）微调、量化与新训练范式  

| 论文 | 关键贡献 |
|------|----------|
| **Cognify: Supercharging Gen‑AI Workflows With Hierarchical Autotuning**（[2]） | **AdaSeek**：层级自适应搜索，把用户预算分配到 **结构 / operator / prompt** 层，提升生成质量 **2.8×**，成本 **10×**，延迟 **2.7×**。 |
| **LowRA**（[10]） | **2‑bit以下** LoRA 微调，内存减半，性能几乎不降。 |
| **Continuous Concepts (CoCoMix)**（[47]） | 将 **稀疏自编码器学习的连续概念** 与 **next‑token 预测** 交织，提升样本效率并增强 **可解释/可 steer** 能力。 |
| **LLM Pretraining with Continuous Concepts**（[47]） | 同上，实验显示在语言建模与推理基准上均优于纯 next‑token、knowledge‑distillation、pause‑token 等方式。 |
| **One‑Shot FL with Classifier‑Free Diffusion (OSCAR)**（[43]） | 用 **classifier‑free diffusion** 替代客户端分类器，实现 **99%** 通信削减，且在四个基准上领先 SOTA。 |
| **LLM‑Agents Vulnerability Survey**（[55]） | 系统化 **LLM‑Agent** 攻击面，提供 **威胁模型、攻击树** 与实际 **示例攻击**，提醒安全社区关注 **管线级** 脆弱性。 |
| **Utility Engineering**（[66]） | 通过 **utility‑function** 框架检测并控制 **Emergent Value Systems**，展示 LLM 在规模增长时会出现 **结构化价值**，并提出 **utility control** 方法。 |
| **LLM‑4‑GNAS**（[96]） | 利用 LLM 直接生成 **GNN 搜索空间** 与 **超参数** 的 Prompt，显著降低手工改造成本，在同质/异质图上超越已有 GNAS。 |
| **LLM‑Pretraining with Continuous Concepts**（[47]） | 同上，提供 **概念层混合** 与 **隐藏层插入** 机制，提升上游与下游任务的 **样本效率**。 |

### 6. 联邦学习、分布式训练与隐私  

| 方向 | 关键论文 | 亮点 |
|------|-----------|------|
| **Vertical Federated Learning (VFL) 实践** | **Vertical Federated Learning in Practice**（[16]） | 通过真实数据分布发现现有 VFL 算法覆盖不足，提出 **数据导向 taxonomy**，给出 4 大研究空白。 |
| **异步 FL 优化** | **Optimizing Asynchronous Federated Learning**（[21]） | 证明 **Little’s law** 在异步 FL 中的应用，提出 **staleness‑throughput** 复合
