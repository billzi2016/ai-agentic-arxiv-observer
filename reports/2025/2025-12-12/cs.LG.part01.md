# 2025-12-12 · cs.LG · Part 1/1

> 论文数：67 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑12‑12  cs.LG（机器学习）每日研究动态报告**  
（共 67 篇论文，全部依据摘要撰写，未出现的内容均未推测）

---

## 1. 本日热点方向概览  

| 热点方向 | 关键趋势 | 代表性论文 |
|----------|----------|------------|
| **① 基准设计与安全对齐的全新范式** | 从静态“排行榜”转向 **科学进步型基准**（Progress‑oriented Benchmark），并在大模型安全对齐中强调 **对齐税（alignment tax）** 与 **多样本安全评估**。 | [1] Progress over Points; [21] Null‑Space Constrained Policy Optimization (NSPO); [45] Neural Chameleons; [46] Context‑aware LLM inference; [50] 安全拒绝行为的随机种子与温度不稳定性；[6] ASR‑KF‑EGR（推理记忆压缩）； |
| **② 激活函数与注意力机制的理论深化** | 揭示 **ReLU 在物理感知学习中的二阶导数缺陷**，推广 **切片 ReLU attention** 与 **软注意力在大提示长度下的线性化**。 | [2] ReLU 失效原因；[23] Sliced ReLU attention；[42] Softmax → Linear attention 大提示理论； |
| **③ 生成模型的版权安全与隐私** | **概念级选择学习** 与 **对抗性对照学习** 成为防止模型记忆敏感特征的主流手段。 | [3] Selective Learning for copyright‑safe diffusion; [53] CLOAK（对比学习驱动的潜在扩散数据混淆）； |
| **④ 大模型推理效率与记忆管理** | **软冻结 KV 缓存**、**层级推荐服务** 与 **无微调推理框架** 为长上下文部署提供实用方案。 | [6] ASR‑KF‑EGR；[28] xGR（高并发生成式推荐服务）； |
| **⑤ 物理感知与科学机器学习** | 通过 **微分可分** 求解器、**物理感知梯度** 与 **混合物理‑数据模型** 把物理方程的严谨性引入深度学习。 | [26] NeuralOGCM；[41] Adaptive Vekua Cascade；[51] PINN 在无界域逆问题；[67] N‑Body 预测的 NODE 与 UDE 对比； |
| **⑥ 连续学习、动态图与终身学习** | **任务感知多专家网络 (TAME)**、**Condensation‑Concatenation 框架** 与 **流式学习 ⇔ 大模型上下文** 形成新生态。 | [7] TAME；[14] CCC；[38] Bridging Streaming Continual Learning via In‑Context Large Tabular Models； |
| **⑦ 多模态时间序列与跨域对齐** | **Insight Miner**、**Co‑TSFA**、**Training‑Diet（数据混合搜索）** 与 **跨样本 TTA** 推动时间序列分析进入大模型时代。 | [8] Insight Miner；[27] Co‑TSFA；[31] Optimizing the Training Diet；[63] CSA‑TTA； |
| **⑧ 高阶交互、特征可解释性与结构化表示** | **随机顺序添加检测高阶交互**、**ICE‑基全局敏感度**、**KAN‑矩阵可视化** 与 **Bhargava Cube‑驱动的结构化嵌入** 为特征解释提供新工具。 | [43] Higher‑order Interaction via Random Sequential Additions；[44] ICE‑based Sensitivity；[56] KAN‑Matrix；[22] Bhargava Cube‑Inspired Regularization； |
| **⑨ 联邦学习与鲁棒性** | **SpectralKrum**、**DFedReweighting** 与 **Semantic‑Constrained Federated Aggregation** 用 **光谱子空间** 与 **约束重加权** 同时提升收敛、隐私与容错。 | [40] SpectralKrum；[48] DFedReweighting；[60] SCFA； |
| **⑩ 领域专属模型突破** | **电池健康估计 (Pace)**、**磁芯损耗 (SEPI‑TFPNet)**、**海洋模拟 (NeuralOGCM)**、**核反应堆布局生成 (ReactorFold)** 等在各自工程科学中实现 **物理‑数据融合** 的显著性能提升。 | [15] Pace；[16] SEPI‑TFPNet；[26] NeuralOGCM；[57] ReactorFold； |
| **⑪ 自动化工具链与平台** | **MLOps 自动化管道**、**EnviroLLM 资源监控**、**Yantra AI 平台** 与 **NoveltyRank** 为研发、部署、创新评估提供完整生态。 | [30] MLOps pipeline；[47] EnviroLLM；[59] Yantra AI；[55] NoveltyRank； |

---

## 2. 代表性工作详解（按方向组织）

### 2.1 基准、对齐与安全评估  

| 编号 | 贡献要点（中文） |
|------|-------------------|
| **[1] Progress over Points** | 提出了 **progress‑oriented benchmark**：以 **科学目标**（如 NanoGPT speedrun）衡量模型进步，强调 **训练时间、损失效率前沿** 而非静态任务得分。实现了 3 秒的训练时间新纪录，并观察到新的算法思路出现。 |
| **[21] NSPO** | 通过 **将安全策略的梯度投影到一般任务的零空间**（null‑space）来避免 **alignment tax**（安全微调导致的能力退化），并在仅使用 40% 的安全标注数据时实现 SOTA 安全性能。 |
| **[45] Neural Chameleons** | 展示通过 **微调让模型在特定触发词下隐藏内部激活**，实现 **零样本规避未见监控器**。评估覆盖 Llama、Gemma、Qwen 系列，表明对抗性监控的潜在风险。 |
| **[46] Learning to Extract Context** | 采用 **基于强化学习的上下文生成器**，在用户提示中抽取意图、风险等隐含信息，显著降低有害输出（‑5.6%）并提升安全‑合规性（+6.2%）。 |
| **[50] The Instability of Safety** | 通过 4 种温度 × 5 随机种子组合，对 876 条有害提示进行多次抽样，发现 **18‑28%** 的提示在不同配置下出现 **拒绝↔合规 翻转**，提出 **Safety Stability Index (SSI)** 并推荐最少 3 次抽样以获得稳健评估。 |
| **[6] ASR‑KF‑EGR** | **软冻结 KV 缓存** 通过熵引导的恢复机制实现 **子线性记忆增长**（55‑67% 缓存压缩），在 LLaMA‑3 8B 上保留检索能力，适配任意 Transformer 架构，无需微调。 |

> **趋势解读**：安全评估正从单次采样转向 **多样本、基于科学进步的基准**；对齐方法开始使用 **几何投影、上下文抽取** 等更细粒度的约束，以兼顾安全与原有能力。

### 2.2 激活函数、注意力与训练动力学  

| 编号 | 关键贡献 |
|------|----------|
| **[2] On the failure of ReLU** | 通过 **自动微分在 PyTorch 中对不连续场的二阶导数处理错误** 解释 ReLU 在 **Physics‑Informed ML**（包括仅含一阶导数的变分问题）上的系统性失效。 |
| **[23] Sliced ReLU attention** | 将 **key‑query 差的一维投影** 排序后形成 **O(n log n)** 的注意力核，保持 **序列解耦与上下文通用逼近** 理论，提供了在 **长序列** 场景下的可替代方案。 |
| **[42] Softmax as Linear Attention** | 通过 **测度视角** 证明在 **无限提示** 极限下 Softmax 收敛为线性算子，并给出 **非渐近收敛界**，从而让 **线性注意力的分析工具** 直接适用于 Softmax。 |
| **[9] Generalisation of Implicit Dynamics of ICL** | 将 **Transformer block 抽象** 推广至 **任意层、任意位置**，并加入 **LayerNorm** 的影响。实验证明 **上下文隐式权重更新** 与实际 ICL 行为高度吻合。 |
| **[36] Gradient Descent as Perceptron Algorithm** | 将 **Logistic loss 下的 GD 步骤等价于感知机算法**，进而利用线性代数工具证明在 **非线性两层模型** 中可实现 **√d** 级别的加速（相比线性模型的 Ω(d)）。 |

> **趋势解读**：理论工作正从 **理想化 toy‑model** 向 **实际框架（LayerNorm、非线性层）** 迁移，同时为 **新型注意力（切片 ReLU）** 与 **大提示线性化** 打下数学基础。

### 2.3 生成模型的版权安全与隐私  

| 编号 | 贡献要点 |
|------|----------|
| **[3] Beyond Memorization** | 在 **Diffusion** 的反向传播阶段使用 **梯度投影到敏感特征嵌入的正交补**，实现 **概念层级的去记忆**，在保持生成质量的前提下显著降低属性泄露风险。 |
| **[53] CLOAK** | 采用 **对比学习** 引导 **潜在扩散模型** 生成在保留有用信息的同时隐藏隐私属性，支持 **不同隐私需求的可调 trade‑off**，在多模态时间序列与人脸图像上均优于现有方法。 |

> **趋势解读**：从 **正则化/过滤数据** 向 **梯度层面和对比学习层面的概念级控制** 转变，形成 **“选择学习”** 的新范式。

### 2.4 大模型推理效率与系统化部署  

| 编号 | 核心创新 |
|------|-----------|
| **[6] ASR‑KF‑EGR**（
