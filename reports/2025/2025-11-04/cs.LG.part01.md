# 2025-11-04 · cs.LG · Part 1/1

> 论文数：88 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑11‑04 cs.LG 每日研究动态报告  

**数据来源**：本日 cs.LG 类别下的 88 篇会议/期刊预印本（标题 + 摘要），全部基于作者提供的原文撰写，未进行任何推断或补充。  

---  

## 1. 本日热点研究方向概览  

| 序号 | 方向 | 涉及论文数 | 代表性关键词 |
|------|------|------------|----------------|
| ① | **量子‑经典混合机器学习** | 2 | QCNN、量子特征映射、Federated Quantum Kernel |
| ② | **因果‑解释与可解释模型** | 8 | CausalDDS、因果图神经网络、因果发现、因果结构、解释型时间序列、知识图嵌入 |
| ③ | **分布迁移、鲁棒性与不确定性** | 13 | Characteristic Function Loss、Gradient‑variation adaptivity、Bayesian Deep Learning、DP‑鲁棒优化、H‑Infinity 过滤、模型去学习、Underspecification、FP8‑MoE、Adaptive‑DRO、Var‑DRO |
| ④ | **高效训练、低精度与模型压缩** | 9 | FP8‑Flow‑MoE、FP8‑centric dataflow、模型迁移、Neural Operator Warm Starts、In‑situ Implicit Neural Compressors、Neural network initialization、Normalizing Flow 预调、FP‑QUBO 隐私、FP8‑MoE、FP8‑MoE 训练框架 |
| ⑤ | **大语言模型（LLM）推理加速与测试时尺度** | 9 | Opportunistic Expert Activation、Sequential‑Self‑Consistency、Inverse‑Entropy Voting、Apriel‑H1/Hybrid MoE、ConMeZO（零阶微调）、Direction‑Clamp PPO、UserAlign、LookUM、IterRef |
| ⑥ | **多模态/时空神经场与连续学习** | 5 | OmniField、CGLUBNF、OmniField、Neural Operator Warm Starts、VecComp、Channel‑ViT、LUMA‑RAG |
| ⑦ | **强化学习在医学、能源与机器人规划** | 5 | Multi‑Agent RL 目标‑中心碳离子治疗规划、GasRL（天然气储能）、Factual Interactive World Model、Reinforcement‑based Data Assimilation、Adaptive‑Neighborhood‑Constrained Q‑Learning |
| ⑧ | **图学习、图分割与图生成** | 7 | Probabilistic Cuts、Evolving Graph Learning (EvoOOD)、RoME（MILP‑MoE）、GraphBSI、Graph Homomorphism Distortion、DeepForm（组形成）、Stochastic Deep Graph Clustering |
| ⑨ | **生成模型与扩散/流模型** | 6 | NAIGN、LookUM、DFM（多样化流匹配）、IterRef、Diversified Flow Matching、Neural Operator Warm Starts（用于 PDE） |
| ⑩ | **行业与应用驱动的专用模型** | 13 | 心音异常检测 (QuPCG)、Arrhythmia H‑Infinity‑LSTM、Alzheimer BRAINS、Crime Predictor (HYSTL)、钢筋钢结构、Jet‑Fuel 需求预测、Pavement Digital Twin、Fishing‑Zone 预测、Ryegrass Growth Forecast、Polymer Property VLM、ECG‑FL (GAF)、Medical Imaging Underspecification、Corporate Credit Scoring (Omega²) |
| ⑪ | **理论与学习框架基础** | 6 | 计算可学习 (CPAC) 与 RER、Causal Discovery on Large Random Graphs、Adam Sharpness Theory、GRACE 教师选择、V‑GIB、Dynamic Priors for BO |

> **总体趋势**  
> 1. **因果与解释** 继续成为提升模型可靠性、跨域迁移与真实决策的核心手段。  
> 2. **低精度与硬件‑感知训练**（FP8‑MoE、FP8‑Flow‑MoE、量子核）正快速突破瓶颈，直接面向大模型部署与资源受限设备。  
> 3. **LLM 推理效率** 通过专家路由、序列化推理、逆熵投票等手段实现 **“更少算子、更高效”** 的新范式。  
> 4. **神经场与连续表示** 越来越多地用于 **跨模态、稀疏时空** 数据，兼顾精准插值与无网格化学习。  
> 5. **强化学习与多智能体** 结合 **因果/交互世界模型**、**分层决策**，在医学规划、能源调度等高风险领域显现成效。  
> 6. **分布迁移、鲁棒优化** 从统计度量（CF、Wasserstein）到自适应 DRO、Var‑DRO 形成完整的 **“从检测‑校正‑保障”** 链路。  

---  

## 2. 方向细分及代表性工作  

### 2.1 量子‑经典混合学习  
| 论文 | 核心贡献 | 任务 & 数据 |
|------|----------|--------------|
| **QuPCG** (1) | 首个把 **QCNN** 用于 **心音（PCG）** 异常检测；将 1‑D 信号经 **小波‑阈值压缩** 成 8×8 图像，仅需 **8 qubits**；在 HLS‑CMDS 数据集上达到 **93.33%**（测试）/ **97.14%**（训练） | 心音二分类（S3 / Murmur） |
| **Federated Quantum Kernel Learning** (13) | 将 **量子特征映射** 与 **联邦聚合** 结合，实现 **多变量 IoT 时间序列** 异常检测；通过本地量子电路压缩 kernel 统计，显著降低通信；在合成 IIoT 基准上优于经典联邦基线 | 多变量时序异常检测（隐私‑效率） |

> **共同点**：都把 **量子特征映射** 作为提升高维时序/信号关联的手段，且 **资源受限**（仅 8 qubits、低通信）是设计驱动。  
> **差异**：QuPCG 侧重 **单机 QCNN**（深度量子卷积），FQKL 强调 **分布式联邦** 与 **核方法** 的组合。  

### 2.2 因果‑解释与可解释模型  

| 论文 | 方法 | 主要创新 | 评估 |
|------|------|----------|------|
| **CausalDDS** (2) | 将药物分子拆分为 **因果子结构** 与 **噪声子结构**；基于 **条件干预** 与 **充分‑独立** 优化目标；显著提升 **cold‑start** 与 **OOD** 预测 | 子结构因果分离、干预机制、可解释子结构 | 超越所有基线，尤其在未知药物组合上 |
| **ProtoTSNet** (4) | 将 **ProtoPNet** 拓展至 **多变量时间序列**；使用 **组卷积 + 自动编码器预训练** 保留特征重要性 | 可视化原型“片段”在时序上对应的模式 | 在 UEA 30 数据集上，解释性方法中 **性能最佳** |
| **Causal Graph Neural Networks for Healthcare** (32) | 综述 **结构因果模型** 与 **因果图神经网络** 在医疗中的应用；提出 **因果数字双胞胎** 框架 | 从概念层面统一因果推理、干预、对抗性评估 | 指出计算成本、验证难点，提供研究路线图 |
| **Causal Discovery on Large Random Graphs** (34) | 在 **Erdős‑Rényi** 与 **Barabási–Albert** 随机 DAG 上给出 **误差收敛** 与 **维度自适应** 理论保证 | 强调 **稀疏/尺度自由** 条件下因果边定向可靠性 | 实验验证误差集中趋于 0 |
| **SKGE** (27) | 将 **实体嵌入** 限制在 **球面**；通过 **Spherization Layer** 进行非线性映射，关系采用 **平移‑投影** | **几何正则化** 产生 **硬负采样** 效果 | 在 FB15k‑237、CoDEx‑M 上显著超越 TransE |
| **GRACE** (61) | 提出轻量级 **GRACE** 指标，仅基于 **学生梯度分布** 评估 **教师‑学生** 知识蒸馏匹配度 | 与信息论的 **留一稳健性** 关联 | 在 GSM8K、MATH 上撒 Spearman 最高 86% |
| **V‑GIB** (30) | 在 **信息瓶颈** 中加入 **几何复杂度（曲率、内在维度）** 正则化；使用 **Hutchinson Traces**、**Jacobian Norm** 近似 | 将 **几何简洁性** 与 **信息压缩** 同时优化 | CIFAR‑10、Fashion‑MNIST 上显著提升少样本效能 |
| **H‑Infinity‑CNN‑LSTM** (23) | 在 LSTM‑CNN 中嵌入 **H‑Infinity 过滤器** 参数，提升对噪声与小样本的鲁棒性 | 控制系统理论与深度学习的跨界 | 在 PhysioNet CinC 2016 上 99.42% 准确率 |

> **共性**：**因果/结构化拆分** + **可解释原型/子结构** 为核心手段，强调 **跨域迁移** 与 **模型透明度**。  
> **亮点**：CausalDDS 与 ProtoTSNet 将 **因果/原型** 与 **深度特征抽取** 结合，实现 **解释性与高精度并存**；SKGE 与 V‑GIB 通过 **几何先验**（球面/曲率）直接约束嵌入空间，推动 **表示学习的结构化**。  

### 2.3 分布迁移、鲁棒学习与不确定性  

| 论文 | 关键技术 | 解决的问题 | 评估/结果 |
|------|----------|-------------|-----------|
| **CFL** (3) | 用 **特征函数 (Characteristic Function)** 估计高维分布差异 | 替代 KL/WS/KS 传统距离，提升 **Domain Adaptation** | 证明在频域测度上更强大 |
| **Gradient‑Variation Online Adaptivity** (11) | 通过 **Hölder 平滑** 的在线学习框架，自适应切换平滑/非平滑 Regret | 将 **在线适应** 与 **离线加速** 统一 | 获得 **通用** 加速优化器，首次在强凸情形实现 universality |
| **CGLUBNF** (5) | **Channel‑Gated Learning Unit** + **Graph Attention + Fourier Features**，并使用 **贝叶斯推断** 提供置信区间 | 处理 **缺失时空空气质量数据**，提供不确定性量化 | 在两大真实数据集上四种缺失模式均优于 5 种 SOTA |
| **OmniField** (6) | **连续神经场** 条件于 **可变模态**，使用 **跨模态 Crosstalk Block** 与 **迭代精炼** | **稀疏/噪声跨模态** 时空学习，无需网格化 | 超越 8 种强基线，噪声容忍接近干净输入 |
| **FP8‑Flow‑MoE** (14) | **FP8‑centric** 数据流、**缩放感知转置** 与 **融合 FP8 操作**，最大程度消除 Q/DQ | 解决 **MoE** 大模型低精度训练的 **双量化误差** | 在 671B 参数 MoE 上提升 **21% 吞吐**、降低 16.5 GB GPU 内存 |
| **Adaptive‑Neighborhood‑Constrained Q‑Learning** (35) | **邻域约束** 直接在 Bellman 目标上限制动作到数据点的邻域；渐进 **自适应半径** 基于数据质量 | 解决 **Offline RL** 中的 **外推错误** | 在标准离线基准上 **SOTA**，对噪声/少量数据更稳健 |
| **Var‑DRO** (86) | 基于 **样本方差** 为每个样本动态分配 **鲁棒预算**；两边 KL‑bound → **线性水填** 解析解 | 传统全局 DRO 过度
