# 2025-05-21 · cs.LG · Part 1/1

> 论文数：140 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑05‑21  cs.LG（机器学习）每日研究动态报告**  
*共 140 篇论文（第 1/1 部分）*  

---

## Ⅰ. 报告概览  

| 主题 | 论文数量 | 关键技术 | 代表性模型 / 数据集 |
|------|----------|----------|-------------------|
| 大语言模型（LLM）推理与安全 | 28 | 轻量化后验验证、RL‑co‑training、熵最小化、价值‑基 RL、推理后处理 | Energy Outcome Reward Model (EORM)、RL‑Tango、TBRM、EM‑FT/EM‑RL/EM‑INF、Pass@K Policy Optimization |
| 选择性/可信预测（Selective Classification、OOD、鲁棒性） | 23 | Neyman‑Pearson 似然比、Bandit‑Spec、SpecGap、SpectralGap、GradPCA、BRO 层、Causal Logit Perturbation | SC‑Likelihood‑Ratios、BanditSpec、SpecGap、BRO、CLP |
| 变换学习与特征工程（Agentic Feature Augmentation、DIFFT、MAFRFS、SplitWise） | 12 | 多代理特征生成、VAE+LDM、基于奖励的特征搜索、Margin‑aware 粗糙集 | MAGS、DIFFT、MAFRFS、SplitWise |
| 图神经网络与图基础模型 | 20 | 多尺度谐波编码、Khan‑GCL、GFMs 调研、结构‑频率感知、GNN 偏差校正 | MSH‑GNN、Khan‑GCL、Graph Foundation Models Survey、NeuBM、EC‑LDA |
| 时间序列与多模态预测 | 15 | 多模态时间序列套件 MoTime、Time‑Tracker、Sonnet、AD‑Based LLM 编码、MoTime‑Suite | MoTime、Time Tracker、Sonnet、FINE、MoTime 数据集 |
| 联邦学习与隐私 | 9 | 垂直联邦学习、标签分布攻击、分布鲁棒 FL、差分隐私标签推理、未标记客户端个人化 | DRDM、EC‑LDA、FLowDUP、Cost‑aware Majority Voting、Federated Graph Learning |
| 强化学习新框架 / 网络结构 | 12 | RLBenchNet 全架构比较、Guided Policy Optimization、Advantage Modulation PPO、RL‑Tango、RL‑AF、B‑MoE 路由一致性 | RLBenchNet、GPO、AM‑PPO、Tango、RLAF、MoE‑LRC |
| 低秩、正则化、稀疏化 | 7 | 可微分低秩近似、稀疏自编码器集合、硬负样本生成、硬负采样、全局梯度裁剪 | EDLRR、Ensembling SAEs、KAN‑GCL、Diffusion‑Transformer‑μP |
| 理论分析（Transformer、深度学习、优化） | 10 | Transformer in‑context 记忆、深度‑泛化界、渐进收敛、聚合上界、梯度方差剪裁 |  Energy Outcome Reward Model,  在‑Context Recall,  D可能收敛结果 |
| 其他热门方向 | 14 | 量化与高效推理、图 OOD、尺度‑自注意力、GPU 能耗基准、微调策略、模型融合、交叉模态推理等 |  FlexQuant、BanditSpec、SpecGap、NOMAD、Merge‑to‑Mix、LLM‑Ens、Agentic Fo… |

> **总体趋势**：  
> 1. **LLM 可信推理** 成为热点，出现了从轻量化后验验证（EORM）到全新 RL‑co‑training（Tango）再到不需标签的熵最小化（EM‑INF）的多元思路。  
> 2. **选择性预测 & OOD 检测** 通过统计检验（Neyman‑Pearson）、Bandit‑驱动超参数自适应（BanditSpec）以及谱差异特征（SpecGap）等手段提升模型在分布迁移下的稳健性。  
> 3. **图神经网络** 正在向**频率感知**、**高阶结构**（HOPSE、ChemHGNN）以及 **Foundation‑style** 的通用图模型（GFMs）迁移。  
> 4. **多模态时间序列** 与 **混合专家**（Time Tracker、MSH‑GNN、MoE‑LRC）在处理时变、跨模态数据方面取得显著进步。  
> 5. **硬件‑感知算法**（FlexQuant、μP‑Diffusion、SUS‑backprop）展示了在边缘/FPGA/LLM 量化、长序列训练中的算力与能耗优化潜力。  

以下对每篇论文进行**核心贡献、方法要点、实验场景**的逐条阐述。为保持可读性，先按主题分组，每组内部按编号递增列出。

---

## Ⅱ. 主题详解 & 论文概览  

### 1️⃣ 大语言模型（LLM）推理、验证与安全  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 任务/数据 |
|------|------|----------|----------|-----------|
| **[1]** | *Learning to Rank Chain-of-Thought: Using a Small Model* | 提出 **Energy Outcome Reward Model (EORM)**，仅 55M 参数、127 倍小于常规 Reward Model，实现对 LLM 推理路径的高效后置验证。 | 能量‑基排序、仅使用 **outcome（正确/错误）** 标签训练，无需细粒度注释。 | 在 **GSM8K**（90.7%）和 **MATH**（63.7%）上提升 Llama‑3‑8B，且能外推至未见模型。 |
| **[6]** | *RL Tango: Reinforcing Generator and Verifier Together for Language Reasoning* | **Tango** 同时用 RL 训练生成器与 **生成式 Verifier**，避免固定或 SFT‑式验证器导致的 reward hacking。 | Verifier 通过 **outcome‑level reward** 训练，过程无需显式步骤标注；两者交替更新，形成共进化。 | 7B/8B 规模模型在 **5 大数学基准** 与 **4 大跨域推理** 上创最佳；在 **ProcessBench** 中 Verifier 也领先。 |
| **[18]** | *The Unreasonable Effectiveness of Entropy Minimization in LLM Reasoning* | 只用 **熵最小化 (Entropy Minimization, EM)** 就能显著提升 LLM 在数学、物理、代码任务上的表现。 | ① EM‑FT：在未标注输出上最小化 token‑level 熵；② EM‑RL：负熵作为唯一奖励的 RL；③ EM‑INF：推理时对 logits 做后处理。 | Qwen‑7B 在 **60K** 标注的 RL 基线上匹配/超越；Qwen‑32B 在 **SciCode** 上匹配 GPT‑4o、Claude 3、Gemini 1.5 Pro，且 3× 更高效。 |
| **[30]** | *Pass@K Policy Optimization: Solving Harder Reinforcement Learning Problems* | 将 **pass@k** 目标直接嵌入 RL 奖励，提出 **PKPO** 与无偏低方差的 **pass@k** 梯度估计器。 | 变换奖励函数以实现任意 **k ≤ n**，并支持 **k‑annealing** 训练；理论上保证无偏且方差降低。 | 在 **GEMMA‑2** 上验证，k ↑ 可显著提升解题成功率，尤其对困难样本效果明显。 |
| **[46]** | *Trajectory Bellman Residual Minimization: A Simple Value‑Based Method for LLM Reasoning* | 将 **Bellman 残差** 直接用于 LLM 推理，提出 **TBRM**，摆脱了基于 critic 的 **policy‑gradient**。 | 只需单条轨迹的 logits 作为 Q‑值，无需重要性抽样或 clipping；提供收敛性证明。 | 在 **math reasoning** 基准上超过 PPO、GRPO 等策略‑based 方法，计算/显存开销更低。 |
| **[22]** | *Filtering Learning Histories Enhances In‑Context Reinforcement Learning* | 对 **学习历史** 进行加权/过滤（LHF）以削弱源算法的次优行为，提升 ICRL 泛化。 | 采用加权经验风险最小化思想，对历史数据根据 **改进幅度**、**稳定性** 进行筛选。 | 在离线 ICRL 基准（离散环境 + 连续机器人）上，3 种 SOTA ICRL 算法均显著受益。 |
| **[31]** | *Group Distributionally Robust Optimization with Flexible Sample Queries* | 将 **GDRO** 的固定样本数限制放宽，允许 **可变样本 query**，并给出首个 **高概率 regret** 上界。 | 把 GDRO 转化为 **两玩家博弈**（在线凸优化 + PLA），引入 **Follow‑the‑Regularized‑Leader**。 | 在合成二分类与真实多类数据上验证，样本数可动态调节仍保持 **O(1/√T)** 收敛。 |
| **[34]** | *Finding separatrices of dynamical flows with Deep Koopman Eigenfunctions* | 引入 **Deep Koopman Eigenfunctions** 逼近正特征函数，用于定位高维系统的 **分离面**（separatrix）。 | 通过学习正特征值对应的 KEF，使其在 separatrix 上为零，并利用优化定位。 | 在合成生态网络、带有决策任务的 RNN、真实神经数据上成功定位并用于 **optimum perturbation**（如 optogenetics）。 |
| **[39]** | *Loss‑Guided Auxiliary Agents for Overcoming Mode Collapse in GFlowNets* | 通过 **Loss‑Guided GFlowNet** (LGGFN) 在主网络 loss 高时驱动辅助 GFlowNet 探索，显著缓解模态坍缩。 | 辅助网络的采样分布由主网络的 **高 loss 区** 主导，实现 **targeted exploration**。 | 在格子、结构序列、贝叶斯结构学习、生物序列设计等 4 大基准上，大幅提升样本多样性与探索效率。 |
| **[41]** | *Scaling Diffusion Transformers Efficiently via μP* | 将 **Maximal Update Parametrization (μP)** 推广至 **Diffusion Transformers**（DiT、U‑ViT、PixArt‑α、MMDiT），实现 **超低调参成本** 的大模型扩张。 | 证明这些扩散 Transformer 的 **μP** 与原始 Transformer 完全对齐，直接迁移学习率、权重尺度。 | 将 **DiT‑XL‑2‑μP** 收敛速度提升 2.9×；在 **PixArt‑α**（0.04B→0.61B）与 **MMDiT**（0.18B→18B）上均取得 **SOTA** 性能。 |
| **[49]** | *SSR: Speculative Parallel Scaling Reasoning in Test‑time* | 将 **Speculative Decoding** 引入 **step‑level**，实现 **并行推理** 加速且不损失正确性。 | **Selective Parallel Module (SPM)** 选出若干潜在思路； **Step‑level Speculative Decoding (SSD)** 实现草稿‑目标协同。 | 在 AIME‑2024、MATH‑500、LiveMathBench 上，Pass@1 提升 13.8% 且计算量降至 30%‑80% 之间。 |
| **[50]** | *Hadamax Encoding: Elevating Performance in Model‑Free Atari* | 提出 **Hadamax** 编码器（Hadamard × max‑pool），在 **Pixel‑Q‑Network (PQN)** 中提升 **Atari‑57** 性能 80%。 | 并行算子结合 **GELU‑激活的平行层**，通过 Hadamard 乘积后 max‑pool 捕获交互特征。 | 在 **Rainbow‑DQN**、原始 PQN 基线上均大幅领先。 |
| **[53]** | *InTreeger: An End‑to‑End Framework for Integer‑Only Decision Tree Inference* | 将 **整数量化** 与 **自动代码生成** 结合，输出 **跨平台 C 实现** 的 **整数‑only 决策树**，保持无精度损失。 | 全流程包括数据 → 结构化树 → 自动整数化 → C 代码生成，支持 ARM、x86、RISC‑V。 | 在三类硬件上显著降低推理时延与能耗，适用于 **edge / IoT** 场景。 |
| **[58]** | *Set‑LLM: A Permutation‑Invariant LLM* | 通过 **新型 attention mask & positional encoding** 使 LLM 对 **集合输入** 具备 **排列不变性**。 | 证明模型在 **集合** 上严格满足 **Permutation Invariance**，并在多选题、模型评估等任务中验证。 | 训练/推理成本保持与原模型相同，显著降低 **order bias**。 |
| **[70]** | *Bridging the Domain Gap in Equation Distillation with Reinforcement Feedback* | 用 **RL‑fine‑tune** 直接优化 **Foundation Model** 生成方程的 **数值适配度**（fitness），缩小源‑任务分布差距。 | Reward 来源于 **下游数值适配**，而非 token‑level 对齐；强化学习直接提升 **方程语义准确性**。 | 在多个 **Data‑to‑Equation** 基准上提升生成方程的 **正确率** 与 **鲁棒性**。 |
| **[94]** | *Large Language Models as Computable Approximations to Solomonoff Induction* | 理论上证明 LLM **训练过程** 可视为 **Solomonoff prior** 的近似，**next‑token 预测** 为 **近似 Solomonoff induction**。 | 通过 **程序长度最小化** 与 **最小描述长度** 视角解释 **in‑context learning**、**few‑shot** 与 **规模律**。 | 基于此提出 **低信度示例优先** 的 few‑shot 样本选择策略，在文本分类上显著提升小模型性能。 |
| **[122]** | *Reward Is Enough: LLMs Are In‑Context Reinforcement Learners* | 提出 **ICRL prompting**：在推理阶段将 **奖励** 反馈写回上下文，让 LLM **自我迭代** 学习。 | 只需 **多轮 Prompt** + 奖励标量，模型自行优化响应；无需额外微调。 | 在 **Game‑of‑24**、创意写作、ScienceWorld、AIME/HMMT**等竞赛任务上显著提升，超过 Self‑Refine 与 Reflexion。 |
| **[129]** | *Large Language models for Time Series Analysis: Techniques, Applications, and Challenges* | **综述**：系统梳理 LLM 在 **时间序列** 领域的 **输入编码、微调、轻量化** 三阶段技术路线。 | 归纳 **从机器学习 → LLM‑驱动 → 时间序列基礎模型** 的发展图谱，指出 **数据标注、跨模态学习、解释性** 等瓶颈。 | 为后续研究提供 **技术路线图** 与 **开放挑战**。 |

> **趋势解读**  
> - **轻量化验证**（EORM）和 **后置奖励**（Tango）正向 **低算力部署** 迈进。  
> - **熵最小化** 证明 **无需标注** 也能激发 LLM 隐藏的推理潜能。  
> - **价值‑基 RL**（TBRM）与 **pass@k 优化** 打破仅关注 **pass@1** 的局限，促进 **多样化解答**。  
> - 对 **LLM‑自我强化学习**（ICRL）以及 **基于信息论的实例选择**（Solomonoff）等理论突破，为 **可解释推理** 铺路。  

---

### 2️⃣ 选择性预测
