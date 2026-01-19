# 2026-01-14 · cs.LG · Part 1/1

> 论文数：67 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2026‑01‑14 cs.LG 论文动态报告  
**数据来源**：当日 arXiv cs.LG 分类（共 67 篇）全部标题与摘要。  
**报告目标**：在保证信息真实性的前提下，提炼每篇工作的核心贡献、方法要点、实验场景与应用方向；对同一研究方向的多篇论文进行横向对比，归纳共性与亮点；再从热点、代表性工作、新颖方法、值得关注的趋势四个层面作系统化梳理，帮助非专业读者快速把握本日学术脉络。

---

## 一、热点方向概览

| 序号 | 方向 | 论文数量 | 代表性关键词 |
|------|------|----------|--------------|
| 1 | **在线学习 & 带宽/切换成本优化** | 2 | 动态 regret、切换成本、Bandit Clustering |
| 2 | **联邦学习（FL）与隐私** | 5 | Split Federated Learning、零阶/一阶混合、DP‑FedSOFIM、量子‑FL、单轮聚类 |
| 3 | **LLM 计算效率与压缩** | 9 | 零阶优化、Pruning（$D^2Prune$）、低秩适配（GeoRA）、量化（Quamba‑SE）、私有 GPU 推理 |
| 4 | **LLM 对齐、奖励学习与 RL 加速** | 7 | SRT、MMR‑GRPO、GIFT、R4、RIFT、Reward‑informed fine‑tuning、RLVR |
| 5 | **科学机器学习（算子学习、物理驱动）** | 9 | DiSOL、DeepONet、DeepLight、Hawkes Attention、HGATSolver、MOF‑LLM、GeoRA、TOCFlow |
| 6 | **可解释性、可靠性、脱敏 & 公平** | 9 | Predictive multiplicity、Counterfactual complexity、FairGU、KTCF、Shapley‑Reconstruction (PRISM)、BalDRO、CUD、Class Adaptive Conformal Training、Unlearning difficulty |
| 7 | **多视图 / 不完整数据聚类** | 2 | DIMVC‑HIA、Deep Incomplete Multi‑View Clustering |
| 8 | **表示几何、稳定性与结构分析** | 4 | Geometric stability (Shesha)、Transformer‑tropical view、Minimal looped Transformers、Eluder dimension 本地化 |
| 9 | **其他创新** | 9 | 记忆 RNN（MRU/BMRU）、CAD 生成（Euclid 步骤）、动手‑学习与 HER、量子‑FL（QFed）等 |

> **总体趋势**：  
> 1. **从“规模”向“效率/隐私/安全”转移**——大量工作聚焦在 **零阶/一阶混合、低秩适配、激活/权重感知剪枝、量化**，并通过 **DP、联邦框架、量子降维** 保证数据或模型的隐私可控。  
> 2. **LLM 对齐与奖励学习细化**——从传统的 “RLHF” 逐步细化为 **GIFT（温度‑SGLD 初始化）**、**R4（排序‑MSE）**、**MMR‑GRPO（奖励多样性加权）** 等更高效、更少人工标注的方案。  
> 3. **科学机器学习的“离散算子”思路**——面对几何或拓扑突变， **DiSOL**、**DeepONet‑Adsorption**、**DeepLight‑Sobolev** 等通过 **离散过程分解**、**Sobolev 训练** 将物理一致性直接编码进网络。  
> 4. **理论层面的新工具**——**局部化 eluder dimension**、**几何稳定性指标 Shesha**、**CUD（电路‑导向的未学习难度）** 为后续方法提供了可量化的评估基准。  
> 5. **数据‑中心化的提升**——**MathMixup**、**EvasionBench**、**Tabular Foundation Model fine‑tuning** 等把 **大规模标注/合成数据** 与 **Curriculum / 多任务调度** 结合，展现出数据质量提升在性能提升中的决定性作用。

下面按照上述热点方向逐篇展开。

---

## 二、详细论文梳理

### 1. 在线学习 & 带宽/切换成本优化  

| 编号 | 核心贡献 | 方法要点 | 场景/实验 |
|------|----------|----------|-----------|
| **[1] SCaLE** | 第一次在 **带噪声 bandit 反馈** 下，针对 **高维动态二次 hitting cost** 与 **ℓ₂‑norm switching cost** 提供 **distribution‑agnostic 子线性动态 regret**。 | - **Spectral regret 分析**：将 regret 划分为 **eigenvalue‑error** 与 **eigenbasis‑perturbation** 两部分。<br>- 采用 **no‑knowledge hitting cost** 的自适应估计。 | 与多种在线学习基线对比，数值实验验证 **统计一致性** 与 **更低累计 regret**。 |
| **[15] Efficient Clustering in Stochastic Bandits** | 在 **固定置信度** 的 **Bandit Clustering** 设定下，打破仅针对高斯臂的假设，扩展到 **向量参数化分布**（满足轻度正则性）。 | - **EBC**：每步只进行 **一次梯度步** 逼近原始最优采样规则，避免每轮求解全局优化问题。<br>- **EBC‑H**：进一步简化为利用 **停止规则中已计算量** 进行采样。 | 通过 **synthetic** 与 **real‑world** 数据集展示 **计算时间显著下降**（每采样 O(1)）且 **渐近最优**。 |

**共性**：均聚焦于 **降低在线学习的计算/通信开销**，并在 **Regret** 或 **样本复杂度** 上提供 **理论保证**。  

**差异**：SCaLE 关注 **连续决策的切换成本**（实际系统如机器人、网络路由），而 EBC 系列聚焦 **离散臂的聚类抽样**，后者更偏向 **实验设计 / 多臂识别** 场景。

---

### 2. 联邦学习（FL）与隐私  

| 编号 | 工作名称 | 关键技术 | 贡献亮点 |
|------|----------|----------|----------|
| **[4] HERON‑SFL** | **Hybrid Zeroth‑ and First‑Order Split Federated Learning** | 客户端使用 **零阶 (ZO) 优化**，服务器保留 **一阶 (FO) 梯度**；借助 **auxiliary network** 进行 **前向‑only** 梯度近似。 | - 消除 **激活缓存**，内存降低 **64%**；<br>- 计算量下降 **33%/step**；<br>- 通过 **低秩假设** 证明收敛速率 **与模型维度无关**。 |
| **[17] DP‑FedSOFIM** | **Differentially Private Federated Stochastic Optimization using Regularized Fisher Information Matrix** | 在服务端维护 **正则化 Fisher 信息矩阵** 的 **rank‑1** 更新（Sherman‑Morrison），仅使用 **privatized 梯度聚合**。 | - **不增加额外隐私成本**；<br>- 客户端只需 **O(d)** 存储；<br>- 在 CIFAR‑10、PathMNIST 上显著 **加速收敛**，在严苛隐私预算下仍保持 **更高精度**。 |
| **[29] DC‑CFL** | **Single‑Round Clustered Federated Learning via Data Collaboration Analysis** | 只用 **DC 分析**（标签分布 TV 距离）一次通信完成 **客户端聚类** 与 **cluster‑wise 训练**。 | - 与多轮 CFL 基线 **相当精度**，但 **只需一次通信**；<br>- 适用于 **强非 IID** 环境。 |
| **[53] QFed** | **Parameter‑Compact Quantum‑Classical Federated Learning** | 将 **量子线路** 用作 **特征映射**，在 FL 中实现 **参数指数级压缩**（polylog‑factor）。 | - 在 FashionMNIST 上 **参数量降低 77.6%**，保持相似 **准确率**；展示 **量子‑FL** 的可行性。 |
| **[43] Private LLM Inference on Consumer Blackwell GPUs** | **实用部署指南** | 使用 **消费级 RTX 5060‑Ti / 5070‑Ti / 5090**，量化（BF16, W4A16, NVFP4, MXFP4）评估 **Qwen3‑8B、Gemma3‑12B、Gemma3‑27B、GPT‑OSS‑20B**。 | - **NVFP4** 提供 **1.6×** 吞吐提升、**41% 能耗**下降；<br>- 详细 **成本模型** 表明消费 GPU 在 **中小企业** 场景可 **成本破局**。 |

**共性**：所有工作都在 **降低通信/计算成本** 与 **强化隐私**（DP、量子压缩）之间寻找 **理论‑实践平衡**。  

**创新点对比**：  
- **HERON‑SFL** 通过 **零阶本地更新** 把 **显存需求** 降至原来的 **1/3**；  
- **DP‑FedSOFIM** 通过 **Fisher 信息** 捕获二阶信息，使 **DP‑FL** 在 **噪声** 环境下仍快速收敛；  
- **DC‑CFL** 通过 **一次性数据协作分析** 将 **聚类与学习** 合并，极大降低 **通信轮数**；  
- **QFed** 通过 **量子特征映射** 把 **模型参数** 压缩到 **数十倍**，开启 **量子‑FL** 的新方向。  

---

### 3. LLM 计算效率、压缩与推理加速  

| 编号 | 方法 | 关键技术点 | 实验表现 |
|------|------|-----------|----------|
| **[20] $D^2Prune$** | Dual Taylor Expansion + Attention Distribution Awareness | - **双 Taylor 展开** 同时估计 **weight** 与 **activation** 误差。<br>- **Attention‑aware KL** 保持 **长尾注意力分布**。 | 在 **OPT‑125M、LLaMA2/3、Qwen3** 上比 SOTA 剪枝方法 **显著提升**，在 **ViT（DeiT）** 亦有 **↑2%** 准确率。 |
| **[34] Quamba‑SE** | Soft‑edge Quantizer for SSM activations | - 三段 **自适应尺度**（小值‑高精度、普通‑标准、异常‑低精度）<br>- 保留 **outlier 信息**，避免硬剪裁。 | 在 **Mamba‑130M** 上 **+2.68%** 单任务得分，整体 **avg +0.83%**。 |
| **[41] Parallelizable Memory Recurrent Units (MRU/BMRU)** | 结合 **多稳态** 与 **并行 scan** | - **Bistable** 记忆单元提供 **持久记忆**，去除非线性递归耦合；<br>- 与 **State‑Space Models** 混合形成 **混合网络**。 | 在 **长程依赖任务** 上表现优于纯 SSM，且 **并行度** 与 **计算成本** 相比传统 RNN 大幅提升。 |
| **[42] Class Adaptive Conformal Training (CaCT)** | 将 **Conformal Prediction** 视为 **augmented Lagrangian** 优化 | - **类条件自适应** 预测集合大小，无需先验分布假设。 | 在 **图像/文本** 长尾数据集上 **显著缩小** 预测集合，保持 **95%** 覆盖率。 |
| **[43] Private LLM Inference on Consumer Blackwell GPUs** | 完整 **成本‑性能‑隐私** 基准 | 详列 **量化方案、上下文长度、工作负载**（RAG、multi‑LoRA、API） | **RTX 5090** 端到端吞吐 **3.5‑4.6×** 于低端 GPU，**成本 0.001‑0.04 $ /M token**。 |
| **[57] Muon‑Optimized Distillation & Quantization** | GPTQ + LoRA + **Muon 优化器** + **数据蒸馏** | - 采用 **KL‑KD** + **贝叶斯超参数搜索**；<br>- 量化后 **2×** 内存压缩，**保持或提升** 任务性能。 | 在 **7B‑12B** LLM 基准上超过仅 GPTQ 的 **5‑12%** 精度提升。 |
| **[61] Chain‑of‑Memory (CoM)** | 轻量化记忆构建 + 动态演化检索 | -
