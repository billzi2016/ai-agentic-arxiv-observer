# 2025-08-10 · cs.LG · Part 1/1

> 论文数：33 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑08‑10 cs.LG 研究动态报告**  
（共 33 篇论文，依据摘要严格归纳，不进行任何捏造或超前推断）

---

## 一、热点方向概览

| 方向 | 涉及论文（编号） | 研究动机 / 关键问题 |
|------|----------------|----------------------|
| **1️⃣ 人类反馈驱动的强化学习 & 模型对齐** | 1、4、12、22、25 | 如何在缺少稠密奖励的情境下利用人类反馈/偏好学习稳健的策略；直接对齐大语言模型（LLM）与人类价值；在风险敏感或稀疏奖励环境中恢复奖励函数或二阶最优点。 |
| **2️⃣ 大语言模型在专业领域的跨模态推理** | 2、9、16、32、26 | 将 LLM 迁移至基因‑心电、因果推断、边缘设备部署、分子序列建模以及隐私‑遗忘攻击，探索可解释、可量化、可部署的能力。 |
| **3️⃣ 隐私保护与联邦学习的激励 / 差分隐私** | 5、30、16 | 在本地差分隐私（LDP）与去中心化极大‑极小优化中，引入代币激励或噪声控制机制，以平衡模型精度与隐私泄露风险。 |
| **4️⃣ 低精度 / 量化训练理论** | 6、16、33 | 低位数梯度导致的收敛速度下降、激活/权重异常值对量化的影响，以及可微分的离散转移模型的梯度训练。 |
| **5️⃣ 训练动力学、隐式偏置与优化新视角** | 19、28、29、21、7 | 从梯度流、重尾噪声、混合专家（MoE）结构到两层 Transformer 与状态空间模型（SSM），系统性分析模型深度、层数、特征变换对学习能力的理论限制。 |
| **6️⃣ 生成模型与扩散/随机插值** | 8、11、17、20 | 用“桥接”过程、因果负采样、ODE 数值误差分析、Schrödinger 桥等手段，提高条件生成、OOD 推荐与无配对数据翻译的鲁棒性与理论可证性。 |
| **7️⃣ 因果推断与奖励识别** | 9、11、22、12 | 通过 LLM 代理自动发现混杂变量、设计因果负采样或稀疏/低秩奖励先验，提升观测数据下的因果效应估计质量。 |
| **8️⃣ 半监督 / SSL 预任务评估** | 15 | 预先量化未标注任务对目标任务性能的影响，提供低成本的任务匹配指标。 |
| **9️⃣ 专用矩阵分解与算子学习** | 3、24 | 给出全局最优的半非负矩阵分解闭式解、以及基于 Onsager 变分原理的无监督算子学习框架，用于混合符号/数值数据。 |
| **🔟 应用层面的深度学习** | 13、18、23、27、31、33、29、30、25 | 包括癫痫发作检测、噬菌体蛋白分类、闪电预测、跨组学疾病诊断、数字孪生农业、微LED 修复、异构时间序列预测、去中心化极大‑极小优化、Stackelberg 表示学习等。 |

---

## 二、代表性工作细分

### 1. 人类反馈驱动的强化学习与模型对齐

| 编号 | 题目 | 核心贡献 |
|------|------|-----------|
| **1** | **Pref‑GUIDE**：Continual Policy Learning from Real‑Time Human Feedback via Preference‑Based Learning | 将实时标量反馈转化为偏好对，提出 **Pref‑GUIDE Individual**（短窗口比较过滤歧义）和 **Pref‑GUIDE Voting**（多用户共识聚合），在三种环境中显著超越传统标量反馈，投票版甚至超越专家设计的稠密奖励。 |
| **4** | **A Principled Loss Function for Direct Language Model Alignment** | 通过从 RLHF 最优性条件直接推导，提出稳健的 **logits‑difference 目标值**（有限而非最大化），理论上避免 DPO 的梯度爆炸与奖励作弊；在 Qwen2.5‑7B 上实现显著胜率提升，接近 Llama‑3.1‑8B。 |
| **12** | **Policy Newton methods for Distortion Riskmetrics** | 为 **Distortion Riskmetrics (DRM)** 目标推导 **policy Hessian**，基于该估计实现 **cubic‑regularized policy Newton**，在有限样本下收敛到 ε‑SOSP（梯度+二阶），首次对风险敏感目标给出二阶收敛保证。 |
| **22** | **Efficient Reward Identification In Max Entropy RL with Sparsity and Rank Priors** | 将 **稀疏常数‑变化先验** 与 **低秩特征先验** 转化为 **线性约束下的稀疏化/秩最小化** 问题，分别给出多项式时间 exact‑solver 与凸松弛求解方案，实现对时变奖励的高精度恢复。 |
| **25** | **Stackelberg Coupling of Online Representation Learning and Reinforcement Learning** | 建模 **Q‑network** 为 Stackelberg 领袖、特征编码器为跟随者，采用 **两时间尺度** 交替更新，实现 MSBE 与方差最小化的分层优化，显著提升 DQN 系列在高噪声、离线目标下的稳定性。 |

### 2. 大语言模型的跨模态推理与部署

| 编号 | 题目 | 核心贡献 |
|------|------|-----------|
| **2** | **How Effectively Can Large Language Models Connect SNP Variants and ECG Phenotypes…** | 首次将 **微调 LLM** 视作 **Chain‑of‑Thought (CoT)** 推理任务，输入结构化/半结构化基因‑心电数据，模型同时生成疾病标签与临床推理文本，展示 LLM 在早期心血管风险评估中的潜在价值。 |
| **9** | **LLM‑based Agents for Automated Confounder Discovery and Subgroup Analysis in Causal Inference** | 将 LLM 代理嵌入因果 ML 流水线，实现 **自动混杂变量发现** 与 **子群划分**，在真实医疗数据上显著缩窄置信区间并揭示未标记混杂因素，降低人工标注成本。 |
| **16** | **Efficient Edge LLMs Deployment via Hessian‑Aware Quantization and CPU‑GPU Collaborative** | 引入 **Hessian‑Aware Quantization (HAQ)** 对激活/权重共同 8‑bit 量化，配合 **expert‑level CPU‑GPU 协同调度**，在 OPT、Mixtral‑8×7B 上实现约 60% 显存削减、显著延迟下降且精度几乎无损。 |
| **26** | **Towards Unveiling Predictive Uncertainty Vulnerabilities…** | 提出 **恶意忘记攻击**（targeted unlearning）专门操纵 **预测不确定性**（而非标签错误），提供两类优化框架并在黑盒设置下证实攻击效果显著；现有防御对该攻击无效。 |
| **32** | **HSA‑Net: Hierarchical and Structure‑Aware Framework for Efficient and Scalable Molecular Language Modeling** | 将 **Mamba** 与 **cross‑attention** 结合的 **Hierarchical Adaptive Projector** 与 **Source‑Aware Fusion** 实现分层特征投射与动态融合，显著提升分子属性预测的表现，克服 GNN 过平滑问题。 |

### 3. 隐私保护与联邦学习的激励机制

| 编号 | 题目 | 核心贡献 |
|------|------|-----------|
| **5** | **Strategic Incentivization for Locally Differentially Private Federated Learning** | 建模 **服务器‑客户端博弈**，引入 **代币奖励** 与 **噪声程度挂钩**，客户端必须累积足够代币才能获得最新全局模型；通过实验验证不同代币/噪声参数对准确度与隐私的权衡。 |
| **30** | **Enhancing Privacy in Decentralized Min‑Max Optimization: A Differentially Private Approach** | 提出 **DPMixSGD**（基于 STORM 的 DP‑mix 更新），在非凸去中心化极大‑极小问题中加入受控噪声且不显著削弱收敛速率，提供形式化的隐私‑收敛上界。 |
| **16**（同上） | **Efficient Edge LLMs Deployment…** | HAQ 同时解决 **激活异常值导致的量化误差** 与 **分布式专家模块的显存瓶颈**，间接提升边缘隐私（模型可在用户侧低位运行）。 |

### 4. 低精度训练与量化理论

| 编号 | 题目 | 核心贡献 |
|------|------|-----------|
| **6** | **Why Does Stochastic Gradient Descent Slow Down in Low‑Precision Training?** | 将低位梯度视为 **梯度收缩因子 \(q_k\)**，证得有效学习率为 \(\mu_k q_k\)，当最小收缩 \(q_{\min}<1\) 时收敛速度受限、稳态误差升高，提供严谨的 **\(\mathcal{O}(\epsilon^{-3.5})\)** 采样复杂度分析（在该文献中对应于后续的 RL 章节）。 |
| **16**（量化） | 同上 | 通过 **Hessian‑aware 量化** 抑制 **激活/权重异常值**，实现 8‑bit 端到端量化而保持原精度。 |
| **33** | **The First Differentiable Transfer‑Based Algorithm for Discrete MicroLED Repair** | 用 **可微分离散转移模块** 对 XY‑stage 位移序列进行梯度优化，避免 RL 的手工特征与慢训练，实验证明在 2000×2000 阵列上减半步骤数并在 2 分钟内完成规划。 |

### 5. 训练动力学、隐式偏置与新结构

| 编号 | 题目 | 核心贡献 |
|------|------|-----------|
| **7** | **What One Cannot, Two Can: Two‑Layer Transformers…** | 证明仅 **两层、每层单头** 的 Transformer 已足以表示 **任意 k‑order Markov 条件 k‑gram**，并给出 **学习动力学分析**（针对一阶马尔可夫的简化模型），揭示浅层网络亦可具备强 ICL 能力。 |
| **21** | **Parity Requires Unified Input Dependence and Negative Eigenvalues in SSMs** | 针对 **S4D / Mamba / DeltaNet** 等对角转移矩阵的 SSM，证明 **仅输入依赖或仅负特征值不足**，即使层叠也无法解决 parity；实验验证 **输入‑依赖 + 负特征** 是必要条件。 |
| **19** | **Intrinsic training dynamics of deep neural networks** | 给出 **intrinsic dynamics** 的数学判据，针对 **ReLU** 与 **线性网络** 给出 **“路径提升”** 与 **平衡/放松平衡初始化** 条件，使得梯度流可在低维“lifted”空间中描述；对线性神经 ODE 给出显式动力学。 |
| **28** | **Online Convex Optimization with Heavy Tails** | 在 **重尾噪声**（\(p\in(1,2]\)）下重新评估经典 OCO 方法，直接获得 **最优子线性 regret**，无需梯度裁剪；进一步推广至 **非光滑非凸** 优化，首次给出重尾噪声下的收
