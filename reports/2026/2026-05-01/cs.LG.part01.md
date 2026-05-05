# 2026-05-01 · cs.LG · Part 1/1

> 论文数：120 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑05‑01 cs.LG 科研动态报告  

**数据来源**：本日 cs.LG（机器学习）分类下的 120 篇预印本文献（标题 + 摘要），全部信息均直接取自摘要，未作任何推测。  

## 目录
1. 本日热点研究方向概览  
2. 细分主题与代表性工作  
   - 2.1 联邦学习与分布式优化  
   - 2.2 大语言模型（LLM）对齐、强化学习与多样性提升  
   - 2.3 生成模型（Diffusion / Flow / 树）与不确定性量化  
   - 2.4 量子机器学习与算子学习  
   - 2.5 多模态与视觉‑语言模型（VLM）的大规模长序决策  
   - 2.6 图神经网络、因果结构与图‑带宽学习  
   - 2.7 统计学习、度量学习与异常检测  
   - 2.8 模型压缩、量化与高效推理  
   - 2.9 安全、鲁棒性与对抗检测  
   - 2.10 强化学习的计算与安全效率提升  
   - 2.11 物理／科学机器学习（自由能、PDE、微分方程、医学）  
   - 2.12 其他创新方法与工具箱  
3. 新颖方法与技术亮点  
4. 值得关注的趋势与未来潜在研究方向  
5. 小结  

---

## 1. 本日热点研究方向概览  

| 方向 | 涉及论文数 | 关键词 |
|------|------------|--------|
| **联邦学习 / 分布式学习** | 5 | Federated Weather Modeling、FedHAW、FSCLB、Hierarchical FL、Federated Linear Contextual Bandits |
| **LLM 对齐、强化学习 (RLVR) 与多样性** | 8 | Uniform‑Correct Policy Optimization、ResRL、DoTS、UCPO、RLVR 多样性、RL with risk measures、Safety‑aware Lagrangian、Pass‑rate Reward for Code |
| **生成模型（Diffusion / Flow / 树）与不确定性** | 9 | Conformalized Quantum DeepONet、FES‑FM、VQ‑SAD、Binomial flows、Trees‑to‑Flows、Stable‑GFlowNet、Divergence‑is‑Uncertainty、Shadow Timestep Embedding、Scale‑Aware Adversarial Analysis |
| **量子机器学习 / 算子学习** | 1 | Conformalized Quantum DeepONet Ensembles |
| **长序列多模态决策 (VLM + RL)** | 2 | Odysseus (VLM long‑horizon RL)、PAMod (phase‑amplitude modulation for time‑series) |
| **图神经网络、因果发现 & 超图** | 4 | HyperODE RCA、M‑CaStLe、CECF、CCWL |
| **度量学习、异常检测、聚类** | 4 | Distance Metric Learning for Conditional Anomaly Detection、CluProp、Uniform‑Correct Policy Optimization (also touches diversity), CADI |
| **模型压缩、量化、低位表示** | 3 | BWLA、RCO (budget‑constrained compression)、AdaMeZO (zeroth‑order optimizer) |
| **安全、对抗、鲁棒性** | 6 | Adversarial Table Permutation、Affinity–Not‑Enough for MoE、RouteHijack (MoE attack)、Shadow Timestep Embedding (information injection)、Detecting Stubborn Hallucinations、Minimizing Collateral Damage in Activation Steering |
| **强化学习的效率/安全** | 7 | Model‑Based RL with Double Oracle, Augmented Lagrangian Multiplier Net, SAVGO, NonZero MCTS, Safe RL with Risk Measures, SAC‑ALaM, TeamTR |
| **科学/工程机器学习** | 14 | Free Energy Surface Sampling (FES‑FM)、Physics‑Informed Local Implicit Representation (PILIR)、MeshFT, USB (unbalanced Schrödinger Bridge), Helmholtz DeepONet, CGM‑JEPA, etc. |
| **工具/框架** | 6 | Odysseus (training framework), DoTS (test‑time synthesis), Psi‑RAG, EventADL, Forager (continual RL testbed), KAHM (query‑side semantic encoding) |

> **总体观察**：本日的论文集中体现了 **两大宏观趋势**：① **大模型与分布式协作**（联邦学习、层级 FL、LLM 对齐/多样性、模型压缩）正在快速融合；② **生成式模型的可靠性**（不确定性校准、对抗鲁棒、可解释性）成为跨领域的共同关注点。

---

## 2. 细分主题与代表性工作  

### 2.1 联邦学习与分布式优化  

| 论文 | 核心贡献 | 方法亮点 | 适用场景 |
|------|----------|----------|----------|
| **[1] Federated Weather Modeling on Sensor Data** | 将 **联邦学习** 引入天气预报，支持地面站、卫星、IoT 等多源传感器在不共享原始数据的前提下协同训练深度模型。 | 通过 **分布式系统** 保护数据隐私，同时利用地理分散的多样化数据提升全球/区域天气预测、异常检测的准确性与鲁棒性。 | 气象中心、智能城市、边缘传感网络。 |
| **[26] Federated Learning with Hypergradient‑based Online Update of Aggregation Weights (FedHAW)** | 提出 **FedHAW**：在每轮联邦训练结束后，以 **超梯度**（对聚合权重的梯度）在线更新客户端聚合系数。 | 超梯度计算开销低，能够在 **数据分布异质** 与 **通信噪声** 环境下提升全局模型的泛化与鲁棒性。 | 移动端、IoT 设备的联邦学习。 |
| **[34] Scaling Federated Linear Contextual Bandits via Sketching (FSCLB)** | 对 **联邦线性上下文 bandit** 引入 **SVD‑sketch** 以降低本地 O(d³) 计算和 O(d²) 通信开销。 | 双‑sketch 策略在决定是否通信时使用压缩矩阵替代协方差矩阵，保持 **最优 regret**（当 sketch 大于协方差秩时）。 | 大规模移动广告、推荐系统中需要 **在线探索‑利用** 的联邦场景。 |
| **[68] Hierarchical Federated Learning for Networked AI** | 将 **层级联邦学习 (HFL)** 视为 **网络架构感知** 设计框架，围绕 **三大设计轴**（架构参数、层级优化分解、层级通信实现）展开系统化论述。 | 强调 **收敛性随层级深度** 而变化，提供 **深层 HFL**（多层层级）相较于平面 FL 的优势与挑战。 | 大规模无线边缘智能、跨组织协同学习。 |
| **[95] Extreme Weather Bench**（虽然是天气评测基准，但与联邦天气建模互补） | 提供 **高影响天气事件** 的统一评估基准，囊括多尺度案例、观测数据与冲击指标，帮助 AI 天气模型（包括联邦模型）在真实极端情形下验证。 | 开源、可扩展、提供 **案例驱动** 的验证方式。 | 气象 AI、灾害预警系统。 |

**共性**：均聚焦 **异构数据、通信受限、隐私保护** 三大难点；通过 **模型聚合权重的自适应更新**（超梯度、Sketch）或 **层级结构的体系化设计**（HFL）实现 **可扩展性** 与 **性能提升**。  

---

### 2.2 大语言模型（LLM）对齐、强化学习与多样性提升  

| 论文 | 关键贡献 | 方法细节 | 评价指标 |
|------|----------|----------|----------|
| **[9] Uniform‑Correct Policy Optimization (UCPO)** | 发现 RLVR 中 **概率质量集中** 导致多样性坍塌，提出 **条件均匀惩罚** 使正确解的概率分布趋于均匀。 | 在 GRPO 基础上加入 **Conditional Uniformity Penalty**；实验显示 Pass@64 提升至 +10%（AIME24），方程级多样性提升 45%。 | Pass@K、解的多样性。 |
| **[13] ResRL (Residual RL) – Negative Sample Projection** | 将 **负样本投影到正样本子空间**，构造 **残差奖励**，在不牺牲多样性的前提下提升推理能力。 | 通过 SVD 获得正样本低秩子空间，投影负样本并对残差进行优势重新加权；在 12 项基准上均优于 NSR。 | Avg@16、Pass@128（数学推理） |
| **[20] Rethinking LLM Ensembling – Mixture‑model‑like Ensemble (ME)** | 将 LLM 集成视作 **混合模型**，在每一步 **随机挑选单模型** 生成下一个 token，省去完整集合的前向传播。 | 与传统 ensemble 相比 **1.78×‑2.68×** 加速，等价采样于全集。 | 推理速度、准确度（与传统 ensemble 基本持平）。 |
| **[44] Decouple before Integration – DoTS** | 通过 **任务向量算术** 在推理时合成 **SFT** 与 **RLVR** 两类微调检查点，避免灾难性遗忘与梯度冲突。 | 采用 **稀疏化 + 归一化** 并用 **贝叶斯优化** 调整合成系数；仅 3% 计算成本即可达到或超越联合微调。 | 数学推理基准、跨任务一致性。 |
| **[56] Evaluating Architectural Reasoning via Obfuscated Natural Number Game** | 通过 **变量混淆** 创建零知识环境，检验 LLM 是否真正具备 **纯粹逻辑推理** 能力。 | 发现通用模型（Claude‑Sonnet‑4.5、GPT‑4o）在混淆后性能显著下降，而专门的推理模型保持稳定。 | 推理准确率、推理时延。 |
| **[57] Deep Kernel Learning for Glaucoma Trajectories** | 将 **Transformer‑BERT** 特征提取器与 **GP** 核结合，实现对 **慢性疾病进展** 的高精度分层预测。 | 在 EHR 多模态数据上学习 **风险子群**，实现对高危患者的早期识别。 | 患者子群划分准确率、AUC。 |
| **[82] Learning in the Fisher Subspace – LoRA Initialization** | 用 **Fisher 信息矩阵**（下游数据导出的曲率）指导 LoRA 低秩子空间的初始化，使微调更贴合任务。 | 与仅依据权重大小的初始化相比，在多任务上显著提升效果。 | 各任务微调指标（如 GLUE、代码生成）。 |
| **[107] Exploring Pass‑Rate Reward in RL for Code Generation** | 实证表明 **Pass‑Rate 作为稠密奖励** 在无 critic RL（如 GRPO）中并未带来预期收益，提示需更精准的奖励设计。 | 对比二元通过/不通过奖励与 Pass‑Rate，分析梯度方向及学习动量。 | 代码生成 Pass@K、收敛速度。 |

**共性**：这些工作均聚焦 **LLM 对齐后的多样性、鲁棒性与效率**，从 **奖励函数设计**（UCPO、ResRL、Pass‑Rate）到 **模型组合策略**（ME、DoTS）再到 **微调初始化**（LoRA‑Fisher），形成了一个 **从训练目标到推理实现** 的完整闭环。  

---

### 2.3 生成模型（Diffusion / Flow / 树）与不确定性量化  

| 论文 | 创新点 | 关键技术 | 实验证明 |
|------|--------|----------|----------|
|
