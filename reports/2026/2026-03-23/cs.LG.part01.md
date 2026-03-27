# 2026-03-23 · cs.LG · Part 1/1

> 论文数：82 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑03‑23 cs.LG 研究动态报告  
**数据来源**：当天 arXiv cs.LG 类别共 82 篇论文（标题+摘要）。本文在遵循原文的前提下，对每篇工作进行归纳、比对与趋势分析，力求信息密度高、结构清晰，兼顾学术与科普阅读需求。

---

## 1. 当日热点方向概览  

| 大方向 | 论文数量（≈） | 主要关注点 |
|---|---|---|
| **大语言模型（LLM）高效对齐与微调** | 6 | Preference alignment（DSPA）、多任务 SFT 过拟合检测（mSFT）、RLVR 方向分析（RLVR‑Direction、P²O）、模型合并（SSAM、FIM‑Merging、Data‑Free Layer‑Adaptive Merging） |
| **离线评估 & 多臂 bandit** | 2 | 确定性日志的 OPE（CIPS）、多样性感知 bandit（Mixture‑Greedy） |
| **学习在隐式可靠性/噪声下的行为** | 2 | Latent reliability 与 MTR 框架、监控规则状态（RSI） |
| **子集/约束优化的连续松弛** | 2 | Multinoulli‑SCG 与 Multinoulli Extension，针对分区约束的子集选择 |
| **几何视角的网络分析** | 2 | Quotient geometry 解释 shallow 网络的隐式偏置，Transformer 通用的泛化界（Sharper Bounds） |
| **边缘/移动端推理加速** | 2 | 特征抽取加速（AutoFeature），稀疏感知 DVFS（SparseDVFS） |
| **专业/行业 AI（混凝土、PPG、医学、细胞）** | 5 | BOxCrete（混凝土强度）、MIMApp（App 预测）、TrustFed（医 疗 联邦不确定性）、CellFluxRL（约束生成细胞图像）、PPG 任务基准（MIMIC‑III‑Ext‑PPG） |
| **多模态大模型融合与扩展** | 3 | SSAM（模型参数子空间对齐合并），Multimodal Time‑Series Anomaly（MindTS），Multimodal Survival（LLM） |
| **图/结构模型新范式** | 2 | Riemannian Geometry for Graph Foundation Models（RFM），BOOST‑RPF（径向配电网功率流） |
| **强化学习（RL）与生成模型** | 8 | GSB‑MDPO（生成式策略优化），Depth‑Recurrent Transformers（递归深度 Transformer），TREX（多目标 RL 解释），Decoupling Exploration (Tree‑Search)，Uncertainty‑Guided Exploration，RLVR‑Direction, 批量策略+提示联合优化（P²O）等 |
| **生成模型的可解释性/安全** | 4 | World‑Model probing（IRIS / DIAMOND），LLM 贴码（Kolmogorov Complexity），LLM‑Steganography 检测（Binoculars），In‑Context Operator Networks 对高阶 PDE 的泛化 |
| **推理效率与量化** | 4 | λ‑GELU（可控 ReLU‑化），FAAR（NVFP4 量化），FISFormer（模糊推理取代 Self‑Attention），Dynamic Activation（dynActivation） |
| **理论与算法复杂度** | 4 | Causal Discovery 条件独立测试复杂度，MoE 架构整体 scaling law，Generalization Bounds for Transformer，Variational Inequality 算法（RAMPAGE） |
| **其它** | 4 | 时间序列预测的 Uncertainty‑aware Flow Matching，Multimodal时间序列异常检测，时间序列蒸馏（CoRA），贝叶斯神经网络后验形状（On Priors vs Over‑param） |

> **结论**：本日重点聚焦在 **LLM 训练/对齐成本的削减**、**多模态模型的资源友好合并**、**RL 与生成模型的高效推理** 以及 **理论层面的通用泛化/复杂度** 四大趋势。

---

## 2. 细分主题与代表性工作  

下面按主题展开，先概括该方向的共性（若干篇论文的共同点），随后逐篇指出每篇的独特贡献与实验对象。

### 2.1 大语言模型（LLM）对齐、微调与合并  

| 论文 | 关键贡献 | 方法亮点 | 实验平台 / 数据 |
|---|---|---|---|
| **DSPA** (Dynamic SAE Steering for Preference Alignment) | 第一次在**推理时**对稀疏自编码器（SAE）进行**条件化 steering**，无需更新基础模型权重。实现了在 Gemma‑2‑2B/9B 与 Qwen3‑8B 上的 MT‑Bench 提升且对 AlpacaEval 兼容。对比两阶段 RAHF‑SCIT，计算 FLOPs 节约最高 4.47×。 | - 从 Preference 三元组生成 **conditional‑difference map**；<br>- 只修改 token‑active latent，不触发全模型梯度；<br>- 通过理论证明 top‑k 剪枝的合理性。 | Gemma‑2 系列、Qwen3‑8B；多项基准（MT‑Bench、AlpacaEval） |
| **mSFT** (Addressing Dataset Mixtures Overfitting Heterogeneously in Multi‑task SFT) | 第一次在 **多任务 SFT** 中显式检测子数据集的过拟合时间点并 “回滚” 到最佳 checkpoint，再继续训练。显著超越 4 种基线，兼容不同数据规模与任务粒度。 | - 迭代搜索 **主动混合**；<br>- 仅添加 **计算预算** 超参数；<br>- 在低算力预算下还能降低 FLOPs。 | 10 个基准、6 种底模型（未指明具体模型） |
| **P²O** (Joint Policy and Prompt Optimization) | 通过 **离散 Prompt Evolution**（GEPA）与 **连续 Policy 更新** 交替，提高 RLVR（Reinforcement Learning with Verifiable Rewards）在“hard samples”上的 advantage 信号，克服 advantage collapse。 | - GEPA 生成成功的推理 Prompt；<br>- **Context Distillation** 将 Prompt 收敛进模型权重，省去推理时 Prompt。 | 在 RLVR 环境中，较基线 GRPO 与 double‑rollout 预算提升至 9.5% 以上 |
| **FIM‑Merging** (Data‑Free Layer‑Adaptive Merging via Fisher Information) | **层自适应合并**的理论首次基于 **Fisher Information Matrix**（FIM）提供 **误差上界**，并且 **只需随机 token 输入**，不需要任何校准数据。显著提升 Long‑to‑Short 推理的准确率（MATH500 +6.2）并把输出长度压缩 92%。 | - 证明累计 Hessian 范数控制合并误差；<br>- 用 **Diagonal FIM** 进行 **per‑layer 合并系数** 计算。 | 7B、1.5B L2S 基准；比较 ACM‑TIES、Task Arithmetic 等 |
| **SSAM** (Singular Subspace Alignment for Merging Multimodal LLMs) | **训练‑自由** 将多个专门化 MLLM（视觉‑语言、音频‑语言）合并成单一多模态模型。利用 **低秩共享子空间** 对语言相关参数进行对齐与合并，避免参数干扰。 | - 将 **模态特有参数** 单独保留；<br>- 在 **低秩子空间** 对语言更新对齐；<br>- 0 数据（无多模态配对）仍超先前训练‑自由方法。 | 四个多模态数据集，胜过同等参数的联合训练模型 |
| **Data‑Free Layer‑Adaptive Merging** (另一篇) | 与 FIM‑Merging 类似，提出 **基于 Fisher 信息的层自适应合并**，给出 **误差上界**，并在 Long‑to‑Short 场景中取得 SOTA。 | 同上 | 同上 |

**共性**：均围绕 **降低对齐/微调的算力/数据需求**、**保持原模型生成质量**，并通过 **理论误差界**、**条件化变换** 或 **层级自适应** 等手段实现 **“不增权重、只调内部表征”** 的思路。  

**趋势**：  
- **推理时对齐**（DSPA）正在成为削减训练成本的可行路线。  
- **层自适应合并**（FIM‑Merging、Data‑Free Merging）提供了 **parameter‑space层面的显式理论保障**，有望在模型包装、知识蒸馏与迁移学习中广泛使用。  
- **多模态模型合并**（SSAM）展示了 **parameter‑space对齐** 超越传统 **数据驱动** 的训练方式，暗示未来 “模型即服务” 场景中 **拼接大型模型** 的成本会大幅下降。  

---

### 2.2 离线评估 & 多臂 Bandit（OPE 与 Mixture‑Greedy）  

| 论文 | 关键贡献 | 方法亮点 | 实验设置 |
|---|---|---|---|
| **CIPS** (Click‑based Inverse Propensity Score) | 首次利用 **用户点击的内在随机性** 生成重要性权重，以实现 **确定性日志政策** 下的 **低偏差 OPE**。 | - 将 **点击概率** 替代传统日志策略的随机性；<br>- 通过偏差/方差理论证明优势。 | 合成实验 + 真实日志数据，均对比 IPS、Ranking‑wise IPS 的高偏差情况 |
| **Mixture‑Greedy** (When Exploration Comes for Free) | 实证显示在 **多样性感知目标** 下，**显式 UCB 探索项** 反而降低采样效率；**Mixture‑Greedy**（仅基于混合比例的贪婪选择）收敛更快、表现更好。 | - 通过 **目标几何** 说明混合目标本身隐含 **线性探索**（均匀内部混合）。 | 多数据集、多评估指标（FID、Vendi）对比 UCB‑based 方法 |
| (未标明）*其他 OPE/Ranking 相关工作* | — | — | — |

**共性**：均关注 **离线数据的偏差问题**，并尝试 **利用用户行为或目标结构本身的随机性/多样性** 来 **“自然探索”**，从而摆脱显式的探索奖励。  

**趋势**：**自然探索** 的概念正逐渐被关注，尤其在生成模型选型与搜索的多臂 bandit 场景中，未来可能走向 **无需额外置信上界** 的高效决策框架。

---

### 2.3 学习在隐式可靠性 / 规则环境下的稳健行为  

| 论文 | 关键贡献 | 方法亮点 | 实验对象 |
|---|---|---|---|
| **MTR** (Monitor‑Trust‑Regulator) | 揭示在 **反馈可靠性不可观测**（latent reliability）时，传统最小化 loss 的算法会**稳健收敛到错误信念**。提出 **MTR 框架**：监控学习动态、估计可靠性并通过慢时尺度 **trust 变量** 调节更新。 | - 通过学习轨迹辨别可靠/不可靠 regime；<br>- 通过 **trust 变量** 抑制偏差累积。 | RL 和监督学习两类任务，对比标准算法 vs. trust‑modulated 系统 |
| **RSI** (Rule‑State Inference) | 为 **规则驱动的合规监控** 引入 **贝叶斯框架**，把正式化规则集合视作 **先验**，对 **潜在合规状态** 进行 **Mean‑field VI** 推断。提供 **可扩展性**（O(n_k+K)）与 **ELBO 单调收敛** 保证。 | - 以 **规则集合** 为结构化先验；<br>- **逐期** 采用 **Kalman‑like** 递推实现 **Sequential RSI**。 | 托戈尔斯财政系统的 2000 家合成企业数据（真实法规） |
| **On the Number of Conditional Independence Tests** | 在 **约束型因果发现** 中证明 **指数‑最优** 的 CI 测试上界（p^{O(s)}），并给出下界 2^{Ω(s)}。提供 **算法/实验验证** 对比 PC 等方法。 | - 通过 **最大无向团大小 s** 替代传统最大度数；<br>- 实证在基因表达与真实数据上提升效率。 | 合成、基因表达、真实数据集 |
| **Causal Discovery in Action** (Chain‑Reaction) | 针对 **链式反应系统**（激活顺序、上游抑制）提出 **唯一可辨识** 的因果结构学习算法，基于 **阻断干预** 仅需少数实验即可恢复完整图。 | - 采用 **阻断干预** 而非一般观测；<br>- 给出 **指数误差衰减** 与 **对数样本复杂度** 证明。 | 合成模型 + 多种链式反应环境 |

**共性**：在 **信息不足**（不可观测可靠性、缺少标记结果）时，**利用学习动态或结构化先验** 进行 **额外的推断或调节**，从而避免错误收敛或提升因果识别效率。

**趋势**：**学习过程本身** 将被视作 **信息来源**（如 MTR 中的轨迹），未来的 **自适应信任/规则推断** 可能成为安全关键系统的标准组件。

---

### 2.4 子集选择、连续松弛与在线/离线算法  

| 论文 | 关键贡献 | 方法亮点 | 适用场景 |
|---|---|---|---|
| **Multinoulli‑SCG** (Multinoulli Extension) | 提出 **Multinoulli Extension (ME)**，一种 **无损连续松弛**，能够把 **分区约束子集选择** 转化为 **学习 multinoulli 先验** 的连续最大化问题，且有 **lossless rounding**。在 **单调 α‑weakly DR‑submodular** 与 **(γ,β)-weakly submodular** 两类目标上，实现 **O(1/ε²)** 次函数评估即可获得近似最优。 | - 参数‑自由；<br>- 与 **Multi‑linear Extension** 相比，保留 **完整可逆的 rounding**。 | 任意需要分区约束而且函数近似子模的任务（特征选择、实验设计） |
| **Multinoulli‑OSCG / OS** (Online) | 基于 ME，进一步提出 **两种在线算法**（Multinoulli‑OSCG、Multin
