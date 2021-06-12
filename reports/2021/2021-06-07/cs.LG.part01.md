# 2021-06-07 · cs.LG · Part 1/1

> 论文数：86 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑06‑07 cs.LG 研究动态报告**  
（共 86 篇论文，全文基于摘要，未加入任何外部推断）

---

## Ⅰ. 引言

6 月 7 日的 cs.LG（机器学习）稿件呈现出四大宏观趋势：

1. **隐私‑安全与公平**：从 **联邦学习安全聚合**、**标签差分隐私**、**光学硬件的差分隐私** 到 **GAN 在隐私/安全中的系统性调研**，研究聚焦在 **“在不泄露个人信息的前提下仍能高效学习”**。  
2. **泛化、迁移与分布转移**：通过 **最优传输 (OT) 归一化的 margin 泛化界**、**可迁移性度量**、**信息论视角的分布偏移** 以及 **医学影像的持续主动学习**，学界正系统化地解释并缓解 **训练‑测试分布不匹配** 的根本原因。  
3. **新型学习目标、损失与正则化**：出现 **Sum‑of‑Ranked‑Range (SoRR) 损失**、**Energy Aligning**、**RegMix**、**Error‑Loss‑Network (ELN)**、**Fit‑to‑Median‑Error** 等 **直接面向鲁棒性或回归的专用目标**，显示对 **传统交叉熵/均方误差的局限** 有了更细粒度的补强。  
4. **高效训练、稀疏与可解释**：**Top‑KAST**、**Smoothness‑Aware Quantization**、**Proxy‑Normalization**、**TENGraD**、**Vanishing‑Curvature** 等工作从 **梯度、通信、数值稳定性** 三个层面推动 **大模型训练成本下降**。  

在此基础上，报告将按 **六个热点方向**（隐私‑安全、泛化‑迁移、学习目标、训练效率、图/几何学习、强化学习/生成模型）展开，**先概括共性，再逐篇列出核心贡献**，并在每节末给出 **值得关注的趋势**。

---

## Ⅱ. 热点方向一：隐私‑安全与公平

| 编号 | 论文标题 | 关键贡献与技术要点 | 任务/应用场景 |
|------|----------|-------------------|----------------|
| **5** | **Securing Secure Aggregation: Mitigating Multi‑Round Privacy Leakage in Federated Learning** | 提出 **Multi‑RoundSecAgg** 框架：① 新的 **多轮隐私泄漏度量**，② **结构化用户选择** 保证任意轮数的长期隐私；兼顾公平性和每轮参与用户数。 | 联邦学习（FL）中跨轮次模型聚合的隐私保护。 |
| **14** | **Antipodes of Label Differential Privacy: PATE and ALIBI** | 两种 **标签 DP** 方案：① **ALIBI**（Laplace + Bayesian 推断），② **基于 PATE 的半监督框架**，在强隐私下仍保持高精度；并通过 **记忆攻击实验** 评估隐私‑效用的真实差距。 | 监督学习模型对训练标签的差分隐私。 |
| **35** | **Photonic Differential Privacy with Direct Feedback Alignment** | 利用 **光学随机投影的噪声** 实现 **Differentially‑Private DFA**；提供理论噪声传播分析和实验验证，证明在 **OPU（光子处理单元）** 上可实现 “privacy‑by‑design”。 | 大规模随机投影硬件上的私密训练。 |
| **49** | **Generative Adversarial Networks: A Survey Towards Private and Secure Applications** | 首个系统性 **GAN‑隐私/安全** 调研：按 **隐私保护**（DP‑GAN、加密 GAN）和 **安全防御**（对抗攻击）两大维度分类；对每类方法的优缺点进行对比，指明 **数据/模型泄露** 的研究空白。 | GAN 在隐私、保密、对抗安全领域的现状与趋势。 |
| **37** | **Formalizing Distribution Inference Risks** | 给出 **属性推断攻击** 的通用定义；展示 **平均节点度推断** 以及对应实验，说明 **属性推断** 与 **成员推断** 的本质区别。 | 对训练模型进行 **属性/统计信息泄露** 风险的理论刻画。 |

### 共同点与创新

- **从单轮到多轮**：第 5 篇首次量化 **多轮用户抽样** 带来的累计泄漏，提供 **结构化抽样策略**。  
- **标签→特征层面**：第 14、35 篇聚焦 **标签或硬件噪声**，而第 37 篇从 **统计属性** 角度提出风险模型，形成 **隐私保护的完整链路**（数据、标签、模型属性）。  
- **理论+系统实现**：所有工作均给出 **形式化度量**（多轮隐私、DP 机制、风险定义）并提供 **公开代码**，强调 **可复现**。

### 值得关注的趋势

1. **多轮/长期隐私度量** 将成为联邦学习安全评估的标配；  
2. **硬件噪声（光学、量子）** 可能成为实现 **低成本 DP** 的新路径；  
3. **属性推断的正式框架** 为 **监管合规**（GDPR、CCPA）提供量化依据。

---

## Ⅲ. 热点方向二：泛化、迁移与分布转移

| 编号 | 论文标题 | 关键贡献 | 任务/实验 |
|------|----------|----------|-----------|
| **4** | **Measuring Generalization with Optimal Transport** | 构建 **OT‑归一化 margin**，将 **optimal transport cost** 视为方差的结构化推广；给出 **大规模经验验证**，能够 **从训练数据与网络参数直接预测泛化误差**。 | 泛化误差估计与理论解释。 |
| **31** | **Quantifying and Improving Transferability in Domain Generalization** | 正式定义 **transferability**（可度量、可计算），给出 **估计误差上界**；实验发现多数 DG 方法的 **可转移特征并不显著**；提出新算法提升 **跨域可转移性**。 | 域通用学习（DG）算法评估与改进。 |
| **48** | **An Information‑theoretic Approach to Distribution Shifts** | 将 **分布偏移** 划分为 **四类误差源**，并对 **Domain Generalization**、**Fair Classification** 中的目标进行信息论比较；提出 **模型选择应依据数据生成过程结构** 的建议。 | 理论层面分析数据偏移与模型选择。 |
| **38** | **OoD‑Bench: Quantifying and Understanding Two Dimensions of Out‑of‑Distribution Generalization** | 鉴别 **“样本属性 shift” 与 “标签属性 shift”** 两大常见分布变化；系统评测 **现有 OoD 方法** 在不同 shift 上的表现，揭示 **单一基准难以全面评估**。 | OoD 通用化基准建设。 |
| **8** | **Continual Active Learning for Efficient Adaptation of Machine Learning Models to Changing Image Acquisition** | 提出 **医学成像的持续主动学习** 框架：检测新扫描仪/协议的 **domain shift**，自适应训练并在 **有限标注预算** 下选取最有价值样本。 | 医学 MRI 脑龄预测的跨扫描仪适应。 |
| **57** | **Learning without Knowing: Unobserved Context in Continuous Transfer Reinforcement Learning** | 在 **连续转移 RL** 中，引入 **未观测上下文**；将专家数据视为 **因果约束的多臂 Bandit**，利用 **因果界限** 加速学习。 | 无上下文信息的跨环境 RL 转移。 |

### 共同点与创新

- **度量驱动**：第 4、31、48、38 篇均努力 **从理论或信息论层面给出可量化的泛化/迁移指标**，而不是单纯的经验对比。  
- **双维度视角**：第 38 篇首次把 **分布 shift** 划分为 **两类**，并在 **benchmarks** 中系统化呈现；第 31 篇进一步把 **transferability** 与 **距离度量** 区分。  
- **主动/因果适应**：第 8、57 篇分别从 **主动学习** 与 **因果约束** 角度提供 **少标注 / 未观测上下文** 的适应方案。

### 值得关注的趋势

1. **可度量的泛化/迁移指标**（OT、信息论、Transferability）正逐步成为 **模型评估的标准**；  
2. **多维度分布 shift** 研究会推动 **更细粒度的 benchmark**（如 OoD‑Bench）形成；  
3. **因果约束 + 主动学习** 组合有望在 **跨域、跨任务** 场景显著降低标注成本。

---

## Ⅳ. 热点方向三：新型学习目标、损失与正则化

| 编号 | 论文标题 | 核心贡献 | 任务/评估 |
|------|----------|----------|-----------|
| **1** | **Sum of Ranked Range Loss for Supervised Learning** | 引入 **SoRR (Sum‑of‑Ranked‑Range)** 框架；通过 **Difference‑of‑Convex Algorithm** 直接优化；实现 **AoRR（样本层）** 与 **TKML（标签层）** 两种新损失，并可组合提升 **多标签/多类鲁棒性**。 | 分类（二元/多类）与多标签学习鲁棒性。 |
| **7** | **Energy Aligning for Biased Models** | 证明 **能量（free energy）** 与类分布呈线性关系；提出 **Energy Aligning**：在推理时对 logits 加 **类特定偏移**，无需改网络结构或二阶段训练；在 **类增量 / 长尾识别** 上显著提升。 | 解决 **类不平衡** 导致的预测偏差。 |
| **11** | **RegMix: Data Mixing Augmentation for Regression** | 对 **回归** 任务设计 **邻域受限混合**：为每个样本学习 **混合邻居数**，避免大距离混合导致负面效应；在合成和真实回归数据上均超越分类混合基线。 | 回归任务的数据增强。 |
| **39** | **Error Loss Networks** | 用 **类 RBF 网络** 学习 **误差到损失的映射**（ELN），形成 **可学习的损失函数**；两阶段训练：先学习 ELN 再用其进行主任务优化。 | 为监督学习自适应构造损失函数。 |
| **15** | **Automation for Interpretable Machine Learning Through a Comparison of Loss Functions to Regularisers** | 将 **Fit‑to‑Median‑Error** 作为 **回归损失** 与 **传统正则化** 对比；在 **船舶功率预测** 中证明其提升 **模型对真实中位数的拟合**，同时不牺牲 MSE。 | 提升回归模型 **可解释性**（逼近条件中位数）。 |
| **41** | **Stability to Deformations of Manifold Filters and Manifold Neural Networks** | 将 **卷积滤波** 与 **Laplace‑Beltrami 指数** 跨到 **流形**；证明 **高频成分在变形下难以区分**，为 **图/流形网络** 的 **鲁棒性设计** 提供理论依据。 | 流形/图神经网络的稳定性分析。 |
| **42** | **Proxy‑Normalizing Activations to Match Batch Normalization while Removing Batch Dependence** | 发现 **Layer/Instance Norm** 会产生 **激活坍缩** 或 **统计缺失**；提出 **Proxy Normalization**
