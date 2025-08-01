# 2025-07-28 · cs.LG · Part 1/1

> 论文数：68 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑07‑28 cs.LG 每日研究动态报告  
（共 68 篇论文，全文基于摘要，仅保留原始专有名词、模型/数据集名称）

---

## 1. 热点方向概览  

| 方向 | 论文数量 | 核心议题 |
|------|----------|----------|
| **Transformer 理论与可解释性** | 7 | ICL 动力学、注意力机制的数学表征、知识获取与抽取、模型内部神经元的普适性、Persona‑驱动推理 |
| **自动机器学习、模型压缩与高效 LLM** | 9 | Bayesian‑Optimization+成功过滤（BOASF）、多专家大模型（Kimi K2、SmallThinker、LoRA‑PAR、MDM‑OC）、模型合并与可逆组合、基于任务子空间的主动学习 |
| **图/超图学习与图生成/稀疏化** | 9 | Shapley‑值图稀疏化、属性图聚类（MPCCL）、超图主动学习（HIAL）、知识图谱路径专家（MoKGR）、异构图生成（ProvCreator）、图对齐与域适应（DARSD） |
| **扩散模型与条件生成** | 6 | 全球降水图填补（条件扩散）、蛋白质结构 PnP（Adam‑PnP）、文本‑图像去偏（SAE Debias）、多模态扩散推理（DE‑M‑NeRF）、因子化机+滑动窗口（SWIFT‑FMQA） |
| **强化学习与离线/跨域 RL** | 4 | 最近邻引导的跨域离线 RL（DmC）、流匹配策略梯度（FPO）、强化学习的因果政策学习（AACE）、RL + LLM 推荐（LAAC） |
| **公平性、隐私与安全** | 5 | 噪声/伪相关对注意力稳健性（Doubly‑Stochastic attention）、分布操纵攻击（Fairness‑Manipulation）、机器删除残差泄露（Reminiscence Attack）、梯度逆向攻击（Grab）、异常定位的 Shapley 统计分析 |
| **科学计算、物理信息神经网络** | 5 | 超高精度 PINN（Hybrid Fourier‑Neural），光学系统代理 (Ray2Ray)，高维 PCE 深度化 (DeepPCE)，沸腾流体预测 (Bubbleformer)，神经符号弹性模拟 (DEM‑NeRF) |
| **元学习与概念学习** | 2 | 高维概念空间的元学习 (Metalearning) |
| **医疗、生命科学与生物信息** | 6 | 前列腺癌多模态诊断、认知预测 fMRI、EEG 跨受试运动想象、蛋白质–化合物交互零样本学习、深度生成的进化模型、AI 辅助治疗策略学习 |
| **其他实用方法** | 9 | 稀疏正则化 (WEEP)、自监督对比学习图聚类 (MPCCL)、差分隐私的模型合并 (MDM‑OC)、自适应多模态插件 (Adam‑PnP) 等 |

> **趋势**：  
> 1. **理论化 + 可解释化** 正在向更高维度、非线性任务推进（如 ICL 的非线性回归、Transformer 作为概率拉普拉斯特征映射）。  
> 2. **高效大模型** 越来越强调 **稀疏专家、可逆合并、局部微调**（SmallThinker、LoRA‑PAR、MDM‑OC），并将这些技术与 **自动机器学习** 框架（BOASF）结合，以降低算力门槛。  
> 3. **图/超图** 研究摆脱传统的“展开为普通图”做法，转向 **高阶交互保留**（HIAL）以及 **基于 Shapley 的公平稀疏化**；与此同时 **生成式图模型**（ProvCreator）开始采用 **Transformer‑seq2seq 编码** 处理异质属性。  
> 4. **扩散模型** 从图像迁移到多模态科学任务（降水、蛋白质、物理模拟），并加入 **自适应噪声估计与多源加权**（Adam‑PnP）。  
> 5. **公平/安全** 方向从 **鲁棒注意力** 评估，扩展到 **分布操纵** 与 **机器删除残差** 的隐私泄露，显示对 AI 合规性的关注在提升。

---

## 2. 代表性工作及核心贡献  

### 2.1 Transformer 理论、注意力与知识存储  

| 编号 | 题目 | 贡献要点（中文） |
|------|------|----------------|
| **[1]** | *Provable In-Context Learning of Nonlinear Regression with Transformers* | 通过阶段性注意力动力学分析，首次对 **非线性回归** 的 ICL 进行可证明收敛；发现 **Lipschitz 常数 L** 决定收敛时间，两种 L 区间给出不同的误差上界。 |
| **[35]** | *Dissecting Persona‑Driven Reasoning…* | 使用 **激活补丁 (activation‑patching)** 揭示 **早期 MLP 层** 将 persona token 编码为更丰富表示，随后 **中层多头注意力** 利用这些信息影响输出；定位若干注意力头对种族/肤色身份的强关注。 |
| **[50]** | *Transformers as Unrolled Inference in Probabilistic Laplacian Eigenmaps* | 把 Transformer 解释为 **概率拉普拉斯特征映射的迭代推理**；证明注意力矩阵相当于图的邻接矩阵，加入 **I‑A**（减去单位矩阵）实现图扩散，可提升语言模型与 ViT 的验证性能。 |
| **[66]** | *Provable Knowledge Acquisition and Extraction in One‑Layer Transformers* | 在单层 Transformer 上给出 **知识获取**（通过注意力模式与特征方向）和 **知识抽取**（Fine‑tuning 触发预训练关系特征）的理论证明；阐明 **关系模板覆盖度** 决定事实抽取成功率，解释低秩微调为何仍可恢复知识。 |
| **[67]** | *Universal Neurons in GPT‑2* | 通过跨模型激活相关性找出 **普适神经元**（在不同 GPT‑2 实例中激活高度相关），并展示其消融会显著提升交叉熵损失，说明这些神经元在语言表征中具 **持久、结构性作用**。 |
| **[34]** | *Breaking the Precision Ceiling in PINNs* | 虽然不直接涉及 Transformer，但提出 **Hybrid Fourier‑Neural** 架构，在物理约束 PDE（Euler‑Bernoulli）上实现 **10⁻⁷ 级误差**，为后续 **神经‑物理混合模型** 提供高精度基准。 |
| **[29]** | *Geometry of Neural Reinforcement Learning…* | 证明两层神经策略在连续动作空间中学习的 **可达状态集合** 落在 **低维流形** 上，流形维度上界为动作空间维度，并通过 **局部流形学习层** 提升高自由度控制任务的表现。 |

> **综合解读**：这些工作从 **注意力权重的收敛行为**、**注意力在图结构中的等价**、**知识在 MLP‑Attention 交互中的存储机制** 以及 **模型内部普适神经元的发现** 四个层面，系统化了对 Transformer **“为什么”和“如何”** 的理论解释，为后续 **可解释、可控的大模型研发** 提供了坚实的数学基础。

### 2.2 自动机器学习、模型压缩与高效大模型  

| 编号 | 题目 | 方法亮点 |
|------|------|----------|
| **[2]** | *BOASF: A Unified Framework for Speeding up Automatic Machine Learning* | 将 **贝叶斯优化 + 自适应成功过滤 (ASF)** 融入 **多臂赌博机** 框架；使用 **Gaussian UCB** 早期剔除表现差的臂，**Softmax** 资源分配；实现更快的 **any‑time** 性能。 |
| **[15]** | *Kimi K2: Open Agentic Intelligence* | 32 B 激活参数、1 T 总参数的 **Mixture‑of‑Experts** 模型；创新 **MuonClip** 优化器（QK‑clip）消除训练不稳定；大规模 **Agentic 数据合成 + RL** 微调，使其在 **Tau2‑Bench、ACEBench、SWE‑Bench** 等基准上领先。 |
| **[40]** | *SmallThinker: A Family of Efficient Large Language Models* | 从 **硬件约束出发** 设计 **两级稀疏结构**（细粒度 MoE + 稀疏前馈），并提出 **预取路由器 + NoPE‑RoPE** 以隐藏存储延迟；在 **4 B / 21 B** 规模下，Q4_0 量化后 CPU 上实现 **>20 tokens/s**。 |
| **[43]** | *LoRA‑PAR: A Flexible Dual‑System LoRA Partitioning Approach* | 受 **系统 1／系统 2** 思想启发，将参数划分为两套 LoRA 子模块，分别针对 **快速直觉任务** 与 **深度推理任务**；采用 **两阶段微调 (SFT → RL)**，显著降低活跃参数数目。 |
| **[42]** | *Modular Delta Merging with Orthogonal Constraints (MDM‑OC)* | 将每个任务模型表示为 **基模型差分 (delta)**，投影到 **正交子空间** 再合并；支持 **可逆拆分** 与 **弹性权重凝聚**，在视觉与 NLP 基准上提升 **后向迁移与解合准确度**。 |
| **[31]** | *Online hierarchical partitioning of the output space in extreme multi‑label data stream* | 提出 **iHOMER**：在线 **层次划分** 标签空间，使用 **Jaccard 相似度** 聚类和 **Bernoulli 过程** 控制实例分配；配备 **全局/局部漂移检测**，在 23 份数据流上显著超过 5 种 SOTA 基线。 |
| **[52]** | *Flow Matching Policy Gradients* | 将 **流匹配 (Flow Matching)** 融入 **PPO‑clip** 架构，形成 **FPO**；无需精确似然计算即可训练 **diffusion‑style** 策略，表现优于高斯策略，尤其在 **条件不足** 情形。 |
| **[61]** | *Large Language Model‑Enhanced Reinforcement Learning for Diverse and Novel Recommendations* | 使用 **LLM 参考策略** 产生新颖候选，轻量 RL 通过 **bilevel actor‑critic** 进一步精炼；通过 **critic 正则化** 抑制 LLM 噪声，在真实推荐数据上提升 **多样性 & 新颖性**。 |
| **[56]** | *Advancing Compositional LLM Reasoning with Structured Task Relations* | **ContextLoRA** 把任务依赖图映射到 **参数子空间**，并通过 **ContextGear** 调度实现 **多任务单模型**；在 **路由规划等 IMAs** 上展示了 **资源受限移动环境** 下的可行性。 |

> **综合解读**：从 **搜索/配置层面**（BOASF）到 **模型结构层面**（MoE、稀疏、LoRA）再到 **模型合并/可逆性**（MDM‑OC）和 **任务调度**（ContextLoRA），当代自动机器学习正向 **“更少算力、更灵活组合、更快速适配”** 的方向汇聚，为 **开源大模型生态** 注入了可持续的技术路径。

### 2.3 图/超图学习、稀疏化与生成  

| 编号 | 题目 | 方法/实验重点 |
|------|------|----------------|
| **[6]** | *Shapley‑Value‑Based Graph Sparsification for GNN Inference* | 利用 **正负 Shapley 贡献** 对边进行稀疏化；相比梯度/扰动解释器，保留关键边、去除误导/对抗边，显著降低推理成本且保持预测精度。 |
| **[8]** | *HIAL: Hypergraph Active Learning via Influence Maximization* | 将 **超图主动学习** 形式化为 **影响最大化**；提出 **双视角影响函数 (MoI + EDV)**，证明 **单调‑子模** 性质，可用 **贪心 (1‑1/e)** 近似；在 7 个数据集上显著超越 GAL 基
