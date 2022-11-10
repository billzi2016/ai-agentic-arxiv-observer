# 2022-11-05 · cs.LG · Part 1/1

> 论文数：19 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2022‑11‑05 cs.LG 每日研究动态报告  

### 一、全局热点概览  

| 大方向 | 关注的核心问题 | 代表性论文（序号） |
|--------|----------------|-------------------|
| **健康与医疗数据智能** | 病患信息需求预测、缺失数据填补、治疗依从性预警、医疗音频数据增强、半导体激光可靠性监测 | 1、6、8、15、3、5 |
| **图‑神经网络与图学习的鲁棒性** | 环境特征导致的分布偏移（covariate / correlation shift）、跨域/未知节点的推断、图结构的高维学习、量子图核 | 4、7、10、12、11 |
| **时序建模与离散事件预测** | 自动发现 governing differential equations、复杂时空点过程、多事件同步预测、损失函数选取 | 2、13、17 |
| **生成式模型与数据增强** | 条件生成、流模型、残差‑Squeeze‑Excitation、变分自编码、量子信息流、微型语言模型 | 5、8、11、12、14、13 |
| **边缘 AI 与 TinyML** | 超低功耗嵌入式推理、模型压缩、在资源受限设备上的端到端学习 | 19 |
| **AI‑辅助材料发现** | 人机协同、知识库驱动的化学空间探索、风险评估 | 18 |

> **科普说明**：上述方向均围绕 **“如何在数据稀缺、分布不稳定或硬件受限的真实场景下，仍然让机器学习模型保持准确、可靠并易于解释”** 这一核心挑战展开。下面逐篇展开细节，并在同一方向内先归纳共性，再指出各篇的独特贡献。

---

## 二、健康与医疗数据智能  

### 2.1 方向共性  
- **需求驱动的推荐 / 预测**：通过患者历史行为（发帖、回复）或生理监测数据，提前预判信息、风险或维护需求。  
- **缺失与噪声数据的处理**：采用生成模型或深度自编码器恢复缺失特征，提升后续预测的可靠性。  
- **可解释性与可部署性**：多数工作在实验阶段已展示 **RMSE、F1、Lift** 等显著指标，并提供 **代码开源** 或 **真实硬件实验**，表明可直接迁移到实际系统。  

### 2.2 代表性工作  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|------|----------|----------|-----------|
| **1** | *Forecasting User Interests Through Topic Tag Predictions in Online Health Communities* | 首次将 **协同过滤** 思路扩展到 **在线健康社区的主题标签预测**，实现“根据用户病程相似性”自动推荐信息。 | - 融合用户个人资料、历史帖子与相似用户交互痕迹的多视角特征。<br>- 将推荐问题形式化为 **topic‑tag 预测**，实现 **时效性** 与 **精准度** 双提升。 | 在专家标注的真实社区数据上，显著优于现有基准（提升标签预测准确率）。 |
| **6** | *Towards a methodology for addressing missingness in datasets, with an application to demographic health datasets* | 提出 **synthetic‑plus‑imputation** 流程：① 高斯混合模型 (GMM) 生成真实感合成数据，② 按 MCAR 机制引入缺失，③ 用 **深度自编码器 (DAE)** 进行恢复。 | - 将 **synthetic data → imputed data → downstream ML** 三段式评估体系系统化。<br>- 在 **聚类、分类** 任务中分别报告 **83% / 80%** 的预测准确率，DAE 在 **log‑loss** 上表现最佳。 | 方法在真实健康人口统计数据和相应的合成测试集上均取得稳健表现，展示可迁移性。 |
| **8** | *Improved Techniques for the Conditional Generative Augmentation of Clinical Audio Data* | 设计 **条件生成对抗网络 (cGAN)**，在 **生成 mel‑spectrogram** 时加入 **残差 Squeeze‑Excitation (SE)** 模块，显著提升临床音频的合成质量。 | - 与传统全卷积生成器相比，残差‑SE 降低特征冗余；<br>- 通过 **Macro F1** 提升 **2.84%**（相对提升 1.14%）。 | 在公开临床音频基准上，合成数据帮助下游分类器显著提升。 |
| **15** | *Predicting Treatment Adherence of Tuberculosis Patients at Scale* | 以 **近 70 万** 印度 TB 患者记录为训练基，构建 **rank‑based 预测模型**，实现 **≈100%** 相比规则基准的提升、**≈214%** 超随机分类器。 | - 解决 **高基数类特征、极低正例比例、分布漂移、算法公平性** 等实际工业难题。<br>- 强调 **可解释性** 与 **大规模部署**（已在多个城市/州试点）。 | 大规模离线实验显示模型在真实业务场景下的 lift 与精确召回率均大幅提升。 |
| **3** | *A Machine Learning‑based Framework for Predictive Maintenance of Semiconductor Laser for Optical Communication* | 三阶段 **实时降解预测 → 异常检测 → 剩余寿命 (RUL) 预测** 框架，首次将 **attention‑based GRU** 与 **卷积自编码器 + attention‑RUL** 组合用于 **半导体激光器**。 | - 降解预测 RMSE = **0.01**（极低误差）。<br>- 异常检测准确率 **94.24%**。<br>- RUL 预测优于已有 ML 基准。 | 基于加速老化实验数据验证，展示在光通信关键组件的真实维护场景中可直接使用。 |
| **5** | *Degradation Prediction of Semiconductor Lasers using Conditional Variational Autoencoder* | 用 **Conditional VAE** 完全数据驱动地预测激光退化趋势，无需任何物理模型。 | - 在 **VCSEL** 与 **可调边发射激光** 数据上达到 **F1 = 95.3%**。<br>- 超越若干传统异常检测基线，能够在老化实验早期 **提前预警** 故障。 | 实验表明模型可显著缩短老化测试时间，降低研发成本。 |

> **趋势观察**：健康/医疗领域正从 **纯机器学习** 向 **混合式（模型+领域知识）** 与 **可解释/可部署** 方向快速迭代；同时 **生成式数据增强** 与 **缺失数据合成** 成为缓解数据稀缺的关键手段。

---

## 三、图‑神经网络与图学习的鲁棒性  

### 3.1 方向共性  
- **分布漂移（covariate / correlation shift）** 成为图分类/回归的主要瓶颈。  
- **提升模型的环境不变性** 常通过 **数据增强**、**不变学习** 或 **结构约束** 实现。  
- **高维/乘积图学习** 与 **量子图核** 为提升可解释性与计算效率提供新思路。  

### 3.2 代表性工作  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|------|----------|----------|-----------|
| **4** | *Unleashing the Power of Graph Data Augmentation on Covariate Distribution Shift* | 提出 **Adversarial Invariant Augmentation (AIA)**：在训练图上 **生成新环境**，同时 **保持稳定特征**（因果特征）不被破坏。 | - 通过对抗式扰动产生“未知环境”。<br>- 兼容任意图分类器，提升在 **covariate shift** 场景下的泛化。 | 多个真实图分类基准（如 **PROTEINS、IMDB‑BINARY**）实验显示显著优于传统数据增强与不变学习方法。 |
| **7** | *Inductive Graph Transformer for Delivery Time Estimation* | 研发 **Inductive Graph Transformer (IGT)**，用于电商 **包裹 ETA** 预测，支持 **未见零售商/地址** 的归纳推断。 | - **解耦管线**：GNN（线性传播）负责生成密集嵌入，Transformer 负责回归。<br>- 简化 GNN（去除激活、可学习线性层），大幅降低参数搜索空间，适配工业规模。 | 在真实物流数据集上，比最先进的 GNN/Transformer 基线 **显著提升** 预测精度。 |
| **10** | *Learning Product Graphs from Spectral Templates* | 针对 **高维乘积图**（如脑信号多视角、图像多视图）提出 **谱模板** 学习框架，显著降低计算复杂度。 | - 直接从 **product spectral templates** 逆推 **乘积图结构**，无需对高维信号直接建模。<br>- 支持 **任意类型的图乘积**（不要求事先知道是 Kronecker、Cartesian 等），参数更少。 | 在合成数据、**脑电信号** 与 **多视角图像** 实验中均取得 **解释性强且性能领先** 的结果。 |
| **12** | *HAQJSK: Hierarchical-Aligned Quantum Jensen‑Shannon Kernels for Graph Classification* | 首创 **Hierarchical Aligned Quantum Jensen‑Shannon (HAQJSK)** 核，融合 **层次对齐结构** 与 **Continuous‑Time Quantum Walk (CTQW)** 信息。 | - 将不同尺寸的图对齐到 **层次转移邻接矩阵** 与 **密度矩阵**，实现 **固定维度表示**。<br>- 通过 **Quantum Jensen‑Shannon Divergence (QJSD)** 计算相似度，保证 **置换不变** 与 **正定性**。 | 在标准图分类基准（如 **MUTAG、PROTEINS**）上优于多数经典图核及已有量子核。 |
| **11** | *Grassmann Manifold Flows for Stable Shape Generation* | 将 **连续归一化流 (normalizing flows)** 移植至 **Grassmann 流形**，实现 **形状空间** 的稳定生成。 | - 在流形上直接学习 **概率分布**，自然去除旋转、翻转等冗余变换的影响。<br>- 在 **log‑likelihood / ELBO** 指标上超越最新的生成模型。 | 在 3D 形状数据集上生成质量高，证明在 **几何形状生成** 中的潜力。 |

> **趋势观察**：图学习正从 **单一数据集** 向 **多环境、跨域** 迁移；**对抗式/不变式增广**、**层次对齐** 与 **谱/量子约束** 成为提升鲁棒性与可解释性的关键技术。

---

## 四、时序建模与离散事件预测  

### 4.1 方向共性  
- **从观测序列自动恢复 governing laws**（如 ODE）或 **预测多步、多点离散事件**。  
- **模型可解释性**（符号化方程、概率分布） 与 **高效推断**（一次前向即可） 是竞争焦点。  

### 4.2 代表性工作  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|------|----------|----------|-----------|
| **2** | *Discovering ordinary differential equations that govern time-series* | 首个 **Transformer‑Seq2Seq** 能在仅一条观测解的情况下 **符号化恢复标量 autonomous ODE**。 | - 预训练于大规模 ODE 合成库，实现 **一次前向** 推断；<br>- 对复杂表达式恢复能力优于或持平现有符号回归方法。 | 多种合成与真实动力系统（如摆动、化学反应）实验表明符号恢复准确率提升。 |
| **13** | *Beyond Hawkes: Neural Multi‑event Forecasting on Spatio‑temporal Point Processes* | 提出 **Transformer + Normalizing Flow + Probabilistic Layer** 的统一网络，实现 **批量预测** 多个未来离散事件的时空分布。 | - 兼容 **Hawkes** 基准，同时突破单事件/单尺度限制。<br>- 在 **南加州地震、Citibike、COVID‑19** 等数据上实现 **SOTA**。 | 通过对比 NLL、RMSE、召回率等指标，显著优于传统 Hawkes 与最新深度点过程模型。 |
| **17** | *A Comprehensive Survey of Regression Based Loss Functions for Time Series Forecasting* | 系统梳理 **14 种回归损失**（如 MSE、MAE、Huber、Quantile、Scale‑Invariant 等）在 **时序预测** 中的适用情境。 | - 为每种 loss 给出 **理论解释 + 实验对比**，并提供 **GitHub** 代码。<br>- 指出 **稳健 loss**（如 Huber）在噪声/偏斜数据上可作为通用基准。 | 在多公开时序数据集上对比实验，验证 **几乎所有数据集** 中 **Huber / MSE** 均表现良好。 |
| **14** | *Small Language Models for Tabular Data* | 将 **小型语言模型 (LLM)** 直接用于 **小规模、低质量表格数据**，通过 **字符级序列编码** 进行端到端学习。 | - 无需特征工程、清洗或标准化，模型内部自行学习特征嵌入。<br>- 通过 **输入归因** 可解释每列特征的重要性。 | 在若干公开表格基准（如 **Bank Marketing、Adult**) 上創下 **record classification accuracy**。 |

> **趋势观察**：时序/离散事件预测正跨越 **符号物理发现** 与 **深度概率建模** 两大阵营；**Transformer** 与 **Normalizing Flow** 的组合在多事件、跨尺度预测中表现出强大的灵活性。  

---

## 五、生成式模型、数据增强与自监督  

| 编号 | 题目 | 生成/增强技术 | 关键创新点 | 主要实验成果 |
|------|------|----------------|------------|--------------|
| **5** | *
