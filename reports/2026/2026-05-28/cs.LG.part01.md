# 2026-05-28 · cs.LG · Part 1/1

> 论文数：122 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑05‑28 cs.LG 每日研究动态报告**  
（共 122 篇论文，约 13 页）

---

## 一、总体概览

| 主题 | 关键词 | 论文数 (≈) | 研究热点 |
|------|-------|------------|----------|
| **大语言模型（LLM）后训练与强化学习** | RL‑VR、RL‑2‑ML、GDSD、On‑Policy Replay、Memory‑contamination、RL‑for‑reasoning、奖励设计 | 14 | 如何在不暴露训练数据的前提下提升模型的推理、数学、代码和安全能力；探索奖励函数、RL‑2‑ML、RL‑VR 与传统 SFT 的协同效应；模型记忆污染检测。 |
| **Diffusion（扩散）语言模型的高效推理** | dLLM、BlockBatch、GDSD、Cluster‑Level Decoding、Speculative Decoding、Bastion、Fast‑dLLM | 9 | 多尺度块并行、分支‑合并、分支‑采样、树形草稿、训练‑免费解码器；显著降低 NFE（函数评估次数）与时延。 |
| **模型大小、可解释性与隐私审计** | 参数推断、Membership‑Inference、Audit‑Framework、黑盒推断、模型合并、模型溢出检测 | 12 | 通过文本记忆、音频对齐、黑盒查询等手段推断模型规模、检测训练数据泄露、评估模型合并成本、追踪可解释性（关系几何、注意力层）。 |
| **动态图、图结构学习与时空建模** | 动态图、双尺度记忆、时序建模、GNN、位置编码、图转移、图谱迁移 | 10 | 引入双尺度保留、可学习衰减核、图on‑graph 理论、位置编码稳定性；在链接预测、节点分类等任务上实现 SOTA。 |
| **多模态融合与时序预测** | 时间序列、TSFM、Multimodal‑RAG、CLIP‑Finetune、音视频‑融合、脑-EEG、脑成像、瓦片‑Encoder | 11 | 将 LLM 与数值 TSFM 结合、跨模态特征对齐、语言‑视觉‑音频统一编码、医学‑脑‑信号增强。 |
| **优化器、学习率与尺度律** | Optimizer‑dependence、S‑Adam、C‑Adam、AdamW、非平滑优化、梯度扰动、神经尺度律 | 8 | 发现优化器显著影响指数尺度律、引入局部几何不稳定度（LGI）衡量非平滑点、梯度扰动统一视角、收敛性理论。 |
| **数据价值评估与子集选择** | Vendi‑Score、子集‑价值、子模函数、矩阵谱函数、子集‑抽样 | 3 | 将 Vendi‑Score 视为子模函数、提出高效梯度‑更新的基于谱函数的子集优化算法。 |
| **可靠性与安全** | 假警报、ICU‑Alarm、调度‑奖励、语义‑安全分类、对齐‑审计、欺诈检测 | 7 | 用时间卷波‑特征+LSTM 降低ICU误报、基于跨模态对齐的安全分类、支付网络标签恢复、对抗鲁棒性。 |
| **其他创新** | 物理基础模型、血糖‑预测、脑‑EEG‑超分辨率、特征‑演化、Causal‑ILP、残差‑几何、自动‑推断、量子‑联邦学习 | 20 | 包括物理模型可迁移性、脑‑信号频率标定、整数规划的并行退火、Bayesian Inverse‑Problem、量子联邦学习等。 |

> **整体趋势**：在 LLM 与扩散模型的后训练、推理加速、模型审计方面出现强烈交叉；与此同时，图神经网络与多模态对齐的理论化进程加速；优化器与尺度律的耦合研究首次出现系统性证据；隐私、数据价值及安全审计成为“黑盒模型”研究的另一重要方向。

---

## 二、热点方向及共性分析

### 1. 大语言模型后训练与强化学习（RL‑VR / RL2ML / GDSD 等）

| 关键共性 | 说明 |
|----------|------|
| **验证奖励（Verifiable Reward）**：基于外部不可篡改的任务约束（如数学证明、程序正确性）进行奖励信号设计。| ① *When RL Suppresses Its Own Vocabulary*（[1]）通过约束满足的拼图任务构建 RLVR；② *GDSD*（[21]）直接将 advantage‑guided teacher 视为 RL 最优解；③ *RL2ML*（[97]）将 RL‑2‑ML 视为有限 rollout 的无偏估计。|
| **消除 RL 产生的“思维抑制”**：RL 可能压制探索性原语（如假设、回溯），导致推理多样性下降。| ① [1] 引入 **novelty bonus**（使用参考模型困惑度）恢复探索原语；② [58] 通过 **Numca** 与 **Hista** 改进价值估计，降低 RL 中的高方差。|
| **对齐与安全**：RL 后训练的安全性、冲突检测被显式评估。| ① *TRACER*（[19]）通过对比学习+WMA 缓解 RL 微调导致的灾难性遗忘；② *PEARL*（[42]）在教学任务中加入多目标奖励；③ *ESPO*（[67]）在数学推理中提前检测失败并截断。|
| **RL 与 SFT 的协同**：先 SFT 再 RL，或“RL‑SFT‑RL”三段式。| ① [1] 与 [22]（PostTime）均展示 **SFT → RLVR** 的两阶段流程；② [97] 通过 **RL2ML** 搭桥，使 RL 与最大似然的目标在有限 rollout 中统一。 |
| **实验规模**：多数工作聚焦 **7‑9 B** 参数模型（如 OLMo‑7B、LLaDA‑8B、Dream‑7B），表明已进入 **中等规模** 实验阶段。|

#### 代表性工作
- **[1] When RL Suppresses Its Own Vocabulary**  
  - **核心贡献**：通过 **reasoning‑primitive vocabulary** 解释拼图‑SFT 如何在无数学数据的情况下提升 OlymMATH-Hard；提出 **novelty bonus** 恢复探索原语，整体提升 `pass@32` **+7 pp**。  
  - **技术亮点**：引入 **9‑类 span classifier + motif extraction** 对 chain‑of‑thought 进行原语分解；实现 **从 16 % → 36 %** 的硬数学能力上限。
- **[21] GDSD**  
  - **核心贡献**：将 **RL 优化的逆 KL 正则** 直接转化为 **teacher‑student** 自蒸馏目标，消除 ELBO 近似偏差。  
  - **实验结果**：在 LLaDA‑8B、Dream‑7B 上 **+19.6 %** 测试准确率，且训练 reward 曲线更平稳。  
- **[67] ESPO**  
  - **核心贡献**：基于 **surrogate regret** 实时检测生成轨迹的失败点，实现 **提前终止**，在 AIME、AMC、MATH‑500 上分别提升 **1.0–2.5 %**，并节省 **>20 %** 代币消耗。  
- **[97] RL2ML**  
  - **核心贡献**：提出一族 **finite‑rollout surrogate objectives**，实现 **无偏梯度估计** 且兼顾 **ML 与 RL 的目标平衡**。  
  - **理论价值**：给出 **group‑level update scale** 与 **信息‑收益** 的闭式关系，为后续 RL‑2‑ML 设计提供统一框架。

### 2. Diffusion 语言模型（dLLM）高效解码

| 共性特征 | 说明 |
|----------|------|
| **多块尺寸并行**：不同块尺寸对应不同 KV‑cache 轨迹，利用分支‑合并（branch‑parallel）实现加速。| *BlockBatch*（[6]）通过 **confidence‑gated token merging** 同时运行 **小块** 与 **大块** 分支；*Bastion*（[54]）则在 **树形草稿** 中动态选择块‑大小。|
| **训练无关的解码**：采用 **训练‑免费** 的分支/采样策略，无需重新训练 dLLM。| *Cluster‑Level Attention‑Guided Decoding (CLAD)*（[43]）利用 **自注意力图** 估计跨簇依赖，实现 **1.7‑8.5×** 加速；*Masked Diffusion Modeling for Anomaly Detection*（[84]）提供 **forward‑only** 采样思路。|
| **RL 优化的 denoiser**：使用 **Guided Denoiser Self‑Distillation (GDSD)**（[21]）提升 dLLM 的 policy 表现。| 与 **BlockBatch** 互补，可在 **Planning/Math/Code** 任务上取得 **10–20 %** 的精度提升。|
| **显著降低 NFE**：在 3‑4 个 dLLM 与 4 个基准数据集上平均 **26.6 %** NFE 减少，整体吞吐率提升 **1.33×**（[6]）。|

#### 代表性工作
- **[6] BlockBatch**：首次把 **块大小本身** 当作 **分支维度**，在同一次前向 Pass 中并行执行 **多尺度块**，通过 **leader‑based 同步** 和 **全序列刷新** 解决 KV‑cache 不一致。实验显示 **26.6 %** NFE 减少、**1.33×** 端到端加速。  
- **[43] CLAD**：把 **高置信度 span** 视为 **cluster**，利用 **self‑attention** 计算跨簇依赖，显著提升 **并行提交** 的安全性。  
- **[54] Bastion**：提出 **budget‑aware** 的 **tree‑structured block diffusion drafting**，在 GPU 约束下动态扩展草稿树；在 4 大基准上实现 **6.61×** 加速。  
- **[21] GDSD**：通过 **逆 KL 正则** 得到 **理论最优 teacher**，实现 **likelihood‑free** 自蒸馏；在数学、代码基准上均优于 ELBO‑based 方法。

### 3. 模型规模、隐私审计与可解释性

| 共性特征 | 说明 |
|----------|------|
| **黑盒模型规模推断**：仅利用 **下一词预测** 与 **记忆度** 估计参数量。| *Inferring the Size of Large Language Models From Popular Text Memorization*（[4]）提出 **记忆准确率向量** 与 **PCA‑latent index**，实现对闭源模型的 **保守下界** 推断。|
| **黑盒成员推断**（Membership Inference）：针对 **音乐、文本、图像、表格** 等多模态数据。| *Auditing Training Data in Generative Music Models*（[3]）通过 **音乐对齐** 与 **shadow‑model** 训练审计器，达到 **98.6 %** 准确率；*A Full‑Pipeline Framework for Evaluating Membership Inference Attacks*（[27]）统一 **威胁模型**、**评价指标**，提供公开审计工具。|
| **模型合并 I/O 预算**：在 LLM 合并时，关注 **expert read‑access** 成本。| *MergePipe*（[30]）将合并视作 **expert access‑set** 预算问题，显著降低 I/O（最高 **10×**）并保持 **≤10⁻³** 参数误差。|
| **可解释性几何**：分析 **Transformer 隐状态关系几何**（rank geometry、注意力分布）。| *Relational Rank Geometry in Transformers*（[45]）通过 **Plücker sign entropy** 检测高阶 token‑关系；*Attention as In‑Context Empirical Bayes*（[15]）提供 **两阶段贝叶斯视角**。|
| **数据价值与子模函数**：Vendi‑Score 与矩阵谱函数统一视角。| *How Much Is a Dataset Worth?*（[25]）展示 **Vendi‑Score** 为 **矩阵谱子模** 的特例，提供 **O(m)** 的高效更新。|

#### 代表性工作
- **[4] Inferring Model Size**：提出 **pairwise statistical test** 与 **scaling‑law estimator**，在公开模型上验证下界准确，进而揭示行业 **“参数天花板”** 与 **“参数膨胀”** 两大策略差异。  
- **[3] Auditing Generative Music**：构建 **shadow‑model‑pair** 训练审计器，实现 **98.6 %** 成员判别；首次在 **音频** 领域展示黑盒成员推
