# 2024-08-07 · cs.LG · Part 1/1

> 论文数：42 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑08‑07 cs.LG 研究动态报告  
**共计 42 篇论文**（第 1/1 部分），覆盖 **优化与仿真、图学习、时序建模、数据价值/公平性、鲁棒性与解释、训练效率与硬件加速、方法论与综述** 等多个热点方向。以下报告按主题归类，先概括共性，再对每篇工作进行逐一解读，力求让非专业读者也能把握核心贡献与潜在影响。

---

## Ⅰ. 热点方向概览

| 方向 | 代表性议题 | 核心技术/方法 | 关键数据/实验 |
|------|------------|--------------|----------------|
| **1. 结构优化与控制** | 物理驱动的拓扑优化、路径规划、能源系统调度、地热注入安全 | Gaussian‑process‑based TO、层次化神经构造 TSP、强化学习 + 传统控制、RL 环境库、基于 Convex 的后训练剪枝 | Stokes 流功耗、工业 TSP 实例、配电网 ESS 调度、地下储层仿真 |
| **2. 生成式数据仿真** | 合成零售交易、空间轨道、口语数学 → LaTeX | GAN (SKU‑aware)、VAE（周期轨道）、大规模文本‑到‑LaTeX 数据集 | 15 项不平衡分类数据、23 M 条口语‑公式对 |
| **3. 图神经网络 & 图表示学习** | 节点相似度引导的聚类、图知识探针、子图预测、异构交通流 | 对比学习 + 相似度矩阵、GraphProbe、多任务 VGAE、Heterogeneous Spatio‑Temporal Graph Sequence Network | 8 项图聚类基准、6 项子图查询、真实交通 OD‑需求 |
| **4. 时序预测 & 可解释性** | 多序列需求预测、时间‑频域解释、因果干预、早期临床因果预测 | Inter‑Series Transformer、SpectralX、InPer、Transformer‑TSF | UCR 时序基准、医疗 SOFA/SAPS‑II、供应链需求 |
| **5. 数据价值、样本选择与不平衡学习** | 影响函数挑选核心训练样本、单元格级别数据估值、MEB‑SMOTE、噪声标签 + 最优传输 | Influence‑function‑based coreset、2D‑OOB、MEB‑SMOTE、Loss‑distance + OT | 40 k 条信用卡记录、15 个不平衡基准、合成噪声标签 |
| **6. 鲁棒性、对抗与解释复杂度** | 域泛化、过平滑、输出多样性对抗、模型解释硬度 | InPer (因果介入+扰动)、Loss Concentration、ReACG、Hard‑to‑Explain 复杂度分析、LaFA 攻击 NMF | 多跨域任务、ImageNet 对抗实验、理论梯度分析 |
| **7. 优化训练效率 & 硬件加速** | 大模型 KV 缓存压缩、并行注意力、Mamba 变长序列、激活函数扩展、适应性摩擦优化器 | FDC、Tree Attention、PackMamba、Activations‑Through‑Extensions、sigSignGrad/tanhSignGrad | Llama‑3.1‑8B、A100 GPU、ResNet‑50、ViT |
| **8. 方法论、综述 & 交叉学科** | 异构 NAS+自动代码优化、时间序列异常检测综述、学习率无关 RL、Pareto‑optimal 学习增强算法 | NAS+ACO、Taxonomy + Survey、模型选择+学习率‑free、平滑性能配置 | 大规模基准、公开数据集、RL‑ADN 环境库 |

---

## Ⅱ. 代表性工作细分

### 1️⃣ 结构优化与控制  
| 编号 | 论文 | 核心贡献 | 方法亮点 | 任务/应用 |
|------|------|-----------|----------|------------|
| **[1]** | Simultaneous and Meshfree Topology Optimization with Physics‑informed Gaussian Processes | 首个 **GP‑驱动的拓扑优化**，摆脱离散网格，连续、无网格 (mesh‑free) 表示 | 将所有设计/状态变量建模为 **GP**，均值函数由共享深度网络参数化；一次 forward 循环即可同时求解状态方程与性能指标的惩罚化优化 | 四个 Stokes 流功率最小化案例，展示对滤波、初始化的鲁棒性 |
| **[6]** | Hierarchical Neural Constructive Solver for Real‑world TSP Scenarios | 针对工业级 TSP 引入 **层次化** 选择层 + **近似聚类**，显著提升在“局部邻近”分布下的解质量 | Choice Layer 受 Hypernetwork 启发、聚类受 EM 启发；统一处理“最近邻”与“全局聚类”两层信息 | 真实物流/配送场景，超过传统 Transformer 与经典启发式方法 |
| **[13]** | AI‑Driven approach for sustainable extraction of earth's subsurface renewable energy while minimizing seismic activity | 将 **强化学习 (RL)** 与 **鲁棒控制** 结合，实现对地下流体注入致震的实时抑制 | RL 负责动态调节控制器参数，控制器本身保证安全与最小功率；在多场景需求下验证了控制‑RL 的协同可靠性 | 深层地热、碳捕获、氢存储的注入控制 |
| **[15]** | RL‑ADN: A High‑Performance Deep Reinforcement Learning Environment for Optimal Energy Storage Systems Dispatch in Active Distribution Networks | 发布 **RL‑ADN** 开源库，提供 **Gaussian Mixture + Copula** 数据增强、**Laurent** power‑flow求解器，显著提升训练效率 | 数据增强通过 GMM‑Copula 生成多样化场景；Laurent 求解器极大削减每步功率流计算量 | 配电网中 ESS 调度，训练速度提升 10×，适配大规模网络 |
| **[17]** | A Convex‑optimization‑based Layer‑wise Post‑training Pruner for Large Language Models | 首个 **后训练** 用 **凸优化 (FISTA)** 实现的 LLM 剪枝，避免昂贵微调 | 在每层加入 **ℓ₁** 稀疏约束 + **累计误差校正**，支持 2:4 半结构化稀疏，跨模型 (OPT/LLaMA 系列) 皆表现优于 SOTA | 125 M‑70 B 参数模型，保持原始精度，显著降低推理 FLOPs |
| **[33]** | PowerPM: Foundation Model for Power Systems | 构建 **电力时间序列 (ETS)** 基础模型，采用 **Masked ETS Modeling + Dual‑view Contrastive** 双层自监督 | 两级编码：Temporal Encoder 捕捉时序+外部变量，Hierarchical Encoder 捕获层级关联；大规模预训练后在 5 种下游任务均实现 SOTA | 电力需求预测、异常检测、用户行为分析；跨私有/公开数据集均保持泛化 |

### 2️⃣ 生成式数据仿真  
| 编号 | 论文 | 核心贡献 | 方法亮点 | 任务/应用 |
|------|------|-----------|----------|------------|
| **[12]** | Consumer Transactions Simulation through Generative Adversarial Networks | 首个 **SKU‑aware GAN** 用于零售交易仿真，模型显式考虑商品库存约束 | 将 SKU 可用性嵌入为 **超图 (hyper‑graph) embeddings**，生成符合库存限制的交易序列 | 零售需求预测、库存优化；实验显示生成样本在商品组合分布上更逼真 |
| **[16]** | Generative Design of Periodic Orbits in the Restricted Three‑Body Problem | 使用 **Variational Auto‑Encoder (VAE)** 学习 CR3BP 周期轨道的内部表征，直接生成新轨道 | 基于大型周期轨道数据集训练，设计 **物理评估指标**（能量、周期误差）验证生成质量 | 航天任务轨道设计、天体动力学研究 |
| **[41]** | MathBridge: A Large Corpus Dataset for Translating Spoken Mathematical Expressions into LaTeX Formulas | 构建 **23 M** 条口语‑LaTeX 对齐数据集，显著提升模型从口语数学到 **LaTeX** 的转换能力 | 通过自动语音识别 + 规则对齐生成高质量对齐；在 T5‑large 上实验显示 sacreBLEU 从 4.77 提升至 46.8 | 教育技术、教育视频字幕、数学搜索引擎 |

### 3️⃣ 图神经网络与图表示学习  
| 编号 | 论文 | 核心贡献 | 方法亮点 | 实验说明 |
|------|------|-----------|----------|----------|
| **[20]** | Reliable Node Similarity Matrix Guided Contrastive Graph Clustering (NS4GC) | 引入 **可靠的节点相似度矩阵** 来指导对比学习，使聚类保持语义相似性 | 通过 **节点‑邻居对齐** + **语义感知稀疏化** 估计理想相似度矩阵；兼顾精度与稀疏性 | 8 大真实图数据集，显著超越现有对比聚类基准 |
| **[25]** | Knowledge Probing for Graph Representation Learning (GraphProbe) | 首个 **图表示探针框架**，系统评估不同 GNN 对 **节点‑路径‑结构** 知识的编码能力 | 设计三类探针 (node‑wise, path‑wise, structural)；覆盖 GCN、WeightedGCN、Self‑supervised GNN 等 9 种模型 | 6 个基准图任务，结果显示 GCN/WeightedGCN 在多任务上更通用 |
| **[32]** | Deep Generative Models for Subgraph Prediction | 将 **Variational Graph Auto‑Encoder (VGAE)** 用作 **子图查询** 的概率生成模型，支持 **零样本** 推断 | 通过 Bayesian Optimization 调整链接/特征/标签权重；提供确定性 & 采样两种推断方式 | 6 大图数据集，AUC 提升 0.06‑0.20，验证生成模型在子图预测上的优势 |
| **[39]** | Heterogeneous Graph Sequence Neural Networks for Dynamic Traffic Assignment | 通过 **异构图** 融合路段、OD 虚链接，学习 **时空关系** 以预测全网络流量 | 采用 **图编码‑解码** 框架，隐式学习车辆路径选择；在 **不完整 OD** 情况下仍保持高精度 | 实际城市交通网络实验，展示对缺失 OD 数据的鲁棒性 |
| **[34]** | Tree Attention: Topology‑aware Decoding for Long‑Context Attention on GPU clusters | 将 **树形归约** 用于跨 GPU 的 **Exact Attention**，实现 8× 加速、2× 内存节省 | 与 Ring Attention 对比，通信量更低；支持多种 GPU 拓扑 (H100 DGX、AMD MI300x、RTX 4090) | Llama 3.1‑8B 解码实验显示 4× 速率提升 |
| **[35]** | FDC: Fast KV Dimensionality Compression for Efficient LLM Inference | 通过 **自适应压缩率**（按层/头部重要性）实现 KV 缓存维度压缩，去除 Palu 的解压步骤 | 结合改进的 Attention Kernel 解决负载不均衡；在保持 99% 精度的前提下降低 64% 完成时间 | 与 Palu 对比，吞吐量提升至 1.97×，适用于大规模 LLM 推理 |
| **[23]** | PackMamba: Efficient Processing of Variable‑Length Sequences in Mamba training | 针对 **Mamba** (状态空间模型) 的可变长序列训练瓶颈，提出 **PackMamba** 高吞吐实现 | 改写并行算子避免跨序列信息泄露；在 A100 上 1.4B/2.8B 模型分别提升 3.06× / 2.62× | 证明对变长序列的批处理可显著提升 GPU 利用率 |
| **[24]** | Inter‑Series Transformer: Attending to Products in Time Series Forecasting | 在供应链需求预测中加入 **跨序列注意力**，帮助模型捕获稀疏、交叉影响 | 统一多任务 Transformer，初始层执行 **Series‑wise Attention**；在医械制造案例及公开 UCR 需求集上均优于基准 | 解决需求稀疏、跨品类关联的实际难题 |
| **[11]** | Time is Not Enough: Time‑Frequency based Explanation for Time‑Series Black‑Box Models (SpectralX) | 首个 **时‑频双域解释** 框架，可插拔任意扰动型 XAI 方法 | 引入 **Feature Importance Approximations (FIA)**，在 **时‑频域** 直接评估特征贡献；用户实验证实解释可解释性 | 在 UCR 多数据集和合成数据上对比 SHAP/Grad‑CAM，FIA 在频域表现更佳 |

### 4️⃣ 数据价值、样本选择与不平衡学习
