# 2024-05-12 · cs.LG · Part 1/1

> 论文数：26 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑05‑12 cs.LG 每日研究动态报告  

**报告撰写依据**：仅依据 26 篇论文的标题与摘要，未做任何外部推断。所有模型、数据集、方法名称均保留原英文形式。  

---

## 一、总体热点概览

| 热点方向 | 代表性论文（编号） | 关键驱动力 |
|----------|-------------------|-----------|
| **可扩展时空序列预测** | 1、17、18、22、9 | 真实业务对 **多变量、长序列、全球尺度** 的预测需求日益增长，传统全局模型或图神经网络的 **二次复杂度** 已成为瓶颈。 |
| **模型压缩与边缘推理** | 2、3、16 | 大语言模型（LLM）和深度强化学习在 **算力/存储受限的边缘设备** 上的部署需要 **量化**、**批处理** 与 **结构化算法** 的协同优化。 |
| **持续学习 / 自适应学习** | 4、5、8、10、15、11 | 业务环境不断变化（跨域、联邦、离线→在线）要求模型在 **不忘旧知** 的同时 **快速适应新任务**。 |
| **图结构与异构图学习** | 1、9、26、22 | 从 **相邻时间序列**、**海洋传感网络** 到 **全球球面网格**，图神经网络和 **因子化注意力** 成为处理大规模空间关联的核心手段。 |
| **新型神经网络结构（KAN 系列、Chebyshev 多项式）** | 6、17、6、16 | 为提升 **函数逼近能力** 与 **解释性**，研究者将 **Kolmogorov‑Arnold 定理** 与 **Chebyshev 多项式** 融入网络结构。 |
| **机器学习理论／公平/去学习** | 11、13、19、21、24、14 | 从 **普适批学习的极小化 regret**、**去中心化网络的对抗鲁棒**、**生存分析的校准**、**公平‑准确权衡** 到 **机器消除（unlearning）**，理论层面的深层次探讨持续升温。 |
| **跨模态/应用驱动** | 9、12、23、25、26、22、18 | 深度学习在 **海洋氧气、情感识别、短信垃圾、药物再利用、天气预报、能源价格** 等实际场景的落地表现出 **专业化模型** 与 **数据稀疏** 的双重挑战。 |

> **整体趋势**：模型规模与数据维度不断扩大（跨域、多模态、大尺度球面），但 **计算资源仍受限**。因此 **高效信息交互（图/neural‑contextual）**、**可压缩推理（量化、批处理）** 与 **自适应学习** 成为本月最活跃的技术交叉点。

---

## 二、热点方向深度解析

### 1. 可扩展时空序列预测
**共性**：聚焦 **多变量依赖** 与 **大规模时空数据**，追求 **线性或近线性计算复杂度**，并通过 **图结构或特殊网络（KAN）** 引入邻域信息。

| 编号 | 论文标题 | 关键贡献与方法 |
|------|----------|----------------|
| **1** | *Context Neural Networks: A Scalable Multivariate Model for Time Series Forecasting* | 提出 **Context Neural Network (CNN)**：在 **线性 O(N)** 的复杂度下，为目标序列动态注入来自 **相邻序列的上下文**；兼顾全局模型的泛化与局部邻域信息，解决传统全局模型 “孤立预测” 的缺陷。 |
| **17** | *TKAN: Temporal Kolmogorov‑Arnold Networks* | 将 **Kolmogorov‑Arnold (KAN)** 与 **LSTM** 融合，构造 **Recurrence KAN (RKAN)** 层，实现 **多步时间序列预测**；通过在层内嵌入记忆管理，提升对 **复杂序列模式** 的捕捉能力。 |
| **18** | *Forecasting with an N‑dimensional Langevin Equation and a Neural‑Ordinary Differential Equation* | 将 **N‑dimensional Langevin 方程**（捕捉平稳特征）与 **Neural‑ODE**（学习非平稳残差）相结合，专门用于 **电力日间价格** 的非平稳预测。 |
| **22** | *CaFA: Global Weather Forecasting with Factorized Attention on Sphere* | 针对 **球面气象网格** 的 **Quadratic attention** 计算瓶颈，引入 **多维因子化卷积核**（仅随轴向分辨率二次），显著降低计算量且在 **1.5° 分辨率、0‑7 天预报** 上保持 SOTA 精度。 |
| **9**  | *OXYGENERATOR: Reconstructing Global Ocean Deoxygenation Over a Century with Deep Learning* | 首个基于 **深度学习** 的全球海洋缺氧重建；提出 **zoning‑varying graph message‑passing** 捕获跨时空海洋关联；结合 **溶解氧 (DO) 变化的归纳偏置**，在稀疏观测下 MAPE 降低约 38.77%。 |

**技术对比**  
- **信息来源**：1 侧重 **最近邻序列**，9 使用 **分区图消息传递**（跨区域），22 通过 **因子化核** 在球面上划分维度，18 用 **物理模型+学习残差** 的混合方式。  
- **复杂度**：1、22 明确实现 **线性或轴向二次** 计算；17 通过 **KAN 的可解释多项式** 达到 **参数高效**；18 的 **Neural‑ODE** 仍依赖 ODE 求解器，对实时性提出挑战。  
- **实验对象**：从 **经济类时间序列（电价）** 到 **气象、海洋、全球气候**，验证了方法的 **跨领域扩展性**。

### 2. 模型压缩与边缘推理
**共性**：针对 **大语言模型（LLM）** 或 **深度强化学习** 在 **边缘设备** 上的高算力需求，分别通过 **后训练量化（PTQ）**、**批处理调度** 与 **结构化算法（ReLU）** 来降低存储/计算开销。

| 编号 | 论文标题 | 关键贡献 |
|------|----------|----------|
| **2** | *Post Training Quantization of Large Language Models with Microscaling Formats* | 系统评估 **SmoothQuant、AWQ、GPTQ** 三种 PTQ 方法的组合；创新性地 **支持微尺度 (MX) 格式**（例如 MXINT），实现 **4‑bit 权重 + 8‑bit 激活** 量化，精度几乎不损失。 |
| **3** | *Edge Intelligence Optimization for Large Language Model Inference with Batching and Quantization* | 为 **Transformer Decoder‑based LLM** 设计 **批处理 + 量化** 的边缘推理模型；提出 **Depth‑First Tree‑Searching with online Pruning (DFTSP)**，在 **NP‑hard** 调度问题上获得 **45%** 的时间复杂度下降并显著提升吞吐。 |
| **16**| *Stochastic Bandits with ReLU Neural Networks* | 在 **一次层 ReLU 网络** 中利用其 **分段线性** 特性，将 **随机臂带宽** 问题转化为 **线性 bandit**；提出 **OFU‑ReLU** 与 **OFU‑ReLU+（批处理）**，实现 **\~√T** regret。 |

**技术对比**  
- **量化层面**：2 侧重 **后训练**、**多格式**；3 则在 **量化** 的同时加入 **批量调度**，兼顾 **通信‑计算资源联合分配**。  
- **目标模型**：2 针对 **通用 LLM**，3 专注 **边缘设备上的 LLM 推理**（尤其是自回归）。  
- **理论保障**：16 在 **Stochastic Bandit** 环境下提供 **显式 regret 上界**，为后续 **边缘 RL** 提供分析工具。

### 3. 持续学习 / 自适应学习
**共性**：在 **分布漂移**、**跨域** 与 **离线→在线** 场景中，保持模型 **记忆** 与 **快速适应** 的平衡，常通过 **元学习、评估器 (assessor)**、**代理 (DRL)** 或 **集成投票** 的方式实现。

| 编号 | 论文标题 | 方法要点 |
|------|----------|----------|
| **4** | *Cross‑Domain Continual Learning via CLAMP* | 引入 **类感知对抗域适配 + 评估器‑引导学习**，两层评估器分别抑制 **负迁移** 与 **噪声伪标签**；采用 **元学习** 优化样本权重，实现 **≥10%** 的跨域 CL 增益。 |
| **5** | *On‑Demand Model and Client Deployment in Federated Learning with Deep Reinforcement Learning* | 将 **Docker 容器** 与 **深度强化学习 (DRL)** 结合，实现 **按需客户端** 的动态部署；利用 **MDP** 框架与 **Master‑/Joiner‑Learner** 结构，提升 **客户端可用性、数据多样性与学习效率**。 |
| **8** | *Ensemble Successor Representations for Task Generalization in Offline‑to‑Online RL* | 通过 **离线数据构建 SR Ensemble**，再生成 **Ensemble Q‑functions**，实现 **跨任务快速适应**；证实单一 SR 在新任务上难以利用离线数据。 |
| **10**| *Adaptive control of recurrent neural networks using conceptors* | 在 **概念器 (conceptor)** 框架下加入 **自适应控制回路**，实时调节内部表征，以实现 **模式插值、网络降级稳健、输入失真鲁棒**。 |
| **15**| *Liquid Ensemble Selection for Continual Learning* | 受 **委托投票 (delegative voting)** 启发，研发 **动态模型委托** 策略，在 **分布转移** 场景下决定**哪些模型学习、哪些模型预测**，显著降低忘记率。 |
| **11**| *Universal Batch Learning Under The Misspecification Setting* | 对 **批学习** 中 **模型类未覆盖真实分布** 的情形进行 **极小化 regret** 分析，给出 **混合分布** 的最优学习器并提供 **Arimoto‑Blahut** 计算框架。 |

**技术对比**  
- **适应机制**：4/15 使用 **评估/投票** 评估样本或模型可信度；5 通过 **DRL** 决策 **容器层面的客户端**；8 采用 **Ensemble SR** 抽象化 **状态转移**；10 通过 **概念器** 动态调节网络内部状态。  
- **场景划分**：跨域连续学习（4）、联邦学习的 **On‑Demand**（5）、离线‑在线 RL 迁移（8）、序列生成与鲁棒性（10）、通用批学习理论（11）。  
- **实验验证**：4、5、8、10、15 均在 **多基准/真实数据** 上实现 **显著提升**（≥10%）或 **更快收敛**。

### 4. 图结构与异构图学习
**共性**：利用 **图神经网络（GNN）** 或 **因子化注意力** 来捕获 **大尺度空间关联**，并关注 **效率** 与 **异构信息整合**。

| 编号 | 论文标题 | 关键技术 |
|------|----------|----------|
| **1** | *Context Neural Networks* | 多变量时间序列的 **邻域图** 信息以 **线性复杂度** 融入模型。 |
| **9** | *OXYGENERATOR* | **Zoning‑varying graph message‑passing**：针对不同海区使用不同图结构，以适应 **时空异质性**。 |
| **22**| *CaFA* | **Factorized Attention**：把球面网格的注意力拆分为 **轴向卷积核**，复杂度 **O(axial²)**。 |
| **26**| *HGTDR* | **Heterogeneous Graph Transformer**：完整三步骤（构图 → 异构 Transformer → 全连接评分）实现 **端到端** 药物再利用。 |

**技术对比**  
- **图的构造**：1 采用 **相邻时间序列** 为边；9 依据 **海域分区** 构建 **分区图**；22 直接在 **球面网格** 上生成 **全局图**；26 通过 **知识图谱** 组合 **药物、蛋白质、疾病等异构节点**。  
- **模型核心**：1 与 9 使用 **消息传递**；22 引入 **因子化注意力**；26 采用 **Transformer** 处理 **异构元路径**。  
- **应用差异**：1、22、9 均聚焦 **时空预测**；26 面向 **生物医药**。

### 5. 新型神经网络结构（KAN、Chebyshev、ReLU）  
**共性**：通过 **函数逼近理论**（Kolmogorov‑Arnold、Chebyshev 多项式）或 **激活函数的分段线性**，在 **表达能力、参数效率、可解释性** 上取得突破。

| 编号 | 论文标题 | 结构创新 |
|------|----------|----------|
| **6** | *Chebyshev Polynomial‑Based Kolmogorov‑Arnold Networks* | 在 **KAN** 边上使用 **可学习的 Chebyshev 多项式** 作为边函数；在 **数字分类、合成函数、分形函数** 上表现出 **更少参数、更高可解释性**。 |
| **17**| *TKAN* | 将 **KAN** 与 **LSTM** 融合为 **Temporal KAN**，在 **递归层** 中引入 **记忆管理**，针对 **多步序列预测**。 |
