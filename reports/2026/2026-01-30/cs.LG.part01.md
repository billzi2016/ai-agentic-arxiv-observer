# 2026-01-30 · cs.LG · Part 1/1

> 论文数：196 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑01‑30 cs.LG 每日研究动态报告**  
（共 196 篇论文，全文中文撰写，专有名词、模型、数据集均保留原文）

---

## 一、热点方向概览  

| 主题 | 关键技术/概念 | 代表性论文 | 研究趋势 |
|------|---------------|-----------|----------|
| **基准与数据集** | 透明、细粒度实验结果、自动化 leaderboard、预测问答生成 | MetaLead【1】、Automating Forecasting Question Generation and Resolution for AI Evaluation【6】、Metric Hub【48】 | ① 把所有实验结果完整收录到公开数据集，以促进可重复性；② 生成‑评估闭环自动化，用 LLM‑驱动的问答平台取代传统人工作业。 |
| **时序图 / 动态网络** | 逆向因果增强、交互‑patch、模式‑机器、对比学习 | CoDCL【2】、Temporal Graph Pattern Machine (TGPM)【10】、Temporal Graph Pattern Machine【11】、Temporal Graph Pattern Machine【14】 | 从“仅预测链接”转向“学习可迁移的演化模式”，并通过对比学习或自监督预训练提升跨域迁移与长时依赖捕获。 |
| **大模型推理与强化学习** | GRPO/Group‑relative Policy Optimization、对比学习、任务感知采样、奖励相对化 | ReNCE【3】、HeaPA【8】、TA‑GRPO【15】、MC‑GRPO【33】、Clipping‑Free Policy Optimization【63】、Transformation‑Augmented GRPO【15】 | ① 将优势估计明确化为对比学习（Noise‑Contrastive Estimation）；② 通过难度感知采样、堆采样、支持多轮采样的 “小‑rollout” 优化显著提升算力效率；③ 剔除 clipping，使用全局 convex penalty 稳定大模型 RL。 |
| **训练效率、并行与异步** | 数据/流水线并行、异步稀疏平均、弹性谱 SSM、渐进式微调 | AsyncMesh【4】、Elastic Spectral State Space Models (ES‑SSM)【17】、Gradual Fine‑Tuning (GFT)【18】、Full‑Graph vs Mini‑Batch GNN【45】 | 异步更新在保持收敛的前提下大幅降低通信；弹性谱 SSM 让单次训练模型可随时截断使用；细粒度的 GNN 训练分析揭示 batch / fan‑out 对收敛和泛化的非等向性影响。 |
| **模型压缩、量化与轻量化** | Low‑rank分解、稀疏化、混合精度、熵编码、逆向稀疏化 | LoRDS【53】、EUGens【30】、Float8@2bits (EntQuant)【62】、D²Quant【174】、LoFT（低维特征子空间机器擦除）【11】 | 低秩分解实现 **“破块”** 的权重量化，保持甚至提升 PEFT 效果；熵编码实现 70B 参数模型 30 分钟完成压缩；通过显式低维子空间实现机器擦除，既保护隐私又极大降低计算。 |
| **可解释性与表征分析** | 稀疏自编码器权重解释、嵌入维度‑泛化、局部内在维度、神经网络权重‑函数定理 | Beyond Activation Patterns【7】、Local Intrinsic Dimension【54】、Dispersion Loss for Small LLMs【139】、Weight‑Based Out‑of‑Context Explanation【7】 | ① 解释从 **激活** 转向 **权重**，揭示 1/4 特征直接决定输出 token；② 用 **局部 Intrinsic Dimension** 解释模型‑模型、模型‑脑对齐及其随模型/数据规模的演化；③ 小模型通过扩散嵌入的 **Dispersion Loss** 抑制特征萎缩。 |
| **联邦学习与机器擦除** | 因果解耦、冲突感知投影、持久擦除、知识恢复 | FedDis【31】、FedCARE【34】、Lethe【36】、Fed‑Listing【168】、LOFT【11】 | ① 将 **因果 disentanglement** 融入联邦预测，显著提升跨客户端迁移；② 通过 **冲突感知投影** 与 **适配器‑两流** 机制实现 **持久**、**低开销** 的联邦擦除；③ 新攻击‑评估框架 Fed‑Listing 揭露 GNN‑Fed 训练的标签分布泄露风险。 |
| **多模态、化学与分子生成** | 指数几何流、复合网络、规模律、混合专家 | EvoEGF‑Mol【12】、Unveiling Scaling Behaviors in Molecular Language Models【60】、Local‑Global Multimodal Contrastive Learning【37】 | 通过 **指数几何流** 同步处理连续坐标与离散化学类别，实现高几何精度；大型分子语言模型呈现 **清晰的 scaling law**，帮助资源在模型/数据/表示之间做最优分配。 |
| **损失函数与学习动力学** | Softmax‑family、对比学习、梯度细分、Shattered Compositionality | Is Softmax Loss All You Need?【56】、Shattered Compositionality【21】、Why GRPO Needs Normalization【105】 | ① 对 **Softmax‑family** 完整理论化，给出一致性‑收敛‑效率三位一体的指引；② 通过实验发现 **Transformer 的技能学习往往是逆序或并行**，导致 “碎片化” 组合错误；③ 归因 GRPO 中的 **标准差归一化** 为 **自适应梯度**，解释其在高方差场景下的加速作用。 |
| **新兴架构与注意力变体** | 稀疏注意力、层级 Shift‑Mixing、Consensus‑Attention、Self‑Attention 常数成本 | Sparse Attention as Compact Kernel Regression【61】、Hierarchical Shift Mixing【71】、Stabilizing Transformer Training Through Consensus【38】、Self‑Attention at Constant Cost per Token【146】 | 通过 **稀疏核** 将注意力解释为紧支撑的核回归；Shift‑Mixing 将交互迁移至跨层实现线性复杂度；Consensus 机制把注意力换成 **图模型**，显著提升学习率容错；Taylor‑approximation 让 **自注意力成本常数化**。 |
| **自监督、对比学习与生成式预训练** | 对比增强、序列‑diffusion、谱‑正则、跨模态对齐 | CoDCL【2】、ReNCE【3】、Conserved Quantity Correction for Neural Operators【29】、Convolution‑Informed NIPA【28】、SPLICE‑Free Policy Optimization【63】 | 将 **对比学习** 与 **因果/结构增强** 结合，为时序图、语言模型与生成式网络提供更稳健的表示；对 **神经算子** 加入守恒约束提升长时序稳定性；NIPA 通过 **模型‑基、模型‑自由、记忆‑控制** 三模块实现高效后验采样。 |

> **总体趋势**：  
> 1. **从单任务向通用、可迁移的基础模型迁移**（如 TGPM、EvoEGF‑Mol、Molecular Scaling 研究）。  
> 2. **“透明、可审计、可擦除” 逐渐成为模型全生命周期的硬需求**（MetaLead、FedCARE、Lethe、LOFT、GUDA 等）。  
> 3. **训练/推理成本的结构性削减**（AsyncMesh、Elastic SSM、LoRDS、Float8@2bits、FastForward 等）正成为论文的核心卖点。  
> 4. **对大模型推理的 RL 框架深化**，从单纯 “优势估计” 走向 **对比学习、相对奖励、难度感知采样** 的多维度优化。  
> 5. **解释性从“激活”向“权重/几何”转变**，并借助 **局部内在维度**、**信息论** 给出统一解释。  

---

## 二、代表性工作细分（按主题归类）

### 1. 基准与数据集  
| 编号 | 题目 | 贡献要点 |
|------|------|----------|
| **1** | **MetaLead** | 完整人工标注的 ML Leaderboard 数据集，记录 **所有实验结果**（包括 baseline、proposed、variation），并区分 **train / test** 数据集，支持跨域对比；为实验透明度提供结构化元数据。 |
| **6** | **Automating Forecasting Question Generation and Resolution for AI Evaluation** | LLM‑驱动的 **大规模预测问答生成‑评估流水线**，生成 1499 条多样化真实世界问题，自动化答案验证，验证模型 Brier 分数提升（Gemini 3 Pro 0.134、GPT‑5 0.149），并展示 **问题分解** 能显著提升预测准确性。 |
| **48** | **Metric Hub** | 提供 **医疗 AI 数据质量度量库**（Metric Card），并给出 **使用决策树** 的指标选择工作流，示例在 PTB‑XL ECG 数据集上验证。 |

### 2. 时序图 / 动态网络  
| 编号 | 题目 | 关键技术 |
|------|------|----------|
| **2** | **CoDCL** | **Counterfactual‑inspired augmentation + contrastive learning**，生成高质量的时序因果对照样本，插件式可嵌入任意时序图模型，实验显著超越 SOTA。 |
| **10** | **Temporal Graph Pattern Machine (TGPM)** | 交互‑patch + Transformer‑backbone + 两类自监督任务（masked token + next‑time），实现 **跨域迁移** 的时序图模式学习。 |
| **11** | **Temporal Graph Pattern Machine** (另一个同名工作) | **交互‑patch** 通过 **时序偏置随机游走** 捕获多尺度结构，结合 **全局 Transformer** 学习演化规律。 |
| **14** | **Action‑Sufficient Goal Representations** | 从信息论角度区分 **value‑sufficient** 与 **action‑sufficient** 表示，证明前者不一定保证后者，并给出 **actor‑derived** 表示的实验优势。 |
| **19** | **Keep Rehearsing and Refining** | 为 **车辆路径规划 (VRP)** 引入 **Dual Replay with Experience Enhancement (DREE)**，在任务漂移场景下显著提升 **学习效率 + 抗遗忘**。 |
| **15** | **Temporal Graph Pattern Machine** (重复) | 同上，强调 **long‑range dependencies** 与 **self‑supervised pre‑training** 的效果。 |
| **16** | **Temporal Graph Pattern Machine** (另一篇) | 侧重 **跨领域迁移**，在多个时序链路预测 benchmark 上取得 SOTA。 |

### 3. 大模型推理与强化学习（GRPO 系列及其改进）  
| 编号 | 题目 | 主要创新 |
|------|------|----------|
| **3** | **ReNCE** | 将 GRPO 的 **优势估计** 替换为 **多标签 Noise‑Contrastive Estimation**，对正负样本做显式对比，验证在数学基准上可匹配 DAPO、online DPO。 |
| **8** | **HeaPA** | **Difficulty‑aware heap sampling** + **on‑policy query augmentation**，维持有界堆，动态拓展 Prompt Pool，实现 **前沿采样** 与 **查询增长**，在 7 项基准上显著加速收敛。 |
| **15** | **TA‑GRPO** | 自动生成 **多样化同义题**（语言、格式、信息顺序变换），通过 **混合奖励** 缓解 **梯度消失** 与 **策略坍塌**，在四大数学基准上提升 pass@32 超过 4 分。 |
| **33** | **MC‑GRPO** | 将 **group mean** 替换为 **median** 作为基线，规避小‑rollout 场景下的 **advantage sign flip**，几乎把 G=2 的效果提升到 G=8 水平。 |
| **63** | **Clipping‑Free Policy Optimization (CFPO)** | 用 **Total‑Variation quadratic penalty** 替代梯度 clipping，保持全局可微，增强 RL 在 **推理 / 对齐** 两大任务上的稳定性。 |
| **105** | **Why GRPO Needs Normalization** | 从 **局部 curvature** 视角解释 GRPO 中的 **std‑normalization** 为 **自适应梯度**，给出三阶段训练行为的理论解释。 |
| **97** | **Reinforcement Learning with Relative Rewards (RLRR)** | 把 **绝对奖励** 改为 **相对排序**，并提出 **Ranking Reward Model**，在推理基准和开放式生成任务上均有提升。 |
| **132** | **Learning Robust Reasoning through Guided Adversarial Self‑Play (GASP)** | 以 **自我对抗** 方式让模型学会 **detect‑and‑repair**，在无监督条件下提升鲁棒性并兼顾干净准确度。 |
| **180** | **PSN‑GRPO (Parameter‑Space Noise for RLVR)** | 在 rollout 前对 **policy 参数** 加噪，提供时序一致的 **trajectory‑level exploration**，配合 **truncated importance sampling** 与 **自适应噪声调度**，显著提升大‑rollout (pass@256) 效果。 |
| **173** | **Manifold‑Reshaping Policy Optimization (MRPO)** | 通过 **Spectral Orthogonal Exploration** 与 **Effective Rank 正则** 强制 **拓宽推理子空间**，在 4B 模型上超越 32B 规模模型的数学基准表现。 |

### 4. 训练效率、并行与可伸缩性  
| 编号 | 题目 | 核心方法 |
|------|------|----------|
| **4** | **AsyncMesh** | **全异步** 数据 + 流水线并行，使用 **Weight Look‑ahead**（流水） + **异步稀疏平均 + EMA 修正**（数据），在 1B 参数模型上保持与同步基准相当的质量，显著降低通信。 |
| **17** | **Elastic Spectral State Space Models (ES‑SSM)** | 只做一次全容量训练，随后 **截断** 任意频谱子集直接用于预算‑受限推理，提供 **smooth budget‑performance 曲线**。 |
| **18** | **Gradual Fine‑Tuning (GFT)** | 为 **flow‑matching** 生成 **温度‑控制
