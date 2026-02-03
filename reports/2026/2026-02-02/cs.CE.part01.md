# 2026-02-02 · cs.CE · Part 1/1

> 论文数：5 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑02‑02 cs.CE 日度研究动态报告  

**数据来源**：本报告基于 arXiv 2026‑02‑02 当日 cs.CE（计算与语言学）板块的 5 篇论文（标题 + 摘要），全部按照原文信息进行解读，未作任何捏造或超出摘要的推断。  

---  

## 1. 当日热点方向概览  

| 方向 | 涉及论文 | 研究驱动 | 关键技术关键词 |
|------|-----------|----------|----------------|
| **跨主体 / 跨域的生物信号与单细胞数据表征** | ① *Mutual‑Guided Expert Collaboration for Cross‑Subject EEG Classification* ② *Cell‑JEPA: Latent Representation Learning for Single‑Cell Transcriptomics* | - EEG 受被试间、会话间差异影响，导致模型泛化差。<br>- 单细胞 RNA‑seq 受高比例 dropout（>90%）噪声，直接重构会把噪声当特征。 | *Mutual‑Guided Expert Collaboration (MGEC)*、*Mixture‑of‑Experts (MoE)*、*Joint‑Embedding Predictive Architecture (JEPA)*、*latent‑space prediction* |
| **隐式神经表示 (INR) 与数值 PDE 求解的理论桥接** | ③ *Neural Geometry for PDEs: Regularity, Stability, and Convergence Guarantees* | 将几何学习与传统数值分析（有限元）统一，回答 “INR 能否直接用于物理模拟？” 的理论疑问。 | *Implicit Neural Representations (INRs)*、*几何正则性*、*a priori 误差估计*、*线性有限元收敛率* |
| **金融稀有事件下的梯度（Greek）估计** | ⑤ *Efficient Counterfactual Estimation of Conditional Greeks via Malliavin‑based Weak Derivatives* | 条件概率极小（稀有事件）时，传统 Monte‑Carlo 或核平滑估计方差爆炸，限制对风险敏感度的实时评估。 | *Malliavin calculus*、*Skorohod 积分*、*弱导数*、*常数方差估计* |
| **土地管理行为的社会‑心理因素建模** | ④ *Modelling Socio‑Psychological Drivers of Land Management Intensity* | 传统土地使用模型侧重经济/生物物理驱动，忽视态度、规范、惯性等心理因素，导致宏观预测偏差。 | *Theory of Planned Behaviour*、*Agent‑Based Model (ABM) 行为扩展*、*环境态度、描述性社会规范、行为惯性* |

> **共性**：四个方向均围绕 **“把领域知识/结构约束引入机器学习/数值方法”** 这一宏观趋势展开，强调 **理论可解释性、鲁棒性**，并通过 **混合模型或新型梯度估计** 规避传统纯数据驱动的局限。

---  

## 2. 代表性工作详细解析  

### 2.1 跨主体 EEG 分类 —— MGEC 框架  

**核心问题**  
- EEG 信号在不同受试者、不同实验会话间呈现强异质性。  
- 现有 *representation learning*（强调 domain‑invariant 表征）会牺牲受试者特有信息；*ensemble learning*（多模型集成）在面对未见受试者时易出现错误累计。  

**理论洞察**  
- 作者提出 **“可约成本”(reducibility cost) 论点**：判断一种学习范式是否适用，取决于把 **domain‑specific 函数**（仅在特定受试者有效）映射到 **domain‑invariant 函数**（跨受试者共享）所需的代价。  

**模型结构**  
1. **Shared expert‑guided learning**：通过共享专家（共享网络）捕获 **可约的 domain‑invariant** 成分。  
2. **Routed expert‑guided learning**：采用 **Mixture‑of‑Experts (MoE)** 结构让不同路由专家专注于 **不可约的 domain‑specific** 成分。  
3. **Mutual‑guided learning**：两类专家相互正则化，防止 **过度约化（失去个体差异）** 与 **不足约化（仍保留噪声）**。  

**实验验证**  
- 在 **七个公开跨受试者 EEG 基准**（包括 BCI competition 数据集等）上，MGEC 均超越最先进方法（如 DANN、EEGNet 等），实现 **显著的分类精度提升**（具体数值未在摘要中给出）。  
- 通过 **合成数据集** 验证了理论上 “可约成本” 与实际性能的对应关系。  

**意义解读（科普化）**  
MGEC 类似于“有专人负责通用规则，有专人负责个人偏好”，两者相互检查，确保既不把所有人都绑在同一个模板上，也不让每个人的特征互相干扰，从而在跨人群的脑电识别中表现更稳健。  

---

### 2.2 单细胞转录组表征学习 —— Cell‑JEPA  

**背景痛点**  
- 单细胞 RNA‑seq 数据的 **dropout 率 >90%**，即大多数基因的表达值是 0（技术噪声）。  
- 传统 **masked‑gene reconstruction**（如 scGPT）把这种稀疏的 0 当作有意义的信号，导致模型学习到噪声而非细胞稳态基因表达模式。  

**创新思路**  
- **从重构稀疏计数 → 预测潜在嵌入**：利用 **Joint‑Embedding Predictive Architecture (JEPA)**，将任务转换为“**用部分基因信息预测细胞在潜在空间的完整表示**”。  
- 关键假设：**细胞身份在基因集合中是冗余的**——即便只观测到少量基因，也能推断出整体细胞特征。  

**模型要点**  
- **Encoder** 将可见基因（部分）映射到 **cell‑level embedding**。  
- **Predictor** 在潜在空间进行 **跨基因预测**，不直接重构原始计数。  
- 通过 **latent‑space对齐** 强迫网络学习 **对 dropout 稳健的特征**。  

**实验结果**  
- **Zero‑shot cell‑type 聚类**：AvgBIO 从 scGPT 的 0.53 提升至 0.72，**相对提升 36%**。  
- 在 **同一细胞系的药物扰动预测** 任务中，虽然 **绝对状态重建** 有提升，但 **效应大小（effect‑size）估计** 并无显著改进，提示 **表征学习** 与 **扰动建模** 在目标上仍是互补的方向。  

**科普解读**  
想象把细胞的完整基因“全貌”藏在一个保险箱里，传统方法试图从只看到的空保险箱里恢复所有内容（噪声多）。Cell‑JEPA 则先把已知的钥匙（部分基因）放进保险箱，预测保险箱内部的完整钥匙组合，从而得到更可靠的细胞身份。  

---

### 2.3 隐式神经表示用于 PDE 求解的几何理论  

**研究空白**  
- 虽然 **Implicit Neural Representations (INRs)** 能高精度表示复杂几何（如 3D 曲面），但 **传统几何误差指标（Hausdorff 距离）** 只能衡量表面重建质量，无法评估其在 **数值 PDE 求解** 中的“可用性”。  

**理论贡献**  
1. **几何正则性定义**：给出 **“最小几何正则性”(minimal geometric regularity)** 的概念，说明 INR 必须满足的光滑度与边界条件，才能作为 **well‑posed 边值问题** 的离散基函数。  
2. **误差传播链**：推导 **INR 训练误差 → PDE 解误差** 的 **a priori** 估计。核心结论是：要想 **与线性有限元 (linear FEM) 同阶收敛**，INR 的训练损失 **必须随网格尺寸 h 二次缩小**（即 loss ∝ h²）。  

**实际意义**  
- 为 **将深度学习几何模型直接用于物理仿真**（如材料力学、流体力学）提供 **可验证的数学依据**。  
- 提示工程实践中：若仅追求表面视觉质量，而不控制训练误差的收敛速率，INR **难以保证数值解的可靠性**。  

**科普说明**  
可以把 INR 想成“柔软的橡皮膜”。要让它在做“受力分析”时表现和传统硬质网格一样好，橡皮膜的光滑程度必须满足一定的“硬度”要求，否则在受力计算中会出现误差放大。作者给出了这套“硬度标准”。  

---

### 2.4 社会‑心理因素在土地管理强度模型中的扩展  

**背景**  
- 传统 **Land‑Use Model**（如 CLUE、FLUS）主要使用 **经济成本、耕作收益、气候因素** 来决定农民/土地管理者的行为。  
- 最近的实证研究表明 **环境态度、社会规范、行为惯性** 直接影响土地管理决策（如采用保守耕作、植被恢复等）。  

**模型创新**  
- 基于 **Theory of Planned Behaviour (TPB)**，构建 **行为扩展** 包含三个心理变量：  
  1. **Environmental Attitudes**（对生态的价值判断）  
  2. **Descriptive Social Norms**（社区中他人实际行为的感知）  
  3. **Behavioural Inertia**（行为变更的阻力）  
- 将上述变量 **嵌入 Agent‑Based Model** 的决策函数，影响每个土地管理者的 **Land Management Intensity**（从低强度保育到高强度耕作的连续尺度）。  

**实验设计**  
- 将扩展模块 **耦合** 至已有的 **land‑use modelling framework**（具体框架未在摘要中指明），在 **理想化的空间配置** 中进行 **情景实验**，旨在 **孤立行为机制** 的作用。  

**关键发现**  
- **社会规范** 的增强会导致 **空间聚集**（相邻 agents 采用相同强度），提升 **景观连通性**。  
- **行为因素之间的非线性反馈** 可产生 **路径依赖、锁定效应**，甚至出现 **多个稳定状态**（如高强度耕作 vs. 低强度保育）以及 **突变转折**。  
- 即使 **行为多样性** 与 **社交互动** 程度很低，也足以在系统层面产生 **显著的生态服务供给差异**。  

**可复用性**  
- 该扩展 **模块化**，可直接嵌入其他代理模型（如 GAE、MOSAIC），未来可通过 **实证调查** 为三类心理变量赋值，实现 **数据驱动的行为参数化**。  

**科普解释**  
想象每位农民在决定是否使用化肥时，不仅看利润，还会受“邻居都在用”“我对环境的看法”“改种怕麻烦”等心理因素影响。把这些因素放进电脑模拟，就能看到整个区域的耕作模式会怎样从“散点”变成“聚块”，甚至出现“一旦开始保育就很难改回高强度耕作”的锁定现象。  

---

### 2.5 稀有事件条件下的金融 Greeks 估计 —— Malliavin‑based 方法  

**金融背景**  
- **Greeks**（Δ, Γ, Vega 等）描述金融衍生品价值对模型参数的敏感度。  
- **Conditional Greeks**：在特定罕见事件（如 “资产价格跌破某阈值”）下的敏感度，常用于 **风险管理、压力测试**。  
- 当条件事件概率极低时，**传统 Monte‑Carlo** 或 **核平滑**（Kernel Smoothing）方法的方差暴涨，导致估计几乎不可用。  

**技术突破**  
1. **Malliavin Calculus**：证明 **条件损失函数** 可写成 **Skorohod 积分** 的形式，进而得到 **无偏 Monte‑Carlo** 表达式，方差与普通 Monte‑Carlo 相同。  
2. **Weak Derivative（弱导数）**：构造 **基于 Malliavin 的弱导数估计**，相较于常用的 **Score Function (Likelihood Ratio) 方法**，其方差 **不随路径长度增长**，保持 **常数级**。  

**两阶段无核方法**  
- **第一阶段**：直接对条件期望做 Skorohod 积分采样，获得 **条件 Greeks 的基线估计**。  
- **第二阶段**：对模型参数求 **弱导数**，得到 **梯度估计**，实现 **常数方差、快速收敛**。  

**意义**  
- 为 **稀有事件下的对冲/套利策略** 提供 **高效且可靠的梯度信息**，可嵌入 **Stochastic Gradient Descent** 或 **强化学习** 框架，实现 **实时风险对冲**。  
- 与传统 **核平滑** 相比，收敛速率显著提升，尤其适用于 **长时间路径（高维）** 的扩散模型（如 Heston、SABR）。  

**科普说明**  
把金融资产的走势想象成一条在森林中随机漫步的小径。要估算在“走到某棵稀有的大树下”时，资产价值的微小变化（Greek），传统方法需要把整个森林的所有可能路径都遍历一次，浪费巨大。作者用 **Malliavin** 的数学工具，把这件事转化为“只观察关键树枝的摆动”，既准确又省力。  

---  

## 3. 新颖方法与技术亮点  

| 方法 | 创新点 | 适用场景 | 可能的后续扩展 |
|------|--------|----------|----------------|
| **Mutual‑Guided Expert Collaboration (MGEC)** | 引入 **可约成本** 理论；结合 **共享专家** 与 **路由专家** 的互补学习；双向 **mutual‑guided 正则化** 防止信息过度/不足约化。 | 跨主体/跨会话的生物信号（EEG、MEG、fNIRS）分类；一般的跨域迁移学习。 | 可将 **可约成本** 视作 **可学习的度量**，与元学习结合；探索在 **多模态**（脑电+行为）场景的推广。 |
| **Cell‑JEPA** | 将 **masked reconstruction** 改为 **latent‑space prediction**；利用 **JEPA** 结构实现 dropout‑robust 表征。 | 高 dropout 单细胞转录组、空间转录组、其他稀疏计数型生物数据。 | 与 **图神经网络** 结合捕获细胞间空间关系；加入 **多模态（ATAC‑seq+RNA‑seq）** 训练。 |
| **INR 几何
