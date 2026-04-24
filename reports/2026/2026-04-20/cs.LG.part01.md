# 2026-04-20 · cs.LG · Part 1/1

> 论文数：101 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑04‑20  cs.LG 当日研究动态报告**  
（共 101 篇论文，全文基于摘要，未作任何捏造或推断）

---

## 一、整体概览与热点趋势

| 主题 | 关键技术/方法 | 代表性论文（篇号） | 近期发展趋势 |
|------|---------------|-------------------|--------------|
| **1. Diffusion 模型与受约束生成** | 流匹配、 Landing 机制、 多步抽样、 离散‑扩散采样顺序优化 | 1‑Grokking of Diffusion Models、14‑Efficient Diffusion under Non‑convex Constraints、42‑DMF、63‑NI Sampling、80‑Discrete Tilt Matching、93‑Denoising Recursion Models | 从 **算法可解释性** → **高效约束采样** → **离散‑扩散的序列优化**，形成“可解释 + 可控 + 高效”三位一体的研发路线。 |
| **2. 大语言模型（LLM）安全、对齐与可控性** | Safety Anchor、几何稳定性（Geometric Canary）、 低秩适配（HiP‑LoRA、LoRaQ）、 连续‑Steerability 检测、 Preference Optimization‑Disentanglement、 纠错‑纠偏率（Correction & Corruption） | 2‑SafeAnchor、5‑The Geometric Canary、10‑HiP‑LoRA、38‑LoRaQ、45‑Disentangled Preference Optimization、46‑Correction & Corruption、98‑Harmful Intent Geometry | **安全性从“输出前几词”向全序列、嵌入空间几何属性迁移**，并通过 **低秩/稀疏/光谱约束** 抑制灾难性遗忘；同时出现 **概率校准** 与 **纠错率分析** 的新评估范式。 |
| **3. LLM 推理、链式思考与记忆管理** | 长链思考 (CoT) 校准、 随机‑梯度‑强化学习 (RLVR)、 神经垃圾回收、 动态中止 (Dynamic Abstention)、 隐空间策略优化 (LEPO) | 16‑LEPO、19‑Learning to Correct、26‑Neural Garbage Collection、56‑Knowing When to Quit、73‑LPSR、68‑CUTS、70‑Hybrid‑Domain Entropy (HEAL) | **“让 LLM 具备可控的推理路径与记忆压缩”** 成为主流：从 **算法层面的梯度校正** → **缓存‑蒸馏‑回滚机制** → **动态中止/抽样**，显著提升计算效率与解答质量。 |
| **4. 参数高效微调（PEFT）与 Continual Learning** | LoRA 低秩适配、 HiP‑LoRA 光谱预算、 SafeAnchor 安全锚点、 任务‑特定梯度投影、 Proximal Decoupling | 2‑SafeAnchor、10‑HiP‑LoRA、94‑Task Switching Without Forgetting、45‑Disentangled Preference Optimization（RC） | 通过 **低秩+光谱约束** 与 **梯度投影到安全子空间** 实现 **跨域、跨任务的连续适配**，并在 **灾难性遗忘** 与 **多适配器合并** 等方面取得显著突破。 |
| **5. KV‑Cache 与长上下文压缩** | MoE‑nD 多层专家路由、 KV‑Cache 结构化压缩 (Eviction + Quantization)、 深度‑缓存下界理论、 KV‑Cache 预测性蒸馏 (FlashFPS) | 4‑MoE‑nD、22‑How Much Cache Does Reasoning Need?、7‑FlashFPS、11‑LLM‑AUG (利用 LLM 生成嵌入层数据)、35‑Predicting LLM Compression Degradation | 逐步从 **统一压缩策略** → **层级异构路由** → **理论深度‑缓存下界**，形成 **“压缩‑可解释‑可预测”** 的完整技术链。 |
| **6. 多智能体协作与信用分配** | COSAC（SeqAU）、 MADDPG‑K、 对策‑去噪‑信用‑分配 | 3‑COSAC、41‑Scalable Neighborhood-Based Multi‑Agent Actor‑Critic、10‑Credit Assignment Variance via Counterfactual Reasoning (101) | **无评审（critic‑free）信用分配** 与 **局部邻域 critic** 成为主流，解决 **团队规模扩展** 与 **方差爆炸** 的难题。 |
| **7. 专用硬件与系统架构** | M100 数据流架构、 Apple NPU‑MoE 推理、 KV‑Cache 硬件友好压缩、 低功耗 µNPU 生态（PhysioLite） | 15‑M100、86‑Efficient Mixture‑of‑Experts LLM Inference with Apple Silicon NPUs、33‑Towards Real‑Time ECG and EMG Modeling on µNPUs | **硬件‑软件协同设计** 越来越聚焦 **数据流‑无缓存** 与 **块状专家路由**，实现 **成本‑性能双提升**。 |
| **8. 领域‑特化模型与基准** | TeleEmbedBench (电信 RAG)、 LLM‑AÛG (无线数据增强)、 CAARL (时序共演预测)、 AeroTransformer (气动预测) | 12‑TeleEmbedBench、11‑LLM‑AUG、49‑CAARL、32‑Towards a Foundation‑Model Paradigm for Aerodynamic Prediction | **跨模态检索**、**少样本增强**、**时序因果建模** 正在形成成熟的 **专业基准生态**，推动行业落地。 |
| **9. 医疗/生物/环保大模型** | Apollo（全景电子健康记录）、 ProtoCLIP（胸片零样本）、 Sonata（IMU 运动表征）、 PhysioLite（ECG/EMG） | 74‑Apollo、58‑ProtoCLIP、31‑Sonata、33‑Towards Real‑Time ECG and EMG Modeling | 多模态 **“全病历‑全信号”** 大模型快速进入 **预测、检索、解释** 三大关键任务。 |
| **10. 物理‑信息神经网络与仿真** | DiLaR‑PINN、 HVAC‑PINODE、 2D+ t PINN、 力学‑残差‑物理约束、 GIST（谱图神经算子） | 48‑Dissipative Latent Residual PINNs、57‑Scalable Physics‑Informed Neural Differential Equations, 71‑PINNs for 2D+ t Reaction‑Diffusion, 66‑GIST | **物理约束 → 可解释 → 高效** 的 **神经算子** 越来越多地用于 **高保真仿真** 与 **快速设计空间探索**。 |
| **11. 联邦学习与分布式协同** | Federated RuleFit、 Federated RLHF、 安全‑累计侵蚀防护、 零次‑RLHF、 RASP‑Tuner | 23‑Federated Rule Ensemble、9‑Efficient Federated RLHF, 29‑RASP‑Tuner, 44‑Semantic‑Based Distributed Learning | **隐私‑高效‑协同** 继续向 **低通信‑高表达** 方向发展，已涵盖 **规则解释** 与 **黑盒优化**。 |
| **12. 计量‑经济与市场预测** | 逆实验框架估计效率、 订单簿预测、 代价‑预算自适应规划 (Platypoos) | 39‑Inverse Experimental Framework, 50‑Scale‑free adaptive planning, 40‑Differentiable Simulators? | 将 **机器学习** 融入 **传统计量模型**，尝试 **早期效率预测** 与 **自适应规划**。 |
| **13. 基础理论与方法论** | KV‑Cache depth‑cache trade‑offs、 轨迹‑可逆性、 低秩压缩预测、 变分自动编码器域适配、 计量‑信息瓶颈、 多视图聚类噪声检测 | 22‑How Much Cache Does Reasoning Need?, 35‑Predicting LLM Compression Degradation, 30‑Variational Autoencoder Domain Adaptation, 6‑Multi‑View Information Bottleneck, 28‑Clusterability‑Based Assessment | 这些工作为 **可解释性**、**资源约束理论** 与 **信息论视角** 提供了 **明确的数学框架**，为后续算法设计提供了重要基石。 |

> **总体趋势**：  
> 1. **安全、可控与对齐** 成为 LLM 研究的核心驱动力，几何/光谱方法提供了新型解释工具。  
> 2. **高效推理**（KV‑Cache、低秩、Mixture‑of‑Experts）与 **硬件协同** 并进，目标是实现 **长上下文、低功耗** 的工业落地。  
> 3. **多模态、跨领域大模型**（医学、航空、环境）迅速出现配套基准，推动 **领域特化的大模型生态**。  
> 4. **信用分配与协同学习** 在多智能体系统中继续突破，尤其是 **无评审（critic‑free）** 方法的出现，使得 **大规模团队** 学习可行。  
> 5. **理论分析**（缓存深度下界、压缩退化预测）为实践提供 **可量化的安全边界** 与 **资源规划**。

---

## 二、细分方向深度解读（按主题顺序呈现）

### 1. Diffusion 模型与受约束生成

| 论文 | 核心贡献 | 方法亮点 | 实验/任务 |
|------|----------|----------|-----------|
| **[1] Grokking of Diffusion Models: Case Study on Modular Addition** | 首次在 **flow‑matching** 目标下观察 **grokking**（过拟合后延迟泛化），并在单图像与多图像两种数据分布中机械拆解模型内部计算。 | 1）发现模型内部先学习 **周期性表示** 再进行 **算术‑视觉分离**；2）提出 **关键时间步阈值** 将算术计算与视觉去噪分段。 | 在 **模块化加法** 任务上实现了对内部表示的可视化分析；对比单图像 vs 多图像 regime 的行为差异。 |
| **[14] Efficient Diffusion Models under Nonconvex Equality and Inequality constraints via Landing** | 统一框架实现 **约束扩散**（非凸等式+不等式），核心创新为 **Landing** 机制代替昂贵的投影。 | 通过 **over‑/under‑damped 动力学** 与 **Landing** 辅助实现约束保持；在 **分子生成、机器人轨迹** 等任务上保持质量的同时显著降低计算。 | 在多约束基准上与 **SOTA** 方法等效但成本更低。 |
| **[42] Attraction, Repulsion, and Friction: Introducing DMF** | 在 **Drifting Model** 基础上加入 **线性摩擦**，证明 **零漂移** 充分保证 **分布等价**（identifiability），并在 **
