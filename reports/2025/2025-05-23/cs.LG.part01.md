# 2025-05-23 · cs.LG · Part 1/1

> 论文数：179 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑05‑23 cs.LG 日度研究动态报告  

> **数据来源**：本日 arXiv cs.LG 类下 179 篇论文的标题与摘要（仅限公开信息，报告严格依据原文，不作任何推断或捏造）。  
> **撰写原则**：  
> - 全程中文输出，保留所有专有名词、模型、数据集、方法名称的原文（不翻译）。  
> - 结构化呈现：热点方向 → 代表性工作 → 新颖方法与技术趋势 → 值得关注的未来方向。  
> - 对每篇论文均给出 **核心贡献、技术要点、任务场景、实验对象/数据集**，并在可能的情况下给出面向非专业读者的科普解释。  
> - 同一方向下先归纳共性，再区分各篇的差异与亮点。  

---

## 一、当天热点研究方向概览  

| 方向 | 论文数量（约） | 关键关键词 |
|------|----------------|-----------|
| **扩散模型 / 生成式建模** | 15 | FLEX、VADD、Diffusion‑Edit Distance、Why Diffusion Models Don't Memorize、Diffusion Self‑Weighted Guidance、Noise PPO |
| **时空/多模态预测** | 13 | Spatio‑temporal diffusion, Irregular multivariate time series, Causal spatio‑temporal prediction, Ellipsoidal forecasting, Hypergraph‑based IMTS |
| **图神经网络与图解释** | 12 | GAT + Attention, GIST, DAM‑GT, Graph‑Inverse Style Transfer, SupGCL, Graph‑based anomaly detection, Graph‑latent GNNs |
| **强化学习 / RL 在大模型中的应用** | 16 | VM2RL, PPO‑BR, IMAGINE, Intrinsic‑motivation RL, RL‑based VM rescheduling, RL‑for‑offline‑RL, RL‑for‑weather forecasting, RL‑for traffic, RL‑for continual RL |
| **大语言模型（LLM）推理、对齐与自训练** | 22 | Value‑Guided Search, CORE‑PO, RPG, IMAGINE, KL‑regularized policy gradient, VGS, C‑LoRA, Thought‑calibration, Verithinker, NFT |
| **多任务/多目标 / 多模态学习** | 10 | Multicalibration (online ℓ₁), Discretization‑free multicalibration, Oracle‑efficient multicalibration, Multi‑objective bandits, Multi‑label feature selection |
| **贝叶斯/不确定性 & 低比特量化** | 9 | NeUQI, Stochastic Depth‑based adaptive inference, COUNTDOWN, NSQQuant, Stochastic Weight Sharing for BNNs, LLM‑Sieve |
| **科学机器学习 / PDE / 物理模拟** | 8 | FLEX (流体湍流), Multiphysics Bench, ConfRover (protein dynamics), KITINet (PDE‑inspired NN), CatBOX (催化 BO), PEAR (天气预测) |
| **数据/基准构建与评测** | 10 | CLIMB (class‑imbalanced tabular), VIBE (vector index benchmark), BLAST (balanced time‑series corpus), SynRES (referring expression synthetic data), X‑MethaneWet, etc. |
| **其 他** | 约 30 | 包括模型压缩、模型解释、记忆与迁移学习、因果分析、模型安全、可解释 AI、知识蒸馏、自动化算法设计等。  

> **整体趋势**：  
> 1. **扩散模型从“生成图像”扩展到精准物理系统建模、时空预测以及强化学习中的策略采样**；  
> 2. **图神经网络正从单纯的节点分类转向**（① **图对抗解释**，② **跨模态（文本‑图）推理**，③ **高效的超大图结构**）；  
> 3. **LLM 推理效率成为热点**：通过 **价值模型（value‑guided search）**、**思考代价校准（thought‑calibration）**、**KL‑正则化的 RL** 等方法在保持或提升准确率的同时大幅削减推理 FLOPs；  
> 4. **多目标/多任务校准（multicalibration）** 与 **在线学习** 正在突破传统离散化框架，实现端到端的可微训练；  
> 5. **科学机器学习在 PDE、流体、分子动力学等高维连续系统中的应用加速，** 结合 **信息几何、混合残差空间** 等新理论。  

下面按主题对代表性论文进行深入剖析。

---

## 二、代表性工作细分（按主题）  

### 1. 扩散模型与物理系统建模  

| 编号 | 论文标题 | 核心贡献 | 技术要点 | 任务/实验 |
|------|----------|----------|----------|-----------|
| **[1] FLEX** | **FLEX: A Backbone for Diffusion‑Based Modeling of Spatio‑temporal Physical Systems** | 首次在 **残差空间**（而非原始数据）上进行扩散建模，理论证明可降低速度场方差、提升训练稳定性；引入 **latent Transformer + U‑Net** 与改进的 skip‑connection，实现局部细节与全局长程依赖的统一建模。 | - 采用 **partial optimal transport** 对快照进行弱/强条件化；<br>- 只需 **2 步逆扩散** 即可完成超分辨率与预测；<br>- 通过采样提供校准的 **不确定性估计**。 | 高分辨率 2D 湍流数据；在 **未见 Reynolds 数、不同边界条件** 下的 OOD 迁移实验。 |
| **[11] VADD** | **Variational Autoencoding Discrete Diffusion with Enhanced Dimensional Correlations Modeling** | 为 **离散扩散**（MDM）加入 **变分自编码器**，在少步去噪时显著提升跨维度相关性建模能力；实现 **高质量样本** 与 **训练稳定**。 | - 通过 **auxiliary recognition model** 最大化变分下界；<br>- 采用 **latent变量** 隐式捕获维度间相关性。 | 2D toy 数据、像素级图像生成、文本生成；在 **少于 5 步** 去噪时优于基线。 |
| **[29] Diffusion Spacetime** | **The Spacetime of Diffusion Models: An Information Geometry Perspective** | 发现传统 **deterministic probability‑flow ODE** 解码会把数据几何平坦化，提出 **时空潜变量 (z = (x_t, t))** 保留 **Fisher‑Rao** 度量，构造 **Diffusion Edit Distance** 用于分子轨迹采样。 | - 证明 **p(x₀|x_t)** 构成指数族；<br>- 给出 **模拟‑free 曲线长度估计** 与 **高效 geodesic** 计算。 | 在 **小分子动力学** 中演示 **低方差转移路径** 与 **区域规避** 的优势。 |
| **[48] Why Diffusion Models Don't Memorize** | **Why Diffusion Models Don't Memorize: The Role of Implicit Dynamical Regularization in Training** | 揭示 **两阶段时间尺度**：生成质量出现的早期 τ_gen 与记忆出现的后期 τ_mem，且 τ_mem 与训练集规模线性增长；解释大模型在 **有限训练时间** 内仍能保持强泛化。 | - 通过 **随机‑features 高维极限** 分析；<br>- 实验验证在 **U‑Net** 与 **synthetic** 数据上两时间点的差异。 | 多种现实/合成数据集；对 **过度训练** 与 **记忆** 的关系提供理论支撑。 |
| **[30] TimeCF** | **TimeCF: A TimeMixer‑Based Model with Adaptive Convolution and Sharpness‑Aware Minimization Frequency Domain Loss** | 将 **多尺度分解** 与 **Sharpness‑Aware Minimization** 结合，提出 **SAMFre** 损失；在长序列预测中显著提升稳健性。 | - 通过 **TimeMixer** 实现 **自适应卷积**；<br>- 将时序分解为 **季节 / 趋势**，上下采样混合聚合。 | 多个真实长序列预测基准；对 **自相关** 抑制效果突出。 |
| **[34] CoMoE** | **Contrastive Representation for Mixture‑of‑Experts in Parameter‑Efficient Fine‑tuning** | 为 **MoE** 加入 **对比学习目标**，在 **top‑k routing** 中利用激活/未激活专家形成正负对，比传统 MoE 更好利用专家多样性。 | - 对比目标恢复 **输入‑专家 mutual information** 差距；<br>- 在 **多任务** / **异构数据** 上提升容量利用率。 | 多个微调基准及多任务设置；提升 **模块化** 与 **专家专化**。 |
| **[36] Multiphysics Bench** | **Multiphysics Bench: Benchmarking and Investigating Scientific Machine Learning for Multiphysics PDEs** | 首个 **大规模多物理 PDE** 数据集，系统评估 **PINNs、FNO、DeepONet、DiffusionPDE** 在耦合场上的表现；提供 **一套实用技巧** 与 **失败案例**。 | - 数据集覆盖 **最广耦合类型、最多方程形式**；<br>- 文献首次展示 **多场耦合** 对现有学习求解器的挑战。 | 通过对 4+ 代表性多物理问题的实验，发现现有模型 **在耦合强度下显著退化**。 |
| **[47] E²‑CSTP** | **Causal Spatio‑Temporal Prediction: An Effective and Efficient Multi‑Modal Approach** | 采用 **双支路因果推断**：主支路做时空预测，辅支路利用额外模态进行因果干预；结合 **GCN + Mamba** 加速编码。 | - **Cross‑modal attention + gating** 融合多源信息；<br>- **因果干预** 消除多模态偏差。 | 4 大真实数据集；在 **准确率提升 9.66%** 与 **计算成本降低 17‑56%** 上取得领先。 |
| **[57] Toward General Continuous Memory** | **Towards General Continuous Memory for Vision‑Language Models** | 为 VLM 引入 **连续记忆 (Continuous Memory)**，仅用 **8 个 dense embeddings** 编码任意多模态/多语言知识；微调仅 1.2% 参数。 | - VLM 本体充当 **记忆编码器**；<br>- 通过 **自动生成的交叉模态记忆** 实现 **零样本推理** 与 **知识检索**。 | 8 项多模态推理基准；显著提升 **推理准确性** 与 **记忆可解释性**。 |
| **[70] Soft‑CAM** | **Soft‑CAM: Making black box models self‑explainable for medical image analysis** | 将 **全局平均池化** 替换为 **卷积类分类层**，保持空间信息使 CNN **自带显式 class activation maps**，无需后置解释器。 | - 结构改动 1 行代码；<br>- 解释质量与 **定量指标** 明显提升。 | 3 大医学图像数据集；保持原有分类性能的同时提升解释可靠性。 |
| **[85] Trinity‑RFT** | **Trinity‑RFT: A General‑Purpose and Unified Framework for Reinforcement Fine‑Tuning of Large Language Models** | 将 **同步/异步、线上/离线、on‑policy/off‑policy** 四大 RL‑fine‑tuning 方式统一在同一框架中，极大降低研发门槛。 | - 模块化 **RFT‑core**；<br>- 高效 **agent‑environment** 接口。 | 多语言模型、对齐、对抗任务等实验，展示 **易用性** 与 **扩展性**。 |
| **[86] DRAG** | **Imagine Beyond! Distributionally Robust Auto‑Encoding for State Space Coverage in Online RL** | 在 **Goal‑Conditioned RL** 中，使用 **β‑VAE + Distributionally Robust Optimization** 强化 latent 空间覆盖，防止因经验偏差导致的 **表征收敛**。 | - 对抗式 **神经加权器** 抽样稀有状态；<br>- 促进 **均匀覆盖** 与 **目标采样**。 | 迷宫、机器人壁障绕行等 hard‑exploration 环境。 |
| **[91] H\"older‑DPO** | **Scalable Valuation of Human Feedback through Provably Robust Model Alignment** | 提出 **Hölder‑DPO**，在 **RLHF** 中实现 **redescending**（对噪声标签的鲁棒性）并提供 **数据噪声估计**（无需额外干净验证集）。 | - 证明 **理论红escending** 性质；<br>- 通过 **梯度‑自由** 方法评估人类反馈质量。 | 在 **Anthropic HH‑RLHF** 数据集上检测噪声，去噪后显著提升对齐效果。 |
| **[93] DesignX** | **DesignX: Human‑Competitive Algorithm Designer for Black‑Box Optimization** | 使用 **双‑agent RL** 自动搜索 **算法结构 + 超参数**，在 10k+ 任务上生成的优化器 **超越手工设计**。 | - 建立 **模块化算法空间**（数百组件）；<br>- 通过 **cooperative training** 同时学习结构与参数。 | 多领域（蛋白‑对接、AutoML、无人机路径）实验显示 **数量级加速**。 |
| **[94] SpectraLDS** | **Provable Distillation for Linear Dynamical Systems** | 将对称 **LDS** 的 **谱变换** 逆向得到原系统，提供 **常数时间/空间** 推断，保持预测精度。 | - **凸优化** 求解；<br>- 适用于 **语言建模** 中的序列预测。 | 在语言建模任务上验证 **推理速度提升** 与 **精度保持**。 |
| **[112] GFWSVD** | **Generalized Fisher‑Weighted SVD: Scalable Kronecker‑Factored Fisher Approximation for Compressing Large Language Models** | 在 **LLM 事后压缩** 中加入 **全/半对角 Fisher 信息**（Kronecker‑factor），比仅用对角更好保留重要参数。 | - 可伸缩的 **Kronecker‑Fisher** 近似；<br>- 与 **SVD‑LLM**、**ASVD** 等对比在 **MMLU** 上提升 3‑6%。 | 在 20‑x 压缩率下保持 **任务性能**。 |
| **[119] Bisimulation Metrics from Samples** | **Distances for Markov chains from sample streams** | 首个 **基于样本的双胞胎度量** 估计方法，使用 **线性规划 + 随机原始对偶** 直接从轨迹学习 **OT‑like** 距离，无需 transition 矩阵。 | - 证明 **样本复杂度**；<br>- 在 **马尔可夫链相似度** 计算上突破传统 “全模型” 限制。 | 合成与真实轨迹实验验证有效性。 |

> **科普解释**：  
> - **扩散模型**可以理解为“逆向噪声过程”，先把数据搞得一团乱，再一步一步“去噪”恢复原始信号。今天的论文大都在**怎么让去噪更快、更可靠**（如只需要两步逆向）或**让模型懂得物理规律**（如流体湍流的速度场）。  
> - **信息几何**则是把这些“噪声空间”看作一块有曲率的土地，研究在这块土地上走最短路径（geodesic）对应的最小修改。  

---

### 2. 大语言模型（LLM）推理、对齐与自训练  

| 编号 | 论文标题 | 核心贡献 | 技术要点 | 实验/数据 |
|------|-----------|----------|----------|-----------|
| **[9] Value‑Guided Search** | **Value‑Guided Search for Efficient Chain‑of‑
