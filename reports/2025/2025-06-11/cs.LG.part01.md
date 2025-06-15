# 2025-06-11 · cs.LG · Part 1/1

> 论文数：93 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑06‑11 **cs.LG** 研究动态报告  
（共 93 篇论文，约 15 大热点方向）

---

## Ⅰ. 本日热点概览  

| 编号 | 主题方向（热点） | 代表性论文（篇号） |
|------|----------------|-------------------|
| 1️⃣ | **大模型效率与自适应蒸馏** | 1、10、56、57、59、60、61 |
| 2️⃣ | **生成式扩散模型的新视角与加速** | 5、7、55、65、77 |
| 3️⃣ | **蛋白质/配体‑设计的语言模型** | 2、16 |
| 4️⃣ | **对抗鲁棒性、因果校正与安全训练** | 4、10、57、70 |
| 5️⃣ | **联邦学习（隐私、异构、容错）** | 11、29、30、44、47、86 |
| 6️⃣ | **对比学习理论与方法** | 38、39、41、74 |
| 7️⃣ | **强化学习＋人类反馈／偏好学习** | 18、22、51、64、67 |
| 8️⃣ | **图/超图神经网络与结构化学习** | 31、45、66、70 |
| 9️⃣ | **物理/化学‑驱动的深度模型（等变、张量、光学）** | 8、24、26、34、58、80 |
| 🔟 | **多模态推理与跨域统一模型** | 20、35、71 |
| 11️⃣ | **可解释/安全的序列生成** | 32、50、84、92 |
| 12️⃣ | **模型压缩、稀疏化与自适应结构** | 25、33、83、85 |
| 13️⃣ | **指标评估、校准与元学习** | 23、42、63、78 |
| 14️⃣ | **因果时空预测与气候模拟** | 21、49、68 |
| 15️⃣ | **医学/健康/工业应用** | 46、58、75、81、93 |

> **整体趋势**：  
> 1. **效率优先**——在 LLM、扩散模型、图网络等大模型上，出现大量“在线蒸馏”“单步生成”“稀疏化”“自适应调度”等手段，目标是 **在保持或提升性能的前提下降本**。  
> 2. **因果/安全意识提升**——因果‑感知后训练（CAPT）、数据偏差消除（ErrorEraser、ErrorEraser‑Plugin）以及对抗鲁棒性、隐私保护（本地差分隐私、数据投毒防御）等研究迅速增多。  
> 3. **跨模态/多任务统一**——从多模态图 LLM（MG‑LLM）到统一的视觉语言模型联邦微调（FedVLMBench），呈现 **“统一表示 + 多任务适配”** 的发展路径。  
> 4. **理论深化**——对比学习、对偶学习、强化学习的收敛/样本复杂度、以及对连续依赖数据的 SSL 理论（TS2Vec、Dependent TS2Vec）提供了严谨的数学支撑。  

以下按主题对每篇论文进行 **核心贡献、方法要点、任务场景、实验/应用** 的详细梳理。  

---

## Ⅱ. 详细主题与论文概览  

### 1️⃣ 大模型效率与自适应蒸馏  

| 篇号 | 标题 | 核心贡献 | 方法特点 | 任务/实验 | 备注 |
|------|------|----------|----------|-----------|------|
| **1** | **On‑the‑Fly Adaptive Distillation of Transformer to Dual‑State Linear Attention** | 提出 **DSLA**（双状态线性注意）并在推理时 **在线替换** Transformer 层，实现 2.3×‑3× 加速。 | - 双隐藏状态（历史 vs. 最近）‑缓解线性注意的短视偏差。<br>- **DSLA‑Serve**：敏感度排层、链式微调，保证每层替换后模型一致性。 | Commonsense reasoning、Long‑context QA、文本摘要。<br>对比 Llama2‑7B、Zamba‑7B。 | 代码已开源。 |
| **10** | **Mitigating Spurious Correlations in LLMs via Causality‑Aware Post‑Training** | 通过 **CAPT**（Causality‑Aware Post‑Training）在 **仅 100 条 ID 样本** 下显著改善 OOD 泛化，尤其在 CLadder、PrOntoQA 上优于更大模型。 | - 将偏置预测拆解为 **Event Estimation + Event Intervention** 两步，去除预训练中的因果偏差。<br>- 不增添新的微调偏差。 | 3B‑规模 LLM，ID/ODD 任务。 | 强调 **因果可解释性** 与 **样本高效**。 |
| **56** | **Multiverse: Your Language Models Secretly Decide How to Parallelize and Merge Generation** | 首次提出 **并行生成的非自回归模型**，在 32B 参数规模上实现 **2× 推理加速**，且保持 AR‑LLM 的质量。 | - **Map‑Process‑Reduce** 三阶段生成框架。<br>- **Multiverse Curator**：LLM‑辅助自动生成并行训练数据。<br>- **Multiverse Attention**：兼容因果注意，解耦并行子任务。 | AIME‑2024/25 评测（54%/46%），不同上下文长度下优于同规模 AR‑LLM。 |
| **57** | **Flipping Against All Odds: Reducing LLM Coin Flip Bias via Verbalized Rejection Sampling** | 将传统 **Rejection Sampling** 用自然语言 **Verbalized Rejection Sampling (VRS)** 包装，显著降低 LLM 对 Bernoulli 分布的抽样偏差。 | - 在 Prompt 中让模型 **自行评估** 采样是否接受。<br>- 理论证明在弱假设下误差下降。 | 多模型实验，显示采样偏差从 0.12 降至 <0.02。 |
| **59** | **Uni‑DPO: A Unified Paradigm for Dynamic Preference Optimization of LLMs** | 在 **Direct Preference Optimization (DPO)** 上加入 **数据质量 + 模型表现自适应加权**，提升训练效率与最终性能。 | - 动态估计每对偏好样本的 **质量分数** 与 **模型当前困难度**，加权损失。 | 在 Gemma‑2‑9B‑IT、Claude 3 Opus、数学/多模态基准上实现 **6.7‑10.2** 分数提升。 |
| **60** | **Textual Bayes: Quantifying Prompt Uncertainty in LLM‑Based Systems** | 将 **Prompt 本身视为可学习的文本参数**，用 **MHLP**（Metropolis‑Hastings with LLM Proposals）进行贝叶斯推断，实现 **不确定性量化** 与 **更精准的预测**。 | - MCMC 采样 + LLM 生成的 proposal。<br>- 支持封闭源 LLM。 | 多任务基准（数学、代码、常识）上提升 **准确率 2‑4%** 且提供置信区间。 |
| **61** | **Optimizing Latent Dimension Allocation in Hierarchical VAEs** | 对 **HVAE** 的层级潜在维度进行 **信息论驱动的最优分配**，显著提升 OOD 检测。 | - 推导最优比率 \(r^\*\) ，给出闭式解；实验验证对多数据集均有提升。 | OOD 检测（CIFAR‑10、SVHN）| 兼容多种 HVAE 架构。 |
| **62** | **Efficient kernelized bandit algorithms via exploration distributions** | 提出 **GP‑Generic** 框架，利用 **exploration distributions** 统一 UCB 与随机化（Thompson）方法，保持 \(\tilde O(\gamma_T\sqrt{T})\) 近似上界。 | - 通过**随机化探索分布**提升实际收敛速度。 | 合成函数、真实强化学习任务。 | 对大尺度核带宽问题有实用价值。 |

**小结**：该方向呈现 **“自适应、轻量、可解释”** 的技术路线；从 **Transformer → Linear Attention**、**AR‑LLM → 并行**、**后训练 → 因果校正**，形成“**在推理/训练阶段动态切换**”的主流思路。

---

### 2️⃣ 生成式扩散模型的新视角与加速  

| 篇号 | 标题 | 核心贡献 | 方法要点 | 实验/任务 |
|------|------|----------|----------|----------|
| **5** | **Anomaly Detection and Generation with Diffusion Models: A Survey** | 首次系统化 **AD + Generation** 的 **DM** 视角，提供 **理论‑实现全链路教程**，并列出 **评分机制、条件策略、架构** 的详细分类。 | - 强调 **生成↔检测的协同循环**。<br>- 讨论 **可扩展性、计算效率**、与 **Foundation Model** 的融合。 | 覆盖图像、视频、时间序列、表格、多模态等。 |
| **7** | **Revisiting Diffusion Models: From Generative Pre‑training to One‑Step Generation** | 发现 **蒸馏的步骤/参数不匹配导致局部极小**，提出 **仅 GAN 目标** 即可实现 **单步生成**，并将扩散视为 **生成式预训练**。 | - 只用 **GAN loss**（不依赖蒸馏），冻结 85% 参数，微调 0.2M‑5M 图像即可。<br>- **频域分析** 解释单步生成能力。 | CIFAR‑10、ImageNet‑1K，接近 SOTA。 |
| **55** | **Canonical Latent Representations in Conditional Diffusion Models** | 引入 **CLAReps**（Canonical Latent Representations），将 CDM 生成的 **类中心潜码** 作为 **知识蒸馏** 的桥梁，显著提升 **对抗鲁棒性** 与 **泛化**。 | - 通过 **稀疏抽样 10% 训练数据** 的 CLAReps 进行 **CaDistill**。<br>- 学生模型在少量数据上即可达到 **强鲁棒性**。 | 多类图像生成、对抗攻击实验。 |
| **65** | **NnD: Diffusion‑based Generation of Physically‑Nonnegative Objects** | 设计 **非负扩散 (NnD)**，在 **Langevin 迭代** 中强制 **非负性**，用于 **3D 体积云** 生成。 | - 采用 **加权 Annealed Langevin**，保持物理约束。 | 视觉专家评估、云物理统计对比。 |
| **77** | **Geometric Regularity in Deterministic Sampling Dynamics of Diffusion‑based Generative Models** | 揭示 **所有采样轨迹** 都落在 **低维子空间** 且呈 **抛物线形状**，提出 **动态规划对齐** 的采样时间表，提升 **5‑10 次函数评估** 下的图像质量。 | - 通过 **DP** 重新排布采样时间步。 | 多种扩散模型（DDPM、Score‑SDE），性能提升显著。 |

**小结**：从 **“扩散 ≈ 生成预训练”** 到 **“单步 GAN 生成”** 再到 **“几何轨迹约束”**，该方向的核心是 **把扩散模型的高昂采样成本压到数次 forward**，并把 **生成能力与理论解释相结合**。

---

### 3️⃣ 蛋白质/配体‑设计的语言模型  

| 篇号 | 标题 | 核心贡献 | 方法要点 | 实验/结果 |
|------|------|----------|----------|-----------|
| **2** | **InstructPro: Natural Language Guided Ligand‑Binding Protein Design** | 首创 **自然语言指令 + 配体公式** 双输入的 **蛋白质生成模型**，并构建 **9.6M** 三元组数据集 **InstructProBench**。 | - **InstructPro‑1B /‑3B** 两个规模的 **Transformer**。<br>- 通过 **语言‑配体对齐** 学习功能描述。 | - AlphaFold3 ipTM 0.918（seen）/0
