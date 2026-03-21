# 2026-03-17 · cs.LG · Part 1/1

> 论文数：87 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2026‑03‑17 cs.LG 每日研究动态报告  
**本文基于当天87篇论文的标题与摘要撰写，严格忠实原文信息，避免任何未出现的推断。**  
报告分为七大主题板块，先概览热点，再逐篇阐释核心贡献、方法要点、实验场景与主要结果，最后归纳出现的研究趋势与值得关注的方向。  

---

### 1️⃣  Transformer 与自注意力的结构创新  

| 编号 | 论文标题 | 核心贡献 | 主要方法 | 实验/数据 |
|------|----------|----------|----------|-----------|
| 1 | **Residual Stream Duality in Modern Transformer Architectures** | 将残差通路视为在 **Depth（层深）** 方向的 Short Sliding‑Window Attention（ShortSWA），提出 **Residual Stream Duality**；系统化解释 ELC‑BERT、DenseFormer、Vertical Attention、DeepCrossAttention、MUDDFormer 等在深度上做显式聚合的工作。 | 理论上证明 depth‑wise residual attention 与序列轴 ShortSWA 等价；提出 **Deep Delta Learning (DDL)** 直接改残差算子；提供硬件友好的两种使用建议：大规模自回归模型优选序列轴 ShortSWA，小改残差链路则选 DDL。 | 通过对比大模型的 KV‑cache 布局、实验验证 DDL 对残差算子改动的效果（具体数据未披露），以及对已有模型的分析。 |
| 31 | **SympFormer: Accelerated attention blocks via Inertial Dynamics on Density Manifolds** | 通过在概率密度流形上引入 **Nesterov‑type 惯性动力学**，得到 **Hamiltonian Momentum Attention**，在保持注意力精度的前提下实现更快收敛。 | 将每个 token 表示为 **位置 + 速度** 两组变量；离散化后得到加速的注意力块；对线性自注意力证明等价于 Stein 变分梯度流，保留椭圆分布。 | 在实现的粒子算法上展示比标准注意力块更快的收敛速度，保持相同的 oracle 调用次数（实验细节未列出）。 |
| 83 | **Scaling Attention via Feature Sparsity** | 把稀疏化从序列轴转向 **特征轴**，提出 **Sparse Feature Attention (SFA)** 与对应的 **FlashSFA** 内核，实现 **O(n²k² / d)** 的计算复杂度。 | 将 query/key 编码为 k‑稀疏码；FlashSFA 在不显式构造稠密得分矩阵的情况下直接在稀疏交叉上计算；在 GPT‑2、Qwen‑3 预训练中保持性能并显著提升速度和 KV‑cache 效率。 | 在大规模预训练和若干下游基准上验证，速度提升最高 2.5×，FLOPs 与 KV‑cache 减少约 50%。 |
| 84 | **Latent Semantic Manifolds in Large Language Models** | 为 LLM 内部隐藏状态提供 **流形几何理论**，定义 **Latent Semantic Manifold**（Riemannian 子流形），用 Fisher 信息度量刻画；提出 **expressibility gap** 衡量词表离散化带来的信息损失。 | 证明两条定理：1) 任意有限词表的失真下界（率失真）；2) 随模型尺度线性增长的 gap（coarea 公式）。 | 在 6 种 Transformer（124M‑1.5B）上实证，发现 **hourglass** 维度结构、曲率分布和线性 gap（斜率 ≈ 0.9），并提供对压缩、解码等的设计启示。 |
| 53 | **High‑Dimensional Gaussian Mean Estimation under Realizable Contamination** | 在 **realizable ε‑contamination**（缺失率随样本而变）模型下给出 **信息‑计算间隙**：SQ 下的下界与接近匹配的算法。 | 通过统计查询（SQ）模型证明必须付出更高样本量或指数时间；提供几乎匹配的 **样本‑时间权衡** 算法（细节未披露）。 | 主要是理论贡献，未报告具体数据集实验。 |

**趋势**：  
- **双向视角**（残差流 vs 序列流、深度 vs 序列）正成为解释新型 Transformer 结构的统一框架。  
- **几何/动力学视角**（流形、惯性动力学、特征稀疏）被用于加速、压缩以及理论解释，显示出与硬件协同设计的潜力。  
- **稀疏化方向** 正从序列掩码转向 **特征稀疏**（SFA）和 **深度残差路**（DDL），以在保持模型容量的同时降低计算/内存开销。  

---

### 2️⃣  Reinforcement Learning with Verifiable Rewards（RLVR）与对齐技术  

| 编号 | 论文标题 | 贡献要点 | 方法亮点 | 实验/结果 |
|------|----------|----------|----------|-----------|
| 2 | **Collaborative Temporal Feature Generation via Critic‑Free RL for Cross‑User Sensor‑Based Activity Recognition** | 提出 **CTFG**：在可穿戴惯性传感器上实现跨用户鲁棒的特征生成，使用 **Group‑Relative Policy Optimization**（无 critic）解决分布偏差。 | Transformer‑based 自动回归特征生成器；奖励 = 分类分离 + 跨用户不变性 + 时间保真度。 | 在 DSADS、PAMAP2 上获得 88.53% / 75.22% 的跨用户准确率，显著降低训练方差，加速收敛。 |
| 7 | **Noisy Data is Destructive to Reinforcement Learning with Verifiable Rewards** | 通过严格重新验证噪声标注数据集，揭示 **100% 噪声数据** 实际上混有干净样本；在真实噪声（Text‑2‑SQL）上发现 **8‑10%** 性能下降。 | 重新构建数据管线，比较多种 RLVR 改进（GRPO、GRPO‑variant）在干净、噪声、真实噪声三种设置下的表现。 | 噪声对 RLVR 的破坏性显著，现有算法未能抵消；强调高质量数据仍是关键。 |
| 8 | **HIPO: Instruction Hierarchy via Constrained RL** | 将 **Hierarchical Instruction Following (HIF)** 形式化为 **Constrained MDP**，使用 **原始‑对偶安全 RL** 强制系统提示（system prompt）约束。 | 通过 primal‑dual 机制在优化目标（用户效用）与系统提示合规性之间划分可行域；在 Qwen、Phi、Llama 等模型上验证。 | 显著提升系统合规率（Cohen’s d ≈ 1.01 对 autonomy）并提升用户效用，且在推理时自动将注意力转向长程系统 tokens。 |
| 9 | **DyJR: Preserving Diversity in RLVR via Dynamic Jensen‑Shannon Replay** | 引入 **Dynamic Jensen‑Shannon Replay (DyJR)**：使用时间敏感的动态缓冲区 + JS‑散度正则化，防止经验回放导致的模式坍塌。 | 动态缓冲区只保留最近的轨迹；在更新时用 JS 散度约束而非直接梯度，保持样本多样性。 | 在数学推理与 Text‑to‑SQL 基准上超越 GRPO、RLEP、Ex‑GRPO，且保持与 GRPO 相近的训练效率。 |
| 10 | **Execution‑Grounded Credit Assignment for GRPO in Code Generation** | 通过 **Execution‑Grounded Credit Assignment (EGCA)** 用执行轨迹定位错误位置，仅为错误片段提供优势 (advantage)。 | 对每个失败样本执行候选程序与离线参考程序，找到最早的语义分歧点并掩蔽后续 token。 | 在 HumanEval 中 Pass@1 提升到 82.1%（+3.1%），MBPP 提升到 68.9%（+1.5%），额外 18% 时钟开销。 |
| 14 | **Offline Exploration‑Aware Fine‑Tuning for Long‑Chain Mathematical Reasoning** | 首次关注 **探索感知的 SFT**：选取低置信度的教师蒸馏数据和高置信度错误的自蒸馏数据，提升策略熵。 | 目标函数 = 低置信度数据的强化学习式蒸馏 + 抑制高置信度错误数据的概率质量转移。 | 在 Qwen2.5‑1.5B‑Math 上提升 Pass@1 平均 +6，Pass@k +5，且在后续 RLVR 训练中保持增益。 |
| 15 | **Dual Consensus: Escaping from Spurious Majority in Unsupervised RLVR** | **Dual Consensus RL (DCRL)**：两阶段投票（anchor‑dominant + explorer‑diverse）生成更可靠的伪标签，无需外部模型。 | 第一步产生多数答案，第二步在临时“忘记”后产生多样化信号；最终目标取两者的调和均值。 | 在 8 项基准上持续提升 Pass@1，训练更稳定，表明无标注 RLVR 可在不依赖外部监督的情况下突破多数模式。 |
| 34 | **When and Why Does Unsupervised RL Succeed in Mathematical Reasoning?** | 建立 **Intrinsic Reward 套件**（简洁性 + 确定性），并用 **Manifold Envelopment** 视角解释模型在何种逻辑先验下成功、何时会崩溃。 | 通过实验发现模型的 “reasoning manifold” 必须被包裹，否则会出现策略坍塌；提供了几何诊断方法。 | 在多模型、多数据集上验证，展示了成功与失败的清晰边界。 |
| 55 | **Stochastic Resetting Accelerates Policy Convergence in RL** | 将 **随机复位**（间歇性返回初始状态）引入 RL，证明即使不改变搜索时间，也能加速价值传播。 | 在网格 world（表格）和连续控制任务中展示加速效果；与折扣不同，最优策略不变。 | 经验上显著降低收敛迭代次数，尤其在稀疏奖励、探索困难的环境中。 |
| 56 | **Dynamic Meta‑Layer Aggregation for Byzantine‑Robust Federated Learning** | 提出 **FedAOT**：金属学习式自适应聚合，根据客户端更新的可靠性动态加权，兼容多标签翻转、噪声+后门混合攻击。 | 不依赖阈值，直接在聚合层面学习 “可信度”。 | 在多种数据集和攻击组合下显著提升全局模型精度，且计算开销低。 |
| 57 | **GIST: Gauge‑Invariant Spectral Transformers for Scalable Graph Neural Operators** | 通过 **内部积** 替代完整谱位置编码，实现 **O(N)** 复杂度且保持 **Gauge Invariance**（不随数值求解器产生的基变换而变化）。 | 关键理论证明近似的图核是严格的 gauge‑invariant，并给出离散误差上界。 | 在 AirfRANS、ShapeNet‑Car、DrivAerNet 等大规模网格上创下 SOTA，PPI 微调 99.5% micro‑F1。 |
| 58 | **Long‑Horizon Traffic Forecasting via Incident‑Aware Conformal ST Transformers** | 在时空 Transformer 中加入 **Adaptive Conformal Prediction** 与基于 **事故严重度** 的动态邻接矩阵，提高长时段预测的校准度。 | 通过分段变系数 (CV) 生成每小时的动态图；引入事故相关特征（清除时间、天气、违规等）对图权重做扰动。 | 在 ODOT 数据集上显著提升多步预测准确率和不确定性区间覆盖率。 |
| 62 | **Transformers Can Learn Rules They've Never Seen** | 通过 **两类受控实验**（XOR Cellular Automaton、符号算子链）证明 Transformer 能在 **无插值** 情况下学习并显式输出未见规则。 | 采用软/硬展开、链式约束传播；提取电路显示 XOR 计算；在符号任务中超过所有 interpolation 基线。 | 2‑层 Transformer 在 XOR 任务 100% 收敛，符号任务平均 41.8%（最高 78.6%），说明模型具备超越单纯相似性插值的规则学习能力。 |
| 71 | **REAL: Regression‑Aware Reinforcement Learning for LLM‑as‑a‑Judge** | 将回归目标（如得分）纳入 RL，采用 **Generalized Policy Gradient** 解决奖励依赖于策略本身的问题。 | 两步分解：① CoT 轨迹探索，② 对最终分数的回归‑aware 细化；提供理论最优性证明。 | 在 Qwen3‑32B 上实现 +8.4 Pearson、+7.2 Spearman 超过 SFT 基线；在多模型、跨域基准上均显著领先。 |
| 73 | **Noise‑Response Calibration: A Causal Intervention Protocol for LLM‑Judges** | 利用 **噪声干预**（SNR、文本扰动）检验 LLM‑Judge 对噪声敏感度，提供 **斜率检验** 统计方法。 | 在 UCI 表格数据与四个文本分类上发现：文本模型对噪声降级呈显著趋势，表格模型往往不显著。 | 揭示了 **模态差异**：文本 LLM‑Judge 更易受噪声影响，提示不同模态需要不同校准策略。 |
| 82 | **Between the Layers Lies the Truth: Uncertainty Estimation in LLMs Using Intra‑Layer Local Information Scores** | 只用一次前向传播，通过 **跨层一致性** 得到紧凑的 **不确定性分数**，在分布转移与 4‑bit 量化下仍保持竞争力。 | 计算每层表示的相似度矩阵，聚合得到 “局部信息分数”。 | 在三种模型上平均提升 +2.86 AUPRC、+21.02 Brier，且对量化模型更鲁棒。 |
| 86 | **Sample‑Transform Cost‑Based Training‑Free Hallucination Detector for LLMs** | 通过 **Wasserstein 距离矩阵** 量化同一提示下多次生成的分布复杂度，提出 **AvgWD** 与 **EigenWD** 两种信号检测幻觉。 | 只需一次生成的多样本，计算两两 token embedding OT 距离；可扩展到黑盒模型（teacher‑forcing）。 | 在多模型、多数据集上表现与不确定性基线相当，提供了 “分布复杂度” 视角的全新检测手段。 |

**整体趋势**  
- **RLVR 体系逐渐细化**：从噪声鲁棒性（7） → **信用分配**（10） → **多样性保持**（9、15） → **系统提示约束**（8） → **离线探索感知的 SFT**（14） → **无监督的双投票**（15），显示出对 **信用路径、奖励信噪比、样本多样性** 的系统性关注。  
- **RL 与安全/隐私交叉**：在 **联邦学习**（56）和 **梯度逆向**（50）等安全议题中，研究者同样采用 **
