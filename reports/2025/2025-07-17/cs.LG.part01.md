# 2025-07-17 · cs.LG · Part 1/1

> 论文数：67 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑07‑17 cs.LG 研究动态报告**  
（共 67 篇论文，按主题归类并逐篇概括核心贡献，兼顾技术细节与科普解释）

---

## 1. 基础模型 / 大语言模型的工业化落地  

| 编号 | 论文 | 关键创新 | 任务与实验 |
|------|------|----------|------------|
| **[1] PinFM** | **PinFM: Foundation Model for User Activity Sequences at a Billion‑scale Visual Discovery Platform** | - 20 B 参数的 Transformer 预训练，专门学习**用户行为序列**；<br>- 设计 **Deduplicated Cross‑Attention Transformer (DCAT)** 以在 **600% 吞吐提升** 的同时满足 **毫秒级延迟、百万级并发** 的工业推荐需求；<br>- 通过“序列改写”让模型显式捕获 **用户序列 ↔ 候选商品** 的交互，提升新商品 20% 参与度。 | 部署在 Pinterest 超过 **5×10⁸** 用户的多场景推荐系统，线上 A/B 实验验证交互学习与吞吐提升。 |
| **[5] Survey** | **A Comprehensive Survey of Electronic Health Record Modeling: From Deep Learning Approaches to Large Language Models** | - 给出 **五大设计维度**（数据‑中心、网络结构、学习策略、多模态、LLM‑系统） 的统一 taxonomy；<br>- 系统梳理 **自监督、知识注入、LLM‑驱动临床代理** 等前沿趋势；<br>- 总结基准、可解释性、临床对齐等开放挑战。 | 以大量公开 EHR 公开数据集（MIMIC‑IV、eICU 等）为依据，提供 **公开方法表（https://survey‑on‑tabular‑data.github.io/）**，便于后续工作快速定位。 |
| **[62] Apple** | **Apple Intelligence Foundation Language Models: Tech Report 2025** | - 两款 **多语言多模态** 基础模型：① 3 B 参数 **on‑device**（KV‑cache 共享、2‑bit 量化感知训练）；② **PT‑MoE**（Track‑parallel Mixture‑of‑Experts）服务器模型，兼顾 **稀疏计算、全局‑局部注意力**；<br>- 采用 **私有云** 与 **隐私保护** 训练管线；<br>- 在 **Swift‑centric FM 框架** 中提供 **guided generation、tool calling、LoRA 微调**。 | 在公开基准（MMLU、HELM）和内部人类评估中，模型与同规模开源基线持平或超越；并已上线至 iOS、iPadOS 等设备。 |
| **[41] IRL‑LLM** | **Inverse Reinforcement Learning Meets Large Language Model Post‑Training: Basics, Advances, and Opportunities** | - 将 **IRL** 框架迁移至 LLM 对齐，系统化 **从人类反馈构建奖励模型** 的流程；<br>- 对比 **RL‑vs‑IRL** 在 LLM 任务中的差异，提供 **数据集、基准、评估指标**；<br>- 讨论 **稀疏奖励 RL** 的经验与理论启示。 | 综合 **OpenAI、Anthropic** 的公开对齐数据，给出实证分析与未来研究路线图。 |

**解读**  
- **工业级 Foundation Model** 已从视觉推荐（PinFM）拓展到 **医疗 EHR**（Survey）与 **移动端 AI**（Apple），核心在于 **超大规模预训练 + 高效微调 + 业务约束（延迟、隐私）**。  
- 伴随 **LLM 对齐** 的 IRL 研究，出现 **奖励模型构建** 与 **人类偏好** 的系统化方法论，预示 LLM 将进入更细粒度的 **任务‑层对齐** 阶段。

---

## 2. 训练动力学与理论分析  

| 编号 | 论文 | 关键理论 | 实证 |
|------|------|----------|------|
| **[2] SGD→Spectra** | **From SGD to Spectra: A Theory of Neural Network Weight Dynamics** | - 将 **SGD** 建模为 **矩阵‑valued SDE**，证明 **奇异值的平方** 服从 **Dyson Brownian Motion**；<br>- 解析出 **γ‑型稳态分布**，解释 **“bulk+tail”** 频谱结构；<br>- 提供 **SDE‑预测** 与 **实际谱演化** 的定量匹配流程。 | 在 **Transformer** 与 **MLP** 上作受控实验，展示理论预测误差 ≤ 5%。 |
| **[11] NTK‑EoS** | **Understanding the Evolution of the Neural Tangent Kernel at the Edge of Stability** | - 研究 **Edge of Stability (EoS)** 场景下 **NTK** 最大特征值的振荡；<br>- 发现 **更大学习率** 使 **NTK 主特征向量** 与 **标签向量** 对齐更强；<br>- 通过 **二层线性网络** 给出理论证明。 | 在 CIFAR‑10、ImageNet 子集的多种网络上观测，实验与理论保持一致。 |
| **[58] Low‑Frequency Bias** | **Provable Low‑Frequency Bias of In‑Context Learning of Representations** | - 提出 **双收敛 (double convergence)** 框架：隐藏表征随 **上下文** 与 **层数** 同时收敛；<br>- 证明收敛导致 **低频（平滑）** 表征偏置；<br>- 进一步解释 **对高频噪声的天然鲁棒性**。 | 在合成任务与真实语言模型（GPT‑2）上实验验证，低频偏置显著提升 OOD 表现。 |
| **[12] NAMMD** | **A Kernel Distribution Closeness Testing** | - 为 **分布相似性检验** 引入 **norm‑adaptive MMD (NAMMD)**，对 RKHS 范数进行自适应缩放；<br>- 在 **type‑I error** 控制下提升 **检验功效**；<br>- 进一步用于 **两样本检验**，在图像、合成噪声上均优于传统 MMD。 | 在 20+ 数据集上对比，平均功效提升 12% 以上。 |
| **[14] iw‑SFT** | **Supervised Fine Tuning on Curated Data is Reinforcement Learning (and can be improved)** | - 将 **SFT** 形式化为 **稀疏奖励 RL** 的下界；<br>- 引入 **importance‑weighted SFT (iw‑SFT)**，使用 **重要性权重** 逼近更紧的 RL 目标；<br>- 在 **LLM** （AIME 2024）和 **连续控制** 上实现 **66.7%** 的新纪录。 | 与 PPO、DPO 等 RL 方法对比，计算开销更低且性能相当。 |

**解读**  
- **SGD‑谱动力学** 与 **NTK‑EoS** 把训练过程的 **宏观谱特性** 与 **微观随机过程** 关联起来，为 **优化器设计**、**学习率调度** 提供理论依据。  
- **低频偏置** 与 **NAMMD** 强调 **表征的平滑性** 与 **核尺度自适应**，说明在 **大模型自监督** 与 **统计检验** 中 **频谱/核结构** 越来越重要。  

---

## 3. 数据中心（Data‑Centric）与数据质量提升  

| 编号 | 论文 | 方法 | 目标 |
|------|------|------|------|
| **[3] Multimodal‑Guided Pruning** | **Multimodal‑Guided Dynamic Dataset Pruning for Robust and Efficient Data‑Centric Learning** | - 基于 **预训练多模态 foundation model** 的跨模态语义一致性，动态评估样本 **难度 + 一致性**；<br>- 采用 **动态 pruning** 而非静态阈值，实现 **训练过程中的样本筛选**。 | 在多任务大规模数据集上提升 **训练效率** 与 **最终模型稳健性**。 |
| **[4] LySep** | **Layer Separation Deep Learning Model with Auxiliary Variables for Partial Differential Equations** | - 引入 **Auxiliary Variables** 把深层网络 **层间耦合** 拆解为 **相邻两层** 的闭式更新；<br>- 交替方向方法（ADMM‑style）实现 **大部分变量的解析解**；<br>- 理论上证明 **LySep** 与原深度模型 **一致**。 | 在高维 PDE 求解基准上显著降低 **loss** 与 **解误差**。 |
| **[30] Teach Old SAEs New Tricks** | **Teach Old SAEs New Domain Tricks with Boosting** | - 训练 **二级 SAE** 专门拟合 **首级 SAE** 的 **残差**，实现 **领域特定特征** 的增量学习；<br>- 在 **LLM** 交叉熵与 **解释方差** 上均表现提升。 | 对医学、法律等特定语料的解释能力提升 10%‑20%。 |
| **[53] Soft‑ECM** | **Soft-ECM: An extension of Evidential C‑Means for complex data** | - 将 **Evidential C‑Means** 推广到 **非欧氏、混合、时序** 数据，使用 **半度量**（如 DTW）进行 **质心** 计算；<br>- 支持 **不确定性** 表达的 **软聚类**。 | 在数值、混合、时间序列数据上达到与传统模糊聚类相当的性能，且更好处理 **混合特征**。 |
| **[38] Uncertainty‑aware KD** | **Uncertainty‑Aware Cross‑Modal Knowledge Distillation with Prototype Learning for Multimodal Brain‑Computer Interfaces** | - 使用 **prototype‑based 相似度模块** 对齐 EEG 与视觉特征；<br>- 引入 **任务特定蒸馏头** 消除 **软标签错配**；<br>- 通过 **不确定性分解** 抑制噪声标签。 | 在公开 BCI 情感识别数据集上相较单模态提升 4%‑7% 准确率。 |
| **[55] IMU‑Video Cross‑modal** | **Improving Out‑of‑distribution Human Activity Recognition via IMU‑Video Cross‑modal Representation Learning** | - 大规模 **IMU‑Video** 未标记数据自监督预训练；<br>- 跨模态对齐提升 **OOD**（如帕金森病）场景下的 **零‑shot/少‑shot** 表现。 | 在 Parkinson’s 数据集上零样本准确率提升 12%；Few‑shot 提升 9%。 |

**解读**  
- **动态数据筛选**（[3]）结合 **跨模态一致性**，让数据质量提升更具 **鲁棒性** 与 **可迁移性**。  
- **残差 SAEs**（[30]）与 **软聚类**（[53]）展示了 **增量学习** 与 **不确定性建模** 在 **解释性** 与 **复杂数据** 处理上的新方向。  

---

## 4. 图神经网络（GNN）与异构图建模  

| 编号 | 论文 | 关键技术 | 任务或实验 |
|------|------|----------|------------|
| **[6] Multi‑Channel GNN** | **Multi‑Channel Graph Neural Network for Financial Risk Prediction of NEEQ Enterprises** | - **Triple‑Channel GIN**：分别处理 **数值特征、文本披露、企业关系图**；<br>- **Attention‑fusion + gating** 提升跨模态鲁棒性。 | 在 7,731 家 NEEQ 企业上，AUC、Precision、Recall、F1 全面超越传统机器学习。 |
| **[26] Fairing‑MRGNN** | **A Spectral Interpretation of Redundancy in a Graph Reservoir** | - 在 **MRGNN** 中引入 **Fairing**（图拉普拉斯的 **pass‑band** 过滤）防止 **过平滑**；<br>- 通过 **随机游走视角** 给出 **谱系数调节 ↔ 冗余随机游走** 的解释。 | 在图分类基准上展示对 **平滑度‑表达能力** 的细粒度调控。 |
| **[54] ATC GNN** | **Air Traffic Controller Task Demand via Graph Neural Networks: An Interpretable Approach to Airspace Complexity** | - **注意力‑GNN** 预测 ATCO 未来清晰指令数；<br>- 通过 **节点消融** 生成 **每机任务负荷分数**，实现可解释性。 | 超越基于 **航路密度的启发式**，在真实空域数据库上显著降低预测误差。 |
| **[31] SMART** | **SMART: Relation‑Aware Learning of Geometric Representations for Knowledge Graphs** | - 对每条 **关系** 动态评估适配的 **Elementary Geometric Transformation (EGT)**（平移、旋转、缩放、反射等），采用 **注意力** 选择最优 EGT；<br>- 低维 EGT 关联学习高维关系嵌入。 | 在 FB15k‑237、WN18RR 与金融 KG 上与 SOTA 相当，证明 **关系‑专属几何** 的有效性。 |
| **[39] NGTM** | **NGTM: Substructure‑based Neural Graph Topic Model for Interpretable Graph Generation** | - 将 **主题模型** 思想引入图生成：每个图是 **潜在主题** 与 **子结构分布** 的混合；<br>- 可在 **局部‑全局** 层面解释生成决策。 | 在分子与知识图生成基准上保持 SOTA 质量，并实现 **主题层面的结构控制**。 |

**解读**  
- **多模态 GNN**（[6]）与 **跨模态融合**（[38]）展示了 **结构化音频/文本/图** 信息的统一建模潜力。  
- **图谱‑几何变换**（[31]）以及 **谱‑保留 Reservoir**（[26]）提供了 **可解释的图表征** 思路。  
- **可解释图生成**（[39]）把 **语言模型的主题建模** 迁移到 **图结构**，为 **可控分子设计** 开辟新路。

---

## 5. 时序建模、预测与缺失填补  

| 编号 | 论文 | 方法亮点 | 实验/应用 |
|------|------|----------|-----------|
| **[7] FLDmamba** | **FLDmamba: Integrating Fourier and Laplace Transform Decomposition with Mamba for Enhanced Time Series Prediction** | - 将 **Fourier + Laplace** 分解嵌入 **Mamba**（State‑Space）框架，捕获 **多尺度周期性 + 瞬态动力学**；<br>- 通过变换提升对 **噪声** 的鲁棒性。 | 在多项基准（ETT、Electricity）上超越 Transformer 与原 Mamba。 |
| **[19] Fremer** | **Fremer: Lightweight and Effective Frequency Transformer for Workload Forecasting in Cloud Services**
