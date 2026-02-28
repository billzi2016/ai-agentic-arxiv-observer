# 2026-02-24 · cs.LG · Part 1/1

> 论文数：99 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑02‑24 cs.LG 每日研究动态报告**  
（共 99 篇论文，全文基于摘要，未做任何捏造或推断，专有名词、模型、数据集、方法均保留原英文写法）

---

## 1. 概览

本日 cs.LG 版块呈现了 **六大热点方向**：

| 序号 | 热点方向 | 代表性子主题 | 关联论文（题目编号） |
|------|----------|--------------|----------------------|
| 1 | **Transformer / Attention 体系的创新** | 非参数教学、剪枝、头级并行、长序列、注意力变体 | 4、6、28、57、73、98 |
| 2 | **大语言模型（LLM）对齐、安全、评估** | 在线对齐、后训练 Curriculum、评估 Gap、Pass@k 与 Pass@1、梯度投影、鲁棒奖励、去毒化 | 3、12、20、55、60、62、72、79、89 |
| 3 | **隐私/联邦学习与跨域协作** | LoRA‑Sparse‑Orthogonal、梯度‑Guided聚合、梯度 Boosting、半监督、面向能源/自行车共享的 FL、无线感知协同 | 9、23、30、47、76、97 |
| 4 | **安全/稳健强化学习及其在 LLM/机器人中的落地** | 安全 RL、Regret‑Guided Search、局部动力学自适应、反思式测试时规划、线性注意力视角、置信度惩罚 | 27、34、46、52、58、59、79、80 |
| 5 | **生成模型、流、扩散、逆问题** | Drifting Model、Variational Invertible Nets (VINA)、Diffusion 证据估计、Ψ‑Samplers、约束安全采样 | 5、8、13、54、65、77、82、88 |
| 6 | **科学机器学习与跨学科应用** | 稀疏 EHR 去噪、蛋白质语言模型、稀疏贝叶斯函数学习、海底地震逆问题、时序临床反事实、3D 分子/材料基础模型、混合情感识别等 | 1、2、22、26、53、86、11、21、24、64、71、95等 |

下面依次展开每个热点方向，先**概括共性**，随后**逐篇阐述核心贡献、方法特点、实验场景与结果**，并指出该方向中出现的**新颖趋势**。

---

## 2. Transformer 与 Attention 的新进展

### 2.1 共性与趋势

1. **提升学习效率**：通过 **非参数教学**（AtteNT）或 **剪枝‑补偿**（Elimination‑compensation pruning）等方法在保持或提升精度的前提下降低训练/推理成本。  
2. **长序列与记忆机制**：**Headwise Chunking**（Untied Ulysses）和 **Interleaved Head Attention (IHA)** 把注意力头之间的交互放大，以克服传统 **多头注意力（MHA）** 的线性扩展瓶颈；**Frayed RoPE**（RoPE‑ID）提供几何视角解释并改进长输入的位置信息。  
3. **硬件友好实现**：**Mamba** 作为高效的混合 RNN‑Transformer 结构被用于 **ECO** 框架，实现了 **GPU/TPU 内存占用** 与 **吞吐量** 的双重优化。  
4. **教学视角**：**Nonparametric Teaching of Attention Learners** 把注意力网络的学习过程映射为函数空间的教学，提出 **Attention Neural Teaching (AtteNT)**，理论上将注意力学习等价于 **importance‑adaptive non‑parametric learning**。  
5. **剪枝新思路**：**Elimination‑compensation pruning** 通过对被删权重相邻的 bias 进行 **最优微扰** 来“补偿”剪枝损失，提出了 **自动微分可计算的扰动公式**，并在多个基准上显著超越传统剪枝。

### 2.2 逐篇说明

| 编号 | 论文标题 | 关键技术 | 任务/实验 | 主要结果 |
|------|----------|----------|------------|----------|
| **4** | *Nonparametric Teaching of Attention Learners* | AtteNT 教学框架 + 功能梯度视角 | LLM 与 ViT 训练（Fine‑tune / 从零） | 训练时间分别缩短 **13.01 %**（LLM）和 **20.58 %**（ViT），准确率不降反升 |
| **6** | *Elimination‑compensation pruning for fully‑connected neural networks* | 权重剪枝 + 相邻 Bias 补偿（自动微分） | 多种网络结构与任务（图像分类、语言建模等） | 在所有对比剪枝方法中实现 **更好压缩‑精度平衡**，理论上证明了补偿的有效性 |
| **28** | *Rethinking Efficiency in Neural Combinatorial Optimization: Batched Preference Optimization with Mamba* | ECO 框架 + Mamba 编码‑解码器 | TSP / CVRP | 在保持或提升最优解质量的同时，显著降低 **显存峰值** 与 **计算时间**（相较于传统 NCO） |
| **57** | *Untied Ulysses: Memory‑Efficient Context Parallelism via Headwise Chunking* | Head‑level细粒度切分 + 激活保存策略 | 训练 Llama‑3‑8B，最大上下文 **5M** token | 激活内存降低 **87.5 %**，训练吞吐保持领先，并在 8×H100 上实现 25 % 以上加速 |
| **73** | *Interleaved Head Attention* | 每头生成 **P** 个 pseudo‑head，线性组合原查询/键/值 | 合成多项式任务、RULER 检索、OpenThoughts 推理 | 在多头结构上提升 **10‑20 %** 检索准确率；在 GSM8K、MATH‑500 上分别提升 **5.8 %** 与 **2.8 %** |
| **98** | *Frayed RoPE and Long Inputs: A Geometric Perspective* | RoPE‑ID（仅对高频通道使用 RoPE） | 长文本基准 LongBench、RULER | 直接消除 **RoPE** 对长输入的性能崩溃，延长可接受序列长度至数万 token |
| **71** | *Archetypal Graph Generative Models* | GraphHull（全局‑局部凸壳）+ DPP 先验 | 链接预测、社区检测 | 在解释性与预测性能上同步提升，提供 **可视化的原型‑社区对应** |
| **64** | *Shared Nature, Unique Nurture: PRISM for Pluralistic Reasoning via In‑context Structure Modeling* | Epistemic Graph（运行时结构）| 创造性/稀有疾病诊断 | 在 3 项创造力基准上取得 **SOTA** 新颖度，真实罕见疾病诊断准确率显著提升 |
| **70** | *HiPPO Zoo* | 多种显式记忆机制（自适应、关联记忆）| 长序列合成、时间序列 | 用显式多项式记忆解释了 **Mamba** 等现代 SSM 的记忆行为，可在流式设置下 **实时更新** |
| **84** | *MINAR: Mechanistic Interpretability for Neural Algorithmic Reasoning* | 归因‑补丁 + 电路发现 | GNN 执行 Bellman‑Ford 等经典算法 | 自动抽取 **神经电路**，解释不同任务间的电路共享情况 |

> **趋势点评**：  
> - **教学视角**（AtteNT）和 **剪枝‑补偿** 把 **优化理论** 与 **网络结构** 更紧密结合；  
> - **长序列** 方案从 **Positional Embedding**（RoPE‑ID）到 **头级并行**（Untied Ulysses）形成完整生态；  
> - **可解释/可解释性** 正在从 **后置可视化** 向 **前置结构化记忆**（HiPPO Zoo、GraphHull）迁移。

---

## 3. 大语言模型（LLM）对齐、安全、评估

### 3.1 共性与趋势

| 关键议题 | 代表方法 | 主要创新 |
|----------|----------|----------|
| **在线对齐 & 鲁棒性** | *Oracle‑Robust Online Alignment*（3） | 引入 **点式不确定集**，对 **log‑linear 策略** 给出闭式敏感性惩罚，oracle 复杂度 $\widetilde O(\varepsilon^{-2})$ |
| **后训练 Curriculum** | *ACTOR‑CURATOR*（12） |
