# 2024-05-29 · cs.LG · Part 1/1

> 论文数：106 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑05‑29 cs.LG 论文动态报告**  
（共 106 篇，全文按主题聚类，随后给出每篇的核心贡献、方法要点、实验场景与主要结果。所有专有名词、模型名称、数据集名称均保留原文，不作翻译。）

---

## 一、热点方向概览

| 方向 | 关联论文（编号） | 研究动机 | 近期趋势 |
|------|-------------------|----------|----------|
| **可解释性与安全** | 1、4、11、30、34、54、62、68、71、78、93、100 | 解释模型在真实业务中的成本、实时性与安全风险。 | • 用 **policy‑gradient**、**watermark**、**半监督/自适应** 的方式把解释压缩到 **实时**、**低内存**；<br>• 通过 **对抗模型抽取**、**水印检测**、**防止 reward‑hacking** 等手段提升安全性。 |
| **多模态生成与跨域融合** | 2、14、64、69、71、84、101 | 大模型往往只在单一模态上训练，跨模态任务缺少对齐数据。 | • **Zipper**（多塔解码器）通过 **cross‑attention** 将独立的 **text ↔ speech** 解码器组合；<br>• **AVIDa‑SARS‑CoV‑2**、**VHHCorpus‑2M** 为 **抗体语言模型**提供大规模序列与交互标签；<br>• **Graph‑based task规划** 将 **LLM** 的子任务视为 **图**，用 **GNN** 纠正 LLM 的注意力偏差。 |
| **隐私、差分隐私与联邦学习** | 3、42、45、81、84、95、96、98 | 数据跨机构、跨设备使用时的 **隐私泄露** 与 **数据不均衡**。 | • 首个 **关系型 DP 合成** 算法实现 **表间关联** 保留；<br>• **FedGELA**、**FedMR**、**FedMAP** 通过 **ETF 分类器、特征空间重塑、MAP 先验** 解决 **类缺失**、**特征漂移**；<br>• **DP‑FL 聚类** 用 **GMM** 与 **大批量** 降噪。 |
| **强化学习（RL）与安全/约束** | 5、6、8、13、18、23、31、35、37、38、44、46、50、56、60、66、70、73、83、86、89、90、94、102 | 传统 **RL** 仍面临 **样本效率、风险约束、模型不确定性** 等瓶颈。 | • **Deep Bayesian Filter**、**DEEP‑HGNN**、**SRCPO**、**SEER**、**Preferred‑Action‑Optimized Diffusion** 等实现 **高效、可解释、风险受控** 的学习；<br>• **MACURA**、**OMPO**、**OMPO** 用 **不确定性感知** 的 **SAM / POD** 设计提升 **采样效率**；<br>• **RLHF** 方向出现 **Direct Reward Optimisation (DRO)**、**VPO**、**SELM** 等 **无奖励模型** 的对齐方案。 |
| **大模型压缩、数值表示** | 10、31、47、57、61、71、75、79、85、92、105 | LLM / 大模型训练成本极高，需 **低精度 / 低秩 / 参数裁剪**。 | • **FP8** 稳定性研究显示 **梯度噪声** 与 **loss‑sharpness** 的关联；<br>• **CALDERA**、**MoNDE**、**STAT**、**Low‑Rank + Low‑Precision** 高效压缩；<br>• **混合专家 (MoE)** 通过 **Near‑Data** 计算降低 **GPU ↔ SSD** 数据搬运。 |
| **时空/图神经网络 & 连续‑离散混合** | 7、28、29、43、50、65、71、98、101 | 复杂 **时空关系**（交通、天气、传感网）需要 **跨图、跨尺度** 表达。 | • **DeepHGNN**、**CITRUS**、**CGProNet**、**S²GNN** 等在 **图谱‑谱域** 双重建模，显著缓解 **over‑squashing、过平滑**；<br>• **Hierarchical‑Classification‑Auxiliary Network (HCAN)** 把 **时间序列** 切分层次进行 **分类‑回归** 联合训练。 |
| **因果 / 对抗 / 数据增强** | 4、37、38、44、53、56、76、99、104、109（未列出） | 对 **模型提取**、**离线数据**、**分布漂移** 进行 **因果分析** 与 **对抗防御**。 | • **CFMark** 用 **双层优化 + NHST** 在 **Counterfactual** 解释中嵌入 **水印**；<br>• **CAIAC**、**GLANCE** 则通过 **因果影响 / 全局动作聚类** 扩充离线数据；<br>• **M3G** 引入 **多重最优传输** 统一 **k‑视图对齐**。 |
| **基础模型（Foundation Model）与跨领域迁移** | 14、36、57、62、66、68、70、78、87、88、90、101、106 | 将 **大规模预训练** 迁移到 **专业/稀缺** 场景（药物、农业、时序、移动）。 | • **AVIDa‑SARS‑CoV‑2**、**VHHCorpus‑2M** 为 **抗体语言模型** 打造 **大规模序列库**；<br>• **TimeGPT**、**Poseidon**、**PMT** 展示 **时序/偏微分方程/人类出行** 基础模型的 **零样本/微调** 能力。 |
| **学习理论、可解释性、训练动态** | 20、24、40、49、55、58、59、63、67、71、79、91、94、96、97、107（未列） | **理论分析** 为 **深度学习** 提供 **收敛、泛化、表达** 视角。 | • **LayerNorm 在 rank‑collapse** 中起决定作用；<br>• **Semiring Activation** 扩展 **非线性算子空间**；<br>• **Turnpike** 与 **Dissipativity** 为 **ResNet** 优化提供 **最优路径** 解释；<br>• **MGDA‑FA** 正式证明 **多目标梯度下降** 在 **广义光滑** 条件下收敛。 |

> **总体趋势**：  
> 1. **解释性 / 安全** 与 **高效算力** 越来越紧密耦合：实时解释、对抗防御、压缩技术在同一篇工作中往往会出现（如 FEX + 水印、DP‑synthetic‑relational 数据 + 低内存）。  
> 2. **跨模态 / 基础模型** 正在从 **单一语言/图像** 向 **多模态、科学/医学** 迁移（抗体、PDE、移动轨迹）。  
> 3. **联邦学习** 正在从 **同构数据** 迈向 **类缺失、异构特征、差分隐私** 的更真实场景。  
> 4. **强化学习** 研究焦点从 **单一奖励** 转向 **约束、风险、离线数据、对抗**，并辅以 **不确定性感知**（MACURA、VPO、SEER）。  
> 5. **理论与可解释性** 的交叉愈加活跃，尤其是 **rank‑collapse、turnpike、dissipativity** 的新发现，为设计更稳健的网络结构提供了数学依据。

---

## 二、代表性工作详细拆解

> 为避免信息冗余，下面每篇论文列出 **核心贡献 / 方法要点 / 实验任务与数据**。  
> 若多篇论文属于同一子方向，首先给出 **共性总结**，随后逐条列出 **差异与亮点**。

---

### 1️⃣ 解释性模型与安全

| # | 论文标题 | 核心贡献 | 方法要点 | 任务/实验 |
|---|----------|----------|----------|-----------|
| 1 | **Fast Explanations via Policy Gradient‑Optimized Explainer** | 将 **归因解释** 表示为 **概率分布**，并用 **policy‑gradient** 优化，实现 **实时、低内存** 的模型无关解释。 | - 引入 **Fast Explanation (FEX)** 框架<br>- 解释分布 `π_expl` 通过 **REINFORCE** 直接最大化解释质量<br>- 与传统 **LIME/SHAP** 的模型无关对比 | - 图像/文本分类（CIFAR‑10、IMDB）<br>- 推理时间削减 **>97%**、显存降低 **70%** |
| 4 | **Watermarking Counterfactual Explanations** | 在 **CF (Counterfactual) 解释** 中嵌入 **不可感知水印**，用于检测 **模型抽取攻击**。 | - **双层优化**：外层学习水印 `w`，内层生成带水印的 CF<br>- **NHST** 检测攻击模型的输出<br>- 保持 CF **validity / proximity** 仅轻度下降 | - 多数据集（Adult, COMPAS 等）<br>- 对比 **F‑1 ≈ 0.89**，CF 质量下降 **<2%** |
| 11 | **Conformal Depression Prediction** | 将 **Conformal Prediction** 与深度抑郁检测结合，提供 **置信区间** 与 **覆盖保证**。 | - **CDP**：无需重训模型，使用 **非参数校准**<br>- **CDP‑ACC**：利用 **邻域松弛** 与 **层叠置信分数** 逼近条件覆盖 | - AVEC‑2013/2014 数据集<br>- 表情 → 抑郁分数，置信区间覆盖率提升 |
| 30 | **Inference‑Time Alignment of Diffusion Models with Direct Noise Optimization** | 在 **扩散模型** 采样阶段直接优化注入噪声，使生成样本符合 **连续奖励函数**（如美学、暗度）。 | - **DNO**：在采样时对噪声 `ε_t` 求梯度，加入 **正则化** 防止 **reward‑hacking**<br>- 对不可微分奖励提供 **proxy‑gradient** | - 图像美学、暗度、光照奖励<br>- 达到 **SOTA reward 分数**，生成时间仅略增 |
| 34 | **Semiring Activation in Neural Networks** | 提出 **可学习的半环激活函数**，将传统激活视为 **特定半环卷积**，实现更宽的 **非线性空间**。 | - 将 **max/min**、**加法**、**乘法** 视为 **tropical / log‑sum‑exp** 等半环<br>- 在 **Fully‑Connected / ConvNeXt** 中替换激活<br>- 通过 **梯度学习** 调整半环参数 | - CIFAR‑10、ImageNet 小规模实验<br>- 与 ReLU、GELU 竞争，无显著精度下降 |
| 54 | **DiveR‑CT: Diversity‑enhanced Red‑Team­ing LLM Assistants** | 通过 **放宽约束** 与 **多样性奖励** 生成更具多样性的 **攻击样本**，提升 **红队** 效果且不牺牲 **攻击成功率**。 | - 目标函数不再仅是 **成功率**，加入 **diversity‑regularizer**<br>- 采用 **自适应权重** 控制两者平衡 | - 对 LLM 助手进行安全红队测试<br>- 多样性指标提升 **1–2 倍**，成功率保持 |
| 68 | **Does learning the right latent variables necessarily improve in‑context learning?** | 系统性实验检验 **显式任务潜在变量** 对 **Transformer in‑context learning** 的影响，结果显示 **提升有限**。 | - 在 Transformer 中加入 **bottleneck** 强制学习任务潜变量<br>- 与标准 Transformer 对比多类 ICL 任务 | - 线性回归、矩阵分解等合成任务<br>- **排名精度** 与 **泛化** 并未显著提升 |
| 71 | **DyDiff: Long‑Horizon Rollout via Dynamics Diffusion for Offline RL** | 通过 **Dynamics Diffusion** 将 **扩散模型** 替代传统动力学模型，实现 **离线 RL** 中的 **长时段 rollout**。 | - 将扩散模型视为 **行为政策的噪声扩散**<br>- 动态注入 **学习策略信息**，迭代更新 | - D4RL 基准（HalfCheetah、Walker2d）<br>- 与 MBPO、DT 全局对比，长 horizon 误差显著降低 |
| 78 | **Comparative Study of Neighbor‑based Methods for Local Outlier Detection** | 对 **邻居局部异常检测** 方法进行系统化 **taxonomy** 与 **实验对比**，发现 **reverse‑KNN** 与 **动态邻居选择** 在高维下表现最佳。 | - 分类 **信息 → 邻居 → 方法** 三层结构<br>- 大规模实验（20+ 数据集） | - 合成 & 真实数据集<br>- 16‑32 维度上 **AUC** 提升 |
| 93 | **Clustering‑Based Validation Splits for Model Selection under Domain Shift** | 将 **最大均值差异 (MMD)** 目标化为 **核 k‑means**，生成 **高分布差异的训练/验证划分**，显著提升 **域迁移模型选择** 稳定性。 | - 直接在 **特征空间** 进行 **约束聚类**<br>- 线性规划保证划分大小、标签比例 | - 视觉、文本、时序域迁移任务<br>- 所选模型的 **测试准确率提升 2–5%** |
| 100 | **Preference Learning Algorithms Do Not Learn Preference Rankings** | 实证发现 **RLHF / DPO** 等偏好学习模型的 **排名精度** 低于 60%，并给出 **理论上理想排名上限**。 | - 计算 **理想 DPO / RLHF** 的 **排序准确率上界**<br>- 分析 **目标函数** 对 **微小偏差** 的不敏感 | - 公开偏好数据集（OpenAI Preference, HH）<br>- 发现 **优化目标** 与 **排名指标** 之间的 **对齐缺口** |

> **共性**：这些工作均关注 **解释 / 生成安全** 与 **高效推理**，从 *算法层*（policy‑gradient、dual‑optimization）到 *系统
