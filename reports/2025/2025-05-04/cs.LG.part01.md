# 2025-05-04 · cs.LG · Part 1/1

> 论文数：33 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑05‑04  cs.LG 当日研究动态报告**  
（共 33 篇论文，全文基于摘要信息撰写，未进行任何捏造或推断）

---

## 一、语言模型（LLM）可控性与校准  
这是当日最为聚焦的热点之一，围绕 **“如何在保持语言质量的前提下，对生成的属性进行精细调控、以及对对齐后模型的置信度进行校正”** 展开。

| 编号 | 核心贡献 | 方法要点 | 任务场景 | 关键实验/结果 |
|------|----------|----------|----------|----------------|
| **[1] Semantic Probabilistic Control of Language Models** | 提出一种利用**序列级验证器梯度**对 LM 进行**概率层面的语义控制**的框架。 | - 通过 verifier 的梯度构造 **局部 LM 分布**（语义相似句子）<br>- 计算 **期望句子嵌入**，进而估计满足约束的概率并反馈到 **next‑token 分布** 中。 | 控制 **toxicity、sentiment、topic‑adherence** 等非词汇层面的属性。 | 在三类控制任务上实现 **>95%** 满足约束，同时保持文本质量不下降。 |
| **[5] Restoring Calibration for Aligned Large Language Models** | 分析 **偏好对齐导致的校准退化**（over‑confidence），并提出**校准感知微调**方案。 | - 通过 **Expected Calibration Error (ECE)** 将模型划分为 **calibratable** 与 **non‑calibratable** 两个 regime。<br>- 对前者使用 **domain‑specific fine‑tuning**；对后者引入 **EM‑algorithm‑based ECE 正则化**。 | 大型语言模型在 **人类偏好对齐** 后的 **可信度校准**。 | 实验表明在多个基准上显著降低 ECE，且在 **非校准 regime** 中仍保持或提升原有下游性能。 |
| **[31] Dialz: A Python Toolkit for Steering Vectors** | 发布 **Dialz** 工具箱，支持 **steering vectors**（激活层向量）在 **开源 LLM** 上的快速实验。 | - 模块化实现：对比数据集生成、向量计算、应用与可视化。<br>- 示例展示通过 **steering vectors** 减少有害输出（如刻板印象）。 | 为 **安全、可解释的生成** 提供 **微调之外的轻量化手段**。 | 代码、教程及对主流开源模型的兼容性已全量开源，方便社区快速上手。 |

**共性与趋势**  
- **梯度/微分信息的利用**（如 [1] 中的 verifier 梯度）正成为实现 **非词汇约束** 的关键技术。  
- 校准研究从 **对齐阶段的副作用** 入手，提出 **基于误差正则化的细粒度微调**（[5]），预示以后对齐与可靠性会更加兼顾。  
- 开源 **工具箱**（Dialz）表明 **社区生态** 正在快速形成，为 **安全、可控 LLM** 的落地提供基础设施。

---

## 二、LLM 计算效率与量化  

| 编号 | 核心贡献 | 方法要点 | 任务场景 | 关键实验/结果 |
|------|----------|----------|----------|----------------|
| **[23] An Empirical Study of Qwen3 Quantization** | 系统评估 **Qwen3** 在 **1–8 位** 低比特量化下的性能保持情况。 | - 复现 5 种 **后训练量化**（PTQ）技术。<br>- 在多数据集上对 **语言理解**、**生成** 任务进行对比。 | 将 **大规模 LLM** 部署到 **资源受限** 环境。 | 中等比特（4–6 位）仍保持竞争性能；**极低比特（≤2 位）** 在语言任务上出现明显退化，提示量化仍有瓶颈。 |
| **[24] Practical Efficiency of Muon for Pretraining** | 证明 **Muon**（二阶优化器的最简实现）在 **大批量训练** 中能够 **超越 AdamW** 的数据效率。 | - 结合 **maximal update parameterization (muP)** 实现 **跨模型/跨规模的超参数迁移**。<br>- 提出 **telescoping algorithm** 对 muP 误差进行统一校正。 | 大规模模型（至 **40 亿参数**）的 **预训练**。 | 在相同计算资源下，Muon 在 **批量大小远超临界批量** 时仍保持更低的训练误差，且整体资源占用仅略高于 AdamW。 |

**共性与趋势**  
- **高效训练** 与 **后训练压缩** 同时受到关注，说明 **大模型的可部署性** 已成为主流需求。  
- **二阶优化**（Muon）与 **参数化技巧**（muP）结合为 **大批量、跨模型** 训练提供了新思路。  
- **低比特量化** 的实验结果提示 **模型结构和优化器** 的协同改进是突破极低位宽的关键。

---

## 三、时间序列预测与多模态融合  

| 编号 | 核心贡献 | 方法要点 | 任务场景 | 关键实验/结果 |
|------|----------|----------|----------|----------------|
| **[2] EnsembleCI: Ensemble Learning for Carbon Intensity Forecasting** | 提出 **EnsembleCI**：基于 **加权子学习器** 的 **自适应区域化** 能源碳强度预测框架。 | - 多子模型并行预测后 **加权融合**。<br>- 自动识别 **区域特征**，提升解释性。 | 电网 **碳强度**（Carbon Intensity）短期/长期预测。 | 在 11 个区域网格上 **MAPE** 均优于 CarbonCast，平均提升 **19.58%**，且 **跨区域方差** 明显下降。 |
| **[6] CASA: CNN Autoencoder-based Score Attention for Efficient Multivariate Long‑term Time‑series Forecasting** | 将 **CNN Autoencoder** 与 **Score Attention** 结合，提供 Transformer‑agnostic 加速模块。 | - 通过 **autoencoder** 降维生成 **分数注意力权重**，显著降低内存。<br>- 可直接插入任意时间序列 Transformer。 | 多变量 **长期预测**（天气、交通等）。 | 在 8 个真实数据集上 **计算资源下降 77.7%**，**推理加速 44%**，并在 **87.5%** 的指标上居首位。 |
| **[18] Efficient Multivariate Time Series Forecasting via Calibrated Language Models with Privileged Knowledge Distillation** | 引入 **TimeKD**：把 **校准语言模型（CLM）** 作为跨模态 **教师**，通过 **特权知识蒸馏（PKD）** 训练高效 **学生模型**。 | - 教师模型使用 **ground‑truth prompt**（LUPI 思想）。<br>- **Subtract‑Attention (SCA)** 精炼跨模态表示。<br>- **PKD** 包括 **相关性蒸馏** 与 **特征蒸馏**。 | 将 **LLM** 的富语义知识引入 **多变量预测**，提升效率。 | 实验显示在真实时序数据上 **预测精度提升**，且 **推理成本显著降低**（相较于直接 LLM 推理）。 |

**共性与趋势**  
- **模型‑无关加速模块**（CASA）与 **跨模态教师‑学生框架**（TimeKD）表明 **强化多模态知识融合** 与 **资源高效化** 正在同步演进。  
- 对 **区域/领域特性** 的自适应（EnsembleCI）仍是提升 **预测鲁棒性** 的关键路径。

---

## 四、图神经网络（GNN）与图学习  

| 编号 | 核心贡献 | 方法要点 | 任务场景 | 关键实验/结果 |
|------|----------|----------|----------|----------------|
| **[7] Wide & Deep Learning for Node Classification** | 将 **Wide & Deep** 结构引入 GCN，提出 **GCNIII**，并结合 **LLM** 进行 **节点特征工程**。 | - 三大技术：**Intersect memory**, **Initial residual**, **Identity mapping**。<br>- 使用 **LLM** 生成跨域节点特征。 | 半监督/全监督 **节点分类**，尤其在 **异质图** 上。 | 实验显示 GCNIII 在 **过拟合 vs 过泛化** 之间取得更好平衡，且在跨域任务上受 LLM 特征提升明显。 |
| **[9] GraphPrompter: Multi‑stage Adaptive Prompt Optimization for Graph In‑Context Learning** | 为 **图 In‑Context Learning** 设计 **三阶段自适应 Prompt 优化** 流程。 | 1. **Prompt Generator**：重构层突出关键信息边。<br>2. **Prompt Selector**：基于 **k‑NN** 与预训练选择层筛选样本。<br>3. **Prompt Augmenter**：缓存替换策略提升泛化。 | 在 **未知图** 上无需微调即可适配下游任务。 | 在所有实验设置下 **相较 SOTA** 提升 **>8%**。 |
| **[17] GRAIL: Graph Edit Distance and Node Alignment Using LLM‑Generated Code** | 首次将 **LLM + 自动 Prompt 调优** 用于 **图编辑距离（GED）** 近似求解。 | - LLM 生成 **计算 GED 的程序**（而非直接预测）。<br>- 自动 Self‑evolution，无需标注 GED 数据。 | GED 近似、跨域 **图相似度** 计算。 | 在 7 个数据集上 **预测质量** 超越 SOTA 神经/非神经方法，且 **跨域泛化** 明显。 |
| **[27] RISE: Radius of Influence based Subgraph Extraction for 3D Molecular Graph Explanation** | 为 **3D GNN** 设计解释方法，利用每个节点的 **影响半径** 将子图局部化。 | - **Radius of Influence** 定义空间邻域。<br>- 只在该局部子图上解释，提高解释的 **物理合理性**。 | 解释 **3D 分子 GNN** 的预测（药物发现等）。 | 实验证明在 3D 分子任务上可提供更具 **结构解释性** 的子图。 |

**共性与趋势**  
- **Prompt‑Driven 图学习** 正从 **参数微调** 向 **零样本适配**（GraphPrompter）转变，配合 **LLM 代码生成**（GRAIL）形成新范式。  
- **解释性**（RISE）与 **跨域泛化**（GRAIL）共同凸显 **可解释、可迁移** 的需求。  
- 在 **节点分类** 场景，引入 **Wide & Deep** 与 **LLM 生成特征**（GCNIII）说明 **跨模态特征融合** 正快速渗透到 GNN 领域。

---

## 五、强化学习、因果发现与决策理论  

| 编号 | 核心贡献 | 方法要点 | 任务场景 | 关键实验/结果 |
|------|----------|----------|----------|----------------|
| **[3] D3HRL: A Distributed Hierarchical Reinforcement Learning Approach Based on Causal Discovery and Spurious Correlation Detection** | 将 **因果发现** 与 **层次 RL** 结合，解决 **延迟效应** 与 **伪相关**。 | - **分布式因果发现** 学习跨时间跨度的因果链。<br>- **条件独立性检验** 剔除伪相关。<br>- 循环 **构建/训练层次策略**。 | 2D‑Minecraft、MiniGrid 等 **长时程决策** 环境。 | 在两类任务上显著提升对 **延迟效应** 的敏感性，成功恢复真实因果关系，决策更可靠。 |
| **[15] SkillMimic‑V2: Learning Robust and Generalizable Interaction Skills from Sparse and Noisy Demonstrations** | 针对 **RL from Interaction Demonstrations**（RLID）中的 **噪声与稀疏** 问题，提出 **数据增强** 与 **自适应轨迹采样**。 | - **Stitched Trajectory Graph (STG)**：发现演示之间潜在转移。<br>- **State Transition Field (STF)**：在邻域状态中建立连续轨迹。<br>- **Adaptive Trajectory Sampling (ATS)**：动态 curriculum 生成。<br>- **Historical Encoding**：记忆依赖的技能学习。 | 交互式机器人、游戏等 **交互技能** 学习
