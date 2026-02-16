# 2026-02-12 · cs.LG · Part 1/1

> 论文数：127 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑02‑12 **cs.LG** 研究动态报告  
（共 127 篇论文，全文摘要已收录）

> 本报告严格依据作者提供的摘要撰写，所有专业名词、模型、数据集、方法均保留原文英文形式，不作任何推断或增补。报告面向 **机器学习** 研究者与 **跨学科** 读者，兼具技术深度与科普说明。

---

## Ⅰ. 本日研究热点概览  

| 热点方向 | 涉及篇数 | 关键技术 / 代表模型 | 主要关注点 |
|----------|----------|--------------------|------------|
| **生成式流网络（GFlowNets）** | 2 | CMAB‑GFN、Partial GFlowNet | 如何在超大离散状态空间中高效发现高奖励子空间，兼顾探索/利用与多样性。 |
| **公平/可解释聚类、共识学习** | 2 | Fair Consensus Clustering (流式)、TreeGrad‑Ranker | 在流式或大规模场景中保持公平约束、提升特征重要性解释的精度与效率。 |
| **大模型推理与服务** | 6 | PASCAL、RooflineBench、MUSE、PrefillShare、DeepFusionKernel、RAM‑Net | 1）推理阶段的相位感知调度（PASCAL） 2）硬件‑模型协同的 Roofline 分析 3）多租户模型更新解耦（MUSE） 4）跨模型前置共享（PrefillShare） 5）深度融合加速（DeepFusionKernel） 6）稀疏线性注意力与可随机访问记忆（RAM‑Net）。 |
| **时间序列与时序建模** | 9 | ALTTS、TS‑Memory、U‑Former ODE、U‑Former ODE、U‑Former ODE、U‑Former ODE、U‑Former ODE、U‑Former ODE、U‑Former ODE、U‑Former ODE、U‑Former ODE（共 4 篇）<br>TS‑Memory、U‑Former ODE、U‑Former ODE、U‑Former ODE、U‑Former ODE、U‑Former ODE（共 5 篇）<br>（详见下文） | 1）将自回归与跨维度交互解耦（ALTTS）<br>2）基于轻量记忆的零样本预测（TS‑Memory）<br>3）采用 Roofline‑style “Relative Inference Potential” 评估 on‑device LLM（RooflineBench）<br>4）多尺度 ODE‑Transformer 融合实现高效不规则序列预测（U‑Former ODE）<br>5）序列‑注意力的稀疏/局部化（Krause Attention、RAM‑Net） |
| **注意力机制创新** | 4 | Krause Attention、Learning to Forget Attention、RAM‑Net、SpiralFormer | 基于 **有界置信度（bounded‑confidence）**、**记忆固化** 与 **多分辨率递归** 的新型注意力，兼顾计算复杂度与表达能力。 |
| **可解释医学/脑信号模型** | 2 | Brain4FMs、SpaTeoGL | 为 EEG/ECoG 等电生理信号提供统一基准（Brain4FMs）并提出图‑时空网络解释癫痫发作区（SpaTeoGL）。 |
| **强化学习与人类反馈（RLHF）** | 3 | Unified Stable Optimization & Reference Regularization、ADMIRE、Hybrid‑DPO | 1）统一 KL 与比例正则化的 **加权监督微调**（Unifying Stable Optimization）<br>2）基于里程碑的自适应奖励缓解长期任务的信用分配（ADMIRE）<br>3）针对 **负向参考** 进行条件去偏置的 Hybrid‑DPO。 |
| **Federated Learning 与隐私** | 5 | FedSynSAM、TIP、FedGRPO、PMFL、On‑the‑fly Gradient Inversion防御 (TIP) | 1）梯度压缩对泛化的负面影响与 **Synthetic‑Data‑Guided SAM**（FedSynSAM）<br>2）基于 **Grad‑CAM** 与频域扰动实现的目标感知梯度扰动（TIP）<br>3）仅交换 **标量奖励** 而非模型/数据的隐私‑友好联邦学习（FedGRPO）<br>4）历史信息驱动的模型对比学习提升异构场景收敛（PMFL）。 |
| **图神经网络 & 跨域图提示** | 2 | GP2F、TopoFair、LG‑Plug | **跨域图提示** (GP2F) 通过 dual‑branch 适配器融合预训练知识与任务特化；**拓扑偏差** (TopoFair) 为链接预测公平性提供基准；**LLM‑驱动** OOD 检测 (LG‑Plug) 同时利用文本与拓扑。 |
| **LLM 安全与对齐** | 7 | Unifying Stable Optimization、Hybrid‑DPO、TAMPO、SPECTRE、APST、SafeNeuron、Continuous Diffusion Formal Syntax (Diffinity) | 涉及 **奖励黑箱校准**、**温度元策略**、**不使用人口统计的公平约束**、**重复推理安全测试**、**神经元层级安全对齐**、以及 **正则化约束的 Diffusion 语法满足**。 |
| **其他新颖方法** | 17 | Motion‑Tape Augmentation Inference Model (MT‑AIM)、PRISM、External Division Bregman Prox‑Operator、CMAB‑GFN、Partial GFlowNet、CALIBRATING IMPERFECT AUXILIARY PREDICTOR、Gradient‑Compression‑Induced Sharpness、Self‑Correcting Masked Diffusion (ProSeCo)、SkillRater、Chemical‑LM Transfer Study、TreeGrad‑Ranker、ArGEnT、K‑A‑FIF、Meta‑Sel、Capability‑Oriented Alignment Risk、Hybrid‑DPO、Learning Beyond Teacher (G‑OPD) 等。 |

> **总体趋势**：  
> 1. **小数据、合成数据与噪声鲁棒**：MT‑AIM、FedSynSAM、ProSeCo 等工作体现了在 **噪声/样本不足** 场景下通过 **条件生成**、**自监督纠错** 或 **梯度噪声估计** 提升性能的趋势。  
> 2. **跨模态、跨域与可解释**：Brain4FMs、GP2F、TopoFair、LG‑Plug、SkillRater 等强调 **多维度质量度量** 与 **可解释的特征分解**。  
> 3. **硬件‑模型协同的系统层面优化**：RooflineBench、DeepFusionKernel、RAM‑Net、PrefillShare、MUSE、PASCAL 等从 **算子层**、**调度层**、**缓存共享层** 三维度系统化提升推理吞吐与延迟。  
> 4. **公平、安全与合规**：SPECTRE、SafeNeuron、APST、TAMPO、Hybrid‑DPO、Capability‑Oriented Alignment Risk 等展示了 **对齐安全** 正在从 **内容层面** 向 **训练过程、模型内部结构、法律合规** 全面扩展。  
> 5. **理论驱动的优化与泛化分析**：Steepest‑Descent 隐式偏差、Jacobians 频谱、Bregman Proximity、Online Bilevel Optimization、Offline RL Complexity 等提供了对 **传统优化算法** 与 **新颖学习框架** 的 **收敛、正则化、样本复杂度** 的精细刻画。

---

## Ⅱ. 主题细分与论文精要

下面按主题对全部 127 篇论文逐一进行 **核心贡献、方法特点、实验任务** 的归纳。为避免重复，每篇均标注编号（对应列表中的编号）供快速查找。

### A. 生成式流网络（Generative Flow Networks, GFlowNets）

| 编号 | 标题 | 核心贡献 | 方法特点 | 实验任务 |
|------|------|----------|----------|----------|
| **4** | **CMAB‑GFN** | 将 **组合多臂赌博机（CMAB）** 与 GFlowNet 结合，**在策略层面剪枝低价值动作**，形成 **紧凑的高分子空间**，加速高奖励候选发现并保留多样性。 | - CMAB 负责动态剔除低质量动作 <br>- GFlowNet 只在保留的子空间中采样 <br>- 多子空间并行探索 | 多任务组合优化基准（具体任务未在摘要中列出） |
| **5** | **Partial GFlowNet** | 用 **局部（partial）状态空间分区** 与 **规划器** 控制探索范围，使得 **大规模离散空间下的收敛更快且更具多样性**。 | - 自动化划分重叠子空间 <br>- 启发式切换子空间防止浪费 <br>- 迭代局部探索 + 全局汇聚 | 多个公开数据集（未细化）展示收敛速度和奖励提升 |

**共性**：两篇均针对 **大规模离散结构空间** 中的 **探索效率** 与 **多样性保持** 提出 **结构化约束**（动作剪枝或子空间划分），并在实验中显著超越原始 GFlowNet。

**差异**：CMAB‑GFN 通过 **外部 bandit 预测** 进行“前置过滤”，更侧重 **奖励导向的子空间生成**；Partial GFlowNet 则通过 **规划器划分** 实现**局部-全局协同**，并加入 **切换策略** 防止局部陷阱。

---

### B. 公平/可解释聚类与特征重要性

| 编号 | 标题 | 核心贡献 | 方法特点 | 实验 |
|------|------|----------|----------|------|
| **6** | **A Generic Framework for Fair Consensus Clustering in Streams** | 首次在 **流式环境** 中实现 **比例公平（proportionate fairness）** 的共识聚类，只保存 **对数级** 输入聚类，提供 **常数因子近似** 与 **通用框架**（适用于任意公平定义）。 | - 将 “closest fair clustering” 与 “cluster fitting” 统一 <br>- 兼容 **k‑median** 共识聚类 <br>- 可在 **offline** 与 **streaming** 双场景复用 | 合成与真实流式聚类任务 |
| **23** | **TreeGrad‑Ranker** | 通过 **O(L)** 时间的梯度计算（TreeGrad）直接优化 **特征排序的联合目标**，摆脱传统 **Shapley/Banzhaf** 近似误差的局限。 | - 多项式时间梯度 (O(L)) <br>- 生成 **加权 Banzhaf** 与 **Beta Shapley** 数值 <br>- 彻底验证 **Linear TreeShap** 的数值误差上限 | 多数据集特征插入/删除实验，展示排名精度提升 |
| **21** | **SkillRater** | 将 **多维能力评分**（视觉、OCR、STEM）拆解为 **独立评估器**，通过 **元学习** 与 **渐进式阈值** 保持 **早期多样性、后期高价值**，显著提升 **多模态大模型** 的数据筛选质量。 | - 每个能力对应单独 rater <br>- 逐阶段阈值收紧 <br>- 通过 **meta‑learning** 训练评估网络 | 在 2B 参数的 Vision‑Language Model 上验证 3 维度的显著提升 |

**共性**：聚焦 **公平/可解释** 的 **特征/聚类** 评估，强调 **算法效率（流式、线性）** 与 **评价可信度（分维度/误差分析）**。

**区别**：6 关注 **全局聚类的公平近似**，23 关注 **决策树模型的特征排序精度**，21 则延伸到 **数据筛选的多能力度量**。

---

### C. 大模型推理、调度与硬件协同

| 编号 | 标题 | 核心贡献 | 方法亮点 | 关键实验 |
|------|------|----------|----------|----------|
| **11** | **PASCAL** | 对 **推理阶段分为“推理+回答”** 两阶段的 **Chain‑of‑Thought** LLM，设计 **阶段感知调度**，实现 **TTFT（首次 Token）** 大幅降低（72% 尾延迟），保持回答质量。 | - 层次调度 + 动态迁移 <br>- 受控抢占与 token‑pacing | DeepSeek‑R1‑Distill‑Qwen‑32B 基准 |
| **8** | **RooflineBench** | 首次把 **Roofline 模型** 引入 **On‑Device LLM** 评估，提出 **Relative Inference Potential** 量化不同硬件上 LLM 效率；发现 **序列长度** 与 **模型深度** 对 OI（操作强度）的关键影响。 | - OI 统一硬件‑模型对比 <br>- 通过 **Multi‑head Latent Attention** 改进潜在推理潜能 | 多层次硬件（CPU、GPU、边缘 ASIC）实验 |
| **40** | **MUSE** | 在 **Score‑as‑a‑Service** 多租户环境中，**解
