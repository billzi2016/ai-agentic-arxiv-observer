# 2026-04-05 · cs.LG · Part 1/1

> 论文数：44 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑04‑05 cs.LG 研究动态报告  
（共 44 篇论文，约 7 千字）

> **说明**：本报告严格依据摘要内容撰写，未对未出现的信息进行推断。所有模型、数据集、方法名称均保留英文原词。为方便非专业读者，报告在每个技术要点后加入科普解释，尽量做到“看得懂、记得住”。

---

## Ⅰ 热点方向概览

| 序号 | 方向 | 关键技术/概念 | 涉及篇数 |
|------|------|--------------|----------|
| 🔥 **1** | **基础模型的可靠性与可解释性** | 代码生成测试一致性 (ACES)、噪声标签鲁棒学习 (OLR)、几何对齐税 (Geometric Alignment Tax)、不确定感知的临床基础模型 (Uncertainty‑Aware FM)、多模态生存预测校准 (Cancer‑Survival), 目标对齐的可验证解释 (ViTaX), 基因组模型的熵上限 (Genomics entropy) | 8 |
| 🔥 **2** | **大模型推理/推断效率** | 超低位宽二值化 Transformer (BWTA)、混合精度 MXFP 注意力 (DMA)、受约束的投机采样 (Cactus)、剪枝‑量化‑蒸馏流水线 (Prune‑Quantize‑Distill) | 4 |
| 🔥 **3** | **生成式科学模型** | 结构预训练的 MD 轨迹生成 (Structure‑Pretraining MD)、物理敏感核的深度前向模型 (Sensitivity Kernels)、AI 代理的演化信息环境基准 (ClawArena)、激光粉床熔融缺陷图谱检索 (LPBF graph retrieval)、有向无环 GAN 框架 (DAGAF)、径向‑角度流匹配 (RAFM) | 6 |
| 🔥 **4** | **贝叶斯采样与双层优化的理论进展** | 多速率 SVGD (Multirate‑SVGD)、随机双层优化的稳定性分析 (SBO Stability)、谱路径回归 (Spectral Path Regression) | 3 |
| 🔥 **5** | **评估指标与数据泄漏** | JKGE_ss（考虑非平稳性的水文模型指标）、LDA 冻结特征的再评估、数据泄漏影响实验 (Leakage Types) | 3 |
| 🔥 **6** | **约束/多目标控制** | 受罚 Whittle 指数 (POW) 解决 Restless Bandits、子空间控制 (SIFT) 进行模型约束蒸馏、MoE 路由三阶段训练分析 | 3 |
| 🔥 **7** | **行业/应用驱动的机器学习** | 预警与治理的水质 E. coli 预测、EEG 图像分类与 LSTM 合成数据、流体控制的 ROM‑DRL、EL‑Niño跨域预测、锯木厂选址决策 (LB‑MCDM)、非参数高斯 Copula 教育数据生成、PM2.5 空气质量映射、无损压缩 StateSMix | 9 |

> **整体趋势**  
1. **可靠性成为模型研发的第一要务**：从代码生成测试的 LOO‑AUC、到多模态生存模型的校准、再到基因组模型的熵瓶颈，研究者正系统化地把“正确性”和“可信度”写进算法设计与评估中。  
2. **极端低位宽推理与硬件协同**：BWTA、DMA、Cactus 等工作展示了“硬件‑算法共同设计”已从概念走向可部署，实现了 10‑30× 的推理加速。  
3. **科学数据的生成式建模正从“纯黑盒”转向“物理感知”**：MD 轨迹、敏感核、径向‑角度流匹配等方法在保持高质量生成的同时，能够恢复或逼近底层物理导数。  
4. **贝叶斯采样与双层优化的细粒度理论**：多速率 SVGD 与 SBO 稳定性提供了对高维、层次化后验的更细致控制，为元学习、超参数调优提供了更稳健的数值工具。  
5. **约束/公平与多任务调度的算法创新**：POW、SIFT、APPA、MoE 训练三阶段等，均围绕“在保持主任务性能的同时满足额外约束（能耗、隐私、跨群体公平）”展开。  

---

## Ⅱ 代表性工作细节（按热点方向逐篇展开）

### 1️⃣ 基础模型的可靠性与可解释性

| # | 论文 | 核心贡献 | 方法亮点 | 任务/数据 | 实验要点 |
|---|------|----------|----------|------------|----------|
| **3** | **ACES** – *Leave‑One‑Out AUC Consistency for Code Generation* | 把 **测试用例的区分能力** 而非数量视作评分依据，提出 **LOO‑AUC** 作为理论度量，基于二元通过矩阵直接计算权重。 | 两种实现：**ACES‑C**（闭式权重）与 **ACES‑O**（迭代优化 LOO‑AUC），均无需额外模型或大量计算。 | LLM 生成代码 + 自动生成单元测试；评估 Pass@k。 | 在多个代码生成基准上实现 **state‑of‑the‑art** Pass@k，且计算开销几乎可以忽略。|
| **9** | **Can LLMs Learn to Reason Robustly under Noisy Supervision?** | 系统化分析 **RLVR**（强化学习带可验证奖励）中的噪声标签，提出 **Online Label Refinement (OLR)**，在训练时通过多数投票的 rollout 成功率动态纠正标签。 | - 早期阶段噪声样本仍能学习；- 通过“正斜率 + 稳定性”两条件自动触发标签修正。 | 数学推理基准（AIME、AMC、MATH‑500、Minerva、Olympiad）以及 OOD 任务 (ARC‑c、GPQA‑diamond、MMLU‑pro)。 | 在噪声比例 0.1‑0.9 下，平均提升 **3.3‑4.6%**，证明 OLR 对 **inactive** 与 **active** 噪声均有效。|
| **16** | **The Geometric Alignment Tax** | 揭示 **离散化 (tokenization)** 对连续空间表征的几何损伤，提出 **Geometric Alignment Tax** 量化这种代价。 | 通过 **rate‑distortion** 与 **MINE** 评估 14 种生物学基础模型的几何失配，发现 **局部‑全局解耦**、**表征压缩** 与 **几何空洞** 三大失效模式。 | 合成动力系统 + 14 生物学基础模型（DNA、蛋白质）。 | 实验证明：使用连续头部而非交叉熵可将几何失真降低 **8.5×**；但更细的离散码本(即码字数增多) 反而会恶化几何结构。|
| **17** | **Uncertainty‑Aware Foundation Models for Clinical Data** | 将患者表征从点嵌入升至 **分布**（set‑valued），利用 **epistemic uncertainty** 来捕捉缺失/不完整的临床测量。 | - 多模态编码器 + **自监督重构 + 对比对齐 + 分布正则化**。<br>- 强制不同视角（缺失子集）产生相同分布，提升一致性。 | 多源临床数据（电子病历、影像、实验室指标）。 | 在多任务临床评估中，提高 **预测性能、缺失鲁棒性、置信度校准**，证明“不确定感知”是医用大模型的关键 inductive bias。|
| **25** | **Good Rankings, Wrong Probabilities: Calibration Audit of Multimodal Cancer Survival Models** | 首次对 **多模态癌症生存模型** 进行 **1‑校准** 检验，发现 C‑index 高的模型往往 **概率预测严重失准**。 | - 直接评估离散时间生存输出；<br>- 对风险分数进行 **Breslow** 重建；<br>- 用 **Platt scaling** 进行后处理降低校准误差。 | TCGA 5 种癌症、3 种模型（MCAT 等），共 290 折。 | 166/290 折 **拒绝** 1‑校准；后处理可将 MCAT 的 5/5 折失效降至 2/5，提示 **仅靠 C‑index** 不能评估临床可用性。|
| **29** | **APPA** – *Adaptive Preference Pluralistic Alignment for Fair Federated RLHF* | 在 **联邦 RLHF** 场景下实现 **多群体公平**：动态加权不同群体的奖励，既不泄露原始偏好数据，也能提升最弱群体的对齐效果。 | - 基于历史对齐奖励 **自适应重加权**；<br>- 与 **PPO** 结合，实现 **FedRLHF**。 | 全球问答基准 (GLOBALQA、OQA) + 三种 LLM（Gemma‑2 2B、Llama‑3.2 3B、Qwen‑3 0.6B）。 | 相比平均聚合提升 **最差组** 28%；整体对齐仍优于极端 **min** 聚合。|
| **30** | **Entropy, Disagreement, and the Limits of Foundation Models in Genomics** | 揭示 **基因组序列的高熵** 导致模型输出近乎均匀、不同模型之间高不一致，说明单纯自监督对 DNA 的学习能力受限。 | - 训练同构模型（文本 vs DNA）并比较 **输出熵、模型间分歧、Fisher 信息流**。<br>- 发现 DNA 模型的 Fisher 信息集中在嵌入层，未能有效捕获 **跨 token 关系**。 | 文本与 DNA 序列数据。 | 实验证明：即便架构、训练规模相同，DNA 模型的 **预测分布** 仍远比文本模型 “flat”，暗示需要 **跨模态/跨任务** 的新训练目标。|
| **41** | **Learning Stable Predictors from Weak Supervision under Distribution Shift** | 将 **监督漂移 (supervision drift)** 定义为 **P(y|x,c)** 在不同上下文之间的变化，利用 CRISPR‑Cas13d 实验数据构建 **跨细胞系、跨时间** 的弱标签基准。 | - 采用线性/树模型对弱标签学习效果进行 **R² 与 Spearman** 评估；<br>- 对比 **跨域** 与 **跨时间** 的转移表现。 | 两个人类细胞系的转录组数据 + 多时间点。 | 跨细胞系仍保持正相关 (ρ≈0.4)；**跨时间** 完全崩溃 (ρ≈0)，说明**监督漂移**是导致转移失败的主要因素，提示在部署前需要检测 **特征‑标签稳定性**。|
| **42** | **Towards Verified and Targeted Explanations through Formal Methods** | 首创 **ViTaX**：在给定 **目标类 t** 的情况下，正式证明 **特定特征子集** 的 **ε‑鲁棒性**（防止 y→t 转移），并输出最小可解释特征集合。 | - 将 **目标导向的半事实解释** 转化为 **约束优化 + 可达性分析**；<br>- 兼顾 **解释紧凑** 与 **形式化保证**。 | MNIST、GTSRB、EMNIST、TaxiNet。 | 与传统 XAI 方法比较，ViTaX 在 **解释精度** 上提升 >30%，且提供 **数学保证**。|

#### 小结
- **评估维度多样化**：从 **LOO‑AUC**、**1‑校准**、**几何对齐税** 到 **正式化解释**，研究者正从单一的准确率/损失转向多角度、可度量的可信度评估。  
- **方法共性**：大多采用 **二级/二层结构**（例如：先对整体打分再用 LOO 评估、先学习整体分布再进行局部校准），体现“先粗后细、先全局后局部”的设计思路。  
- **差异亮点**：ACES 侧重 **代码生成测试** 的内部一致性；OLR 关注 **噪声标签的在线纠正**；Geometric Alignment Tax 关注 **离散化的几何代价**；ViTaX 提供 **形式化安全解释**，三者分别对应 **软件工程、机器学习鲁棒性、模型可验证性** 三大子领域。

---

### 2️⃣ 大模型推理/推断效率（硬件‑算法协同）

| # | 论文 | 关键技术 | 效率提升 | 主要实验平台 |
|---|------|----------|----------|---------------|
| **5** | **Diagonal‑Tiled Mixed‑Precision Attention (DMA)** | 使用 **MXFP (microscaling floating‑point)** 低位宽格式，在 **Triton** 中实现 **对角块混合精度** 计算核。 | 在 **NVIDIA B200 GPU** 上保持生成质量，**显著加速**（具体加速倍数未报，但显著） | LLM 推理 |
| **6** | **BWTA** – *Binary Weights & Ternary Activations* | 通过 **零点失真分析** 设计 **二值权重/三值激活** 方案；训练阶段采用 **Smooth Multi‑Stage Quantization**；推理阶段提供 **专用 CUDA MatMul**。 | 在 **NVIDIA GPU** 上实现 **16‑24×** 的 **kernel‑level** 加速，**216‑330 tokens/s** 的 **端到端** 提速；显存占用大幅降低。 | BERT、GLUE、LLM |
| **36** | **Cactus** – *Constrained Acceptance Speculative Sampling* | 将 **投机采样** 视为 **约束优化**，在保证与校验模型分布 **受控偏离** 的前提下提升 **接受率**。 | 在多基准上实现 **更高接受率** 且不显著牺牲质量；具体提升依赖于 **acceptance‑rate vs. KL‑bound** 的平衡。 | 各类 Auto‑Regressive LLM |
| **37** | **Prune‑Quantize‑Distill** | **顺序** : ① **
