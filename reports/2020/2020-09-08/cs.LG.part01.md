# 2020-09-08 · cs.LG · Part 1/1

> 论文数：31 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2020‑09‑08 **cs.LG** 研究动态报告  
（共 31 篇论文，全文标题+摘要已提供，以下报告严格依据原文信息撰写，不作任何虚构推断）

---

## 一、热点概览  

| 方向 | 代表性关键词 | 主要趋势 |
|------|--------------|----------|
| **图神经网络（GNN）与图结构学习** | adversarial attack, hierarchical message‑passing, unified label‑propagation, scheduler‑GNN, interpretable node embeddings | ① **规模化**：从全图攻击转向子图或层次结构（SGA、HC‑GNN）以降低时空复杂度；② **功能融合**：将特征传播与标签传播统一（UniMP）或与 RL 调度相结合（GraSP‑RL）；③ **可解释性**：符号节点表示（SNoRe）以及注意力‑驱动解释（RETAIN 在图上的潜在延伸）。 |
| **联邦学习 / 隐私保护** | contribution measurement, low‑rank training, homomorphic encryption, CKKS | 趋向 **实时贡献评估**（FedCM）和 **边缘低写入训练**（Low‑Rank Training），以及在同态加密下保持 **高精度推理**（CNN‑Approx‑Act）。 |
| **自动化超参数 / 贝叶斯优化** | sequential uniform design, functional Bayesian optimisation, sequential subspace search | 从传统基于代理模型的 BO（如 GP‑EI）转向 **序列均匀设计**（SeqUD）以及 **实验者直觉驱动的子空间搜索**（Sequential Subspace Search），兼顾 **并行批处理** 与 **全局收敛可证明性**。 |
| **持续学习与不平衡数据** | partitioning reservoir sampling, multi‑label long‑tail, replay | 提出 **数据流式不平衡持续学习**（PRS）并提供 **专门的长期尾部标签基准**（COCOseq、NUS‑WIDEseq），解决 **灾难性遗忘 + 长尾分布** 双重难题。 |
| **高效矩阵运算 / 稀疏学习** | sparse co‑occurring directions, limited‑space approximate multiplication | 通过 **稀疏 SVD** 降低 COD 的时间复杂度，仍保持 **O((m_x+m_y)ℓ)** 的空间上界。 |
| **深度学习的损失函数与分布匹配** | weighted empirical stretching (WES) | 以 **分布重叠面积** 为核心指标，提供对 **任意标签分布**（单峰、双峰、偏斜）均有效的损失函数，表现出对 **极端尾部误差** 的鲁棒性。 |
| **可解释性与医疗 AI** | RETAIN, attention, glucose forecasting | 将 **双层注意力** 机制用于血糖预测，兼顾 **临床解释** 与 **预测精度**，并在两套真实糖尿病数据集上接近 LSTM/FCN 的性能。 |
| **神经 PDE 求解 / 物理感知网络** | PINNs, GatedPINN, domain decomposition | 引入 **网格自由、域分解的 PINN**，在大规模 GPU 集群上实现 **可扩展训练**，并与传统谱求解器进行精度对标。 |
| **理论学习算法** | Black‑Box approachability, integer‑valued NN via MIP, regret with global costs | 将 **FTRL** 融入 **Blackwell‑approachability** 并推广到 **ℓ\_p** 全局代价；提出 **MIP‑驱动的整数神经网络训练**（包括结构优化与批量学习），提升在 **数据稀缺/低内存** 环境下的可行性。 |
| **应用层面** | relation extraction from EHR, trauma outcome prediction, fraud detection, podcast recommendation, concept drift in process mining | 多模态信息融合（Hi‑RES）、基于 **贝叶斯 IRL** 的动物群体运动推断、**同态加密** 下的 CNN 推断、以及 **概念漂移** 标准化框架（CONDA‑PM）等。 |

> **总体趋势**：2020 年 9 月的 cs.LG 论文集中体现了 **“规模化 + 隐私 + 可解释」** 三大驱动力。研究者们通过 **子图/层次结构、稀疏数值技巧、MIP/同态加密** 等手段，显著降低了对算力与存储的需求；同时，**解释性模型（RETAIN、SNoRe）** 与 **公平/贡献评估（FedCM）** 再次受到关注，显示出机器学习在实际业务与医疗场景中的落地需求日趋成熟。

---

## 二、核心方向深度解读  

### 1. 图神经网络与图结构学习  

| 论文编号 | 核心贡献 | 方法亮点 | 实验/数据 |
|----------|----------|----------|-----------|
| **[1] Adversarial Attack on Large Scale Graph** | 提出 **Simplified Gradient‑based Attack (SGA)**，只在 **子图** 上完成攻击，显著降低时间/内存。 | 多阶段攻击框架 + **Degree Assortativity Change (DAC)** 评估指标。 | 四个真实图网络（Cora、Citeseer 等），攻击多种 GNN（GCN、GraphSAGE），保持与最先进攻击相近的成功率。 |
| **[3] Masked Label Prediction: Unified Message Passing Model** | **UniMP** 把 **特征传播** 与 **标签传播** 同时纳入训练/推理，使用 **Graph Transformer** 结合 **masked label prediction** 防止过拟合。 | 通过随机遮蔽一部分标签并预测，实现自监督的标签学习。 | 在 **Open Graph Benchmark (OGB)** 上创下新纪录。 |
| **[15] Hierarchical Message‑Passing Graph Neural Networks** | **HC‑GNN** 通过 **层次社区检测** 将原图重构为 **多层超图**，实现长距信息的快捷传递且不增大计算复杂度。 | **Intra‑/inter‑level** 传播机制；兼容多种基准 GNN 编码器。 | 9 个数据集（包括 transductive、inductive、few‑shot），在 **节点分类 / link prediction / community detection** 上均优于 SOTA。 |
| **[21] Graph neural networks‑based Scheduler for Production planning problems using Reinforcement Learning** | **GraSP‑RL** 将作业调度 (**JSSP**) 表示为图，利用 GNN 抽取特征后交给 RL 选取下一个作业，实现 **去中心化** 学习。 | 将调度问题视作 **分布式优化**，并在 **注塑生产** 环境（30 job / 4 machines）验证。 | 超越 FIFO、Tabu Search、GA；对 **开放车间** 与 **反应式 JSSP** 仍具竞争力。 |
| **[28] SNoRe: Scalable Unsupervised Learning of Symbolic Node Representations** | 通过 **邻域哈希** 生成 **可解释的符号特征**，并结合 **SHAP** 生成单样本解释图（nomogram）。 | 与 **Variational Graph AutoEncoder、node2vec、LINE** 对比保持竞争性能；实现 **大规模** 向量化。 | 11 个真实网络数据集实验验证。 |
| **[30] CONDA‑PM – Concept Drift Analysis in Process Mining** | **系统性文献综述 + CONDA‑PM 框架**，提供概念漂移分析的 **阶段、需求、粒度** 模型。 | 对现有漂移检测方法的成熟度进行评估，指出研究空白。 | 通过 SLR 形成 **概念漂移分析标准**。 |

**共性概括**  
- **规模化**：SGA、HC‑GNN、SNoRe 均采用 **子图/层次** 或 **哈希** 技术，显著削减时间/空间开销，解决传统 GNN 在 **大图** 上的瓶颈。  
- **功能融合**：UniMP 把 **特征+标签** 的信息流统一到同一 Transformer，体现了 **信息互补** 的趋势。  
- **可解释/公平**：SNoRe 与 **SHAP** 直接对结论可解释；GraSP‑RL 通过图结构提升 **业务可解释性**（调度规则），为工业部署提供依据。  

**创新点对比**  
- **攻击 vs 防御**：SGA 关注 **对抗鲁棒性**，而 HC‑GNN 与 UniMP 更关注 **信息表达**。  
- **任务场景**：GraSP‑RL 将 GNN 与 **强化学习** 跨界结合，拓宽了 GNN 在 **调度/运筹** 的应用。  
- **解释手段**：SNoRe 用 **符号特征**（人类可读），而 UniMP 则通过 **mask‑label** 进行自监督，两者在 **可解释性来源** 上互补。

### 2. 联邦学习、隐私保护与边缘训练  

| 论文编号 | 核心贡献 | 方法亮点 | 实验 |
|----------|----------|----------|------|
| **[4] FedCM: A Real‑time Contribution Measurement Method for Participants in Federated Learning** | **FedCM** 提出 **实时、基于注意力的贡献率** 计算，兼顾当前轮次与历史信息。 | **实时更新** 使其可用于 **算力/通信资源调度**；对 **数据量 & 数据质量** 敏感。 | 与 SOTA 方法对比，表现更敏感；已在 **COVID‑19 医疗影像** 任务中部署。 |
| **[24] Low‑Rank Training of Deep Neural Networks for Emerging Memory Technology** | **低秩训练** 方案降低 **写入次数** 与 **辅助内存需求**，适配 **非易失性存储**（如 PCM、ReRAM）。 | 通过 **低秩分解** 替代全参数梯度更新，保持 **准确率** 并显著减少 **写操作**。 | 在卷积网络多任务适配实验中优于标准 SGD。 |
| **[16] Highly Accurate CNN Inference Using Approximate Activation Functions over Homomorphic Encryption** | 在 **CKKS 同态加密** 下，用 **四次多项式** 近似 **Swish** 激活并配合 **BatchNorm**，提升加密环境下的分类精度。 | 将 **非线性激活** 逼近到 **低阶多项式**，兼顾 **计算效率** 与 **精度**（MNIST +0.04%，CIFAR‑10 +4.11%）。 | 实验基于 **Microsoft SEAL** 实现。 |

**趋势解读**  
- **实时公平分配**：FedCM 把 **贡献度** 计算纳入每轮训练，直接服务于 **动态资源调度**，是联邦学习向 **运营化** 迈进的关键一步。  
- **边缘算力限制**：Low‑Rank Training 通过 **低写** 设计，解决了 **新型非易失性存储** 的寿命瓶颈，为 **边缘自适应学习** 提供可能。  
- **加密推理**：近似激活 + 同态加密在保持 **高精度** 的同时，实现了 **端到端隐私计算**，预示着 **MLaaS** 场景的安全化趋势。

### 3. 超参数优化、贝叶斯优化与实验者直觉引导  

| 论文编号 | 贡献 | 关键技术 | 评测 |
|----------|------|----------|------|
| **[8] Hyperparameter Optimization via Sequential Uniform Designs** | **SeqUD** 将 HPO 视为 **计算实验**，利用 **均匀设计** 逐批生成探索点，无需代理模型或 acquisition 优化。 | **实时增量均匀点** 生成算法；支持 **并行批处理**。 | 在若干基准 HPO 任务上超越 **SMAC、TPE、BOHB**。 |
| **[7] Sequential Subspace Search for Functional Bayesian Optimization Incorporating Experimenter Intuition** | 引入 **实验者先验（长度尺度、平滑度、周期性）** 到 **GP** 协方差，生成 **随机子空间** 并在子空间内做 BO。 | **有效维度** 分析 → 子线性 **regret bound**；三类实验验证（盲函数匹配、铝合金强化函数、深度学习学习率调度）。 | 在真实函数优化中显著提升收敛速度。 |
| **[20] Refined approachability algorithms and application to regret minimization with global costs** | 通过 **Follow‑the‑Regularized‑Leader (FTRL)** 实现 **Blackwell‑approachability** 的 **广义距离** 最小化。 | 支持 **ℓ\_p** 全局代价的 **显式依赖** 分析；提供 **Regret** 上界。 | 在在线学习实验中验证对 **global‑cost regret** 的优势。 |

**共性**  
- **无需昂贵代理模型**：SeqUD 直接利用 **均匀设计**，削减了对 **GP 建模** 的依赖，适合 **高维、离散** 超参数空间。  
- **先验直觉嵌入**：在功能 BO 中，通过 **实验者的协方差设定** 将人类经验形式化，为 **科学实验**（材料、深度学习调度）提供更快的搜索路径。  
- **理论保障**：Approachability 研究提供 **regret** 与 **距离度量** 的统一框架，为 **在线学习** 与 **多目标优化** 打下新基石。

### 4. 持续学习、长尾分布与数据不平衡  

| 论文编号 | 贡献 | 方法细节 | 实验数据 |
|----------|------|----------|-----------|
| **[11] Imbalanced Continual Learning with Partitioning Reservoir Sampling** | 首次系统化 **多标签长期流** 的 **长尾** 挑战，提出 **PRS** 采样策略保持 **head/tail** 兼顾。 | **Partitioning Reservoir** 根据标签频率分层抽样，实现 **均衡 replay**。 | 新建 **COCOseq、NUS‑WIDEseq** 两大基准，展示对少数类的遗忘显著降低。 |
| **[19] Optimal training of integer‑valued neural networks with mixed integer programming** | 用 **MIP** 训练 **整数值 NN（INN）**，并提出 **结构自动化**（神经元数）与 **批量训练** 两大改进。 | 两种新 MIP 模型：① **可变神经元数** 的结构搜索；② **批量** 方式提升可处理样本规模。 | 两个 **小数据集**（数据稀缺）下，准确率、训练时长及所需数据量均优于此前 MIP 方法。 |

**趋势**  
- **长尾 & 多标签**：PRS 明确指出 **多标签流** 中的 **尾部概念遗忘**，并提供 **benchmark**，推动后续研究从 **单标签** 向 **真实业务数据** 迁移。  
- **离散/整数网络**：MIP 训练打开了 **低位宽、低功耗硬件**（如 FPGA、嵌入式）上 **整数网络** 的可行性，为 **边缘 AI** 提供了新思路。

### 5. 多模态生成模型与正则化流  

| 论文编号 | 贡献 | 方法核心 | 结果 |
|----------|------|----------|------|
| **[12]
