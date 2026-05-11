# 2026-05-07 · cs.LG · Part 1/2

> 论文数：259 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑05‑07 cs.LG 研究动态报告（第 1 页 / 共 259 篇）

> **报告结构**  
> 1️⃣ 热点方向概览  
> 2️⃣ 生成模型前沿（能量模型、单步流、对称约束、加速采样）  
> 3️⃣ 图神经网络与几何/算子学习（鲁棒性、表达力、理论新解）  
> 4️⃣ 联邦学习与隐私‑高效协同（知识蒸馏、LoRA、稀疏通信）  
> 5️⃣ 强化学习与离线/自适应控制（Tokamak、Chunking、Discounting、安全评估）  
> 6️⃣ 大语言模型推理与系统层面优化（KV‑Cache、预算感知、稀疏注意）  
> 7️⃣ 可解释性、鲁棒性与评估新方法（投票、OOD、校准、攻击）  
> 8️⃣ 未来趋势与研究空白  

> **撰写原则**  
> • 依据摘要不作推断，只呈现论文自报核心贡献。  
> • 所有模型、数据集、算法名称保持原文不译。  
> • 每篇论文均给出 **问题场景 → 方法要点 → 实验验证**，并在同一方向下对比亮点。  

---

## 1️⃣ 热点方向概览

| 方向 | 核心议题 | 代表性子主题 |
|------|-----------|--------------|
| **生成模型** | 静态能量‑基、单步流匹配、对称约束、采样加速 | Energy‑based Lyapunov视角、MeanFlow/MeLISA、SymDrift、EDDY、Conservative‑Flow、Flow‑Matching Distillation |
| **图神经网络 / 算子** | 对抗鲁棒性、表达力极限、几何失真、全谱/光谱算子 | Adversarial GNN Benchmark、Full‑Spectrum GNN、Neural‑Operator Forgetting、GSWL、GRL‑Safety |
| **联邦学习** | 异构数据、通信压缩、隐私‑感知、低秩/二进制压缩 | FedeKD、FoE、Adaptive LoRA (AS‑LoRA)、DiBA、FedGMC、VAR‑Fusion等 |
| **强化学习** | 离线 RL、Chunking、变动折扣、控制‑最大化 | Offline RL for Tokamak、Adaptive Q‑Chunking、AdaGamma、SOPE、RVPO、Control‑Maximization |
| **LLM 系统层面** | KV‑Cache 可压缩、预算‑感知注意、稀疏推理、结构化推理 | KV‑CAT、HCInfer、Echo、Budgeted Attention Allocation、LLMSpace、LLM‑Inference‑Caching |
| **可解释性/评估** | 投票行为、OOD 检测、纠错抑制、鲁棒评估、梯度噪声分析 | Exact Structure of Binary Test‑Time Aggregation、Scaling Pretrained OOD Detection、Correction Suppression、Gradient‑Momentum Coupling、NFI (Numerical Feature Inflation) |

> **整体趋势**：  
1. **从多步到单步**——多篇工作（MeLISA、MeanFlow、FP‑FM、SymDrift、EDDY）致力于一次性生成或一次性采样，以摆脱传统的逐步扩散/去噪过程。  
2. **几何/控制视角渗透**——能量模型采用 Lyapunov/控制理论，Full‑Spectrum GNN 引入双谱过滤，Neural‑Operator Forgetting 引入几何记忆模型，凸显“几何+控制”已成为设计核心。  
3. **系统效能与隐私同步**——在 Federated Learning 与 LLM 推理中， **通信/存储压缩**（DiBA、FoE、KV‑CAT、HCInfer、Echo）与 **隐私保障**（FedeKD、AS‑LoRA、VAR‑FL）并行发展，表明业界已经进入 **端到端系统层面** 的优化阶段。  
4. **安全/评估方法标准化**——对抗 GNN 基准、投票行为解析、OOD 检测的标度实验、纠错抑制分析等，为以后统一评测框架奠定基石。  

---

## 2️⃣ 生成模型前沿

| # | 论文标题 | 研究问题 & 场景 | 方法创新点 | 实验与发现 |
|---|----------|----------------|------------|------------|
| **[1]** | *Energy Generative Modeling: A Lyapunov‑based Energy Matching Perspective* | 统一 **训练‑采样** 为同一非线性控制过程；解释能量模型的收敛与采样属性。 | 将 KL 视为 **Lyapunov函数**；提出 **有限步 Langevin 停止准则**；证明 **加法能量** 保留 Gibbs 不变分布并具备闭环 Lyapunov 证书。 | 在合成分布上验证理论预测；展示 Lyapunov 框架可用于 **Barrier‑Function** 与 **Contraction‑Metric** 设计，拓宽能量生成的控制工具箱。 |
| **[3]** | *Towards Scalable One‑Step Generative Modeling for Autoregressive Dynamical System Forecasting* (MeLISA) | 高维流体动力学长期预测，需保持统计特性且一次性生成。 | **MeanFlow** 通过块‑级随机转移核一次生成预测块；引入 **Window‑Consistency MeanFlow** 与 **Time Increment Consistency** 目标，约束多时滞统计。 | 在 2D Kolmogorov 流 & 渐近通道流上，MeLISA 超越神经算子基线（误差、能谱、TKE），且推理速度与或优于神经算子。 |
| **[4]** | *Adaptive Q‑Chunking for Offline‑to‑Online Reinforcement Learning* | 传统离线‑至‑在线 RL 固定 action chunk 大小导致效率/信用分配失衡。 | **AQC**：为每个状态比较多尺度 chunk 的优势相对基线，使用 **discount‑scaled归一化** 消除偏差；给出噪声免疫理论界。 | 在 OGBench、Robomimic、RoboCasa‑GR1 上实现 SOTA 成功率；可直接提升大规模 VLA 模型的 chunk‑based 规划。 |
| **[13]** | *Information‑Preserving Domain Transfer with Unlabeled Data in Misspecified SBI* (SPIN) | SBI 在模型失配下常出现后验偏差，单纯对齐分布不保留参数信息。 | **双向循环翻译**：在训练时把模拟数据翻译到真实域再翻回，利用原始模拟标签强制 **参数‑相关互信息** 保持。 | 在合成与真实物理基准上，随着失配程度升高，SPIN 的后验误差改进更加明显。 |
| **[22]** | *CoMemNet: Contrastive Sampling with Memory Replay Network for Continual Traffic Prediction* | 连续流量预测需应对网络拓扑演化，传统模型采用静态图。 | 双分支 **Online/Target**：Target 通过 Wasserstein‑Distance 提取动态对比样本；加入 **Node‑Adaptive Temporal Memory Buffer** 防止记忆爆炸。 | 在三大真实交通数据集上 SOTA 性能；显著缓解灾难性遗忘。 |
| **[30]** | *Reward Shaping and Action Masking for Compositional Tasks using Behavior Trees and LLMs* | 复合任务的子任务奖励与动作遮罩缺乏可重用性与鲁棒性。 | 使用 **行为树 (BT)** 结构化奖励与遮罩；通过 **SMT‑solver** 验证 BT 正确性；实现自动化子任务生成。 | 在五个组合任务上，相比基线提升训练效率与成功率；展示 BT‑LLM 融合的 **可验证可组合** 特性。 |
| **[43]** | *RepFlow: Representation Enhanced Flow Matching for Causal Effect Estimation* | 传统流匹配在因果效应估计中缺少表征能力，易受选择偏差。 | 将 **表示学习** 与 **Conditional Flow Matching (CFM)** 结合；使用 **L2 正则化** 保证潜在空间尺度；通过 Wasserstein 正则化减轻选择偏差。 | 在六大因果基准上整体优于现有方法，兼具点估计与分布估计优势。 |
| **[54]** | *Physical Fidelity Reconstruction via Improved Consistency‑Distilled Flow Matching for Dynamical Systems* | 高保真流体场重建成本高（多步采样）。 | 将 **流匹配教师** 蒸馏为 **单步一致性模型**；使用噪声‑初始化的 **逆向轨迹** 直接实现条件重建。 | 在 Smoke、Turbulent Channel、Kolmogorov 流上，学生模型保持谱指标，推理加速 12×；比从头训练的单步模型提升 23.1% SSIM。 |
| **[55]** | *Towards Steering without Sacrifice: Principled Training of Steering Vectors for Prompt‑only Interventions* | 现有 SV 训练需手工调节 factor，且全序列 SV 常削弱生成质量。 | **Joint 训练** steering factor 与方向；引入 **Prompt‑only SV (PrOSV)** 只在少量 prompt token 上干预。 | 在 AxBench 上 PrOSV 超越传统 FSSV；在对抗鲁棒性上保持或提升性能。 |
| **[64]** | *TFM‑Retouche: A Lightweight Input‑Space Adapter for Tabular Foundation Models* | Tabular Foundation Models 在不同任务间微调成本高，且表现差异大。 | **输入‑空间残差适配**，保持 backbone 冻结；使用 **后置 identity guard** 防止负迁移。 | 在 TabArena‑Lite (51 任务) 上提升 56 Elo，位居 Pareto 前沿。 |
| **[69]** | *Causal Reinforcement Learning for Complex Card Games: A Magic The Gathering Benchmark* | 需同时评估 **因果解释** 与 RL 在高维、隐信息卡牌游戏中的表现。 | 构建 **MTG‑Causal‑RL** 基准，提供 **SCM**、多层奖励、因果 credit‑trace。 | 探索性评估显示 **Masked PPO** 与新 **CGFA‑PPO** 能捕获因果干预，超过随机基线。 |
| **[71]** | *PRISM: Iterative Cross‑Modal Posterior Refinement for Dynamic Text‑Attributed Graphs* | 动态文本图需捕捉时序语义与结构交叉的细粒度变化。 | 将 **语义‑行为** 双模态分离；采用 **迭代 posterior refinement**，自适应从语义先验到行为后验。 | 在 DTGB 基准上在时序链接预测、目标节点检索上取得显著提升。 |
| **[77]** | *SymDrift: One‑Shot Generative Modeling under Symmetries* | 对称约束（旋转、平移）在单步生成中难以保持。 | **Symmetrized drift**：对坐标空间 drift 进行对称化；引入 **G‑invariant embedding** 消除歧义。 | 在分子、过渡态生成基准上优于已有单步模型，且比多步扩散快 40×。 |
| **[81]** | *Grokking or Glitching? How Low‑Precision Drives Slingshot Loss Spikes* | 训练后期出现 “Slingshot” 失稳现象，未有量化解释。 | 证明在高置信度阶段 **正确类梯度被零化**（数值吸收），导致 **梯度零和** 失衡；提出 **Numerical Feature Inflation (NFI)** 机制。 | 实验证明 NFI 能解释梯度爆炸‑恢复循环；对低精度训练的安全性提供理论警示。 |
| **[84]** | *Mean‑Mode Screaming: Mean–Variance Split Residuals for 1000‑Layer Diffusion Transformers* | 极深 Diffusion‑Transformer 出现 **Mean‑Mode Screaming** ——均值支配导致信息塌陷。 | 将残差分为 **Mean‑coherent** 与 **Centered** 两部分；引入 **Mean‑Variance Split** 使均值与方差分别更新。 | 在 400‑layer DiT 上成功阻止崩塌，保持性能；在 1000‑layer 规模上验证可训练性。 |
| **[92]** | *Memory Inception: Latent‑Space KV Cache Manipulation for Steering LLMs* | 传统 prompt‑steering 会在 KV‑Cache 中占据大量显式 token，导致长对话成本高。 | **Memory Inception**：仅在选定层插入 **latent KV banks**，实现 **选择性 KV 分配**；并保持对齐效果。 | 在人格‑steering 和结构化推理基准上，显著压缩 KV 使用（最高 118×）且保持或提升性能。 |
| **[99]** | *The Weight Gram Matrix Captures Sequential Feature Linearization in Deep Networks* | 揭示深层网络训练中 **权重 Gram 矩阵** 如何决定特征线性化。 | 引入 **Feature Learning Equation**，将权重 Gram 与 **Virtual Covariance** 关联，解释 **Neural Collapse** 与线性插值。 | 通过实验验证特征逐层向目标线性化的过程，为解释训练动力学提供统一框架。 |
| **[111]** | *Perceive, Route and Modulate: Dynamic Pattern Recalibration for Time Series Forecasting* (DPR) | 统一模型在全局权重上难以适配时间序列局部模式变化。 | **Dynamic Pattern Recalibration**：轻量化 **Perceive‑Route‑Modulate** 流程，对每个 token 动态路由到 **可学习响应模式基**。 | 在 12 种时序基准上显著提升，且作为 Adapter 使用时几乎不增参数。 |
| **[124]** | *A Unified Pair‑GRPO Family: From Implicit to Explicit Preference Constraints for Stable and General RL Alignment* | RLHF 中 GRPO 存在 **梯度噪声** 与 **收敛不稳定** 的问题。 | 提出 **Soft‑Pair‑GRPO**（将组奖励改为二元偏好），理论上梯度是原 GRPO 的正比例；进一步引入 **Hard‑Pair‑GRPO** 加入 **显式概率约束** 与 **KL‑fit**。 | 在 HH‑RLHF、UltraFeedback 与 MuJoCo HalfCheetah 上均实现更高的偏好胜率与训练稳定性。 |
| **[127]** | *Asymmetric On‑Policy Distillation: Bridging Exploitation and Imitation at the Token Level* | 标准 OPD 在负优势区梯度方差大、探索受限。 | **AOPD**：在负优势区使用 **局部 KL‑投射** 替代负强化；正优势区仍保留
