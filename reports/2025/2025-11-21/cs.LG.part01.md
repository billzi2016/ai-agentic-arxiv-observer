# 2025-11-21 · cs.LG · Part 1/1

> 论文数：63 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑11‑21 cs.LG（机器学习）每日研究动态报告**  
（共 63 篇论文，按照技术主题归类并逐篇概述核心贡献）

---

## Ⅰ. 热点方向概览  

| 方向 | 涉及篇数 | 关键技术 / 关键词 | 研究动机 |
|------|----------|-------------------|----------|
| **1. 图结构建模与子图挖掘** | 5 | Graph Linear Transformations、DS‑Span、Graph‑based LLM routing、Monte‑Carlo Tree Search + 多Agent、全局路由批次生成（WGAN） | 传统 GNN 只能做局部信息传播，深层或跨跳聚合成本高；同时在实际系统（路由、专利、用户‑模型匹配）中需要对图的全局结构进行高效搜索与解释。 |
| **2. 大模型（LLM）个性化、对齐与安全** | 9 | PersonalizedRouter、FIRM、APRIL、Whistleblowing、Geometric‑Disentanglement Unlearning、PersonaAgent‑GraphRAG、Hybrid Classical‑Quantum BERT、Deterministic Inference across TP、SAM vs SGD 稳定性 | 随着模型规模爆炸，**多目标对齐**、**隐私/去中心化训练**、**用户偏好建模**以及**模型安全/可解释**成为核心需求。 |
| **3. 生成式分子/化学建模** | 5 | TS‑DFM、FlexiFlow、Diffusion as MD、Hash‑collision 影响、Periodic‑layer DLD | 生成高质量分子结构、过渡态预测以及分子动力学模拟的计算成本仍然是瓶颈，因而出现 **流匹配 / GAN / 物理‑驱动** 的混合方法。 |
| **4. 强化学习与控制** | 5 | Feudal Q‑learning、R2PS（部分可观测追捕）、Clustered LQR、Physical RL、Adaptive Policy‑Evaluation (APRIL) | 强化学习在层次结构、部分可观测和硬件约束下的 **收敛性/稳健性** 仍缺系统化理论，本文提供了收敛分析、信念保持以及物理实现的全新视角。 |
| **5. 时序 / 多变量时间序列学习** | 5 | EMTC、CroTad、Latent ODE for ECG、Step‑E（噪声标签清洗）、Mask‑redundancy k‑means | 长时序、噪声标签与子段异常检测是工业、医疗的关键痛点，研究围绕 **动态掩码、对比强化学习、连续 ODE 表示** 展开。 |
| **6. 联邦学习、分布式与高效推理** | 4 | FIRM、SSFMLFS、Layer‑wise 高冲击参数量化、Adaptive Layer‑wise 变换量化 | 目标是 **在保证隐私 / 低通信成本的前提下**，保持大模型的多目标对齐或低位宽推理能力。 |
| **7. 可解释/可持续 AI** | 4 | Energy Scaling Laws for Diffusion、Diffusion‑MD、Adversarial Transferability (BSS)、Deterministic Inference across TP | 关注 **能耗、碳足迹、对抗鲁棒性、结果可复现**，提供了从硬件层面到算法层面的度量与改进方案。 |
| **8. 其它多模态 / 业务应用** | 7 | sEMG‑to‑IMU、单细胞 RNA‑seq imputation、Patent Claim Tree‑Search、CubeletWorld 城市建模、微流体 DLD 优化、自动化质量控制（MALDI‑MS）等 | 体现机器学习向 **生物医学、城市规划、制造、材料科学** 的跨域渗透。 |

---

## Ⅱ. 代表性工作详细解读  

### 1. **Graph Linear Transformations（论文 [1]）**  
- **核心贡献**：提出 **Graph Linear Transformations（GLT）**，一种基于 **高斯信念传播（Gaussian Belief Propagation）** 的线性算子，可在一次矩阵乘法中直接实现 **直接邻居 + 间接邻居** 的特征混合。  
- **方法亮点**：  
  - 将图视为 **walk‑summable 高斯图模型**，通过构造精度矩阵得到不同的 **传播偏置**（如只保留边级交互或全局结构平滑）。  
  - 省去显式的多跳路径枚举，理论上对 **同质** 与 **异质**（homophilic / heterophilic）图均适用。  
- **实验与结果**：在 Cora、Citeseer、Pubmed（同质）以及 Texas、Cornell、Wisconsin（异质）上，GLT 的单层模型在 **分类准确率** 与 **宏 F1** 均超过最强的 **局部消息传递 GNN** 与 **动态邻居聚合模型**（如 GraphSAGE、GAT）。  

### 2. **PersonalizedRouter（论文 [2]）**  
- **核心贡献**：为 **多模态 LLM 选路** 场景构建 **图‑基用户偏好模型**，可在 **任务上下文、查询、候选 LLM、用户决策** 四类节点间形成 **异构图**。  
- **方法亮点**：  
  - 通过 **图嵌入 + 路径采样** 学习用户‑模型匹配度；  
  - 两种评估策略：**多成本‑效率仿真** 与 **LLM‑as‑Judge**，分别从离线仿真与在线审判两方面衡量。  
- **实验**：构建 **PersonaRoute‑Bench**（1000 人工模拟用户 × 10 LLM），在两种仿真下分别提升 **15.38% / 9.83%**，对新用户/新 LLM 的 **少样本适配** 能达到 **64.81% / 85.80%** 的满模型性能。  

### 3. **ToC：Tree‑of‑Claims Search（论文 [8]）**  
- **核心贡献**：将专利权利要求编辑视为 **蒙特卡洛树搜索（MCTS）** + **多代理 LLM** 的**结构化搜索**。  
- **系统组成**：  
  - **EditorAgent**（基于 LLM 提出编辑建议），  
  - **ExaminerAgent**（模拟审查员，用链式思考评估新颖性与现有技术），  
  - **多目标奖励**（新颖性、范围保留、语义一致性）。  
- **实验**：在 **1145 条专利请求** 的基准上，零样本/少样本均实现 **复合评分提升 8%**（最高 **9%**）。证明 **MCTS + 多代理** 能在 LLM 基础上提供可解释、可控的专利撰写优化。  

### 4. **FIRM（Federated In‑client Regularized Multi‑objective alignment，论文 [10]）**  
- **核心贡献**：在 **联邦学习** 场景下实现 **多目标对齐**（助人为乐 vs 安全）的 **通信‑高效** 方法。  
- **技术要点**：  
  - 每个客户端在本地 **正则化** 多目标优化，使 **保留梯度** 与 **遗忘梯度** 正交，从而 **无需向服务器发送多梯度**。  
  - 仅传输 **单套参数**，极大降低带宽占用。  
- **理论保障**：收敛至 **Pareto‑stationary** 点，并提供 **有限时间收敛** 上界。  
- **实验**：在 **LLM 对齐** 任务上表现出更平滑的训练曲线、较低的 **客户端分歧漂移**，并在 **Pareto 前沿** 上实现更好的 **帮助性 / 无害性** 权衡。  

### 5. **PepEVOLVE（论文 [4]）**  
- **核心贡献**：针对 **宏环肽**（macrocyclic peptide）设计，提出 **位置感知动态编辑** 框架。  
- **创新点**：  
  - **动态掩码 + CHUCKLES 移位** 增强预训练，使模型能自动发现 **高价值可编辑位点**；  
  - **多臂强盗路由器** 学习“哪类残基可带来高奖励”；  
  - **Group‑Relative Advantage** 在强化学习更新中提升稳定性。  
- **实验**：在 **Rev‑binding 宏环肽基准** 上，mean score 从 0.6 提升至 **0.8**，最优候选达到 **0.95**（对比 0.87），并且收敛步数显著减少。  

### 6. **CroTad：Contrastive Reinforcement Learning for Trajectory Anomaly Detection（论文 [6]）**  
- **核心贡献**：首次在 **子轨迹层面** 引入 **无阈值、对比强化学习** 的在线异常检测框架。  
- **技术路线**：  
  - **对比学习** 捕获多条正常轨迹的多样性；  
  - **强化学习** 负责实时异常得分，能够 **在线更新**。  
- **实验**：在两套真实城市交通数据（北京、旧金山）上，实现 **子段定位误差 < 5 m**，且对 **不规则采样、噪声** 具备鲁棒性。  

### 7. **Energy Scaling Laws for Diffusion Models（论文 [12]）**  
- **核心贡献**：将 **Kaplan‑style scaling law** 拓展至 **GPU 能耗预测**，基于 **FLOPs** 给出 **能耗‑模型‑硬件** 三维映射。  
- **实验设置**：四大 diffusion 系列（Stable Diffusion 2/3.5、Flux、Qwen）在 **A100 / A4000 / A6000** 三类 GPU、分辨率 256‑1024²、步数 10‑50、fp16/fp32、classifier‑free guidance。  
- **结果**：每类硬件内部 **$R^2>0.9$**，跨硬件 **rank‑correlation >0.85**，说明 **推理成本** 主要由 **迭代去噪** 主导，可用作 **绿色 AI 部署规划** 的基准。  

### 8. **Diffusion Models are Molecular Dynamics Simulators（论文 [46]）**  
- **核心贡献**：严谨证明 **扩散采样** 与 **Langevin 动力学** 完全等价：每一步反向去噪相当于 **Euler‑Maruyama** 积分，得分网络即 **能量梯度**。  
- **意义**：  
  - 将 **分子动力学** 的时间步长控制转换为 **模型容量 + 步数** 两个可调超参；  
  - 仅使用 **平衡构型快照** 即可训练 **无手工力场** 的 **MD**，并提供 **信息论误差界** 区分离散化误差与模型误差。  
- **实验**：在 **MD17** 数据集上，生成轨迹的 **自相关** 与传统 MD 相匹配，且在 1000 步采样时误差仅为 **0.07 kcal·mol⁻¹**。  

### 9. **Geometric‑Disentanglement Unlearning（论文 [16]）**  
- **核心贡献**：提出 **忘记‑保留** 之间的 **几何正交约束**：更新方向若与 **保留梯度子空间正交**，则局部保留损失不变。  
- **实现**：在任意 **梯度‑基忘记** 方法上加 **Projection (GU)**，实现 **side‑effect‑free** 的参数更新。  
- **实验**：在 **TOFU、MUSE、WMDP‑cyber** 三大 LLM 忘记基准上，忘记强度提升 **62%**，保留强度提升 **31%**。  

### 10. **Hybrid Classical‑Quantum BERT（论文 [42]）**  
- **核心贡献**：将 **n‑qubit 量子电路** 与 **BERT** 进行 **混合微调**，用于文本分类。  
- **技术细节**：  
  - 量子层负责 **高维特征映射 + 参数共享**，经典层负责 **语言建模**；  
  - 使用 **SPSA** 进行量子参数优化，避免对不可微分模块的反向传播。  
- **实验**：在 **AG-News、DBPedia** 等基准上，混合模型在 **准确率** 上略优于纯 BERT（+0.8%），并在 **参数量** 与 **推理延迟** 上实现 **30%** 的节省。  

### 11. **Deterministic Inference across Tensor Parallel (TP) Sizes（论文 [59]）**  
- **核心贡献**：开发 **树形不变核（Tree‑Based Invariant Kernels, TBIK）**，保证在不同 **TP** 规模（GPU 数）下 **位级相同** 的矩阵乘法与归约。  
- **实现**：在 **Triton**
