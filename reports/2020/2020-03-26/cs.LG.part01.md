# 2020-03-26 · cs.LG · Part 1/1

> 论文数：20 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2020‑03‑26 cs.LG 研究动态报告  

## 一、当日热点方向概览  

| 方向 | 涉及论文（序号） | 关键技术关键词 |
|------|-------------------|----------------|
| **元学习 / 零样本/少样本适应** | 1、5、15、16 | Siamese + Zero‑Shot Regression、Meta‑Learning (MAML / Reptile)、Conditional Distribution Learning、Ordinal Regression RNN |
| **图神经网络（GNN）理论与实现** | 2、17、18 | 谱‑空间 / 空间卷积等价、Depthwise‑Separable Graph Conv、Collective Learning、Normalizing Flows 对齐 |
| **无监督/半监督域适应与分布对齐** | 3、18、19 | MMCD、结构风险最小化、Log‑Likelihood‑Ratio Flows、增量学习、神经适配器 |
| **模型安全、隐私与对抗** | 13、14 | 数据感知 vs. 数据盲目 Poisoning、特征遮蔽 (Cloak)、互信息上界 |
| **高效标签/数据获取：主动学习、增量学习** | 6、19、12 | 信息量‑代表性‑多样性三准则、逐层适配、单例生成 (Transformer) |
| **科学/工业应用驱动** | 4、7、8、9、10、11、20 | 深度学习在科学发现、机器人服装操作、VAE 低维二值数据、光谱分类、混沌信号图像化、短文本 Biterm 模型、模糊‑粗糙基因选择 |
| **跨模态/跨任务迁移** | 1、5、7、15、16 | 从大规模公共数据到小规模实验室数据、从代码自动补全到机器人抓取、从 PDE 初始条件到通用求解器 |

> **整体趋势**：2020‑Q1 的 cs.LG 研究呈现出“**数据效率**”的统一主题——无论是通过 **元学习**、**主动学习**、**增量学习** 还是 **分布对齐**，都在尝试用更少的标注或更少的重新训练来实现 **跨域、跨任务** 的模型迁移。同时，**图神经网络的理论统一**（谱‑空间 ↔ 空间）与 **安全/隐私** 的基础研究逐步走向系统化。

---

## 二、方向细分与代表性工作

### 1. 元学习 / 零样本 / 少样本适应  

| 论文 | 核心贡献 | 方法亮点 | 任务场景 & 实验 |
|------|----------|----------|----------------|
| **[1] CAZSL** | 首次把 **Zero‑Shot Regression** 与 **上下文感知** 融合，面向机器人推力模型的快速泛化。 | 使用 **Siamese 网络** 进行特征共享，加入 **Embedding‑Space Masking** 与基于 **Context Variables** 的正则化；在 **Omnipush** 数据集上验证元学习能力。 | 机器人操控中遇到未知工件时，能够仅凭工件的几何/材料属性快速预测交互力。 |
| **[5] On‑the‑Fly Adaptation of Source Code Models** | 将 **Meta‑Learning**（first‑order MAML、Reptile）用于代码自动补全的 **行级维护** 场景，显著提升对新文件的适应性。 | 将动态评估（每读一个 token 更新模型）转化为 **Few‑Shot 任务**：在文件中挑选 **support tokens**（前后）进行快速微调。 | 在大规模 **Java GitHub** 数据库上，对标动态评估等基线，标识符预测提升 **44 %**，字面量提升 **15 %**。|
| **[15] Learning To Solve Differential Equations Across Initial Conditions** | 将求解固定 PDE（如 **Burger’s Equation**）视作 **条件概率分布学习**，一次训练即可覆盖任意初始条件。 | 采用 **Conditional Neural Network**（隐式概率映射）取代每次重新训练的传统做法。 | 在 Burger’s 方程实验中展示对不同初值的快速推断，显著降低了传统数值求解的计算成本。 |
| **[16] Zero‑shot and few‑shot time series forecasting with ordinal regression RNN** | 提出 **Ordinal‑Regression RNN**，在 **大量量化时间序列** 上学习共享嵌入，以支持 **零样本/少样本** 预测。 | 将时间序列离散化为序号，利用 **共享特征空间** 实现对未见序列的直接预测。 | 在若干公开 TSF 数据集（仅数十点训练）上，误差显著低于普通 RNN 基线。 |

**共性**：均把**跨任务迁移**视为**少量标注/无标注**的学习问题，核心思路是**在大规模任务上预训练通用表示**，随后通过**少量上下文信息**实现快速适配。  

**差异点**：  
- CAZSL 强调 **物理上下文（对象特征）** 与 **回归** 目标，针对机器人操作。  
- 代码适配侧重 **文本序列（代码）**，采用 **元学习** 替代动态评估，突出 **support token** 选择策略。  
- PDE 求解把 **初始条件** 当作 **条件变量**，实现“一次训练、全条件推断”。  
- 时间序列预测通过 **序数回归** 将 **序列相似性** 编码为共享嵌入，适合极端稀缺数据。

---

### 2. 图神经网络（GNN）理论统一与表达力提升  

| 论文 | 核心贡献 | 方法亮点 | 实验与评估 |
|------|----------|----------|------------|
| **[2] Bridging the Gap Between Spectral and Spatial Domains in Graph Neural Networks** | 给出 **谱‑空间 ↔ 空间** 卷积的等价性理论，构建统一框架并设计 **自定义频率谱卷积** 与 **深度可分离图卷积**。 | 在 **Spectral‑Designed Graph Convolutions** 中实现 **可转移的谱滤波系数**，并在 **空间域** 直接使用；深度可分离卷积显著降低参数量。 | 在 **transductive**（Cora、Citeseer）与 **inductive**（PPI）任务上均取得 **参数数目下降 + 精度不降** 的效果，首次实验验证 **谱滤波转移**。 |
| **[17] A Collective Learning Framework to Boost GNN Expressiveness** | 引入 **Collective Learning**（标签依赖）与 **自监督** 相结合的框架，提升现有 GNN 的 **表达能力**。 | 通过 **Monte Carlo 采样** 在 **inductive** 场景下生成 **标签嵌入**，并与原始节点特征一起进行 **协同学习**。 | 在 5 个真实网络数据集（包括 Ogbn‑Arxiv）上，对 **GCN、GraphSAGE、GAT** 均有 **5‑10%** 的分类提升。 |
| **[18] Log‑Likelihood Ratio Minimizing Flows** | 将 **分布对齐** 引入 **正则化流（Normalizing Flow）** 框架，基于 **Log‑Likelihood Ratio** 统计量进行 **概率模型对齐**。 | 通过 **Likelihood‑based 目标** 获得 **已知下界** 的收敛保证，克服对抗式对齐训练不稳的缺点。 | 在 **domain adaptation**（digits → MNIST‑M）和 **unsupervised image‑to‑image translation** 上，保持局部结构且比 MMD/对抗方法表现更好。 |

**共性**：三篇工作都在**理论层面**推动 GNN 的 **可解释性** 与 **通用性**：  
- 通过等价变换（2）或标签依赖建模（17）提升 **表达力**；  
- 结合 **概率流**（18）拓展 GNN 在 **分布对齐** 任务中的使用。

**创新点对比**：  
- 2 侧重 **卷积算子本身** 的设计与 **参数效率**（深度可分离）。  
- 17 侧重 **GNN 与传统集体分类** 的融合，提升 **标签传播** 能力。  
- 18 将 **分布对齐** 与 **流模型** 结合，提供 **统计下界**，为 **可靠对齐** 打下理论基础。

---

### 3. 无监督/半监督域适应与分布对齐  

| 论文 | 核心贡献 | 方法亮点 | 实验 |
|------|----------|----------|------|
| **[3] Learning transferable and discriminative features for unsupervised domain adaptation** | 同时优化 **可迁移性**（MMCD）和 **判别性**（局部流形正则化 + 类混淆最小化） | 用 **Maximum Mean and Covariance Discrepancy (MMCD)** 捕获 **一阶+二阶** 分布差异；在 **Structural Risk Minimization** 统一框架下学习 **domain‑invariant 分类器**。 | 在 **5** 大型真实数据集（Office‑31、VisDA‑2017 等）上，显著超越仅用 MMD 的基线。 |
| **[18] Log‑Likelihood Ratio Minimizing Flows**（同上） | 通过 **log‑likelihood ratio** 与 **normalizing flows** 实现 **端到端** 的分布对齐，提供 **显式收敛下界**。 | 与传统 MMD/对抗方式不同，直接最小化 **似然比统计量**，兼顾 **局部结构** 与 **全局匹配**。 | 同上实验，重点评估 **结构保持** 与 **对齐质量**。 |
| **[19] Incremental Learning Algorithm for Sound Event Detection** | 提出 **神经适配器** 连接 **源模型** 与 **目标模型**，实现 **增量学习**（新声事件）且不遗忘旧事件。 | 通过 **adapter layer** 在保持旧模型特征的同时，快速学习 **少量新数据**；实现 **knowledge migration** 与 **catastrophic forgetting** 的双重解决。 | 在 **DCASE16** 与 **US‑SED** 数据集上，新增声类召回率提升，旧类性能保持不降。 |

**共性**：三篇均在 **“少标注或无标注”** 场景下，通过 **分布匹配** 或 **知识迁移** 来提升模型的 **跨域鲁棒性**。  

**区别**：  
- 3 更侧重 **特征层面的统计匹配**（MMCD）与 **判别结构**（类混淆），适用于 **分类** 场景。  
- 18 引入 **概率流**，在 **生成式对齐**（如图像翻译）中表现优异。  
- 19 聚焦 **音频增量学习**，通过结构化 **adapter** 进行 **知识迁移**，解决 **连续学习** 中的忘记问题。

---

### 4. 隐私保护与对抗安全  

| 论文 | 核心贡献 | 方法亮点 | 实验 |
|------|----------|----------|------|
| **[13] A Separation Result Between Data‑oblivious and Data‑aware Poisoning Attacks** | 在 **LASSO 特征选择** 环境下，理论证明 **数据感知**（Full‑Info）攻击比 **数据盲目**（Oblivious）攻击更强。 | 通过构造 **最优对手** 的上、下界，给出 **分离定理**，表明两类攻击本质不同。 | 实验在合成与真实数据上验证 **攻击成功率** 的差异，强调防御时需考虑 **攻击者信息水平**。 |
| **[14] Not All Features Are Equal: Discovering Essential Features for Preserving Prediction Privacy** | 提出 **Cloak** 框架，使用 **梯度最大化扰动** 发现 **最小必要特征子集**，并用 **常量值** 替代其余特征以降低信息泄露。 | 支持 **黑盒模型**（仅需查询输出），通过 **Mutual Information 上界** 理论保证；优化过程包括 **特征筛选** 与 **常量值搜索** 两阶段。 | 在多个公开回归/分类任务上，互信息下降 **85 %**，预测性能损失仅 **1.4 %**，显著削弱 **属性推断攻击**。 |

**趋势**：从 **攻击模型的理论区分**（13）到 **实际隐私防护工具**（14），显示了 **机器学习安全** 正在从“**攻击/防御**”的对立走向 “**可度量、可操作**” 的系统化设计。

---

### 5. 主动学习、增量学习与数据高效生成  

| 论文 | 核心贡献 | 方法亮点 | 实验 |
|------|----------|----------|------|
| **[6] Integrating Informativeness, Representativeness and Diversity in Pool‑Based Sequential Active Learning for Regression** | 首次在 **回归任务** 中同时兼顾 **信息量、代表性、样本多样性** 三大准则，提出 **三种融合策略**。 | 通过 **掩码/权重** 调和三种指标，在每轮选样时实现 **综合最优**。 | 在 12 个跨领域回归数据集上，与单一准则基线相比，标注成本降低 **≈20 %**，预测误差提升。 |
| **[12] StrokeCoder: Path‑Based Image Generation from Single Examples using Transformers** | 利用 **Transformer** 在 **单张路径图像** 上学习生成模型，可从单例合成大量 **变形图像**。 | 将图像绘制过程抽象为 **路径序列**，使用 **自回归 Transformer** 学习路径分布；通过 **数据扩增** 获得多样化样本。 | 在手写字符与简笔画任务上，生成图像视觉质量接近多例训练的基线。 |
| **[19] Incremental Learning Algorithm for Sound Event Detection**（同上） | 通过 **神经适配器** 实现 **增量学习**，兼顾 **知识迁移** 与 **防忘记**。 | 只在 **适配层** 做少量参数更新，避免重新训练全模型。 | 在 DCASE16 与 US‑SED 数据集上，实现新声类学习 **≥ 5 %** 提升，旧类性能基本保持。 |

**共性**：均围绕 **“少标签/少数据”** 场景，提出 **主动选择
