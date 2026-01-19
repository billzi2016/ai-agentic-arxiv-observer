# 2026-01-15 · cs.LG · Part 1/1

> 论文数：74 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑01‑15 cs.LG 研究动态报告**  
（共 74 篇论文，约 4 000 字，全文中文，保留所有英文专有名词）

---

## Ⅰ. 本日热点主题概览

| 主题 | 涉及论文 | 关键技术/问题 |
|------|----------|----------------|
| **差分隐私与隐私‑效用权衡** | ① Interpolation‑Based Optimization for Enforcing lp‑Norm Metric DP、②9 Fundamental Limitations of Favorable Privacy‑Utility Guarantees for DP‑SGD | 细粒度 / 连续域的 **lp‑norm Metric DP** 优化；DP‑SGD 在 **f‑DP** 框架下的 **噪声下限** 与效用下界 |
| **大语言模型（LLM）安全、可控与压缩** | 7 Continuous‑Depth Transformers、21 Understanding and Preserving Safety in Fine‑Tuned LLMs、23 LOOKAT、31 In‑Context Source and Channel Coding、45 PROMA、52 STEM、53 Single‑Stage Huffman Encoder、65 Mugi、71 Size is Not the Solution (Deformable Conv)、73 Activation Sensitivity for PTQ | **连续深度 ODE‑Transformer**；**梯度子空间安全约束**；**KV‑Cache / Attention 量化**（LOOKAT、Mugi）；**后训练量化统一视角**（Activation Sensitivity）；**稀疏/嵌入式 FFN**（STEM） |
| **时序/时间序列学习的多模态、少样本与不确定性** | ② Kinematic Tokenization、4 LLM‑based Time‑Series Classification、5 In‑Context Operator Learning on Probability Measures、10 Time Aggregation Features for XGBoost、35 DualCD、38 EvoMorph、51 ProbFM、55 Stochastic ROM、67 Beyond Accuracy (Forecast AC score)、74 Latent Structural Similarity Networks | **连续时间 Token（样条系数）**；**LLM‑Hybrid 编码器**（Inception 为唯一提升）；**In‑Context 运输算子**；**特征聚合 / 事件计数窗口**；**双因果 disentangle**；**基于 Deep Evidential Regression 的不确定性分解** |
| **联邦学习/去中心化协作** | 8 PID‑Guided Partial Alignment for Multimodal DFL、9 CAFEDistill、44 GradESTC、56 CEPAM、57 Distributed Perceptron、58 High‑accuracy Diffusion Sampling（虽为采样但涉及分布式） | **信息分解（PID）+局部特征切片**；**冲突感知早停蒸馏**；**时空相关梯度压缩**；**量化‑噪声可调的统一隐私‑通信机制** |
| **可解释/可解释性增强** | 11 BPE、12 Unlabeled Data Can Provably Enhance ICL、19 M2M、20 Step‑by‑Step Causality、47 Mixtures of Transparent Local Models、48 Process‑Guided CBM、49 KAN vs MLP、60 Analytic Bijections for Normalizing Flows、63 Digital Metabolism | **行为画像框架**（BPE）；**在‑Context EM** 证明；**少量线性映射的跨语言对齐**（M2M）；**多专家 LLM 因果树查询**；**透明局部模型混合**；**概念瓶颈+过程约束** |
| **强化学习新范式** | 15 Sparse‑RL、37 SuS、41 CS‑GBA、42 Adaptive Batching RL、43 DeFlow、46 Transformer‑Based Cognitive Radio（RL‑style 调制）、70 Realistic Curriculum RL for Marine Navigation | **稀疏 KV‑Cache + off‑policy校正**；**策略‑惊奇奖励**；**梯度引导后门攻击**；**自适应批次 look‑ahead**；**流匹配离线 RL** |
| **图/结构学习** | 22 SNGCL、27 Graph Regularized PCA、39 PLGC、62 Tensor Network Jet Tagging、41 CS‑GBA（图结构 RL） | **拉普拉斯平滑+三元组 loss**；**图正则化的低频投影**；**自监督伪标签凝聚**；**MPS/TTN 在 FPGA 实时** |
| **组合优化 + 机器学习融合** | 50 Combinatorial Optimization Augmented ML、54 On the origin of neural scaling laws、55 Stochastic ROM、58 High‑accuracy Diffusion Sampling、59 DInf‑Grid、62 Tensor Network Jet Tagging、64 Planning for Feature Engineering、65 Mugi（VLP） | **COAML 框架统一**；**从随机图到语言的 scaling law 解释**；**基于变分推断的随机降阶模型**；**高精度 Diffusion 求解的迭代复杂度降至 polylog** |
| **应用层面（医学、气候、材料等）** | 14 Sperm Morphology AI、26 Reinforcement Learning to Discover Monsoon Index、30 X‑SAM、32 Unsupervised LSTM Autoencoders for CMAPSS、36 MetaDG Traffic Flow、71 Deformable Conv for PADL、72 Surface Wettability Prediction、73 Activation Sensitivity for PTQ、75 （无）| **医学图像读片**；**气候指数强化学习发现**；**Sharpness‑Aware 优化改进**；**无标签故障检测**；**动态图在交通预测**；**物理感知卷积**；**激光纹理润湿预测** |

> **总体趋势**：  
> 1. **跨模态、跨任务的统一架构**（LLM + 专用时序编码、图‑PPM、混合优化）逐渐成为主流。  
> 2. **隐私‑效用理论深化**：从 **Metric DP** 的稀疏‑插值到 **f‑DP 下的噪声下限**，为实际系统提供可验证的安全预算。  
> 3. **LLM 可控性和压缩**：从 **连续‑深度 ODE‑Transformer** 到 **KV‑Cache 量化（LOOKAT、Mugi）**，并通过 **梯度子空间安全分析** 保证微调后安全。  
> 4. **少样本/无标签学习的理论化**（ICL‑EM、In‑Context OT）与 **自监督图/时序聚合**（PLGC、EvoMorph）共同提升模型在数据稀缺场景的可靠性。  
> 5. **可解释/透明模型的系统化研究**（BPE、Transparent Local Mixture、Process‑Guided CBM）正在从“后置解释”向“前置约束”转变。

下面对每篇论文进行 **核心贡献**、**方法要点**、**实验/应用场景** 的详细阐述，并对同一方向的多篇工作进行 **共性归纳 + 差异化亮点**。

---

## Ⅱ. 细分方向及代表性工作

### 1️⃣ 差分隐私与隐私‑效用权衡

| 编号 | 题目 | 核心贡献 | 方法特色 | 实验/数据 |
|------|------|----------|----------|------------|
| **[1]** | *Interpolation‑Based Optimization for Enforcing lp‑Norm Metric Differential Privacy in Continuous and Fine‑Grained Domains* | ① 提出 **稀疏锚点 + 对数凸插值** 方案，使 **lp‑norm Metric DP** 在连续、细粒度域上可高效求解；② 证明插值过程的 **点对点隐私保持**；③ 通过 **一维分解** 解决高维插值导致的隐私泄露。 | - 采用 **log‑convex 组合** 保证 mDP；<br>- **维度分解** 将多维插值拆解为一维序列；<br>- 同时优化 **扰动分布** 与 **隐私预算分配**。 | 在 **真实位置数据集**（城市级 GPS）上比较基线（Laplace、Gaussian）与本方法，展示 **更低的实用损失** 与 **严格的 lp‑norm 隐私保证**。 |
| **[29]** | *Fundamental Limitations of Favorable Privacy‑Utility Guarantees for DP‑SGD* | 在 **f‑DP** 框架下给出 **DP‑SGD** 的 **几何下界**：若要保持小的 **trade‑off separation κ**，噪声乘子必须满足 **σ ≥ 1/√(2·ln M)**（M 为梯度更新次数），从而限制效用。 | - 通过 **hypothesis‑testing 曲线** 推导上界；<br>- 对 **shuffle‑sampling** 与 **Poisson subsampling** 给出同阶结果。 | 实验在 **CIFAR‑10、EMNIST** 上验证噪声下限对模型准确率的影响，显示 **实用噪声仍然较大**，提示 DP‑SGD 在严格对抗隐私模型下的 **效用瓶颈**。 |

**共性与创新点**  
- 两篇均围绕 **Privacy‑Utility Trade‑off**，但 **[1]** 关注 **机制层面的构造**（连续域的 mDP），**[29]** 则提供 **信息论下界**，为 **机制设计** 提供不可逾越的约束。  
- **[1]** 的稀疏‑插值思路可与 **[29]** 的噪声下限相结合：在预算受限情况下，仅对最关键锚点加噪，可在 **隐私预算** 上实现 **更细粒度的分配**。

---

### 2️⃣ 大语言模型（LLM）安全、可控、压缩

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|------|----------|----------|-----------|
| **[7]** | *Continuous‑Depth Transformers with Learned Control Dynamics* | 将 **Transformer 中间层** 替换为 **Neural ODE 块**，并引入 **低维控制信号 u** 实现 **推理时属性调节**（情感、风格等）。 | - **向量场 Fθ(H,τ,u)** 通过 **显式拼接** 控制信号；<br>- 采用 **adjoint 方法** 实现 **O(1) 记忆**；<br>- **连续深度** 使梯度流平稳、无爆炸/消失。 | 在 **情感控制**、**语义插值** 两任务上，正负情感控制准确率 98% / 88%；与离散 Transformer 的延迟相当。 |
| **[21]** | *Understanding and Preserving Safety in Fine‑Tuned LLMs* | 揭示 **安全梯度子空间** 与 **效用梯度子空间** 的 **低秩 vs 高维** 结构冲突，提出 **Safety‑Preserving Fine‑tuning (SPF)**：在每一步投影去除与安全子空间冲突的梯度分量。 | - 用 **单样本估计** 获得 **安全子空间**；<br>- **投影操作** 保证 **安全漂移上界**；<br>- 对 **深度微调** 与 **动态 jailbreak** 均表现鲁棒。 | 在 **OpenAI‑style** jailbreak 实验中，SPF 能恢复 **> 95%** 的原始安全对齐，同时保持 **任务性能**。 |
| **[23]** | *LOOKAT: Lookup‑Optimized Key‑Attention for Memory‑Efficient Transformers* | 将 **KV‑Cache** 的 **product quantization + asymmetric distance computation** 引入 Transformer，实现 **64×**（95.7% Fidelity）甚至 **32×**（95% Fidelity）压缩，显著降低 **带宽** 消耗。 | - **子空间分解** + **码本学习**；<br>- **查表** 取代解码，attention 变为 **计算‑bound**；<br>- **无需模型结构或再训练**。 | 在 **GPT‑2** 上测试，rank correlation ρ>0.95，序列长度 1024，压缩后吞吐量保持不变。 |
| **[31]** | *In‑Context Source and Channel Coding* | 提出 **Receiver‑side In‑Context Decoding (ICD)**，利用 **Error Correction Code Transformer (ECCT)** 提供 **比特可靠性**，通过 **可靠性‑引导的位翻转** 生成 **候选码流**，再交给 **LLM‑based arithmetic decoder** 完成 **源‑信道联合解码**。 | - **不改发射端**，仅在接收端加入 **LLM + 编码器**；<br>- **理论保证** 稳定性与收敛；<br>- 对 **AWGN、Rayleigh** 渠道均优于传统 SSCC 与 JSCC。 |
| **[45]** | *PROMA: Projected Microbatch Accumulation for Reference‑Free Proximal Policy Updates* | 在 RL 中提出 **reference‑free KL 控制**：通过 **投影去除高方差梯度分量**，实现 **更紧的 KL 约束**，兼顾 **收敛速度** 与 **行为多样性**。 | - **两种投影**（累计梯度、微批内部）均可与 **数据并行** 配合；<br>- 与 **GRPO**、**PPO clipping** 对比，显示 **更低 KL 漂移**。 |
| **[52]** | *STEM: Scaling Transformers with Embedding Modules* | 用 **token‑indexed embedding lookup** 替代 **FFN up‑projection**，保持 **稀疏激活**、**CPU‑offload**，显著降低 **per‑token FLOPs**，并提供 **可解释的知识编辑/注入**。 | - **静态稀疏**（无需
