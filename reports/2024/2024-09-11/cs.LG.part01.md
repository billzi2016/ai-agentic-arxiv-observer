# 2024-09-11 · cs.LG · Part 1/1

> 论文数：52 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑09‑11 cs.LG 每日研究动态报告  

> **报告撰写原则**  
> 1. 所有信息严格来源于论文摘要，未出现的内容不做推断。  
> 2. 专有名词、模型/数据集名称均保留原英文（如 *Llama‑2‑13b‑chat、FedMD‑CG、PF‑PPO* 等），不作中文翻译。  
> 3. 报告结构为 **热点方向 → 代表性工作 → 方法亮点 → 价值趋势**，每篇论文均有对应描述，兼顾非专业读者的可读性。  

---  

## Ⅰ. 本日热点方向概览  

| 序号 | 方向 | 论文数量（占比） | 关键词 |
|------|------|----------------|--------|
| 1 | 大语言模型（LLM）安全、对齐与行为调控 | 3 | *Representation Tuning、PF‑PPO、Policy Filtration* |
| 2 | 联邦学习（FL）隐私保护、异构协同、效率提升 | 5 | *FedMD‑CG、FedStitch、FedImpres、Riemannian FL、Heterogeneity‑aware FL* |
| 3 | 神经算法推理（Neural Algorithmic Reasoning, NAR） | 4 | *Multiple Solutions、Recurrent Aggregators、RNAR、NAR‑Benchmark* |
| 4 | 图神经网络（GNN）深度、通用性与注意力分析 | 3 | *Markov Heads、Moscat、GPT2‑DTMA* |
| 5 | Diffusion 模型安全、隐私防护与高效采样 | 4 | *CPSample、Alignment Review、Consistency Model Sampling、Gradient Inversion with Diffusion* |
| 6 | 边缘/嵌入式学习（TinyML、On‑Device 训练） | 4 | *TinyPropv2、Dataset Distillation & Model‑Size Adaption、AdaPtive Adapter Routing、TinyML Incremental* |
| 7 | 数据集相似度与迁移学习（决策导向） | 2 | *OTD³、Data Information Matrix (DIM)* |
| 8 | 多模态对齐与偏好学习 | 3 | *CoMM、MTPL、Multimodal Contrastive* |
| 9 | 合成数据与持续预训练 | 2 | *EntiGraph Synthetic Continued Pretraining、TrialSynth* |
|10| 可解释性与数学约束的神经网络 | 2 | *Diophantine Equation Encoding、LLM‑generated Features* |
|11| 主动学习、采样效率与规模化 | 2 | *FIRAL / Scalable Active Learning* |
|12| 物理驱动神经网络压缩、连续学习等其他方向 | 5 | *Adaptive H‑matrix Compression、Boltzmann Sampling via Consistency Models、Online Graph Filtering、Self‑training Contrastive Loss、Gradient Inversion Attack* |

总体来看，**安全/隐私**、**高效/低资源训练**、以及**跨模态/决策导向学习**是本日最活跃的研究聚焦点。

---  

## Ⅱ. 代表性工作及核心贡献  

### 1. 大语言模型安全与对齐  

| 论文 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|----------|
| **Representation Tuning**（[1]） | 将表现方向的激活向量直接写入模型，实现 “offline” 的行为调控，首次提出 **representation tuning**（余弦相似度 + token loss 双目标） | – 通过在 *Llama‑2‑13b‑chat* 中定位与 **honesty** 相关的激活向量；<br>– 在残差流 (residual stream) 中加入正/负倍数实现可控诚实度；<br>– 与仅使用 token loss 的微调、以及在线 steering（实时向量加法）对比，前者效果更强且更具泛化性。 | 在 honesty‑probing prompts 上评估，代码、模型已开源。 |
| **Policy Filtration for RLHF (PF‑PPO)**（[4]） | 通过过滤 reward model 输出噪声样本，提高 **RLHF** 中的 PPO 学习信噪比，解决 reward model 在复杂推理任务上不可靠的问题 | – 采用 R² 作为过滤策略评估指标；<br>– 在代码生成（HumanEval、MBPP、LeetCode）与数学推理（Ape210K、CMATH）两大基准上实验 | PF‑PPO 在 7B 参数模型上实现 HumanEval +7.9%，LeetCode Contest +10% 的 **SOTA** 增益，代码已公开。 |
| **Policy Filtration for RLHF (PF‑PPO) – 进一步细化**（同上） | 同上，提供了 **Reward‑model‑agnostic** 的过滤机制，兼容不同 reward model 结构 | – 通过比较不同过滤策略对 R² 的提升，选出最优方案 | 同上。 |

> **科普说明**：  
> - **LLM 安全**：传统做法是在推理时实时加向量控制（online steering），但需要每次算子额外开销。**Representation Tuning** 把这个向量直接写进模型内部，使得模型出厂即具备调控能力，类似给模型“装上了安全阀”。  
> - **RLHF 噪声**：RLHF 过程依赖人类偏好训练的 **reward model**。如果 reward model 本身不够可靠，模型会学到错误的奖励。PF‑PPO 通过筛掉“可疑”样本，让 PPO 只在可信的奖励上更新，从而显著提升代码生成等任务的性能。  

### 2. 联邦学习（FL）隐私保护与异构协同  

| 论文 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|----------|
| **FedMD‑CG**（[3]） | 提出 **conditional‑generator** 代替特征提取器进行服务器端聚合，兼顾高隐私与高性能 | – 客户端模型拆分为 *feature extractor + classifier*；<br>– 服务器端只聚合 **conditional generator**；<br>– 通过 **knowledge distillation** 在 latent feature 与 logits 级别保持一致性；<br>– 设计 **diversity loss** 与 **additional classification loss** 增强本地学习 | 在多种图像分类任务上验证，显著优于传统 FL（不依赖额外鉴别器 like cGAN）。 |
| **FedStitch**（[19]） | **层级化** 通过 **预训练块拼接** 实现异构设备参与 FL，极大降低内存/能耗 | – 客户端从预训练块池中挑选最匹配本地数据的块；<br>– 服务器做 **RL‑weighted aggregation** 与 **搜索空间优化**；<br>– 本地 **energy optimizer** 控制能耗；<br>– 逐步缩小块池规模，保持可伸缩性 | 在多任务实验中提高准确率最高 **+20.93%**，内存降低 **79.5%**，能耗下降 **89.41%**，加速 **+8.12%**。 |
| **FedImpres**（[32]） | 引入 **Federated Impression**：在本地训练时使用 **全局合成数据**（由全局模型蒸馏得到）缓解数据异构导致的 **catastrophic forgetting** | – 通过每轮通信后 **distill** 全局模型，生成代表全局信息的合成数据；<br>– 合成数据与本地真实数据一起训练，提高泛化 | 在 **BloodMNIST** 与 **Retina** 上相较于基线提升 **≈20%** 的分类准确率。 |
| **Riemannian FL (RFedAGS)**（[21]） | 将 FL 推广到 **黎曼流形**（非欧几里得）空间，引入 **gradient‑stream averaging** 兼顾 **partial participation** 与 **数据异质性** | – 服务器侧 **梯度流均值** 而非单纯模型参数平均；<br>– 在固定与衰减步长两种情形下提供 **全局收敛** 证明；<br>– 实验涵盖合成与真实数据 | 在合成与真实数据集上验证收敛速度与精度均优于传统 FL。 |
| **Heterogeneity‑aware FL (FedStitch‑variant)**（[19]） | 与 **FedStitch** 相同，重点在 **RL‑weighted aggregator** 处理 **non‑IID** 场景 | 同上 | 同上 |
| **Privacy‑Preserving Federated Learning with Consistency via Knowledge Distillation Using Conditional Generator**（[3]） | 同 **FedMD‑CG**（已列） | 同上 | 同上 |

> **科普说明**：  
> - 在传统 FL 中，每台设备只上传 **模型参数/梯度**，但如果设备硬件差异大（低功耗 MCU 与高端 GPU），统一模型会导致 **内存/计算瓶颈**。**FedStitch** 通过让每个设备挑选适配自己的 **预训练模块**（类似把大模型拆成可拼接的乐高块），在保证整体性能的同时，大幅降低本地资源消耗。  
> - **FedImpres** 在每轮聚合后生成 “**全局印象**” 的合成数据，用来抵消本地数据分布的偏差，从而把 **catastrophic forgetting**（本地模型因数据异构忘记已有知识）问题降到最低。  

### 3. 神经算法推理（Neural Algorithmic Reasoning, NAR）  

| 论文 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|----------|
| **Neural Algorithmic Reasoning with Multiple Correct Solutions**（[2]） | 首次在 NAR 框架下实现 **多解输出**（如单源最短路可有多条等长路径） | – 生成专门的 **多解训练数据**；<br>– **采样 + 验证** 流程从模型输出中挑选合法解；<br>– 以 **Bellman‑Ford** 与 **Depth‑First Search** 为案例 | 为 NAR 社区提供首个多解实验基准。 |
| **Recurrent Aggregators in Neural Algorithmic Reasoning**（[16]） | 用 **循环神经网络（RNN）** 替代 GNN 中的 **可置换聚合**，在节点有自然顺序的任务上提升性能 | – 当图结构节点顺序显著（如排序、堆）时，RNN 能捕捉顺序信息；<br>– 在 **Heapsort** 与 **Quickselect** 上创下 **state‑of‑the‑art**（Quickselect micro‑F1 = 87%） | 在 CLRS‑30 基准中表现优异。 |
| **RNAR (Recurrent NAR)**（[16]） | 同上，强调 **RNN 聚合** 在 **Heapsort / Quickselect** 任务的突破 | 同上 | 同上 |
| **Neural Algorithmic Reasoning – Extended (Recurrent Aggregators)**（[16]） | 同上 | 同上 | 同上 |
| **Neural Algorithmic Reasoning – Multiple Solutions (Methodology)**（[2]） | 同上 | 同上 | 同上 |

> **科普说明**：  
> - 传统 **神经网络** 学习算法（如最短路）时只能输出 **唯一解**，但实际问题往往存在 **多个正确答案**。**Multiple Solutions** 工作通过 **构造多解标签** 与 **后处理采样**，让网络学会 “给出所有可能的合法答案”。  
> - **RNAR** 通过把 **GNN 的求和聚合** 换成 **RNN 的顺序读取**，在需要保序的算法（堆排序、快速选择）中获得更高精度，证明在 NAR 中 **聚合方式** 也能成为关键创新点。  

### 4. 图神经网络（GNN）深度与通用性  

| 论文 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|----------|
| **Unveiling Markov Heads in Pretrained Language Models for Offline RL**（[5]） | 发现 PLM（如 GPT‑2）注意力头中存在 **Markov Head** —— 只关注最近 token，导致 **短程** 环境表现好、长程环境差 | – 定量分析每个 head 的 **attention distribution**；<br>– 证明 **Markov Head** 通过 **embedding 再训练 / fine‑tuning** 均不可改变；<br>– 提出 **GPT2‑DTMA**（Mixture of Attention）在 Decision Transformer 中混合多种注意力模式 | 在离线 RL 环境中，GPT2‑DTMA 短程性能保持，长程性能差距显著缩小。 |
| **Mixture of Scope Experts at Test (Moscat)**（[7]） | 解释 **深层 GNN** 在 **同质 / 异质** 图上的表现差异，提出 **Moscat** 在测试时动态混合 **浅层/深层** 专家 | – 理论分析表明不同节点的 **同质度** 随深度变化出现偏好转移；<br>– **Moscat** 在测试时为每个节点挑选
