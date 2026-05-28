# 2026-05-23 · cs.LG · Part 1/1

> 论文数：58 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑05‑23 cs.LG 研究动态报告  

## Ⅰ 概览  

本日共收录 **58 篇** 计算机科学‑机器学习（cs.LG）方向的 arXiv 预印本，涵盖 **大模型评估、训练优化、强化学习、联邦学习、图/序列模型、可解释性与安全、以及跨模态/科学对齐** 等多个热点。整体趋势可以概括为：

1. **大语言模型（LLM）评测体系日趋细化**——从传统准确率转向 **逻辑推理、 omissive bias、tabular 推理、上下文再加权** 等多维度诊断。  
2. **训练与推理算子“可学习化”** 成为主流：**Interdomain Attention、LAPLEX、Muon、PILOT、CAffNet** 等通过显式的数学结构或自适应优化，使模型在计算、记忆、约束满足等方面实现更高效或可控。  
3. **强化学习的鲁棒性与风险感知** 继续深化：**量化贝叶斯风险 MDP、生成式 OOD 正则化、契约式反馈语义** 等在离线/在线 RL 中提供更稳健的策略保证。  
4. **分布式与隐私学习** 关注硬件异构、去中心化可信执行和 **记忆化未学习**（unlearning）等问题，出现 **区块链联邦学习、硬件感知 FL、联邦记忆剪枝** 等新方案。  
5. **跨模态科学对齐** 的评估方法逐步丰富：**TC‑Bench、MindAlign、SemanticZip、AvAtar** 等尝试量化 **感知‑物理一致性、主动对齐、压缩‑解压的语义保真**。  

下面按照上述主题对每篇论文的核心贡献、方法特征、实验场景与关键结果进行详细梳理。

---

## Ⅱ 大模型评估与推理新基准  

| 编号 | 论文 | 主要贡献 | 方法/基准 | 实验任务 & 数据 |
|------|------|----------|----------|-----------------|
| **[1]** | *ChaosBench‑Logic v2* | 建立 **40 886 题、165 个动力系统** 的 FOL 推理基准，首次在 **动态系统参数依赖** 上评测 LLM。提出 **CARE**（Calibration‑and‑Adversarial‑Robust Evaluation）协议，暴露 **prior collapse、paraphrase 不一致、分叉问题** 等病态。 | 14 个主流模型（包括闭源模型、开源 Qwen 2.5‑32B） | 通过 MCC 评估，跨系统推理表现接近随机（MCC≈0.05），而给定前提的 FOL 演绎可达 MCC≈0.52。 |
| **[3]** | *Omissive Bias in Religious Representation* | 首次量化 **LLM 对宗教视角的缺失**（omissive bias），构建 **AllFaith 基准**（150 条伦理问答）并引入 **LLM‑as‑judge** 打分规则。 | 人类调研对照，27 种模型 | 所有模型均显著低于人类对宗教提及的期望；在抽象存在性问题上提及度略高，而在“丧失、婚姻、成瘾”等实务情境中则明显不足。 |
| **[5]** | *CurveRL* | 将 **Prompt 重加权** 形式化为 **效用函数的泛函导数**，提出 **分位数坐标变换**（quantile coordinate transform）实现 **分布感知的权重分配**。 | 通过 **GRPO、REINFORCE** 等已有方法对标 | 在多个推理基准上超越 GRPO，显示 “分布感知” 是提升 RL‑VR 效率的关键轴。 |
| **[17]** | *LLMTabBench* | 专为 **表格分类** 设计的 **零/少样本基准**，系统评估 **任务描述、少样本示例** 对 LLM 先验的交互效应。 | 对比 TabPFN、各类 LLM | 零样本表现可与 few‑shot TabPFN 相匹配；但添加少量示例有时会与模型先验冲突，导致性能下降。 |
| **[27]** | *ECHO* | 在 **Terminal agents** 中引入 **环境交叉熵混合目标**（Environment Cross‑entropy Hybrid Objective），让模型在每次 rollout 中学习 **预测终端输出**，从而将原本稀疏的奖励转化为 **密集监督**。 | 基于 GRPO 的原始策略梯度 | 在 TerminalBench‑2.0 上将 Qwen3‑8B 的 pass@1 从 2.70% 提升至 5.17%，并在未见 OOD 任务中实现 **自我改进**（无需专家示例）。 |
| **[32]** | *RL with Learnable Textual Feedback* | 将 **文本反馈** 视为 **双层 Stackelberg 博弈**，提出 **Bi‑NAC**（Bilevel Natural Language Actor‑Critic），同步学习 **反馈生成器** 与 **策略**。 | 2B/6B LLM 与 GRPO 对照 | 在 MATH‑500、GPQA 等基准上分别实现 46.6%/49.3% 的通过率，显著优于同规模 GRPO。 |
| **[31]** | *Rethinking Federated Unlearning via the Lens of Memorization* | 将 **联邦删除** 重新定义为去除 **唯一记忆化信息**，提出 **Grouped Memorization Evaluation** 指标并实现 **FedMemPrune**（基于参数剪枝的记忆削减）。 | 多模型对比、与重训练基准对齐 | 在保持原有性能的前提下，记忆削减程度接近全局重训练，证明“记忆化视角”对联邦删除的有效性。 |
| **[37]** | *An Effective‑Rank Audit of Alignment‑Induced Activation Shifts* | 使用 **对齐修改矩阵的有效秩**（effective rank）对 **三大开源指令调优 LLM**（Llama‑3.1、Gemma‑2、Qwen‑2.5）进行细粒度安全激活审计。 | 多层 3‑层 MLP 结构 | 发现轻度秩增益提升鲁棒性，过强正则化反而无效；同时指出有效秩诊断并非安全专属性指标。 |
| **[36]** | *Polymorphism Is Rotation* | 揭示 **独立训练的 Transformer** 在内部激活空间上仅差一个随机正交旋转（polymorphism），并提供 **Procrustes 对齐** 以在不同模型间迁移 **稀疏自编码器特征**。 | 2‑层 Dyck‑3 Transformer、9 个 Pythia‑70M 种子 | 单一次性旋转即可恢复内部表征重建误差至 0.025 EV，可用于跨模型解释与迁移。 |

**共性与趋势**  
- **评测维度细化**：从单一准确率转向 **一致性、鲁棒性、逻辑层级、伦理/宗教覆盖** 等多维度。  
- **主动/自适应评估**：CARE、Bi‑NAC、ECHO 等通过 **对抗/自监督** 手段挖掘模型潜在失效模式。  
- **分布感知**：CurveRL、Bi‑NAC 均强调 **通过分布结构**（分位数、梯度差异）来决定权重或反馈，体现对 **数据分布不均** 的更细致处理。  

---

## Ⅲ 可学习算子、优化器与约束满足  

| 编号 | 论文 | 核心创新 | 关键实验/指标 |
|------|------|----------|----------------|
| **[4]** | *Interdomain Attention* | 将 **深度状态空间模型（SSM）** 融入注意力层，使用 **核近似 + 基函数投影** 将查询映射到固定维度的状态向量，兼具 **线性复杂度** 与 **长上下文保持**。 | 在 FineWeb‑Edu 上 125M‑1.3B 规模的语言模型实验，验证在 **验证困惑度** 与 **八任务常识套件** 上均优于同规模 SSM 与 Softmax 注意力。 |
| **[20]** | *Momentum Streams for Optimizer‑Inspired Transformers* | 将 Transformer 残差更新解释为 **一阶优化器** 步骤，设计 **三动量（triple‑momentum）** 等 **Adam/AdamW、Muon、SOAP** 变体。 | 与标准 Transformer 在相同算力下预训练，TMMFormer 达到最低验证损失；梯度流分析表明 **动量** 而非 **预条件** 是性能提升的关键。 |
| **[38]** | *LAPLEX* | 提出 **可学习的 Laplace 核**（phased Laplace‑kernel）层，利用 **FFT‑级别的 O(n log n)** 计算实现 **超大维度（10⁹）** 的稠密矩阵‑向量乘。 | 在二维图像分类与高维协方差建模（3·10⁶ 维）上获得 **训练速度与表达力** 的双赢。 |
| **[55]** | *Muon in Vision Transformers* | 分析 **矩阵感知优化器 Muon** 在 ViT 中的 **梯度谱** 行为，发现 **数据增强** 与 **Muon** 的交互显著影响梯度分布，进而解释其在长尾数据上的优势。 | 在 ImageNet‑100、Pl@ntNet‑300K 上对比 AdamW，Muon 在 **宏观 Top‑1** 上提升显著，尤其在 **强增强** 配方下收益最大。 |
| **[35]** | *PILOT* | 通过 **梯度方向一致性** 信号动态调节 **动量、归一化、符号更新** 的比例，实现 **在线学习** 的自适应优化器。 | 在 FashionMNIST、CIFAR‑10 上的 CNN 与 ResNet‑18 均刷新最佳准确率（CIFAR‑10 ResNet‑18 达 93.42%）。 |
| **[6]** | *ChainzRule* | 用 **可学习多项式层 + Differential Regularization (DREG)** 替代传统激活，显式约束 **层级 Jacobian**，强制网络学习 **低频、结构稳态** 表征。 | 在 Pima Diabetes、SST‑5、Yelp‑Full、CIFAR‑10‑C 等五域任务中均显著优于 SVM、XGBoost、RNTN、BERT‑base 等基准；提供 **梯度尾比 τ≈1.01** 作为样本效率指标。 |
| **[22]** | *CAffNet* | 引入 **Hard Constraint‑Affine (CAffine) 层**，在 **前馈网络和 Transformer** 中嵌入 **输入相关的仿射约束**，实现 **不放松的硬约束满足**，且保持 **通用近似** 能力。 | 多任务实验验证在约束满足严苛的工业控制、机器人规划等场景下实现 **零违约**。 |
| **[45]** | *Beyond the Aggregation Dilemma* | 通过 **SUPRA**（Shared‑Unique Prior‑Retaining Architecture）实现 **拓扑无关 MLP + 轻量 GNN** 双路设计，解决 **多模态图学习** 中 **信号‑噪比退化** 与 **梯度耗竭** 两大路径病症。 | 在多模态图基准上取得 **SOTA**，显存占用下降 3.5×，训练速度提升 4.4×。 |

**趋势解读**  
1. **算子层面的可学习化**（Interdomain Attention、LAPLEX、Muon）让模型在 **复杂空间结构**（长上下文、全局相互作用）上不再受传统注意力的二次成本限制。  
2. **约束驱动的可解释性**：CAffNet、ChainzRule、CAffNet 通过 **显式 Jacobian/Affine 约束**，为 **安全关键应用**（如工业控制、自动驾驶）提供了 **可验证的行为保证**。  
3. **优化器自适应**：PILOT、Momentum‑Inspired Transformers、Muon 通过 **梯度统计/谱信息** 动态调节更新规则，体现从 **固定超参数** 向 **算法自调** 的转变。  

---

## Ⅳ 强化学习：鲁棒性、风险感知与安全约束  

| 编号 | 论文 | 关键思路 | 主要实验 |
|------|------|----------|----------|
| **[7]
