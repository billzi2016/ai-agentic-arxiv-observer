# 2024-11-09 · cs.LG · Part 1/1

> 论文数：28 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑11‑09 cs.LG 研究动态报告  

**报告概览**  
本日收录 28 篇 cs.LG （机器学习）领域的预印稿，内容横跨大语言模型（LLM）多模态推理、联邦/拆分学习、图神经网络（GNN）基础模型、Kolmogorov‑Arnold 网络（KAN）系列、稳健/分布外（OOD）泛化、强化学习（RL）平均奖励设定、以及面向实际场景（气候、管道泄漏、野火、故障诊断等）的数据集与压缩技术。  
报告按**研究热点**‑**代表性工作**‑**新颖方法**‑**值得关注的趋势**四层结构展开，力求覆盖每篇论文的核心贡献、技术细节、实验场景与评测结果，兼顾非专业读者的可读性。

---

## Ⅰ. 热点方向概览  

| 热点方向 | 涉及篇数 | 主要技术关键词 |
|----------|----------|----------------|
| **LLM 多模态推理与模型压缩** | 1, 10, 11 | 可视化时间序列、VL‑Time、Post‑Training Quantization (PTQ)、Quantization‑Aware Training (QAT)、概念瓶颈 (Concept Bottleneck) |
| **联邦/拆分学习与隐私保护** | 4, 22, 25 | 分层拆分联邦学习（PHSFL）、差分隐私、语义拆分学习 (Semantic Split Learning) |
| **图基础模型与图学习框架** | 8, 18, 28, 23 | 计算树词汇、GFT、图卷积网络 (GCN)、多视图 PAC‑Bayes、先进的高阶池化 |
| **Kolmogorov‑Arnold 网络 (KAN) 及其物理/分离化变体** | 9, 24, 19 | KAN、SPIKAN、物理感知 KAN、在管道泄漏预测中使用 KAN 作为全连接层 |
| **稳健/分布外泛化、因果学习** | 3, 15, 27 | 梯度一致性 (CGLearn)、状态时间表示 (SCR)、ERGODIC‑理论检验 |
| **强化学习（平均奖励）与状态表示** | 7, 15 | MRBEAR、State Chrono Representation |
| **高效网络结构与计算‐友好度** | 2, 5, 6, 14, 20 | PMFFNN、线性球面切片 OT (LSSOT)、镜像下降视角的 EM、层次谐波分解 (HiHa)、抑制局部熵下降 (SED) |
| **数据集构建与特定行业应用** | 17, 19, 26 | 摩洛哥野火数据集、MKTCN 管道泄漏预测、低比特深度声学故障诊断 |
| **理论分析、模型选择与学习框架** | 16, 21, 23, 13 | 弱→强学习、分布可学习性、PAC‑Bayes 多视图界、在线并行多任务 ADMM |

这些方向相互交叉：例如 **KAN** 既是新激活函数的研究热点（9），也是 **物理感知**（24）和 **时序异常检测**（19）的实现手段；而 **LLM** 的可视化 + 量化（1、10）直接服务于 **资源受限边缘** 场景（22、25）。

---

## Ⅱ. 代表性工作详细解读  

### 1. LLM 多模态推理与高效量化  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验场景 & 结果 |
|------|------|----------|----------|-------------------|
| **[1]** | *A Picture is Worth A Thousand Numbers: Enabling LLMs Reason about Time Series via Visualization* | 首个系统化评测基准 **TimerBed**，发现零样本 (ZST) 与少样本 (few‑shot ICL) 在时间序列推理上表现极差；提出 **VL‑Time** 用可视化方式把数值序列转化为图像，再交给多模态 LLM 进行语言引导推理。 | - 将时间序列绘制为折线 / 热力图等可视化； - Prompt 中加入 “请先观察图像，再回答下列问题”。<br>- 与传统纯文字输入相比，显著提升了信息密度和 LLM 对模式的捕获能力。 | 在 TimerBed 上的 7 大真实任务中，VL‑Time 将 ZST 性能提升约 **140 %**，并将 token 消耗降低 **99 %**，few‑shot ICL 也实现了同尺度的提升。 |
| **[10]** | *Optimizing Large Language Models through Quantization: A Comparative Analysis of PTQ and QAT Techniques* | 系统对比 **PTQ** 与 **QAT** 在 10 M–1 B 参数 LLM 上的量化效果，首次引入 **混合精度分配理论**（基于层敏感度与权重方差），提出比例因子 **γ** 以统一两种方法的性能上界。 | - 通过 **INT8** 与 **INT4** 两级量化，分别实现 **40 %** 与 **60 %** 的算力/功耗下降。<br>- 在边缘设备上实现 **2.4×**（INT8）和 **3×**（INT4）吞吐提升，功耗降低 60 %。 | 量化后模型在 GLUE、LAMBADA 等语言基准上保持 **≤ 6 %** 的性能损失；开源代码和量化配置均在 GitHub 上共享。 |
| **[11]** | *Concept Bottleneck Language Models For protein design* | 将 **概念瓶颈 (Concept Bottleneck)** 思想搬到 **蛋白质语言模型**，在隐藏层插入可解释概念向量，每个神经元对应特定的生物学概念（如二级结构、疏水性）。 | - **线性映射** 从概念空间到 token 预测，使得 **概念插值** 可以直接控制生成的蛋白序列属性。<br>- 通过 **概念干预** 能将目标属性提升 3 倍以上。 | 在 **Pfam** 预训练与 **TAPE** 下游任务上，CB‑pLM（24 M–3 B 参数）与传统 Masked Protein LM 在 perplexity 与结构预测准确率上持平；概念可视化实验显示模型决策过程可解释。 |

> **科普说明**：  
> - **TimerBed** 类似于“医学影像的 X‑光”，把时间序列“画出来”，让大语言模型“看图说话”。  
> - **量化** 是把模型的浮点数“压缩”成更少的比特，像把高清图片降到 8 位颜色，既省存储又快推理。  
> - **概念瓶颈** 则相当于在模型内部放了“黑板”，先写下概念（比如“亲水”）再写出序列，让人类可直接修改黑板内容。

---

### 2. 联邦/拆分学习与隐私保护  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验与评估 |
|------|------|----------|----------|------------|
| **[4]** | *Personalized Hierarchical Split Federated Learning in Wireless Networks* | 提出 **PHSFL**：在 **层次拆分** 结构中仅训练模型 **body**（特征提取）而 **classifier** 维持随机初始化，随后在每个客户端微调 classifier 实现 **个性化**。 | - 通过理论分析证明模型拆分对全局误差的影响；<br>- 采用 **两层聚合**（客户端 → 边缘服务器 → 云端）提高通信效率。 | 在合成的异构数据分布以及真实移动网络流量上，与传统 Split‑FL、FedAvg、FedAvg‑Per 等方法相比，PHSFL 的 **个人化精度** 提升 **≈ 12 %**，通信成本下降 **≈ 30 %**。 |
| **[22]** | *Federated Split Learning for Human Activity Recognition with Differential Privacy* | 将 **拆分学习** 与 **差分隐私 (DP)** 结合，用 **加速度计 + 陀螺仪** 双模态数据实现 **HAR**；对比 **传统 FL**，在 **隐私‑效能** 之间取得更好平衡。 | - 只在客户端保留前置特征抽取层，后端执行聚合；<br>- 在加入 **Gaussian DP** 噪声后，模型在 **UCI HAR** 数据集上仍保持 **≥ 85 %** 的准确率。 | 同等通信轮次下，FSL‑DP 的 **每轮通信时长** 比 FL 缩短 **≈ 40 %**，且在不同隐私预算 (ε) 下表现出 **平滑的准确率下降曲线**。 |
| **[25]** | *TinyML NLP Scheme for Semantic Wireless Sentiment Classification with Privacy Preservation* | 设计 **TinyML** 级别的 **语义拆分学习 (Semantic Split Learning, SL)**，面向低功耗无线终端的 **情感分类**，并在 **Rayleigh 衰落 + 加性噪声** 环境中评估隐私与能耗。 | - 将 **词嵌入 + 轻量 Transformer** 前置在终端，仅将高层特征发送至服务器；<br>- 引入 **DP‑Noise**，对比 FL 与中心化学习 (CL) 的 **重建误差**。 | SL 在 **SST‑2** 数据集上达 **≈ 88 %** 准确率，而 **重建误差** 是 FL 的 **4 倍**、CL 的 **≈ 18 倍**；功耗与二氧化碳排放分别降低 **≈ 60 %** 与 **≈ 70 %**。 |

> **科普说明**：  
> - **拆分学习** 类似于把“模型拆成两块”，前半在手机上跑，后半在云端跑，减轻手机的算力压力。  
> - **差分隐私** 是在发送的特征上加入不可逆噪声，确保即使服务器被攻击，也无法逆推出单个用户的原始数据。  

---

### 3. 图神经网络基础模型与图学习  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验与评估 |
|------|------|----------|----------|------------|
| **[8]** | *GFT: Graph Foundation Model with Transferable Tree Vocabulary* | 首个 **Graph Foundation Model**（GFM），定义 **可转移树词汇 (Tree Vocabulary)** —— 将 **消息传递产生的计算树** 视为“单词”。 | - 采用 **自监督预训练** (对计算树的序列化进行掩码预测)；<br>- 把 **树结构** 直接嵌入 Transformer 进行跨任务、跨域的迁移学习。 | 在 **Open Graph Benchmark** (OGB) 的节点分类、链接预测、图分类三大任务上，GFT 的 **平均提升** 达 **5‑7 %**，且负迁移现象显著降低。 |
| **[18]** | *Multistage non-deterministic classification using secondary concept graphs and graph convolutional networks* | 提出 **二级概念图 + GCN** 的 **多阶段非确定性分类** 框架，先用 GCN 抽取 **12 维高层特征**，再通过 **不完全模型** 进行中间推理，最后基于 **概念图** 给出确定标签。 | - 采用 **不确定性模型** (如贝叶斯 GCN) 在前两阶段抑制错误传播；<br>- **概念图** 以逻辑规则校正最终决策。 | 在 **Cora、Citeseer、PubMed** 三数据集上分别取得 **96 % / 93 % / 95 %** 的准确率，超越传统 GCN、GraphSAGE、GAT。 |
| **[28]** | *Learning From Graph-Structured Data: Addressing Design Issues and Exploring Practical Applications in Graph Representation Learning* | 综合综述后提出两大新模型：① **高阶池化 GNN**，捕获 **多节点交互**；② **分子图生成模型**，在 **GNN** 主干上学习 **不变/等变** 分子特征，同时生成 **原子位置**。 | - 高阶池化通过 **张量乘积** 实现 3‑body/4‑body 交互；<br>- 生成模型使用 **变分自回归** 与 **距离约束** 同时优化。 | 在 **ZINC**、**QM9**、**OGB‑G** 上，池化 GNN 在 **图分类** 提升 **≈ 4 %**，分子生成在 **有效性** 与 **多样性** 指标上分别超过 **76 % / 0.62**，优于现有 **GraphVAE**、**MolGAN**。 |

> **科普说明**：  
> - **计算树** 可以想象成“图神经网络一步一步算出来的思路图”，把它当作语言模型的单词，让模型学会“通用图推理”。  
> - **高阶池化** 类似于把多人对话压缩成一个整体摘要，捕获多方交互信息，而不仅是单个节点的特征。

---

### 4. Kolmogorov‑Arnold 网络（KAN）系列及其物理感知拓展  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验与评估 |
|------|------|----------|----------|------------|
| **[9]** | *A Survey on Kolmogorov‑Arnold Network* | 首篇系统综述 KAN，梳理 **spline‑parameterized 可学习激活函数**、其在 **时间序列
