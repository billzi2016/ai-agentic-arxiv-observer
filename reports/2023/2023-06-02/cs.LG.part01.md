# 2023-06-02 · cs.LG · Part 1/1

> 论文数：83 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑06‑02 cs.LG 每日研究动态报告**  
（共 83 篇论文，全部基于摘要原文整理；未出现的内容一律不予推断）

---

## 1️⃣ 本日热点研究方向概览  

| 序号 | 关键词 / 研究主题 | 关联论文（标题） |
|------|----------------|-------------------|
| 1 | **因果可分离表示 / 独立因果机制** | 1、13 |
| 2 | **半监督学习 → 放宽无标签数据分布假设** | 2 |
| 3 | **离线/在线Bandits 与贝叶斯后悔最小化** | 3 |
| 4 | **异构联邦学习（特征异构、模型融合、共识图）** | 4、13、19、20、21、26、41、46 |
| 5 | **受限观测的强化学习（延迟/缺失、无界状态、稳定性）** | 5、10、30、71、77 |
| 6 | **数据/模型高效化（Coreset、低秩、梯度稀疏、分布式GNN）** | 6、34、35、38、42、44、48、55、59、61、62、65、71 |
| 7 | **图神经网络 (GNN) 结构差异、鲁棒性、解释性、加速** | 12、14、16、22、36、57、70、82、83 |
| 8 | **多模态学习可信度校准** | 8 |
| 9 | **对抗训练与鲁棒性理论** | 9、25、27、34 |
| 10| **Transformer 在特殊领域的迁移（ECG、时序、药物、分子）** | 7、33、59、80 |
| 11| **主动学习 / 人机交互新范式** | 11、78 |
| 12| **隐私保护生成模型（Diffusion、LLM、知识蒸馏）** | 15、52、67 |
| 13| **强化学习的超参数调优与自动化** | 17、28、53 |
| 14| **公平性 / 偏见审计在医学 / 金融** | 18、44、58 |
| 15| **生成模型与判别模型的融合（GAN‑Discriminator 指导 Diffusion）** | 48 |
| 16| **可解释/可解释AI（XAI）在医学、图网络等）** | 31、50、60、73、83 |
| 17| **多目标/多任务学习的算法创新** | 28、60、74 |
| 18| **能源/边缘计算优化（DVFS、硬件加速）** | 63、57 |
| 19| **生物信息与化学领域的机器学习（分子、晶体、石油）** | 23、40、45、51、53、65、71 |

---

## 2️⃣ 代表性工作概述  

### 2.1 因果可分离表示（ICM‑VAE）  
**论文 1**：《Learning Causally Disentangled Representations via the Principle of Independent Causal Mechanisms》  
- **核心贡献**：从 **独立因果机制 (Independent Causal Mechanisms, ICM)** 的视角重新定义因果可分离性，并提出 **ICM‑VAE** 框架。  
- **方法亮点**：使用 **flow‑based diffeomorphic 函数** 将噪声映射到潜在因果变量；引入 **因果可分离先验**（由辅助标签学习）约束潜在结构。  
- **理论保障**：证明因果因素与机制在 **置换 + 元素级再参数化** 下可辨识。  
- **实验**：在合成/真实数据上展示高因果因子分离度、对干预的鲁棒性以及可进行 **反事实生成**。

### 2.2 放宽无标签数据假设的半监督学习（UnMixMatch）  
**论文 2**：《Scaling Up Semi-supervised Learning with Unconstrained Unlabelled Data》  
- **核心贡献**：突破传统半监督学习要求 **标记/未标记同分布** 的限制，能够利用 **自由生活** 的大规模未标记数据。  
- **三大模块**：① 硬数据增强的 **监督学习器**（强正则化）；② **对比一致性正则化** 抽取未标记数据的潜在表示；③ **自监督损失** 增强表征学习。  
- **实验结果**：在四个常用数据集上提升 **4.79%** 超过现有方法，且通过消融实验证实每个模块的贡献。

### 2.3 可信度校准的多模态学习（CML）  
**论文 8**：《Calibrating Multimodal Learning》  
- **问题**：现有多模态分类模型在 **缺失或受损模态** 时预测置信度反而升高，导致可靠性差。  
- **提出**：**CML 正则**（Confidence should not increase when a modality is removed），通过在训练时强制置信度随模态缺失单调下降。  
- **兼容性**：可直接嵌入现有模型，实验表明在 **置信度校准、分类准确率、鲁棒性** 三方面均有提升。

### 2.4 联邦学习中的特征异构与共识图（Feature‑Fusion + Consensus Graph）  
**论文 4**：《Federated Learning of Models Pre‑Trained on Different Features with Consensus Graphs》  
- **场景**：分布式感知系统中不同传感器拥有 **不同视角/模态**（异构特征），传统 FL 强制模型同构导致性能受限。  
- **技术**：① **特征对齐**：学习跨客户端的特征对应关系；② **共识图**：捕获局部特征空间的高阶交互并进行聚合。  
- **实证**：在 **电网、交通网络** 真实时序数据上显著提升预测性能。

### 2.5 对抗训练理论与鲁棒过拟合（CGRO）  
**论文 9**：《On the Clean Generalization and Robust Overfitting in Adversarial Training from Two Theoretical Views》  
- **现象**：对抗训练在 **干净数据** 上仍可保持较好泛化，但 **鲁棒误差** 与 **干净误差** 之间出现明显 **鲁棒过拟合**（CGRO）。  
- **两视角**：① **表示复杂度**：在二分类、分离数据集下，仅需 **O(N·D)** 额外参数的 ReLU 网络即可实现 CGRO；② **训练动力学**：在结构化数据上，两层卷积网络呈现 **三阶段相变**，最终收敛到 **鲁棒记忆** 区导致 CGRO。  
- **实验**：在真实图像数据集上验证理论预测。

### 2.6 多模态生成模型的隐私蒸馏（Privacy Distillation）  
**论文 15**：《Privacy Distillation: Reducing Re-identification Risk of Multimodal Diffusion Models》  
- **目标**：在 **文本‑图像** 生成模型的分享过程中防止 **可识别信息泄露**。  
- **步骤**：① 在真实数据上训练 **扩散模型**；② 生成 **合成数据** 并过滤高重识别风险实例；③ 用过滤后的合成数据再训练第二个 **扩散模型**。  
- **结果**：合成模型在保持下游任务性能的同时显著降低 **重识别风险**。

### 2.7 低秩训练的正交约束（Robust Low‑Rank）  
**论文 34**：《Robust low-rank training via approximate orthonormal constraints》  
- **痛点**：低秩近似可降低计算/存储，但会提升 **对抗脆弱性**（奇异值爆炸）。  
- **创新**：在低秩流形上加入 **近似正交约束**，保持 **良好条件数**，从而兼顾 **效率** 与 **鲁棒性**。  
- **理论**：证明在存在高性能低秩子网络时，该方法能很好逼近全模型。  
- **实验**：在多项任务中对比传统低秩方法，展示 **无精度损失** 且 **对抗鲁棒性提升**。

### 2.8 Transformer‑based 时序模型的稀疏路径假设（SSA）  
**论文 59**：《The Information Pathways Hypothesis: Transformers are Dynamic Self‑Ensembles》  
- **假设**：Transformer 的 **稠密自注意力** 中仅有少数 **信息通路** 对最终性能至关重要，且这些通路随输入动态变化。  
- **方法**：提出 **Stochastically Subsampled self‑Attention (SSA)**，在训练期间随机抽样子集实现 **4–8×** 的记忆/计算压缩，同时 **正则化** 效果提升。  
- **实验**：在 NLP、CV、图学习等多任务上均取得 **更好泛化** 与 **显著加速**。

### 2.9 联邦学习中的知识编辑与可编辑学习（FEL）  
**论文 26**：《On Knowledge Editing in Federated Learning: Perspectives, Challenges, and Future Directions》  
- **概念**：将 **增量学习** 与 **可编辑学习（知识增删）** 融合到联邦场景，提出 **Federated Editable Learning (FEL)** 框架。  
- **内容**：系统性梳理 **忘记（unlearning）** 与 **知识增强** 方法，指出 **通信、隐私、异构性** 等挑战并给出未来研究方向。

### 2.10 训练‑推理协同的 Edge‑Cloud 动态电压频率调度（DVFO）  
**论文 63**：《DVFO: Learning‑Based DVFS for Energy‑Efficient Edge‑Cloud Collaborative Inference》  
- **目标**：在 **边缘‑云协同推理** 中同时调度 **CPU/GPU/内存频率** 与 **特征切片 off‑loading**，实现 **能耗降低 33%**、**延迟缩短 28–59%**，且精度损失 ≤ 1%。  
- **技术**：采用 **深度强化学习**（DRL）+ **思考‑同时‑移动（thinking‑while‑moving）** 策略 + **空间‑通道注意力** 提取次要特征用于 off‑load。

---

## 3️⃣ 细分主题及每篇论文核心要点  

下面按主题对全部 83 篇论文进行归类，每篇均给出 **任务场景、方法特点、实验/评价关键点**，供读者快速把握每篇贡献。

### 3.1 因果表示与因果学习  
| 编号 | 题目 | 任务 | 关键方法 | 实验/结果 |
|------|------|------|----------|-----------|
| 1 | Learning Causally Disentangled Representations via the Principle of Independent Causal Mechanisms | 学习因果可分离的潜在表征 | ICM‑VAE：flow‑based diffeomorphic 映射 + 因果 disentanglement prior | 可辨识性理论证明；高因果因子分离度、对干预鲁棒 |
| 13 | Federated Learning Games for Reconfigurable Intelligent Surfaces via Causal Representations | RIS 相位配置（通信）跨环境的 federated 学习 | 基于 **Invariant Risk Minimization (IRM)** 的 **FL‑Games**；学习 **不变因果表示** | 与基线相比在 OOD 环境提升 **15%** 预测准确率 |

### 3.2 半监督学习 & 无约束未标记数据  
| 编号 | 题目 | 任务 | 方法 |
|------|------|------|------|
| 2 | Scaling Up Semi‑supervised Learning with Unconstrained Unlabelled Data | 放宽同分布假设的半监督学习 | **UnMixMatch**：监督学习 + 对比一致性 + 自监督 |
| 49 | An Adaptive Method for Weak Supervision with Drifting Data | 非平稳弱监督标签来源的自适应窗口估计 | 动态窗口自适应，理论保证近似最优 |


### 3.3 强化学习（RL） 与决策理论  

| 编号 | 题目 | 场景 | 创新点 |
|------|------|------|--------|
| 5 | Efficient Reinforcement Learning with Impaired Observability | 延迟/缺失状态观测 | 给出 **\tilde O(√poly(H)SAK)** 的上下界，证明在观测受限条件下仍可有效学习 |
| 10 | Symmetric Replay Training | 组合优化中的 DRL 样本效率 | **SRT**：利用高奖励样本的对称路径进行 replay，无额外交互 |
| 17 | Hyperparameters in Reinforcement Learning and How To Tune Them | RL 超参数调优 | 将 **AutoML** 的最佳实践引入 RL；系统实验显示自动调优优于手工调优 |
| 30 | ReLU to the Rescue: Improve Your On‑Policy Actor‑Critic with Positive Advantages | 改进 **A3C** 的贝叶斯近似 | ReLU 正优势、谱归一化、Dropout 近似贝叶斯推断；显著提升 MuJoCo、ProcGen |
| 71 | Reinforcement Learning with General Utilities | 目标为函数式占用度 (general utilities) | 单循环 **归一化策略梯度** + 递归动量方差约减；对大状态‑动作空间提供 **\tilde O(ε^{-3})** 的样本复杂度 |
| 77 | Learning to Stabilize Online Reinforcement Learning in Unbounded State Spaces | 稳定性（Lyapunov）在无限状态空间 | 两步法：Lyapunov 成本形状 + 状态变换；在排队网络、信号控制中实现 **稳定且高效** 的策略 |

### 3.4 联邦学习（FL）与分布式协同  
| 编号 | 题目 | 关键问题 | 方法 |
|------|------|----------|------|
| 4 | Federated Learning of Models Pre‑Trained on Different Features with Consensus Graphs | 特征异构 + 本地模型融合 | **特征对齐 + 共识图** |
| 13 | Federated Learning Games for RIS | 环境异质性 | **IRM + FL‑Games** |
| 19 | Federated Domain Generalization: A Survey | **FDG** (联邦
