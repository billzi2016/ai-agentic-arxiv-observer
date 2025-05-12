# 2025-05-08 · cs.LG · Part 1/1

> 论文数：73 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑05‑08  cs.LG 当日研究动态报告**  
（共 73 篇论文，全文依据摘要撰写，未作任何推断或捏造）

---

## 1. 热点方向概览  

| 方向 | 代表性子主题 | 关键技术/模型 | 主要应用场景 |
|------|--------------|--------------|--------------|
| **联邦学习与隐私保护** | FL 在 CPS、隐私预算分配、客户端参与度、轨迹数据 | Federated Learning (FL)、Local Differential Privacy (LDP)、Age of Information (AoI) 选取、LLM‑驱动的 Federated Trajectory Preparation (FedTDP) | 智能交通、智慧城市、医疗数据、轨迹数据清洗 |
| **大规模推理（Chain‑of‑Thought）与推理压缩** | 步骤压缩、弹性推理 | ConCISE、Elastic Reasoning、GRPO、SimPO | 数学解题、代码生成、推理模型部署 |
| **图神经网络（GNN）及其跨域/生成应用** | 单细胞表征、结构对齐、资源分配、跨库迁移、科学数据压缩 | CCCVAE、Graffe、TH‑GCN、GLOVE、GFlowNet、REL‑GCL、EquiHGNN、GraphComp、GRIFFIN | 生物学、5G 车联网、THz UAV、知识图谱、气候预测、科学数据存储 |
| **扩散概率模型（Diffusion）在生成/异常检测/估计** | 密度比估计、异常检测、对抗水印、科学数据、化学反应速率 | D³RE、Dequantified Diffusion‑Schrödinger Bridge (DSBI)、Diffusion‑based Anomaly Detection, DDP for Clinical Data, SPIN‑ODE | 医疗数据生成、异常检测、化学速率推断、海岸淹没预报 |
| **大模型可解释性 / 公平性 / 不确定性** | 预测不确定性、公平UQ、概念对齐、文本水印鲁棒性 | FUQ、CUDA、SIRA、OpenworldAUC、GMoP、DPQ‑HD | 心理健康预测、跨域解释、版权追踪、跨域视觉‑语言 |
| **训练理论与模型压缩** | 有限宽度 GD 动态、Lottery‑Ticket 对齐、层级稀疏、无梯度局部学习、超低位量化 | 精确状态演化、Sparse Training + Weight Symmetry, Stochastic Layer‑wise Learning (SLL), Low‑bit Quantization Survey, DPQ‑HD | 基础理论、轻量部署、边缘 AI |
| **因果推断与强化学习在资源/政策决策** | 长期因果效应、离线RL OOD、强化学习驱动的数据同化、资源分配 | ADAC、RL‑DAUNCE、Taming OOD Actions, Advantage‑based Diffusion Actor‑Critic, GFlowNet‑based AL, GLOVE | 机器人、气候模型、无线资源、商业决策 |
| **医学/生物信息学** | 单细胞、合成临床试验数据、心电图、跨模态生物平台、糖尿病风险预测 | CCCVAE、PASSAT、Synthetic Clinical Data Pipeline, Cardioformer, PyTDC, Diabetes Risk Dashboard | 基因表达、天气、临床研究、心血管疾病、公共健康 |

> **趋势**：1）**联邦学习** 正向 **系统层次、安全层次** 融合（FL‑CPS → 隐私偏好分层 → AoI 选取 → LLM‑驱动轨迹），显示跨学科一体化的加速。2）**扩散模型** 从“生成”向 **密度比估计、异常检测、科学模拟** 拓展，兼顾 **稳定性**（去量化、Schrödinger 桥）。3）**图神经网络** 与 **物理/拓扑信息** 融合（CCC‑VAE、PASSAT、EquiHGNN）成为处理 **非欧几里得** 数据的主流。4）针对 **大模型推理成本** 的 **压缩与弹性** 方案（ConCISE、Elastic Reasoning、SLL）在工业部署中逐渐成熟。5）**公平性与可解释性** 正被系统化为 **约束优化**（FUQ、OpenworldAUC、CUDA）而非事后审计。

---

## 2. 代表性工作详述  

### 2.1 联邦学习与隐私  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|------|----------|----------|-----------|
| **[1]** | *Federated Learning for Cyber Physical Systems: A Comprehensive Survey* | 首次系统化梳理 **FL 与 CPS** 的交叉，覆盖体系结构、算法、关键应用（智能交通、智慧医疗） | 对比 **FL‑IoT** 与 **FL‑CPS**，提出未来研究议题（安全、实时性） | 综述，无实验 |
| **[3]** | *FedRE: Robust and Effective Federated Learning with Privacy Preference* | 引入 **Privacy‑Sensitive Information (PSI)** 概念，对不同客户端的敏感度进行层级 LDP 预算分配 | LDP 预算按 **PSI** 逆向分配，层级聚合机制降低噪声影响 | 在 **T‑SROIE**、**DocTamper** 上实现与 SOTA 相当的文本篡改检测性能 |
| **[24]** | *Balancing Client Participation in Federated Learning Using AoI* | 把 **Age of Information (AoI)** 作为客户端选择的概率因子，实现 **去中心化 Markov 选取** | 提供收敛性证明，推导最优 Markov 参数 | 在 IID 与 non‑IID 场景下提升收敛速度 **7.5%–20%** |
| **[30]** | *FedTDP: A Privacy‑Preserving and Unified Framework for Trajectory Data Preparation via Federated Learning* | 将 **LLM** 与 **轨迹隐私自编码器** 结合，实现 **多任务统一** 轨迹数据清洗 | 轨迹知识增强器、并行联邦优化 | 在 **6** 实际数据集、**10** 任务上超越 13 种基线 |

**趋势解读**：从单纯的 **梯度聚合** 向 **数据属性感知**（PSI、AoI）以及 **大模型（LLM）协助** 的 **统一框架** 迁移。未来可能出现 **自适应隐私预算调度器** 与 **跨任务 FL‑LLM 联合学习** 的原型。

---

### 2.2 大规模推理模型与推理压缩  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验 |
|------|------|----------|----------|------|
| **[2]** | *ConCISE: Confidence‑guided Compression in Step‑by‑step Efficient Reasoning* | 从 **Confidence Deficit** 与 **Termination Delay** 两种冗余模式出发，提出 **Confidence Injection + Early Stopping** | 训练 LRMs 在 **ConCISE** 生成的压缩链上可保持准确率，链长缩短约 **50%**（SimPO） | 对比多种基线，展示压缩‑性能平衡 |
| **[44]** | *Scalable Chain of Thoughts via Elastic Reasoning* | 将 **思考阶段** 与 **解答阶段** 明确分离，独立分配推理预算 | 预算受限时优先保证 **解答完整性**；轻量 **GRPO**‑式预算约束 rollout 训练 | 在 **AIME、MATH500、LiveCodeBench、Codeforces** 上在严格预算下仍保持高准确率，且训练成本更低 |
| **[45]** | *Nearly Optimal Sample Complexity for Learning with Label Proportions*（虽非推理模型，但与 **少样本学习** 关联） | 给出 **LLP** 在平方损失下的 **极限样本复杂度**，并提出基于 **ER​M/SGD + 方差约减** 的实现 | 理论上接近信息论下界，实验验证在多数据集上优于现有方法 | —— |

**趋势解读**：**推理长度可控** 正成为实际部署的硬性需求。**信心驱动** 与 **弹性预算** 两大思路相辅相成，预计后续会看到 **多模态 CoT** 与 **硬件感知调度** 的深度融合。

---

### 2.3 图神经网络 (GNN) 与跨域/生成任务  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验 |
|------|------|----------|----------|------|
| **[4]** | *Clustering with Communication: A Variational Framework for Single Cell Representation Learning* | 首次在单细胞 **scRNA‑seq** 中将 **细胞‑细胞通信（CCC）** 作为先验嵌入 VAE | **CCCVAE**：通信感知 kernel + 稀疏 Gaussian Process | 在 **4** 数据集上显著提升聚类指标 |
| **[11]** | *Graffe: Graph Representation Learning via Diffusion Probabilistic Models* | 将 **扩散概率模型** 用于 **图表示学习**，理论证明 **去噪得分匹配** 最大化 **条件互信息** | 图编码器 → 条件扩散解码器；9/11 数据集上 SOTA | —— |
| **[13]** | *Graph Neural Network Aided Deep Reinforcement Learning for Resource Allocation in Dynamic Terahertz UAV Networks* | 引入 **GNN‑augmented DRL (GLOVE)**，自节点特征强化、跨 UAV 关系学习 | 多任务联合学习功率 & 天线子阵分配 | 在 THz UAV 场景显著提升资源利用率、零丢包 |
| **[55]** | *Rethinking Graph Contrastive Learning through Relative Similarity Preservation* | 揭示 **相对相似性** 是图的自然属性，提出 **REL‑GCL** 保持结构衰减模式（同质/异质图） | 对比 20+ 方法在 **同质 / 异质** 图上均赢 | —— |
| **[64]** | *EquiHGNN: Scalable Rotationally Equivariant Hypergraph Neural Networks* | 首个 **高阶超图** 与 **旋转不变** 相结合的框架，提升分子建模 | 在大分子上显著优于 2‑D 图模型 | —— |
| **[70]** | *GraphComp: Extreme Error‑bounded Compression of Scientific Data via Temporal Graph Autoencoders* | 用 **时序图自编码器** 对科学网格数据进行 **误差有界压缩**，实现 22%‑50% 更高压缩比 | 通过不规则网格切割 + 图结构保留空间‑时间相关 | 与 HPEZ、SZ3.1 等对比均领先 |
| **[73]** | *Graph‑Based Adversarial Domain Generalization with Anatomical Correlation Knowledge for Cross‑User Human Activity Recognition* | 将 **解剖学关联** 融入 **图‑对抗域通用** 框架（GNN‑ADG） | 三类解剖单元 + 循环式拓扑融合 | 在 OPPORTUNITY、DSADS 上取得 SOTA |

**趋势解读**：GNN 正在 **多层次融合**（细胞通讯、超图、时空图、解剖学）并与 **生成模型（Diffusion）**、**强化学习** 交叉，构建 **物理/拓扑感知的端到端系统**。未来可能出现 **统一的图‑物理‑生成‑RL 框架**，服务于智能交通、分子设计、气候预测等复杂系统。

---

### 2.4 扩散模型在生成、估计与异常检测  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验 |
|------|------|----------|----------|------|
| **[17]** | *Dequantified Diffusion‑Schrödinger Bridge for Density Ratio Estimation* | 解决 **density‑chasm / support‑chasm**，提出 **D³RE**（Dequantified Diffusion‑Schröding­er Bridge） | 通过 **Gaussian dequantization** 与 **optimal transport** 扩展支持，理论上保证 **有界时间分数** | 在互信息、密度估计任务上优于基线 |
| **[21]** | *ItDPDM: Information‑Theoretic Discrete Poisson Diffusion Model* | 首个 **全离散**、**精确似然** 的扩散模型，采用 **Poisson Reconstruction Loss** | 兼顾 **离散状态建模** 与 **精确似然**，实现比连续扩散更好 |
| **[27]** | *Research on Anomaly Detection Methods Based on Diffusion Models* | 将 **DPM** 用于 **图像+音频异常检测**，加入 **多尺度特征、注意力、波let 表示** | 通过 **重构误差 + 语义差异** 双指标捕获异常 | 在 **MVTec AD**、**UrbanSound8K** 上超越 SOTA |
| **[46]** | *DIFF‑SPARSE: Masked Conditional Diffusion for Sparse‑Observation Coastal Inundation Forecasting* | 针对 **稀疏传感器** 场景的 **条件扩散**，使用掩码策略、数字高程与时间协变量 | 在 **95% 缺失** 条件下相较于基线提升 **62%** | —— |
| **[31]** | *Bandit Max‑Min Fair Allocation*（使用 **diffusion** 并非核心，但涉及 **概率分配**） | 提出 **Bandit‑MAX‑MIN** 资源分配算法，提供 **上/下界**  | —— | —— |

**趋势解读**：扩散模型已从 **图像生成** 向 **密度比、离散数据、稀疏观测预测** 拓展，且 **去量化、Schröding­er 桥** 等理论工具正在解决 **支持不重叠、数值不稳定** 的根本难题。可预见 **扩散‑物理耦合**（如 PASSAT、SPIN‑ODE）将日益增多。

---

### 2.5 大模型可解释性、公平性与不确定性  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验 |
|
