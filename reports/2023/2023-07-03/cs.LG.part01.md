# 2023-07-03 · cs.LG · Part 1/1

> 论文数：48 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑07‑03 cs.LG 研究动态报告  

**数据来源**：当天 arXiv cs.LG 分类下 48 篇论文的标题与摘要。  

**编写原则**  

- 只依据摘要信息撰写，绝不自行推断。  
- 保留 all 专有名词、模型/数据集/方法的英文原文。  
- 对每篇论文给出核心贡献、方法亮点、实验或应用场景。  
- 同一研究方向的论文先给出共性概括，再分别指出差异与创新。  
- 结构化、层次分明，兼顾科研深度与科普可读性。  

---

## 一、热点研究方向概览  

| 方向 | 主要议题 | 代表性论文（编号） |
|------|----------|--------------------|
| **1. 可解释性、鲁棒性与安全** | 知识价值评估、特征归因确认偏差、模型对抗攻击、数据中毒、分布漂移、异常检测、对抗鲁棒性 | 1、9、11、12、24、25、42、44 |
| **2. 图神经网络 (GNN) 与时序图** | 图级异常检测、图分类/链接预测综述、解释引导的数据增强、时序图基准、平面图完全不变性、交通流预测、动态图回声网络 | 5、10、22、23、32、36、39 |
| **3. 自监督、迁移学习与大模型搜索** | 自监督药物发现、任务相关性度量、Neural Architecture Transfer 2、一次性全网 (OFAv2) 及其迁移、对比学习在 HAR 中的细调 | 7、8、17、29 |
| **4. 强化学习 (RL) 与多智能体** | 多智能体对抗/协作的鲁棒性、批量学习在双模环境、理论分析的神经 ODE 与时间序列、视角泛化、理论激励（Theory‑of‑Mind） | 12、13、20、21、27 |
| **5. 时序/跨域预测与异常检测** | ImDiffusion（时序缺失+扩散）、Neural Chronos ODE、COVID‑19 人口年龄敏感性分析、流行病预测（CNN+Data Assimilation） | 3、4、26、21 |
| **6. 大模型部署与效率** | 移动端 Diffusion（Stable Diffusion）、Rockmate（PyTorch 重新计算内存调度） | 33、38 |
| **7. 医疗健康与生物信息** | Alzheimer 开放集诊断（OpenAPMax、OpenClinicalAI）、Amyloid‑β 因果推断、血糖预测可解释模型 | 16、18、45、40 |
| **8. 统计学习理论与方法创新** | Neural Hilbert Ladders、神经网络层次 RKHS、在线最近邻分类、主动学习代表错误、半监督概念分解、主题模型 vMF+OT | 31、30、19、14、35、6 |
| **9. 生成模型与采样理论** | 学习扩散采样的变分框架、Improved sampling via learned diffusions | 34、4（扩散在异常检测） |

> **整体趋势**：  
> 1. **解释性与安全性** 仍是主流，尤其在模型可解释性、对抗/中毒防御、分布漂移下的不确定性估计方面出现大量方法论创新。  
> 2. **图神经网络** 持续向 **时序/动态**、**解释驱动**、**完全图同构** 方向深化，伴随 **Temporal Graph Benchmark** 的发布，为统一评估提供了基础设施。  
> 3. **自监督+大模型搜索** 通过一次性全网（OFAv2）与迁移技术显著降低 NAS 成本。  
> 4. **强化学习** 正向 “鲁棒性+多智能体协同” 迁移，尤其关注 **对抗攻击** 与 **多模环境** 的训练技巧。  
> 5. **边缘部署** 越来越关注 **扩散模型** 与 **内存优化**（如 Rockmate），显示生成模型的工业化进程。  

---

## 二、代表性工作细读  

### 1. 可解释性与鲁棒性  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|----------|----------|----------|-----------|
| **1** | *Worth of knowledge in deep learning* | 提出一个 **模型无关** 框架，用量化实验评估**先验知识价值**，揭示数据量、估计范围对知识价值的依赖关系（依赖、协同、替代效应）。 | 借鉴**可解释机器学习**思想，使用 **M‑estimator** 量化知识贡献，可直接套用到常见网络（CNN、Transformer 等）。 | 在多种网络结构上实验，展示框架可帮助提升 **informed ML** 表现并识别不恰当的先验。 |
| **9** | *Thompson Sampling under Bernoulli Rewards with Local Differential Privacy* | 在 **本地差分隐私 (LDP)** 约束下，对 **多臂赌博机** 的 **Thompson Sampling** 提供 **随机 regret** 上界。 | 分别分析 **线性、二次、指数** 三种 LDP 机制，推导对应 regret 边界并进行数值仿真。 | 实验展示不同隐私预算 ε 下收敛行为，验证理论分析。 |
| **11** | *Fixing confirmation bias in feature attribution methods via semantic match* | 提出 **semantic match** 概念，用结构化实验检验特征归因结果是否真正对应 **人类概念**，缓解确认偏差。 | 基于 **Cinà et al. 2023** 框架，设计 **平滑激活图** 作为子符号解释；提供 **指标** 衡量 semantic match；在 **表格、图像** 两类任务上验证。 | 通过实验展示该方法能够发现 **有用**（聚焦真实对象）与 **有害**（聚焦伪相关）两类行为。 |
| **24** | *What Distributions are Robust to Indiscriminate Poisoning Attacks for Linear Learners?* | 对 **线性学习器** 在 **无差别投毒** 场景下进行理论分析，给出 **高斯分布** 的 **最优攻击** 行为并阐明何种分布天然鲁棒。 | 证明当 **类别分布分离度高且方差低**，且 **投毒点集合规模受限** 时，线性模型可抵御攻击。 | 解释了实证中不同基准数据集对投毒攻击的差异，为防御设计提供先验。 |
| **25** | *Empirically Validating Conformal Prediction on Modern Vision Architectures Under Distribution Shift and Long-tailed Data* | 系统评估 **后验式与训练式** **Conformal Prediction** 在 **分布漂移** 与 **长尾** 场景下的安全性。 | 在 **大规模视觉模型**（ResNet、ViT 等）与 **ImageNet‑R、ImageNet‑A** 等漂移数据集上实验。 | 发现多数方法在漂移情况下失去 **安全保证**，长尾类别常出现 **误差率** 超标，提示部署须慎重。 |
| **42** | *Robust Uncertainty Estimation for Classification of Maritime Objects* | 将 **Monte Carlo Dropout** 的 **类内不确定性** 与 **异常检测** 技术结合，得到更完整的 **不确定性度量**。 | 在公开的 **CIFAR‑10** 与内部 **SHIPS** 数据集上评估，显著降低 **FPR95**（8% 提升）且 **宽容度** 提升 77%。 | 方法 **模型无关**，无需重新训练即可提升海事目标分类的鲁棒性。 |
| **44** | *Systematic Bias in Sample Inference and its Effect on Machine Learning* | 揭示 **小样本推断** 会导致对少数族群的 **系统性低估**，解释机器学习中常见的 **少数族群预测偏差**。 | 通过 **70+ 子样本** 在 **Adult** 与 **COMPAS** 数据集上进行实验，展示 **小样本推断偏差指标** 与实际低估率的高相关（0.56 / 0.85）。 | 为公平性研究提供了统计层面的解释框架。 |

**共性**：这些工作均以 **理论或经验** 方式解释 **模型在真实环境中的安全/公平风险**，并提供 **度量或改进手段**，体现了当前机器学习向 **可靠 AI** 转型的关注点。

---

### 2. 图神经网络与时序图  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/数据集 |
|------|----------|----------|----------|------------|
| **5** | *Graph-level Anomaly Detection via Hierarchical Memory Networks* | 首次提出 **层次记忆网络 (HimNet)** 同时学习 **节点层** 与 **图层** 正常模式，实现局部与全局异常图检测。 | 采用 **图自编码器** + **两级记忆模块**（node memory、graph memory），端到端训练。 | 在 **16** 个真实图数据集上显著超越 SOTA，且对异常污染具有鲁棒性。 |
| **10** | *A Survey on Graph Classification and Link Prediction based on GNN* | 系统综述 **GNN** 在 **图分类 / 链路预测** 中的 **卷积算子** 与 **池化算子**，并划分 **注意力、自动编码器** 两大类模型。 | 归纳 **数据集**（e.g., MUTAG、PROTEINS）与 **应用场景**，为后续研究提供完整图景。 |
| **22** | *Temporal Graph Benchmark for Machine Learning on Temporal Graphs* | 发布 **Temporal Graph Benchmark (TGB)**，提供 **大规模、跨领域** 的时序图数据集（社交、交通、金融等），并配套 **评估协议** 与 **自动化 pipeline**。 | 实验显示 **简单方法** 往往优于现有时序图模型，凸显 **基准多样性** 对方法评估的重要性。 |
| **23** | *ENGAGE: Explanation Guided Data Augmentation for Graph Representation Learning* | 引入 **解释驱动的对比数据增强**，利用 **平滑激活图** 评估节点重要性，进而 **保留关键结构**、**去除冗余信息**。 | 两种 **结构/特征** 增强方案，理论上基于 **信息论** 证明有效性。 | 在 **图级 / 节点级** 多任务上，多种 GNN 架构均取得提升。 |
| **32** | *PlanE: Representation Learning over Planar Graphs* | 针对 **平面图** 设计 **完整不变性** 学习框架，灵感来源于 **Hopcroft‑Tarjan** 同构算法。 | 可扩展至 **大规模**，在 **Planar Graph Benchmarks** 中取得 **多项 SOTA**。 |
| **36** | *ESGCN: Edge Squeeze Attention Graph Convolutional Network for Traffic Flow Forecasting* | 在交通流预测中加入 **Edge Features** 与 **Edge Attention**，自适应生成 **Adjacency Matrix**，并加入 **节点对比损失**。 | 组合 **W‑module**（逐节点卷积）与 **ES‑module**（时空 GCN），显著提升四大真实交通数据集的预测精度。 |
| **39** | *Dynamical Graph Echo State Networks with Snapshot Merging for Dissemination Process Classification* | 将 **快照合并** 的数据增广与 **DynGESN**（图回声网络）结合，用 **多个 reservoir 编码器** 捕获时空特征，改进 **信息传播分类**。 | 在 **6** 个 DPC 基准上优于原始 DynGESN 与若干核方法。 |

**共性**：  

- **异常检测** 与 **时序图学习** 是两大热点。  
- **解释驱动**（ENGAGE）和 **层次记忆**（HimNet）展示了 **从局部到全局** 的信息整合趋势。  
- **Benchmark**（TGB）和 **Survey**（[10]）为该领域提供了 **统一评价平台**，预计会推动更系统化的比较实验。  

---

### 3. 自监督、迁移学习与大模型搜索  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/结果 |
|------|----------|----------|----------|----------|
| **7** | *Understanding the Transferability of Representations via Task-Relatedness* | 提出 **Task‑Relatedness** 度量（类先验、标签集、特征差异）作为 **迁移学习可行性上界**，无需目标任务标签即可估计迁移效果。 | 通过 **上界公式** 与 **实证相关性**（高相关性 0.8+）验证该指标可用于 **模型池选择**。 | 在 **视觉 & 语言** 多任务上实验，显著提升模型选取效率。 |
| **8** | *CardiGraphormer: Unveiling the Power of Self‑Supervised Learning in Revolutionizing Drug Discovery* | 将 **Self‑Supervised Learning**、**Graphormer** 与 **Cardinality Preserving Attention** 融合，提出 **CardiGraphormer**，在 **药物发现** 场景提升分子表征质量。 | SSL 预训练 + GNN 双路径，能够处理 **节点、子图、全图** 任务；显著降低计算时间。 | 在多个药物属性预测基准上超越传统 GNN，展示了 **可解释性** 与 **效率** 双重优势。 |
| **17** | *Neural Architecture Transfer 2: A Paradigm for Improving Efficiency in Multi‑Objective Neural Architecture Search* | 在 **OFAv2** 超网络基础上，提出 **NATv2**，通过 **初始化/预处理/归档更新** 策略以及 **后处理微调**，提升 **多目标 NAS** 效率与子网质量。 | 充分利用 **
