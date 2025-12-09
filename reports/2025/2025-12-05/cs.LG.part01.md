# 2025-12-05 · cs.LG · Part 1/1

> 论文数：79 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑12‑05   cs.LG（机器学习）   当日研究动态报告**

> 本报告基于当天 arXiv 公开的 79 篇论文摘要编写，严格遵循原始文字，不进行任何捏造或推断。全文使用中文，保留所有英文专有名词、模型名称与数据集名称，以帮助读者直接对照原文。报告按照 **研究热点 → 代表性工作 → 方法创新 → 未来趋势** 四层结构展开，并在每个主题下对同一方向的多篇论文先给出共性概括，再逐篇说明差异与亮点，力求信息密度高、科普友好。

---

## 1. 热点概览

| 主题 | 涉及篇数 | 关键关键词 |
|------|----------|------------|
| 大模型安全、可控与知识删减 | 8 | `Roblox Guard 1.0`、`RG‑SAGA`、`Selective Gradient Masking`、`Entropy Ratio Clipping`、`RLHF`、`Parameter‑Space Safety Grafting` |
| 可解释性与可信推断 | 9 | `IT‑SHAP`、`Credal/Interval Deep Evidential Classification`、`MARS + N‑ball`、`Sparse Post‑Training Attention`、`KV‑Cache Compression (KQ‑SVD)` |
| 联邦学习与非凸优化 | 1 | `Cost‑Aware Client Selection`、`RG‑SAGA` |
| 多跳问答与检索规划 | 1 | `PathFinder (MCTS + LLM‑feedback)` |
| 科学与工程领域的机器学习应用 | 13 | 天气/气候下采样、材料结构预测、蛋白‑配体打分、比特币硬件 ROI、半导体 MRR、湍流回归、系统药理学图推理、润滑剂蒸气压、阿尔茨海默病预测等 |
| 神经网络结构搜索 / 优化器创新 | 5 | `RevoNAD`、`Hyperparameter Transfer for Matrix‑Preconditioned Optimizers`、`MuON / SOAP / Shampoo`、`Neural Architecture Design with LLMs`、`Pareto‑guided Evolutionary Selection` |
| 强化学习与决策过程 | 5 | `Entropy Ratio Clipping`、`Average‑Reward RVI Q‑learning`、`Temporal Range`、`Meta‑Learning Beam Tracking`、`JaxWildfire` |
| 图神经网络与图推理 | 7 | `GRASP`、`Bounded Graph Clustering`、`SCoNE`、`Routed Online Best‑of‑n (RoBoN)`、`RIG (Redundancy‑guided Invariant Graph learning)`、`Modular Jets`、`Operator‑consistent GNN (OCGNN‑PINN)` |
| 数据高效学习、蒸馏与合成 | 6 | `Utility Boundary of Dataset Distillation`、`Synthetic Microdata for Business Surveys`、`ImpUgan (cGAN Imputation)`、`MaxShapley`、`Privacy Leakage in Generative AI`、`Bootstrapping Synthetic Data for Continual Learning` |
| 其它值得关注的创新方向 | 9 | `Approximate vs Exact Symmetry`、`Device‑Edge Co‑Inference for GNNs (GCoDE)`、`ARC‑AGI without Pretraining (CompressARC)`、`Neural Coherence`、`K2‑V2 (360‑open LLM)`、`AdaPID & GH‑PID`、`Physics‑Guided Mask‑Aware Diffusion for Traffic`、`Time‑Series Foundation Model (TS‑Hint)`、`IdealTSF` |

> **总体趋势**：  
> 1. **安全与可控** 仍是大模型研究的核心，涉及输入/输出审核、记忆删除、知识局部化以及训练过程的全局约束。  
> 2. **可解释性** 进入 “高保真” 阶段，研究者通过张量代数、概率可信区间、稀疏注意力等手段，使解释方法在理论复杂度与实际可用性之间取得平衡。  
> 3. **跨学科机器学习** 继续深化：从气象下采样到半导体工艺、从药理学图模型到阿尔茨海默病多模态预测，算法越来越注重“物理先验” 与 “多源信息融合”。  
> 4. **优化器 / 超参数迁移** 的系统化研究表明，只有在 **\(\mu\)P** 这类“参数尺度传递”框架下才能实现大模型层面的可靠加速。  
> 5. **图学习** 与 **多视图异常检测** 方向出现 **结构约束 + 计算效率** 双重突破，体现对大规模图数据的实用需求。  
> 6. **生成式数据** 的安全性争议日益突出，攻击‑防御对抗成为新一轮理论与实践的热点。

下面进入详细分章节的论文梳理。

---

## 2. 大模型安全、可控与知识删减

### 2.1 共性概述
- **安全目标**：防止不当输出、泄露专有知识、降低模型对有害能力的记忆。
- **技术路线**：① 输入/输出统一管线（监管模型+Fine‑tune） ② **梯度路由** 或 **选择性梯度遮蔽** 把敏感知识压缩至特定参数子集 ③ **后训练全局约束**（如熵比裁剪） ④ **对抗微调** 验证防护强度。
- **评估方式**：自建安全基准（如 `RobloxGuard‑Eval`）、LLM‑as‑judge、忘记集合的保留率、隐私/泄露攻击成功率。

### 2.2 具体工作

| # | 论文标题 | 关键创新 | 实验/评估 |
|---|----------|----------|----------|
| **4** | **Taxonomy‑Adaptive Moderation Model with Robust Guardrails for Large Language Models** | ① 以 **Llama‑3.1‑8B‑Instruct** 为 backbone，进行 **instruction fine‑tuning**； ② 采用 **synthetic + open‑source safety 数据**，加入 **Chain‑of‑Thought (CoT) 理由** 与 **输入反转**（input inversion）提升上下文理解；③ 发布 **RobloxGuard‑Eval** 可扩展安全分类基准。 | 在未见安全分类上显著优于同类模型，展示跨领域泛化能力。 |
| **5** | **When Forgetting Builds Reliability: LLM Unlearning for Reliable Hardware Code Generation** | 提出 **语法保持的忘记 (syntax‑preserving unlearning)** 以及 **floor‑aware selective loss**，在不破坏 RTL 代码结构的前提下删除 IP、泄漏代码或不安全模式；实现 **一次 epoch** 即可处理 **3×** 大的忘记集合。 | 在 RTL 合规性、功能完整性与合成率上与原始模型持平，验证了大规模记忆删除的可行性。 |
| **30** | **Beyond Data Filtering: Knowledge Localization for Capability Removal in LLMs** | 改进 **Gradient Routing** 为 **Selective Gradient Masking (SGTM)**，对噪声标签更鲁棒；实验在 **双语合成数据** 与 **生物学知识** 两个场景下比传统数据过滤和原始 Gradient Routing 有更好的 **retain/forget** 权衡；对抗微调需要 **7×** 更多步骤才能恢复被忘记的知识。 | 通过 LLM‑as‑judge 评价，证明 SGTM 在删除能力时不易被后续微调“复活”。 |
| **53** | **Whatever Remains Must Be True: Filtering Drives Reasoning in LLMs, Shaping Diversity** | 分析 **RL‑HF** 产生的 **mode‑seeking** 效应；提出 **α‑divergence** 框架在 **过滤后的目标分布** 上进行优化，可在 **覆盖率‑精度** 两端自由平衡。 | 在 **Lean 定理证明** 基准上实现覆盖率前沿的最佳性能。 |
| **55** | **When Privacy Isn't Synthetic: Hidden Data Leakage in Generative AI Models** | 设计 **黑盒 membership inference attack**：利用 **聚类‑中位点** 与 **密度重叠** 检测 synthetic 数据与真实训练数据的结构相似性；对 **DP‑trained** 生成模型仍有显著泄漏。 | 在医疗、金融等三大敏感领域均展示可观的成员泄露率，提示仅靠差分隐私不足以防止信息泄漏。 |
| **78** | **Mitigating Catastrophic Forgetting in Mathematical Reasoning Fine‑tuning through Mixed Training** | 通过 **混合训练**（Math + NLI）防止 **LLM** 在专门化微调过程中的 **灾难性遗忘**；即使 **1:15** 的 NLI 比例也能显著提升保留能力。 | 采用 **Flan‑T5‑Base**，在保留 NLI 准确率 **86%** 的同时保持数学任务 **12%** 的提升。 |
| **79** | **The Forgotten Shield: Safety Grafting in Parameter‑Space for Medical MLLMs** | **参数空间安全嫁接**：从原始基础模型抽取安全知识向量，干预微调过程；并通过 **细粒度参数搜索** 在 **安全** 与 **医学性能** 之间取得平衡。 | 在多个医学多模态 LLM 上显著提升安全基准分数（≈9‑10/10），而医学任务损失 ≤ 2%。 |
| **64** | **K2‑V2: A 360‑Open, Reasoning‑Enhanced LLM** | 通过 **全栈开放**（模型权重、训练历史、数据排版）以及 **推理‑中心化** 预训练，构建 **可审计** 的开放模型，以促进社区在安全/可解释等方向的二次开发。 | 在多项推理基准上接近 **Qwen‑3‑235B**，为后续安全研究提供实验平台。 |

### 2.3 亮点与趋势
- **统一的安全评估框架**（RobloxGuard‑Eval）正逐步成为标准，后续工作多会围绕同一 benchmark 进行横向比较。
- **知识局部化**（SGTM）与 **记忆删除**（Unlearning）已经从“数据过滤”阶段迈向 **参数子空间** 控制，这为 **可逆性** 与 **审计** 奠定了理论基础。
- **RLHF 产生的多样性缺失** 被 **α‑divergence** 重新诠释，说明在微调阶段兼顾 **覆盖** 与 **精度** 已有可行方法。
- **安全与功能的双向兼容**（如混合训练、参数‑空间嫁接）表明未来的大模型安全实现不需要在性能上做“牺牲”，而是通过 **多任务协同** 与 **层级约束** 达成。

---

## 3. 可解释性、可信推断与模型压缩

### 3.1 共性概述
- **目标**：提升解释的 **保真度**（高忠实度）、 **可解释性**（结构化、可视化）以及 **不牺牲性能**。
- **技术手段**：① 张量代数化的 **高阶交互指标**（IT‑SHAP）② **深度证据学习**（Credal/Interval）③ **局部非线性 surrogate**（MARS + N‑ball）④ **稀疏注意力**（Post‑training）⑤ **KV‑cache 低秩压缩**（KQ‑SVD）。
- **评估**：通过 **RMSE / MAE** 对解释误差、 **OOD 检测** 成功率、 **注意力稀疏度** 与 **推理路径完整性** 等指标量化。

### 3.2 论文细节

| # | 论文标题 | 方法核心 | 关键结果 |
|---|----------|----------|----------|
| **3** | **Interaction Tensor SHAP** | 将 **Shapley‑Taylor Interaction Index (STII)** 用 **Tensor Train** 表示，利用离散有限差分的 **多线性结构** 把高阶交互的 **权重张量** 明确化；证明在 **Tensor Train** 下可在 **NC²** 并行复杂度内计算，否则 **#P‑hard**。 | 提供 **精确** 与 **可并行** 的高阶交互解释计算方案，理论上划定可行边界。 |
| **19** | **Credal and Interval Deep Evidential Classifications** (CDEC / IDEC) | 通过 **信念函数** 与 **置信区间** 同时估计 **epistemic** 与 **aleatoric** 不确定性；在 **MNIST / CIFAR‑10/100** 与 **OOD** 数据上实现 **state‑of‑the‑art**
