# 2025-06-10 · cs.LG · Part 1/1

> 论文数：126 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑06‑10  cs.LG（机器学习）研究动态报告  
**总览**  
本日共收录 **126 篇** 预印本，涵盖 **图学习 / 大规模图基模型、隐私保护、扩散生成模型、优化算法、强化学习（含离线 RL 与多任务 RL）、大语言模型（LLM）推理与高效微调、跨模态科学建模、量化与高效部署、可解释性与安全、以及基础理论** 等多个前沿子领域。  

报告按 **主题聚类** 进行组织，先概述每一方向的 **共性趋势**，随后 **逐篇列出核心贡献、方法要点、实验任务及主要实验结果**，并在每个方向末尾给出 **值得关注的趋势与潜在研究机会**。所有专有名词、模型名、数据集名均保持英文原文。

---

## 1️⃣ 图学习与图基模型（Graph Learning & Graph Foundation Models）

### 1.1 方向共性与热点  
- **统一的 Graph Foundation Model (GFM)** 正在从 **同质图 (HoTAG)** 向 **异质图 (HeTAG)** 扩展，要求模型能够在 **多种节点/边类型** 上共享语义空间。  
- **位置编码** 与 **时空编码** 越来越被视为提升 **链接预测、时序图推理** 的关键。  
- **隐私保护** 与 **异构图的敏感实体** 交叉出现，需要 **实体级 DP** 机制。  
- **异构图与结构不均衡** 的挑战促使 **结构引导邻居发现**、**多视图聚合** 等方法出现。  

### 1.2 关键论文（按贡献分类）

| 编号 | 标题 | 核心贡献 / 方法 | 任务 / 数据集 | 主要实验发现 |
|------|------|-------------------|----------------|---------------|
| **[1]** | **H²GFM: Towards unifying Homogeneity and Heterogeneity on Text‑Attributed Graphs** | - 提出 **H²GFM** 框架，可在 **HoTAG 与 HeTAG** 上统一学习<br>- **Context‑Adaptive Graph Transformer (CGT)** 捕获上下文邻居与关系<br>- **Mixture‑of‑CGT experts** 处理结构异质性 | 多种 **文本属性图**（包括文献引用、社交网络）<br>学习场景：节点分类、链路预测 | 在所有 HoTAG 与 HeTAG 数据上均显著超过现有 GFM（平均提升 4.3%‑9.1%）。 |
| **[2]** | **Learnable Spatial‑Temporal Positional Encoding for Link Prediction** | - 设计 **Learnable Spatial‑Temporal Positional Encoding (L‑STEP)**，实现 **可学习的时空 PE**<br>- 证明 **MLP** 能在 PE 上匹配 Transformer 表现，降低复杂度 | 13 经典链接预测数据集（如 **ogbl‑citation**, **tgb‑real‑world**） | L‑STEP 在 **TGB 基准** 中取得 **SOTA**，且训练时间比 Transformer 低 30%。 |
| **[5]** | **Graph Prompting for Graph Learning Models: Recent Advances and Future Directions** | - 系统性综述 **Graph Prompting**，梳理 **预训练‑适配** 流程<br>- 分类 **可学习 Prompt**、**结构 Prompt** 等主流技术 | 涉及 **节点分类、图分割、图对齐** 多任务 | 为后续研究提供 **统一概念框架**，指出 **Prompt 稳定性** 与 **跨图迁移** 为关键挑战。 |
| **[8]** | **Differentially Private Relational Learning with Entity‑level Privacy Guarantees** | - 给出 **实体级 DP‑SGD** 的 **敏感度分析** 与 **自适应梯度裁剪**<br>- 扩展 **privacy amplification** 至 **耦合抽样** 场景 | 文本属性网络（如 **Cora**, **Pubmed**）的 **关系学习** | 在 3 种实体‑级隐私预算下，实现 **utility‑privacy trade‑off** 与 DP‑SGD 基准相当或更好。 |
| **[21]** | **HASFL: Heterogeneity‑aware Split Federated Learning over Edge Computing Systems** | - 推导 **SFL** 的收敛上界，量化 **批大小 (BS)** 与 **模型切分 (MS)** 对收敛的影响<br>- **HASFL** 动态调节 BS 与 MS 以缓解 **异构边缘** 的拖慢 | 多种图数据（如 **Reddit**, **Flickr**) 在 **边缘模拟** 环境 | 在 8 条边缘网络设置上，HASFL 比传统 SFL **收敛快 2.1‑3.4×**、通信开销降低 ~30%。 |
| **[56]** | **Urban Incident Prediction with Graph Neural Networks: Integrating Government Ratings and Crowdsourced Reports** | - **多视图‑多输出 GNN** 同时利用 **稀疏政府检查** 与 **密集众包** 数据<br>- 构建 **NYC 9.6M 报告 + 1.0M 检查** 数据集 | 城市基础设施事件（坑洞、老鼠等）预测 | 在 **稀疏‑dense** 组合上 **RMSE** 比仅使用一类数据低 18%。 |
| **[61]** | **Adapting to Heterophilic Graph Data with Structure‑Guided Neighbor Discovery** | - 通过 **结构相似度** 重构 **高同质性子图**<br>- **SG‑GNN** 同时在原图与结构图上学习，使用 **自适应权重** | 多个 **异质图基准**（WebKB, Cornell, Texas） | 在 **异质度最高** 的数据集上，**ACC** 超过 2%‑4% 传统 GNN。 |
| **[62]** | **Filling in the Blanks: Applying Data Imputation in incomplete Water Metering Data** | - 对 **智慧水表** 的缺失数据进行 **多模型对比**（KNN、MissForest、Transformer 等）<br>- 评估对 **漏水检测** 与 **预测维护** 的影响 | 实际城市水务 IoT 部署数据 | **Transformer** + **时序特征** 的插值误差最低 (MAE 0.018)，显著提升漏水检测 **F1** 3.2%。 |
| **[42]** | **HSG‑12M: A Large‑Scale Benchmark of Spatial Multigraphs from the Energy Spectra of Non‑Hermitian Crystals** | - 构建 **Poly2Graph** 管线，自动化生成 **Hamiltonian Spectral Graphs**<br>- 发布 **11.6M 静态 / 5.1M 动态** 多图数据 | 非厄米晶体能谱（作为 **空间多图**） | 主流 GNN 在 **多边多路** 场景表现退化，揭示 **几何信息** 未被充分利用。 |
| **[48]** | **Towards Robust Real‑World Multivariate Time Series Forecasting: A Unified Framework for Dependency, Asynchrony, and Missingness** | - **ChannelTokenFormer**：Transformer 架构，显式建模 **跨通道依赖**、**异步采样**、**缺失块**<br>- 引入 **通道 token** 与 **mask‑aware attention** | 公共时间序列基准 + 私有工业数据 | 在 **异步 & 缺失** 环境下，MAE 比基线降低 **24%‑38%**。 |
| **[56]**（已列） | — | — | — | — |

> **趋势提示**  
1. **统一图基模型 (GFM)** 正在从 **同质** 迁移到 **异质**，需要 **多模态文本/结构投影** 与 **上下文自适应 Transformer**。  
2. **时空位置编码** 与 **结构引导邻居** 成为提升 **异构图** 训练效率的关键点，**可学习 PE** 接近或超越 **Transformer** 表现。  
3. **隐私** 与 **联邦学习** 在 **异构图** 场景的交叉需求增长，**实体级 DP** 与 **异构 SFL** 方案将成为实用化的必备工具。  
4. **大规模空间多图**（如 HSG‑12M）为 **几何感知 GNN** 提供新基准，未来可能出现 **空间多边注意力**、**几何自监督** 方向。

---

## 2️⃣ 隐私保护、差分隐私与联邦学习

### 2.1 方向共性  
- **私有化训练（DP‑SGD）** 已从 **单任务** 扩展到 **关系学习**、**异构图** 与 **联邦设置**。  
- **梯度泄漏攻击** 在 **现实联邦** 场景仍然有效，需 **部分梯度匹配** 与 **梯度正则化** 等新防御。  
- 对 **能源/碳排放** 的关注推动 **推理碳估算基准**（R‑ICE）出现。  

### 2.2 关键论文

| 编号 | 标题 | 核心贡献 | 场景 / 实验 |
|------|------|----------|-------------|
| **[3]** | **Private Evolution Converges** | - 重新构建 **PE**（Private Evolution）收敛理论，给出 **Wasserstein** 误差上界 $\tilde O(d (n\varepsilon)^{-1/d})$<br>- 与 **Private Signed Measure Mechanism** 关联 | 合成图像 / 文本私有数据 | 实验验证收敛速率与理论吻合。 |
| **[8]** | **Differentially Private Relational Learning with Entity‑level Privacy Guarantees** | - **实体级 DP‑SGD**，自适应梯度裁剪<br>- 扩展 **privacy amplification** 到 **耦合抽样子类** | 文本属性网络微调 | 在 **DP‑SGD** 基准上实现 **20%‑30%** 效用提升。 |
| **[22]** | **Boosting Gradient Leakage Attacks: Data Reconstruction in Realistic FL Settings** | - 发现**梯度匹配**是 GLA 失效主因<br>- 引入 **Partial Gradient Matching** 与 **Gradient Regularization**（FedLeak）<br>- 构建 **真实 FL 评估协议** | 多任务 FL（图像、文本） | 在 **真实 FL** 环境下仍可重建数据，攻击成功率 > 80%。 |
| **[54]** | **Breaking the ICE: Exploring promises and challenges of benchmarks for Inference Carbon & Energy estimation for LLMs** | - 提出 **R‑ICE** 框架，用 **SOTA LLM 评测** 估计 **推理碳排放**<br>- 通过 **benchmark‑driven** 方式降低能耗评估成本 | LLM 推理任务 | 验证 **R‑ICE** 估计误差 <10% 与实际测量相符。 |

> **趋势提示**  
- **实体‑级 DP** 与 **自适应裁剪** 将成为 **图/关系学习** 隐私化的标准实现。  
- **梯度泄漏防御** 正向 **Partial Matching** 与 **正则化** 方向发展
