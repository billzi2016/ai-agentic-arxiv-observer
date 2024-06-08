# 2024-06-04 · cs.LG · Part 1/1

> 论文数：118 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑06‑04 cs.LG 每日研究动态报告  
（共 118 篇论文，全文基于摘要原文撰写，未自行推断，专有名词、模型/数据集名称保持英文原样）

---

## 一、热点方向概览  

| 方向 | 关键论文（编号） | 主要研究内容 |
|------|----------------|--------------|
| **神经算子与偏微分方程（Neural Operators / PDE）** | 1, 35, 57 | 构造 **Neural Green's Operators (NGO)**、局部神经场 **AROMA**、多项式增强的 **PANN**，实现更高精度、可解释且可推广的 PDE 求解。 |
| **图神经网络、图结构增强与可扩展性** | 4, 13, 24, 65, 100, 106 | **UniAug**（基于扩散的图结构增强），理论分析 **Graph Transformers** 的自注意力与位置编码，一系列 **图对抗扩散卷积**、**Temporal Graph Rewiring**、**CTAN**，以及对 **图拓扑‑特征关系** 的系统性基准。 |
| **大模型推理、通用性与安全** | 25, 30, 63, 84, 86, 92 | **AIW** 展示 LLM 在极简算数任务上的推理崩溃；**Iteration Head** 揭示 CoT 推理背后的 “迭代头”；**LLM在硬算数**（63）对位数差异的实验解释；**Robust Conformal Prediction**（10）与 **Robust Federated CP**（10）抵御拜占庭攻击；**Uncertainty量化**（84）用于检测 LLM 幻觉。 |
| **联邦学习、隐私与鲁棒性** | 9, 10, 16, 36, 68, 113 | **FedHome 采样比较**（9），**Rob‑FCP**（10）提供拜占庭鲁棒的联邦保守预测；**Freddie**（16）实现可复现的联邦持续学习；**One‑Shot FL**（36）通过 Bayesian Pseudocoresets 大幅降低通信；**Mixture‑of‑Dirichlet‑Multinomials**（68）改进服务器端仿真；**混合精度 OTA‑FL**（113）适配异构边缘计算。 |
| **生成模型、合成数据与物理约束** | 8, 55, 115 | **Physics‑informed Diffusion**（8）在电网负荷上超越 GAN/Flow 等基线；**Transformer‑enabled Time‑Series Synthesis**（55）系统性综述；**ST‑DPGAN**（115）在时空数据上实现差分隐私。 |
| **优化与学习‑算法层面** | 2, 5, 6, 7, 17, 40, 41, 50, 52, 70, 101, 102 | **NGVI 收敛速率**（2），**Bifurcated GFlowNet**（5），**PDHG‑Net**（6）＋两阶段 L2O；**MCR²** 全局几何分析（7）；**Langevin Sampling** 硬件局限（17）；**随机策略评估** 与 GFlowNet 关联（40）；**SLTrain**（41）将稀疏+低秩用于 LLM 预训练；**Riemannian 无学习率优化**（50）；**DRVAE**（52）在连续剂量效应估计中的表征分离；**AutoActivator**（70）在类增量学习中的单元动态；**IF‑COMP**（101）用 Boltzmann Influence 函数估计数据复杂度；**适应性偏好缩放**（102）改进 RLHF。 |
| **理论分析与可解释性** | 11, 12, 18, 19, 20, 42, 43, 45, 46, 47, 71, 84, 92 | **MM‑PHATE**（11）可视化 RNN 隐状态演化；**DCSOD**（12）用 NAS 探索密集连接对 OOD 检测的影响；**DNN 验证 OOD 推广**（18）；**Inference Attacks Survey**（19）提供 3MP 分类体系；**BYOL 系列理论**（20）；**Fractal‑dimension 通用化**（42）；**带前瞻信息的 RL**（43）；**安全策略评估**（45）在元‑RL 中的下界；**Fine‑tuning 优化器调研**（46）；**聚合算法的公理化**（47）；**层次生成原型**（71）在联邦增量学习中的偏差抑制；**LLM 置信度量化**（84）；**RoutePlacer**（92）用 GNN 端到端预测布线可行性。 |
| **新型网络结构与加速** | 14, 15, 22, 23, 28, 56, 62, 77, 79, 80, 83, 88, 94 | **Bayesian Mesh GNN**（14）直接从 CAD mesh 学几何特征；**MambaDM**（15）在离线 RL 中利用多尺度序列建模；**PETRA**（22）利用可逆网络实现并行梯度计算；**CAP**（23）少量标注即可进行 NAS 预测；**ReLU‑KAN**（28）加速 KAN 训练20×；**Extended Mind Transformers**（56）用外部记忆显著提升长文本推理；**Label‑wise 不确定性**（62）细粒度判别；**Temporal K‑Arnold Transformer**（77）把 KAN 与 Transformer 结合；**AROMA**（35）局部神经场；**MoE 整体压缩**（80）提出层/块裁剪；**Loki**（83）低维 Keys 稀疏注意力；**EchoMamba4Rec**（88）在序列推荐中融入双向 SSM 与频谱滤波；**OpLaS**（94）构造可操作的潜空间。 |
| **强化学习、决策与安全** | 20, 43, 45, 49, 52, 71, 91, 103, 111 | **BYOL‑AC / BYOL‑VAR**（20）提供动作条件自预测学理论；**Lookahead RL**（43）利用即时观测提升 regret；**Test‑time Regret Minimization**（45）给出下界与新假设；**Belief‑State Entropy Max**（49）针对 POMDP 的梯度方法；**DRVAE**（52）在药物合成路线上加入能量模型；**层次生成原型**（71）缓解联邦类增量偏差；**RL‑based Market Collusion**（91）展示 RL 代理在寡头市场的隐式合谋；**空间‑社交感知 Transformer**（103）提升自动系统轨迹预测；**标签推断攻击审计**（111）用于评估隐私机制。 |

> **总体趋势**  
1. **“算子化 + 物理约束”** 成为求解高维 PDE 与科学计算的主流路线（NGO、AROMA、PANN、Physics‑informed Diffusion）。  
2. **图数据规模化** 通过 **扩散‑生成的结构增强**（UniAug）和 **图重排/重新连通**（Temporal Graph Rewiring、CTAN）取得突破。  
3. **大模型可解释性/鲁棒性**：从 **CoT 迭代头**、**LLM 幻觉量化** 到 **拜占庭‑鲁棒联邦保守预测**，安全与可解释并重。  
4. **少标注/NAS 与自监督**：**CAP、DCSOD、ReLU‑KAN** 等展示在标注稀缺场景下的高效搜索与加速。  
5. **优化理论深化**：非共轭 NGVI、GFlowNet 与 RL 价值函数的关联、Langevin 动力学硬实例、Fractal‑Dimension 对泛化的检验，为算法设计提供更可靠的数学指引。  

---

## 二、代表性工作细化（按热点分组）

### 1. 神经算子与 PDE 求解  

| 编号 | 论文标题 | 核心贡献 | 方法特点 | 实验/应用 |
|------|----------|----------|----------|-----------|
| **1** | **Neural Green's Operators for Parametric Partial Differential Equations** | 首次提出 **Neural Green's Operators (NGO)**：把 **Green 函数** 的有限维表示与 **神经网络** 结合，仅学习 Green 函数随 PDE 参数的非线性依赖，从而把学习目标从完整解算子降到 **Green 函数**。 | - 保持 Green 算子的线性作用；<br>- 网络结构可嵌入 **对称性、光谱、守恒** 等数学属性；<br>- 支持 **单步训练** 并在自回归方式下实现任意时间步长的精确动力学。 | 在 **经典线性/非线性 PDE**（含时变）上超越 DeepONet、FNO、ViMON，尤其在 **OOD** 数据上表现更稳健；还能生成 **预条件矩阵** 加速传统迭代求解。 |
| **35** | **AROMA: Preserving Spatial Structure for Latent PDE Modeling with Local Neural Fields** | 提出 **局部神经场** 编码‑解码框架，可直接处理 **非规则网格、点云**，避免切片/拼接。 | - 编码器得到平滑的 **潜在空间**；<br>- 用 **条件 Transformer** 对潜在序列建模；<br>- **Diffusion‑based** 训练提升长期滚动的数值稳定性。 | 在 **1‑D/2‑D PDE**（包括 Burgers、波动方程）上实现更长滚动且误差更低。 |
| **57** | **Polynomial‑Augmented Neural Networks (PANNs) with Weak Orthogonality Constraints for Enhanced Function and PDE Approximation** | 将 **多项式基** 与 **深层网络** 融合，加入 **弱正交约束** 防止基函数相互干扰，并提供 **基剪枝** 与 **多项式预条件**。 | - 同时拥有 **多项式的快速收敛** 与 **DNN 的高维表达**；<br>- 适用于光滑函数、有限光滑度函数及 **PDE** 求解。 | 在 **函数回归** 与 **PDE 求解**（Poisson、Heat）实验显示比单独 DNN、纯多项式均有显著误差降低。 |

> **为什么值得关注**：NGO 把 PDE 的 **线性算子结构** 明确嵌入网络，使得模型在 **参数化、可解释性** 与 **泛化** 上都有理论支撑；AROMA 与 PANN 则展示了 **局部化、混合基** 对高维科学计算的潜力。

### 2. 图神经网络 & 可扩展图学习  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/结果 |
|------|----------|----------|----------|-----------|
| **4** | **Cross‑Domain Graph Data Scaling: A Showcase with Diffusion Models** | 首次提出 **UniAug**：在 **离散扩散模型** 上预训练上千幅跨域图，学习通用结构模式；下游使用 **guided diffusion** 对原图进行结构增强，实现 **plug‑and‑play** 性能提升。 | - 使用 **离散扩散** 捕捉多域图模式；<br>- 增强阶段 **条件生成** 保持原图属性。 | 在 **节点分类、图分类、链接预测** 多任务上均取得 **显著提升**，证明图数据能像 NLP/视觉一样受益于 **规模效应**。 |
| **13** | **What Improves the Generalization of Graph Transformers? A Theoretical Dive into the Self‑attention and Positional Encoding** | 给出 **浅层 Graph Transformer**（含相对位置编码）在 **半监督节点分类** 上的 **样本复杂度** 分析，证明 **自注意力的稀疏化 + 位置编码** 能显著降低所需标注样本。 | - 采用 **辨识节点 / 非辨识节点** 的图数据模型；<br>- 通过 **SGD** 推导显式的 **样本上界**。 | 实验在 **synthetic & real** 数据上验证理论预测，说明 **结构化位置编码** 对泛化贡献巨大。 |
| **24** | **Graph Adversarial Diffusion Convolution** | 将 **图信号去噪** 表述为 **min‑max** 对抗优化，引入 **扰动图结构**（基于 Laplacian 距离），得到 **GADC**：在 **异质/同质图** 上提升鲁棒性并改善 **heterophilic** 图性能。 | - 额外 **对抗扰动项**；<br>- 与 **GDC** 相比拥有更强 **攻击抵御**。 | 在 **Cora、Citeseer、Pubmed、Chameleon、Squirrel** 等数据集上实验，GADC 在 **噪声/攻击** 场景下显著优于原 GDC。 |
| **65** | **Temporal Graph Rewiring with Expander Graphs** | 首次在 **Temporal Graph Neural Networks** 上引入 **Expander Graph** 重排（TGR），在 **continuous‑time** 动态图中构造 **信息高速路**，缓解 **信息陈旧、节点过度压缩**。 | - 用 **expander propagation** 生成跨时间远距离的连接；<br>- 与 **TGN / TNCN** 基线对比，显著提升 **MRR**。 | 在 **TGB** 基准（tgbl‑review、tgbl‑coin、tgbl‑comment、tgbl‑flight）上取得 **+22%‑+50%** 改进。 |
| **100** | **Long Range Propagation on Continuous‑Time Dynamic Graphs** | 基于 **ODE** 框架的 **CTAN**（反对称网络），专门提升 **长程依赖**（空间/时间）传播能力。提供 **理论收敛** 与 **实验** 两方面支撑。 | - 采用 **continuous‑time anti‑symmetric** 动力学；<br>- 对 **长距离节点** 与 **久远时间事件** 的信息传播有明确优势。 | 在 **synthetic long‑range** 与 **real‑world** 动态图任务上（如 Reddit、Wikipedia）均优于 **TGN、TGAT、CTDG**。 |
| **106** | **Hyperbolic Benchmarking Unveils Network Topology‑Feature Relationship in GNN Performance** | 提供 **Hyperbolic soft‑configuration model** 生成多种拓扑‑特征的合成图，用以系统评估 **GNN** 对 **度分布、聚类、同质性** 等结构的敏感度。 | - 生成 **可控的拓扑‑特征相关性**；<br>- 对 **GCN、GAT、GraphSage、GIN** 等进行大规模基准。 | 结果显示 **拓扑‑特征耦合** 对不同 GNN 表现差异显著，为
