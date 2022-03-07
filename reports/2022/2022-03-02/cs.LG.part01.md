# 2022-03-02 · cs.LG · Part 1/1

> 论文数：55 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑03‑02   cs.LG   日度研究动态报告  

**报告结构**  
1. 本日热点方向概览  
2. 代表性工作及核心创新（按研究主题分组）  
3. 新颖方法与技术细节（重点论文）  
4. 趋势与展望——从本日成果看未来几个月的研究走向  
5. 附录：全部 55 篇论文的简要信息（标题 + 核心贡献）  

> 本报告严格依据各篇摘要撰写，未加入任何未出现的推断。专有名词、模型/数据集名称保持原英文，便于检索与复现。  

---

## 1. 本日热点方向概览  

| 方向 | 包含论文数量 | 关键技术/议题 |
|------|--------------|----------------|
| **大规模/高效训练** | 7 | FastFold（AlphaFold 训练加速），DCT‑Former（基于离散余弦变换的轻量自注意力），Bit‑constrained 线性随机带宽，量化几何 Lipschitz 估计，Adaptive Gradient 本地保证，Vecchia GP 大规模贝叶斯优化，连续时间元学习 |
| **联邦学习、隐私与安全** | 6 | 基于图的 Personalized‑FL，K‑asynchronous FL，差分隐私 GNN（GAP），Vertical‑FL 标签泄漏防护，安全的 group‑fair 排名，Faith‑Shap 交互解释 |
| **强化学习（RL）及其变体** | 12 | 可解释策略蒸馏（BCMER），GVF‑导向探索，库存管理中的延迟 RL，RL+Optimal‑Transport 求解 TSP，Quality‑Diversity（QD）稀疏奖励，Bootstrapped DQN 噪声多样性，离线RL综述，基于对比学习的图像RL，Curriculum‑Evolution（ACCEL），Ensemble Sampling regret，RL 对抗鲁棒性，RL 基准的可验证性 |
| **图神经网络与图数据** | 7 | CandidateDrug4Cancer（癌症药物图基准），GAP（DP‑GNN），SelfKG（自监督实体对齐），软标签主动学习，Skew‑Symmetric 有向图聚类，点云等变网络，GAN 在非线性模态分析中的应用 |
| **公平性、可解释性与稳健性** | 8 | Adaptive Discriminative Regularization（ADR），Faith‑Shap，Ex‑post group‑fair 排名，Low‑Degree Multicalibration，MaxPooling 可表达性理论，Synthetic data 特征重要性警示，Deep Metric Learning 对抗鲁棒性，Correlation Clustering 隐私 |
| **理论分析与新范式** | 6 | Neural Collapse under MSE，MaxPooling 表达极限，Linear Stochastic Bandits over Bit‑Constrained Channel，Ensemble Sampling regret bound，Quantitative Geometric Lipschitz，Low‑Degree Multicalibration |
| **应用与系统** | 9 | On‑Device Learning（TinyML），自动乘客计数，IoT 数据流事件检测，医疗影像 Transfer Learning，CKD 检测混合特征选择，Survey Open‑Response Clustering，High‑Modality Multimodal Transformer，Continuous‑Time Meta‑Learning，Stochastic Parametric Differentiable Predictive Control，Nonlinear Modal Analysis（GAN） |

> 可以看到，当天的论文在 **“效率/规模”** 与 **“隐私/安全”** 两大主题上最为集中，而强化学习仍保持高度多样化，并逐步向 **“解释性”** 与 **“可验证性”** 迁移。  

---

## 2. 代表性工作及核心创新  

下面按主题挑选 **代表性工作**，先描述该方向的共性挑战，再逐篇列出每篇论文的创新点与实验验证。  

### 2.1 大规模/高效训练  

| 论文 | 核心贡献 |
|------|----------|
| **FastFold** (第 6 篇) | 通过 **Dynamic Axial Parallelism** 与 **Duality Async Operations** 改进模型并行度；提出 **AutoChunk** 自动分块机制，将 AlphaFold 推理时的显存占用降低 80%；将训练时长从 11 天缩至 67 小时，推理加速 7.5‑9.5×，在 512 GPU 上实现 6.02 PFLOP/s 的聚合吞吐。 |
| **DCT‑Former** (第 30 篇) | 将 **离散余弦变换 (DCT)** 用作自注意力的近似，对 dot‑product 注意力的 $O(n^2)$ 开销进行频域压缩；实验显示在保持相同精度的前提下显存占用显著下降，推理速度大幅提升，适用于嵌入式实时场景。 |
| **Linear Stochastic Bandits over a Bit‑Constrained Channel** (第 31 篇) | 设计 **自适应编码** 与 **置信集决策** 双层框架，使得在仅 $O(d)$ 位的通信预算下仍能实现 **order‑optimal regret**；扩展到非线性观测模型与多臂带宽 1 位的情形。 |
| **A Quantitative Geometric Approach to Neural‑Network Smoothness** (第 32 篇) | 建立 **几何量化框架** 来估计网络的 Lipschitz 常数；推出基于 SDP 的 **GeoLIP** 工具，准确性与可扩展性均超过现有方法；理论上证明 Lipschitz 估计的计算硬度与不同范数之间的不可转移性。 |
| **Adaptive Gradient Methods with Local Guarantees** (第 47 篇) | 提出 **局部预条件子** 学习机制，利用 **自适应 regret** 上界证明在在线学习环境下可比拟最佳本地预条件子；在视觉与语言基准上实现“单次运行即等效于手工调参”的学习率调度。 |
| **Scalable Bayesian Optimization Using Vecchia Approximations of Gaussian Processes** (第 53 篇) | 将 **Vecchia 近似**（空间统计中的稀疏 GP）移植到高维 BO；加入 **warp‑GP**、**mini‑batch 训练** 与 **并行 Thompson 采样**；在多个基准函数及强化学习任务中表现优于 SOTA。 |
| **Continuous‑Time Meta‑Learning (COMLN)** (第 50 篇) | 将元学习的梯度迭代视为 **常微分方程 (ODE)**，使用 **前向模式微分** 计算元梯度，内存开销不随适应路径长度增长；在 few‑shot 图像分类上实现更快的适应与更低显存需求。 |

**共性挑战**：大模型（AlphaFold、Transformer）在训练/推理阶段的 **计算/显存瓶颈**。这些工作均通过 **模型并行化、算子替代（如 DCT）或稀疏近似** 来降低资源消耗，同时保持或提升精度。  

### 2.2 联邦学习、隐私与安全  

| 论文 | 核心贡献 |
|------|----------|
| **Personalized Federated Learning With Graph** (第 3 篇) | 在传统 PFL 只做全局模型平均的做法上，引入 **客户端关系图**，通过 **结构化联邦学习 (SFL)** 同时学习全局模型与每个客户端的个性化模型；可使用已有图或自动学习隐藏关系；在交通与图像基准上验证提升。 |
| **Towards Efficient and Stable K‑Asynchronous Federated Learning …** (第 33 篇) | 提出 **WKAFL**：两阶段加权 $K$‑异步 FL，先挑选 **一致的梯度** 再 **自适应学习率**；理论上支持 **无限滞后** 与 **非 IID** 数据，实验显示收敛速度、精度与稳定性均优于现有异步 FL 方法。 |
| **GAP: Differentially Private Graph Neural Networks with Aggregation Perturbation** (第 14 篇) | 首次在 GNN 训练与推理阶段 **统一添加噪声到聚合函数**，实现 **边级** 与 **节点级** 的差分隐私；采用 **R\'enyi DP** 分析，支持多跳聚合，显著提升隐私‑准确性 trade‑off。 |
| **Label Leakage and Protection from Forward Embedding in Vertical Federated Learning** (第 52 篇) | 揭示 **前向嵌入** 也能泄露标签；提出基于 **最小化距离相关性** 的防护目标，使标签方在训练时压制嵌入与标签的关联；实验证明在已有 DP 与梯度扰动防御上进一步降低泄露风险。 |
| **Sampling Ex‑Post Group‑Fair Rankings** (第 10 篇) | 为 **随机公平排名** 设立 **一组自然公理**，证明唯一满足这些公理的分布 $D$ 只支持 **后置 group‑fair 排名**；提供 **动态规划** 与 **随机游走** 两种采样算法，后者在大 $k$ 场景下更快。 |
| **Faith‑Shap: The Faithful Shapley Interaction Index** (第 7 篇) | 在解释性机器学习中，把 **交互 Shapley** 定义为 **最高忠实的 $\ell$‑阶多项式近似**；通过加入 **交互版 dummy、symmetry、linearity、efficiency** 四条公理，得到唯一且计算可行的 **Faith‑Shap**，并与已有交互指数进行对照实验。 |
| **Low‑Degree Multicalibration** (第 37 篇) | 将 **多校准 (multicalibration)** 的指数级样本/计算复杂度降低为 **低阶多项式**，构建了一系列 **低阶层次**，在多分类情况下实现 **指数级样本复杂度改善**，保持原有公平/准确性保证。 |

**共性挑战**：在 **分布式学习** 中兼顾 **模型性能** 与 **数据隐私**，且 **图结构信息**（客户端关系图、GNN 的邻接）往往被忽视。这些论文或通过 **图结构的知识共享**，或通过 **差分隐私机制** 的细粒度设计，或通过 **新颖的公平/解释公理**，为后续的安全联邦学习提供了可复用的框架。  

### 2.3 强化学习（RL）与其扩展  

| 论文 | 核心贡献 |
|------|----------|
| **Keeping Minimal Experience to Achieve Efficient Interpretable Policy Distillation (BCMER)** (第 2 篇) | 引入 **多维超球交叉 (MHI)** 将经验划分为 **边界点** 与 **内部点**，只保留关键边界点；再用 **最近邻模型** 生成解释性决策规则；实验显示经验量可压缩至 1.4‑19.1 %且保持高蒸馏性能。 |
| **Follow your Nose: Using General Value Functions for Directed Exploration in RL** (第 8 篇) | 将 **General Value Functions (GVFs)** 与 **有向探索** 结合；学习能够直接指导动作采样的价值函数；在不同规模的网格导航任务上超越多种基线。 |
| **A Learning Based Framework for Handling Uncertain Lead Times in Multi‑Product Inventory Management** (第 9 篇) | 基于 **Delay‑Resolved Deep Q‑Learning (DRDQN)** 处理 **动作延迟**（不确定交货期）与 **观测延迟** 双重延迟；同一模型可迁移处理两种延迟，无需重新训练；在多产品库存仿真实验中实现接近最优的性能。 |
| **Combining Reinforcement Learning and Optimal Transport for the Traveling Salesman Problem** (第 11 篇) | 将 **熵正则化最优传输** 作为网络层嵌入 **RL**，实现 **无监督学习** 的 TSP 求解；相比自回归方法大幅提升推理速度，验证了 OT 在约束强化学习中的有效性。 |
| **Improving the Diversity of Bootstrapped DQN by Replacing Priors With Noise** (第 19 篇) | 将 **Bootstrapped DQN** 中的 **随机先验** 替换为 **高斯噪声**，提升头部之间的多样性；在 Atari 基准上显著提升分数，证明噪声比固定先验更利于探索。 |
