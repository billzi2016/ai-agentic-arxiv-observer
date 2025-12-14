# 2025-12-10 · cs.LG · Part 1/1

> 论文数：73 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑12‑10   cs.LG  当日研究动态报告（73 篇）**  
（全部基于论文标题与摘要，未作任何推断或捏造）

---

## Ⅰ. 当日热点方向概览

| 序号 | 研究主题 | 代表性论文（摘要关键词） |
|------|----------|--------------------------|
| 1 | **科学计算与物理驱动神经网络** | *Tensor‑Compressed and Fully‑Quantized Training of Neural PDE Solvers*；*Improved Physics‑Driven Neural Network to Solve Inverse Scattering Problems*；*Rates and architectures for learning geometrically non‑trivial operators* |
| 2 | **边缘 AI、模型压缩与量化** | *Tensor‑Compressed…*、*Hetero‑SplitEE*、*TinyD\'éjàVu*、*Ariel‑ML*、*SHARe‑KAN*、*Mixture of Lookup Key‑Value Experts* |
| 3 | **图神经网络在组合优化 / 推荐系统** | *Branching Strategies Based on Subgraph GNNs*、*How Do Graph Signals Affect Recommendation*、*Incorporating Fairness in Neighborhood Graphs for Fair Spectral Clustering* |
| 4 | **自监督、对比学习与表示学习** | *Contrastive Learning for Semi‑Supervised Deep Regression*、*Self‑Supervised Learning with Gaussian Processes*、*Stanford Sleep Bench*、*Text2Graph* |
| 5 | **大型语言模型（LLM）安全、对齐与提效** | *Black‑Box Behavioral Distillation Breaks Safety Alignment in Medical LLMs*、*Intelligently Weighting Multiple Reference Models for Direct Preference Optimization of LLMs*、*AP‑BMM*、*Detailed balance in large language model‑driven agents* |
| 6 | **多模态、知识图谱与检索** | *Encoder‑Free Knowledge‑Graph Reasoning with LLMs via Hyperdimensional Path Retrieval*、*KGOT*、*INFORM‑CT*、*MEDXAI* |
| 7 **公平性、因果发现与鲁棒性** | *Cauchy‑Schwarz Fairness Regularizer*、*Representation Invariance and Allocation*、*Cluster‑Dags as Powerful Background Knowledge For Causal Discovery* |
| 8 | **强化学习安全 / 交通预测** | *CFLight: Enhancing Safety with Traffic Signal Control through Counterfactual Learning*、*Towards Resilient Transportation: A Conditional Transformer for Accident‑Informed Traffic Forecasting* |
| 9 | **生成模型加速、流模型** | *FALCON*、*LLaDA2.0*、*DB2‑TransF* |
| 10 | **其它应用驱动** | *Predicting Polymer Solubility*、*Construction Material Price Forecasting*、*Vehicle Edge Caching*、*Wildfire Containment Time Prediction* 等 |

> **总体趋势**：在资源受限的边缘平台上实现**高效、可量化**的科学计算；**自监督 + 不确定性**逐渐成为通用表征学习的主流；**LLM 对齐安全**出现系统性攻击与防御讨论；**图神经网络**在组合优化、推荐系统以及公平图构建中的理论与实践鸿沟被进一步量化；**多模态检索**开始借助**超维计算**和**知识图谱**实现“一次查询即解释”。  

---

## Ⅱ. 主题细分与论文深度解读

### 1️⃣ 科学计算与物理驱动神经网络

| 论文 | 任务 / 场景 | 创新方法 | 实验亮点 |
|------|--------------|----------|----------|
| **Tensor‑Compressed and Fully‑Quantized Training of Neural PDE Solvers** | PINN 训练（2‑D Poisson、20‑D HJB、100‑D Heat）在边缘设备上实时求解 | ① SMX（Square‑Block Mixed‑Precision）消除反向传播数据复制 ② 基于 Stein’s estimator 的差分量化缓解下溢 ③ TT‑Layer 部分重构（PRS）抑制量化误差累计；硬件加速器 **PINTA** | 与全精度基线相当或更佳；速度提升 5.5‑83.5×；能耗降低 159.6‑2324.1× |
| **Improved Physics‑Driven Neural Network to Solve Inverse Scattering Problems** | 电磁逆散射（ISP）| 引入 **GLOW**（Gaussian‑localized Oscillation‑Suppressing Window）激活函数提升收敛稳定性；动态子区域识别降低漏检并加速；加入 **Transfer Learning** 以适配实际场景 | 在数值仿真与实验中实现更高重建精度、鲁棒性与效率，超越现有最先进方法 |
| **Rates and architectures for learning geometrically non‑trivial operators** | 学习双纤维变换（Radon、地理射线等）| 证明双纤维积分算子不受维度灾难；提出基于**Level‑Set Cross‑Attention**的网络架构，实现超代数收敛 | 通过理论证明与实验验证，展示仅少量训练样本即可学习此类几何算子 |
| **Physics‑Aware Heterogeneous GNN Architecture for Real‑Time BESS Optimization** | 三相不平衡配电网的 BESS 调度 | 将相电压、负荷与 BESS 状态嵌入 **异构图节点**；在 GCN、GAT、GraphSAGE、GPS 上加入物理约束损失（SoC、C‑rate）| 在 CIGRE 18‑bus 系统上实现电压 MSE ≤ 1e‑6；约束违例几乎为零，保证可行调度 |
| **FALCON** | 连续正则流（CNF）在分子 Boltzmann 采样中的高效似然估计 | **Few‑step Accurate Likelihoods**：混合训练目标鼓励流的可逆性，使少步采样即可得到足够准确的似然 | 在分子采样任务上比最新 CNF 快 100 倍，且采样质量不下降 |

**共性**：均围绕**“把物理先验嵌入深度网络”**展开，一方面通过**结构化正则化/激活函数**提升数值稳定性，另一方面通过**张量压缩 / 低精度训练**实现边缘部署。  
**差异**：① 1 侧重模型压缩与专用硬件；② 7 提出激活函数与子区域自适应；③ 13 从**学习理论**层面说明无维度灾难；④ 30 将 **异构图** 用于三相电网；⑤ 43 关注流模型的 **似然计算** 加速。

---

### 2️⃣ 边缘 AI、模型压缩与量化

| 论文 | 场景 | 方法亮点 |
|------|------|----------|
| **Tensor‑Compressed…**（同上） | PINN 在资源受限平台 | 完全量化、张量分解、SMX 训练框架 |
| **Hetero‑SplitEE** | 异构 IoT 端的 Split Learning | 允许每个客户端**不同切点**（early‑exit），提出 **Sequential** 与 **Averaging** 两种协同训练策略；在 CIFAR‑10/100/STL‑10 上保持竞争精度 |
| **TinyD\'éjàVu** | MCU（128 KB RAM）上的连续传感器流推理 | **流式推理** 与**滑动窗口重叠**算法，RAM 占用最高降低 90%（与 StreamiNNC 相比） |
| **Ariel‑ML** | 多核 MCU（Arm Cortex‑M / RISC‑V / ESP‑32）上的 TinyML 并行化 | 基于 **嵌入式 Rust** 的自动并行化管线，兼顾 **推理延迟** 与 **内存占用** |
| **SHARe‑KAN** | 预训练 Vision KAN（B‑spline）在边缘加速 | 通过 **Gain‑Shape‑Bias** 分解 + 共享码本实现 **Int8** 量化，存储压缩 13.9×，精度损失 ≤ 2% |
| **Mixture of Lookup Key‑Value Experts (MoLKV)** | 端侧 LLM 推理（基于 MoLE） | 将 **Key‑Value** 机制加入 **上下文感知** 的 expert 选择，显著降低验证损失 |
| **PINTA**（硬件） | 见 1 | 通过硬件级 **精度可伸缩** 加速上述量化框架 |

**共性**：**压缩‑量化‑异构计算**是实现 **“边缘智能科学计算”** 的关键路径；**代码生成/硬件协同**（如 PINTA、Ariel‑ML）提升了部署可行性。  
**亮点对比**：① Hetero‑SplitEE 在 **分布式** 场景实现 **异构早退出**；② TinyD\'éjàVu 与 Ariel‑ML 均聚焦**内存‑并行**，前者侧重算法层面、后者提供 **语言（Rust）+工具链** 支持；③ SHARe‑KAN 通过 **后训练向量量化** 在不需微调的情况下压缩预训练模型。

---

### 3️⃣ 图神经网络（GNN）在组合优化、推荐与公平图构建

| 论文 | 任务 | 方法要点 |
|------|-----|----------|
| **Branching Strategies Based on Subgraph GNNs** | 强分支（Strong Branching）在 MILP 中的学习 | 证明 **node‑anchored Subgraph GNN**（表达力 < 3‑WL）足以近似 Strong Branching；实验发现 **O(n)** 复杂度导致显著内存瓶颈，实际性能不如 MPNN |
| **How Do Graph Signals Affect Recommendation** | 推荐系统中 **低/高频** 图信号的作用 | 理论证明低频与高频均可通过 **平滑用户‑物品相似度** 贡献；提出 **Frequency Signal Scaler** 模块（可插拔）以及 **Space Flip** 恢复图嵌入表达力 |
| **Incorporating Fairness in Neighborhood Graphs for Fair Spectral Clustering** | 公平谱聚类的图构造 | 设计 **Fair k‑NN / ε‑neighborhood** 构造，使每个节点邻域的敏感属性比例与整体比例匹配；实验在 3 类合成 + 10 类真实数据上显著提升公平性指标 |
| **KGOT** | 分子‑蛋白相互作用预测 | 将多模态生物知识图聚合后 **Optimal Transport** 生成高质量伪标签；在多任务（虚拟筛选、蛋白检索）上超越最新基线 |
| **Encoder‑Free Knowledge‑Graph Reasoning with LLMs via Hyperdimensional Path Retrieval**（PathHD） | KG‑QA 推理 | 用 **Hyperdimensional Computing** 表示路径（GHRR 超向量），只需 **一次 LLM 调用** 完成答案与路径解释；在 WebQSP、CWQ、GrailQA 上 Hits@1 与强基线持平或更好，且延迟降低 40‑60% |

**共性**：从 **表达能力**（Subgraph GNN）到 **频率调节**（低/高频）再到 **公平图构造**，研究者在探索 **“理论可解释性 ↔ 实际可部署性”** 的平衡；在 **跨模态生物图** 与 **LLM‑KG 结合** 上，**高效路径检索** 与 **伪标签生成** 成为提升性能的关键手段。  
**差异**：Branching 工作侧重 **算法效率**（内存瓶颈），而 How‑Do‑Graph‑Signals 则提供 **通用信号调节模块**；Fair Graph 聚焦 **数据预处理公平性**；KGOT 与 PathHD 则把 **图结构信息** 与 **LLM/OT** 融合，分别在 **预测精度** 与 **推理效率** 上取得突破。

---

### 4️⃣ 自监督、对比学习与表示学习

| 论文 | 目标 | 创新点 |
|------|------|--------|
| **Contrastive Learning for Semi‑Supervised Deep Regression** | 用对比学习提升回归的半监督学习 | **光谱排序（Spectral Seriation）** 通过特征相似矩阵恢复未标记样本的序关系；**动态规划** 选取鲁棒特征；提供理论保证 |
| **Self‑Supervised Learning with Gaussian Processes (GPSSL)** | 引入不确定性到 SSL | 在表示上施加 **GP 先验**，对 **Stein 估计** 进行贝叶斯后验推导；等价于 **Kernel PCA / VICReg**，但可输出 **后验不确定性**，在下游任务上表现更佳 |
| **Stanford Sleep Bench** | PSG（多导睡眠）预训练基准 | 构建 17,467 条 PSG 数据集，13 项临床任务；系统评估多种 SSRL（对比、时序、掩码等），发现 **对比学习** 在 **死亡/疾病预测** 上显著优于其他方法 |
| **Text2Graph** | 低资源文本分类（LLM+GNN） | 用 LLM 生成 **稀疏标签**，再通过 GNN **标签传播** 完成全局分类；提供 **能耗/碳排放** 评估，证明图传播在资源受限环境下更绿色 |
| **Semantic‑Aware Cooperative Communication and Computation Framework**（TCSC） | 车联网中的语义任务 offloading | 将 **多智能体 PPO** 与 **线性规划** 结合解决 **符号字数** 与 **时延** 之间的折中，提升任务完成率 |

**共性**：自监督方向正从 **特征相似+光谱结构**、**高斯过程不确定性**、**大规模多任务基准** 三个维度推进；对 **非监督** 场景的 **不确定性量化** 与 **能耗评估** 正成为评估新标杆。  
**亮点**：GPSSL 通过 **GP 协方差** 把相似性自然映射到表示空间，避免显式正负样本构造；Contrastive Regression 将 **未标记样本的序关系** 直接用于对比学习
