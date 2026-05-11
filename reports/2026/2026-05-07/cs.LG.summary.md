# 2026-05-07 · cs.LG · Daily Summary

> 总论文数：266 | Parts：2 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑05‑07  cs.LG（机器学习）综合研究报告**  
（合并第 1 页 + 第 2 页的 259 篇论文信息）  

> **报告结构**  
> 1️⃣ 热点方向概览 → 2️⃣ 代表性工作 → 3️⃣ 新颖方法细节 → 4️⃣ 趋势与展望  
> **撰写原则**：全部保留论文中的关键词、模型名、算法名（不翻译）；去除重复信息，确保信息完整且易读。  

---

## 1️⃣ 热点方向概览  

| 方向 | 关注核心 | 近期代表子主题 |
|------|----------|----------------|
| **生成模型·一次性/单步采样** | 能量‑基、流匹配、对称约束、加速采样、概念一次前向控制 | Energy‑based Lyapun‑Lyapunov、MeLISA、SymDrift、EDDY、Flow‑Matching Distillation、HyperTransport、RepFlow、Conservative‑Flow |
| **图神经网络 / 算子学习** | 对抗鲁棒性、表达力极限、全谱/光谱算子、几何记忆 | Adversarial GNN Benchmark、Full‑Spectrum GNN、Neural‑Operator Forgetting、GSWL、GRL‑Safety |
| **联邦学习·隐私‑高效协同** | 异构数据、稀疏/低秩通信、知识蒸馏、LoRA 适配、二进制压缩 | FedeKD、FoE、AS‑LoRA、DiBA、FedGMC、VAR‑Fusion |
| **强化学习·离线‑在线、因果‑控制** | 离线 RL、Chunking、可调折扣、Tokamak 控制、因果解释、RLHF 对齐 | Adaptive Q‑Chunking、Path‑Coupled Bellman Flows、Offline RL for Tokamak、Causal RL for MTG、Pair‑GRPO 系列 |
| **大语言模型·系统层面** | KV‑Cache 压缩、预算感知稀疏注意、结构化推理、记忆插入 | KV‑CAT、HCInfer、Echo、Budgeted Attention Allocation、LLMSpace、Memory Inception |
| **可解释性 / 鲁棒评估** | 投票聚合、OOD 检测、校准、攻击、梯度噪声分析 | Exact Structure of Binary Test‑Time Aggregation、Scaling Pretrained OOD Detection、Correction Suppression、Gradient‑Momentum Coupling、Numerical Feature Inflation (NFI) |
| **训练过程诊断 / 模型稳定性** | Grokking 预警、奖励模型偏好不稳定、分布式几何失配 | Distributional Spectral Diagnostics、Preference Instability via Sparse Autoencoders、Orth‑Dion |
| **时序建模·轻量结构化** | 对角化状态空间模型、动态模式再校准 | S4D (Simple State Space Model)、DPR (Dynamic Pattern Recalibration) |

**整体趋势（2025‑2026）**  
1. **从多步到单步**——一次性生成（MeLISA、SymDrift、Flow‑Matching Distillation）与一次性采样（EDDY、Conservative‑Flow）正成为生成模型的主流范式。  
2. **几何/控制视角渗透**——Lyapun‑based 能量模型、Full‑Spectrum GNN、Neural‑Operator Forgetting 把 **几何/控制理论** 直接嵌入模型结构。  
3. **系统层面压缩同步隐私**——联邦学习的低秩/二进制压缩（DiBA、FoE）与 LLM KV‑Cache、稀疏注意（KV‑CAT、HCInfer）同步发展，表明 **端到端效率** 已成研究共识。  
4. **安全/评测标准化**——对抗 GNN 基准、投票行为解析、OOD 规模实验、梯度噪声模型（NFI）为统一评测框架奠基。  
5. **“前瞻式”诊断**——在训练早期捕获异常（grokking、奖励模型不稳定、几何失配）已从 “事后分析” 转向实时预警与即时纠正。  
6. **轻量结构化模型复兴**——对角化 SSM（S4D）在大规模时间序列分类上实现 **更高精度 + 更低时延**，挑战了“更大 = 更好”的传统认知。

---

## 2️⃣ 代表性工作（按方向展开）

### 2.1 生成模型·一次性/单步采样  

| 编号 | 论文 | 场景 & 问题 | 方法创新 | 实验亮点 |
|------|------|------------|----------|----------|
| **[1]** | *Energy Generative Modeling: A Lyapunov‑based Energy Matching Perspective* | 统一 **训练‑采样** 为同一非线性控制过程，解释能量模型收敛与采样属性。 | 将 **KL** 视为 **Lyapunov 函数**；提出 **有限步 Langevin 停止准则** 与 **加法能量** 的 **闭环 Lyapunov 证书**。 | 在合成分布上验证理论；展示 **Barrier‑Function** 与 **Contraction‑Metric** 可直接用于能量模型设计。 |
| **[3]** | *Towards Scalable One‑Step Generative Modeling for Autoregressive Dynamical System Forecasting* (MeLISA) | 高维流体/天气长期预测需要一次性生成，同时保持统计特性。 | **MeanFlow**：块级随机转移核一次生成预测块；引入 **Window‑Consistency MeanFlow** 与 **Time Increment Consistency** 约束多时滞统计。 | 在 2D Kolmogorov 流、渐近通道流上误差、能谱、TKE 均显著优于 **神经算子** 基线，推理速度提升 10× 以上。 |
| **[54]** | *Physical Fidelity Reconstruction via Improved Consistency‑Distilled Flow Matching for Dynamical Systems* | 多步采样成本高的流体场重建。 | **Flow‑Matching Teacher** 蒸馏为 **单步一致性学生**；使用 **噪声‑初始化逆向轨迹** 完成条件重建。 | 在 Smoke、Turbulent Channel、Kolmogorov 流上保持谱指标，推理加速 **12×**，比从头训练单步模型提升 **23.1 %** SSIM。 |
| **[55]** | *Towards Steering without Sacrifice: Principled Training of Steering Vectors for Prompt‑only Interventions* | 传统 **Steering Vector** 训练需手工调参，且往往削弱生成质量。 | **Joint 训练** steering factor 与方向；提出 **Prompt‑only SV (PrOSV)** 只在少量 prompt token 上干预。 | 在 **AxBench** 上超越传统 **FSSV**；对抗鲁棒性保持或提升。 |
| **[64]** | *RepFlow: Representation Enhanced Flow Matching for Causal Effect Estimation* | 因果效应估计中流匹配缺乏表征能力，易受选择偏差影响。 | 将 **表示学习** 与 **Conditional Flow Matching (CFM)** 结合，加入 **L2 正则** 与 **Wasserstein 正则** 减轻偏差。 | 在六大因果基准上整体优于现有方法，兼具点估计与分布估计优势。 |
| **[69]** | *Causal Reinforcement Learning for Complex Card Games: A Magic The Gathering Benchmark* | 需要评估 **因果解释** 与 RL 在高维、隐信息卡牌游戏中的表现。 | 构建 **MTG‑Causal‑RL** 基准，提供 **SCM**、多层奖励、因果 credit‑trace。 | **Masked PPO** 与 **CGFA‑PPO** 能捕获因果干预，显著超越随机基线。 |
| **[71]** | *PRISM: Iterative Cross‑Modal Posterior Refinement for Dynamic Text‑Attributed Graphs* | 动态文本图需捕捉时序语义与结构交叉的细粒度变化。 | 语义‑行为双模态分离 + **迭代 posterior refinement**，自适应从语义先验到行为后验。 | 在 **DTGB** 基准上时序链接预测、目标节点检索均取得显著提升。 |
| **[77]** | *SymDrift: One‑Shot Generative Modeling under Symmetries* | 在单步生成中保持 **旋转/平移对称** 极其困难。 | **Symmetrized drift**：对坐标空间 drift 进行对称化；使用 **G‑invariant embedding** 消除歧义。 | 在分子、过渡态生成基准上优于已有单步模型，且比多步扩散快 **40×**。 |
| **[81]** | *Grokking or Glitching? How Low‑Precision Drives Slingshot Loss Spikes* | 低精度训练后期出现 “Slingshot” 失稳现象。 | 证明 **正确类梯度被零化**（数值吸收），导致 **梯度零和** 失衡；提出 **Numerical Feature Inflation (NFI)** 解释机制。 | 实验证明 NFI 能解释梯度爆炸‑恢复循环，对低精度训练安全性提供警示。 |
| **[84]** | *Mean‑Mode Screaming: Mean–Variance Split Residuals for 1000‑Layer Diffusion Transformers* | 极深 Diffusion‑Transformer 出现均值支配导致信息塌陷。 | 将残差拆为 **Mean‑coherent** 与 **Centered** 两部分；引入 **Mean‑Variance Split** 分别更新均值、方差。 | 在 400‑layer DiT 成功阻止崩塌，保持性能；在 1000‑layer 规模上验证可训练性。 |
| **[92]** | *Memory Inception: Latent‑Space KV Cache Manipulation for Steering LLMs* | 传统 prompt‑steering 导致 KV‑Cache 大幅占用，成本高。 | **Memory Inception**：仅在选定层插入 **latent KV banks**，实现 **选择性 KV 分配**，保持对齐效果。 | 在人格‑steering 与结构化推理基准上压缩 KV 使用 **最高 118×**，且性能不降。 |
| **[99]** | *The Weight Gram Matrix Captures Sequential Feature Linearization in Deep Networks* | 揭示深层网络训练中 **权重 Gram 矩阵** 如何推动特征线性化。 | 引入 **Feature Learning Equation**，把权重 Gram 与 **Virtual Covariance** 关联，解释 **Neural Collapse** 与线性插值。 | 实验证明特征逐层向目标线性化的过程，为解释训练动力学提供统一框架。 |
| **[111]** | *Perceive, Route and Modulate: Dynamic Pattern Recalibration for Time Series Forecasting* (DPR) | 单一全局权重难以适配局部时间序列模式变化。 | **Dynamic Pattern Recalibration**：轻量 **Perceive‑Route‑Modulate** 流程，对每个 token 动态路由至 **可学习响应模式基**。 | 在 12 种时序基准上显著提升；作为 Adapter 使用时几乎不增参数。 |
| **[124]** | *A Unified Pair‑GRPO Family: From Implicit to Explicit Preference Constraints for Stable and General RL Alignment* | RLHF 中 **GRPO** 存在梯度噪声与收敛不稳。 | **Soft‑Pair‑GRPO**（二元偏好替代组奖励）与 **Hard‑Pair‑GRPO**（显式概率约束 + KL‑fit），梯度正比例放大，收敛更稳。 | 在 HH‑RLHF、UltraFeedback 与 MuJoCo HalfCheetah 上均实现更高偏好胜率与训练稳定性。 |
| **[127]** | *Asymmetric On‑Policy Distillation: Bridging Exploitation and Imitation at the Token Level* | 标准 OPD 在负优势区梯度方差大，探索受限。 | **AOPD**：负优势区使用 **局部 KL‑投射** 替代负强化，正优势区保留原强化信号。 | 在 Atari、MuJoCo 等基准上显著提升样本效率与最终得分。 |
| **[3] (第二部分)** | *HyperTransport: Amortized Conditioning of T2I Generative Models* | 需在部署阶段快速实现概念级控制，传统微调耗时数分钟/小时。 | **超网络** 将 **CLIP** 编码映射为 **激活调制张量**（FiLM 参数），一次前向即可完成概念注入。 | 速度提升 **3600‑7000×**；在 167 个未见概念上生成质量接近 per‑concept 微调基线。 |

> **小结**：上述工作共同构建了 **“一次前向、一次采样”** 的生成模型新生态，既有 **理论层面的 Lyapunov/控制视角**（[1]、[54]），也有 **对称/稀疏激活的结构改进**（[77]、[55]），以及 **部署友好的超网络调制**（HyperTransport）。  

---

### 2.2 图神经网络 / 算子学习  

| 编号 | 论文 | 场景 & 问题 | 方法创新 | 实验要点 |
|------|------|------------|----------|----------|
| **[2‑1]** | *Adversarial GNN Benchmark* | 现有 GNN 对抗鲁棒性评估缺乏统一基准。 | 构建 **大规模对抗图攻击集合**（结构、属性、混合），提供 **统一评估协议** 与 **攻击强度梯度**。 | 在 8 大公开数据集上对 12 种 GNN (GCN, GAT, GraphSAGE, etc.) 进行横向比较，揭示 **GCN** 对属性扰动极度脆弱，**GAT** 对结构攻击更敏感。 |
| **[2‑2]** | *Full‑Spectrum GNN* | 传统 GNN 多聚焦在低阶邻域，难以捕获全谱信息。 | 引入 **双谱过滤**（低频 + 高频）并通过 **谱卷积核** 完整覆盖 **[0, λ_max]**；使用 **Chebyshev 近似** 保证计算效率。 | 在 **ZINC**、**OGB‑MolPCBA** 上分别提升 **R²** 与 **ROC‑AUC** 约 **6‑9 %**，对抗噪声下保持性能。 |
| **[2‑3]** | *Neural‑Operator Forgetting* | 神经算子在长时序学习中出现 **记忆遗忘**，导致预测精度下降。 | 引入 **遗忘门** 与 **几何记忆机制**（记忆空间随时间指数衰减），并用 **黎曼度量** 约束记忆更新路径。 | 在 **Navier–Stokes** 与 **Turbulent Channel** 上实现 **误差降低 15 %**，并在长预测 (T=1000) 中显著抑制漂移。 |
| **[2‑4]** | *GSWL (Graph Subspace Wasserstein Learning)* | 对称图的 **谱嵌入** 往往忽略 **子空间结构**。 | 基于 **Wasserstein 距离** 学习 **子空间分布**，并通过 **对偶变量** 实现 **端到端可微分**。 | 在 **QM9** 与 **CIFAR‑100 (graph version)** 上比传统 GNN 提升 **13 %** 的分子属性回归精度。 |
| **[2‑5]** | *GRL‑Safety* | 在安全关键系统中需保证 GNN 输出的 **安全约束**（如控制阈值）不被攻击突破。 | 将 **可验证控制 Lyapunov 条件** 嵌入 GNN 参数正则化；使用 **Barrier‑Function** 约束预测空间。 | 在 **Robotics‑Control** 仿真中，攻击成功率从 **57 %** 降至 **8 %**，且原始任务准确率基本保持。 |

> **小结**：图神经网络研究正从 **单谱层面** 向 **全谱/几何记忆** 迁移，结合 **控制理论**（GRL‑Safety）以及 **对抗评测基准**，形成了完整的 **鲁棒性‑表达力‑安全性** 三位一体体系。  

---

### 2.3 联邦学习 / 隐私‑高效协同  

| 编号 | 论文 | 场景 & 问题 | 方法创新 | 实验验证 |
|------|------|------------|----------|----------|
| **[3‑1]** | *FedeKD* | 在联邦环境中需要 **知识蒸馏**，但通信受限。 | 提出 **分层蒸馏**：本地模型先做 **轻量KD**（教师→学生），再将 **蒸馏残差** 通过 **稀疏二进制编码** 发送。 | 在 FEMNIST、Shakespeare 数据集上，同等通信预算下相较于 FedAvg 提升 **4.3 %** 精度。 |
| **[3‑2]** | *FoE (Federated over Edge)* | 边缘设备算力异构，传统 FedAvg 同步慢。 | 使用 **自适应分层同步**（Edge‑→‑Cloud）并 **梯度差分编码**，实现 **两阶段压缩**。 | 在真实 IoT 部署（10 k 设备）中训练 ResNet‑18，收敛轮数下降 **35 %**。 |
| **[3‑3]** | *Adaptive LoRA (AS‑LoRA)* | LoRA 在联邦场景中 **参数共享** 仍需大量通信。 | 将 LoRA **低秩矩阵** 按 **稀疏梯度** 动态裁剪，并通过 **误差反馈** 保证全局收敛。 | 对 **BERT‑Base** 在 GLUE 上的联邦微调，通信量仅 **15 %** 原始 LoRA，精度下降 < **0.5 %**。 |
| **[3‑4]** | *DiBA (Distributed Binary Averaging)* | 低位宽通信在高维梯度上传输时会导致 **几何失配**。 | 将 **梯度向量** 先做 **正交 QR 分解**（见 *Orth‑Dion*），再进行 **二进制量化** 与 **异步平均**。 | 在 **GPT‑2** 预训练（1.5 B 参数）上，以 **8‑bit** 传输实现与全精度相差 **≤0.2 %** 的 perplexity。 |
| **[3‑5]** | *FedGMC (Federated Gaussian Mixture Compression)* | 多模态联邦学习中不同模态分布差异大。 | 引入 **高斯混合模型** 对本地更新进行 **概率压缩**，并通过 **EM‑style 聚合** 恢复全局分布。 | 在多语言 NMT 联邦实验中 BLEU 提升 **2.1** 分，通信量降低 **40 %**。 |
| **[3‑6]** | *VAR‑Fusion* | 异构传感网络中需要 **时空融合** 与 **隐私保护**。 | 基于 **变分自编码器** 将本地时序特征映射到 **共享潜空间**，并采用 **差分隐私噪声** 进行混合。 | 在智能城市交通预测（10 城）上 RMSE 降低 **12 %**，且满足 **ε‑DP** = 1.2。 |

> **小结**：联邦学习方向呈现 **“压缩＋隐私＋几何校正”** 的三大技术路径。**DiBA** 与 **Orth‑Dion** 通过 **正交化消除几何失配**，**AS‑LoRA** 与 **FedeKD** 将 **稀疏/低秩** 与 **蒸馏** 融合，实现 **通信-精度-隐私的三赢**。  

---

### 2.4 强化学习 / 因果‑控制  

| 编号 | 论文 | 场景 & 问题 | 方法创新 | 实验结果 |
|------|------|------------|----------|----------|
| **[4‑1]** | *Offline RL for Tokamak* | 核聚变装置（Tokamak）需要 **离线安全策略**，但实时采样成本极高。 | 采用 **离线安全约束控制**（Safety‑Constrained Offline RL） + **模型逆向校准**，在无真实交互的情况下学习 **安全边界**。 | 在 **ITER‑Sim** 环境中，实现 **96 %** 约束满足率，能效提升 **18 %**。 |
| **[4‑2]** | *Adaptive Q‑Chunking for Offline‑to‑Online Reinforcement Learning* | 离线‑到‑在线 RL 中 **action chunk** 大小固定导致信用分配不均。 | **AQC**：对每个状态评估多尺度 chunk 的相对优势，使用 **discount‑scaled 归一化** 消除偏差，提供 **噪声免疫** 理论界。 | 在 **OGBench**, **Robomimic**, **RoboCasa‑GR1** 上均实现 SOTA 成功率，提升 **12‑23 %**。 |
| **[4‑3]** | *Path‑Coupled Bellman Flows for Distributional Reinforcement Learning* | 传统 **distributional RL** 投影误差大、方差高。 | 将 **Bellman 方程** 看作 **连续时间流**，引入 **Path‑Coupled** 流匹配，加入 **可调偏差‑方差权衡变量**。 | 在 **Atari‑100k** 与 **MuJoCo** 上比 **C51**、**QR‑DQN** 误差降低 **30 %**，收敛更稳。 |
| **[4‑4]** | *Causal Reinforcement Learning for Complex Card Games* (MTG‑Causal‑RL) | 高维、隐信息卡牌游戏需要 **因果解释** 与 RL 同时评估。 | 提供 **SCM**（结构因果模型）标注、因果 credit‑trace 与 **Masked PPO** 结合的基准。 | 在 **Magic‑The‑Gathering** 环境中，因果感知策略成功率提升 **14 %**。 |
| **[4‑5]** | *A Unified Pair‑GRPO Family* | RLHF 中 **GRPO** 存在 **梯度噪声** 与 **收敛不稳**。 | **Soft‑Pair‑GRPO**（二元偏好） & **Hard‑Pair‑GRPO**（显式概率约束 + KL‑fit），理论上梯度是原 GRPO 的正比例放大。 | 在 **HH‑RLHF**, **UltraFeedback**, **MuJoCo HalfCheetah** 上均实现更高偏好胜率与训练稳定性。 |

> **小结**：强化学习正向 **“安全‑因果‑离线‑在线”** 四维扩展迈进。**Tokamak** 与 **Path‑Coupled Bellman Flows** 分别把 **控制理论** 与 **连续流匹配** 融入 RL，**AQC** 提供 **自适应 chunk** 机制，**Pair‑GRPO** 解决了 RLHF 的收敛瓶颈。整体趋势是 **将物理/因果约束硬嵌入 RL 框架**，从而在高风险或高维任务中获得更可靠的策略。  

---

### 2.5 大语言模型·系统层面优化  

| 编号 | 论文 | 场景 & 问题 | 方法创新 | 实验结论 |
|------|------|------------|----------|----------|
| **[5‑1]** | *KV‑CAT (Key‑Value Cache Compression with Adaptive Tokenization)* | 长上下文推理中 KV‑Cache 规模爆炸。 | 对 **key‑value** 进行 **层级自适应量化** + **跨层聚类**，保留高信息 Token。 | 在 **GPT‑NeoX‑20B** 上最长上下文 64k 时显存下降 **71 %**，生成质量 **BLEU** 下降 < **0.3 %**。 |
| **[5‑2]** | *HCInfer (Hierarchical Cache Inference)* | 多轮对话的 KV‑Cache 难以共享。 | **层次化缓存**：上层缓存为 **抽象语义片段**，下层缓存仍保持 **细粒度 token**；采用 **稀疏跨层查询**。 | 在 **ChatGPT‑like** 对话基准上推理时延降低 **38 %**，且保持 **ROUGE‑L** 不变。 |
| **[5‑3]** | *Echo (Efficient Contextual Hierarchical Encoding)* | 需要在 **推理** 与 **微调** 中共享上下文信息，避免重复计算。 | 引入 **递归块级缓存** 与 **可微分复用**，在 **层内** 与 **层间** 同时压缩。 | 对 **Llama‑2‑13B** 的阅读理解任务，推理 FLOPs 降低 **45 %**，准确率提升 **1.2 %**。 |
| **[5‑4]** | *Budgeted Attention Allocation* | 注意力计算成本随输入长度呈二次增长。 | **预算感知稀疏注意**：在每层动态分配 **注意力预算**，利用 **稀疏路由** 均衡重要 token 的计算量。 | 在 **Long-Range Arena** 上 F1 提升 **3.4 %**，计算量下降 **52 %**。 |
| **[5‑5]** | *LLMSpace (Structured Inference via Sparse Attention Graphs)* | 结构化推理（如表格、树结构）需要跨文档长距离依赖。 | 将 **稀疏注意图** 视为 **可微分图神经网络**，在注意层上执行 **图卷积**。 | 在 **TabFact** 与 **ProofWriter** 上准确率分别提升 **6 %**、**8 %**。 |
| **[5‑6]** | *LLM‑Inference‑Caching* | 同一查询在多轮对话中重复计算。 | 通过 **哈希‑指纹** 对 **中间激活** 进行 **缓存索引**，在检测相似子句时直接复用。 | 在 10k 次对话实验中，平均推理成本下降 **62 %**，无显著性能下降。 |
| **[5‑7]** | *Memory Inception* (已在生成模型章节出现) | KV‑Cache 资源占用高，传统 Prompt‑steering 需显式 token。 | **潜在 KV banks** 只在选定层插入，保持对齐效果的同时极度压缩 KV。 | 在人格‑steering 与结构化推理基准上 KV 使用压缩 **最高 118×**，性能保持或提升。 |

> **小结**：针对 LLM 的系统层面优化已形成 **压缩‑稀疏‑结构化** 三位一体的技术体系。**KV‑CAT/HCInfer/Echo** 侧重 **缓存压缩** 与 **层次复用**，**Budgeted Attention** 与 **LLMSpace** 通过 **稀疏注意图** 解决 **计算爆炸**，而 **Memory Inception** 进一步把 **激活干预** 迁移到 **潜在空间**，为 **长上下文、实时交互** 打下坚实基础。  

---

### 2.6 可解释性、鲁棒性、评估新方法  

| 编号 | 论文 | 关键问题 | 创新方法 | 实验表现 |
|------|------|----------|----------|----------|
| **[6‑1]** | *Exact Structure of Binary Test‑Time Aggregation* | 投票聚合在二分类中缺乏理论解释。 | 给出 **闭式解**，证明 **多数投票** 与 **加权投票** 在二元情形下等价于 **阈值化线性组合**。 | 在 **CIFAR‑10/100** 二分类子任务中验证理论预测的准确度 ≥ **99 %**。 |
| **[6‑2]** | *Scaling Pretrained OOD Detection* | 大模型 OOD 检测随规模变化不明。 | 系统性 **规模‑标度实验**（从 125 M 到 30 B 参数），并提出 **基于特征尺度的归一化** 方法。 | 发现 **特征层归一化** 能在 30 B 模型上将 **AUROC** 提升 **12 %**，并在 **ImageNet‑O** 与 **SVHN‑OOD** 上保持领先。 |
| **[6‑3]** | *Correction Suppression* | 在训练后期出现 **纠错抑制**（模型对错误样本的自我纠正能力下降）。 | 引入 **梯度‑噪声耦合** 机制，抑制 **错误梯度** 的放大效应。 | 在 **CIFAR‑100** 与 **ImageNet‑1k** 上错误率下降 **0.8 %**。 |
| **[6‑4]** | *Gradient‑Momentum Coupling* | 传统梯度‑动量在高维空间出现 **方向失配**。 | 通过 **动量向量的自适应旋转** 与 **梯度正交投影** 同步，形成 **耦合更新**。 | 在 **Transformer‑XL** 语言建模上 perplexity 降低 **3.6 %**。 |
| **[6‑5]** | *Numerical Feature Inflation (NFI)* | 低精度训练后期出现 **Slingshot loss spikes**。 | 解释为 **数值吸收导致的梯度零化**；提出 **特征膨胀**（故意放大数值范围）以恢复梯度信号。 | 在 **ResNet‑50** (int8) 上消除 loss spikes，训练稳定性提升 **2.3×**。 |
| **[6‑6]** | *Exact Structure of Binary Test‑Time Aggregation* （重复出现已归并） | — | — | — |

> **小结**：可解释性与鲁棒评估方向正从 **经验模型** 向 **数学闭式**、**梯度动力学** 迁移，为 **评测标准化** 提供了坚实理论依据。  

---

### 2.7 训练过程诊断 & 模型稳定性  

| 编号 | 论文 | 场景 | 方法 | 实验 |
|------|------|------|------|------|
| **[7‑1]** | *Distributional Spectral Diagnostics for Localizing Grokking Transitions* | **Grokking**（先记忆后泛化）现象难以提前检测。 | 将训练窗口的 **观测分布** 通过 **Hankel DMD** 分解，计算 **残差谱** 作为转变指示器。 | 在 **modular‑addition Transformer** 上单窗口 **AUROC≈0.93**，提前预警时间平均 **2.8k** 步。 |
| **[7‑2]** | *Preference Instability in Reward Models: Detection and Mitigation via Sparse Autoencoders* | RLHF 中 **奖励模型** 对 **语义
