# 2020-05-29 · cs.LG · Part 1/1

> 论文数：23 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2020‑05‑29 cs.LG（机器学习）每日研究动态报告**  
*共 23 篇论文，涵盖特征选择、因果图学习、模型鲁棒性、结构搜索、数据高效利用以及新颖的理论‑算法框架等多个前沿方向。下面按主题进行归纳、对每篇工作进行详细解读，并给出本日研究趋势的综合评估。*  

---

## 1. 当日热点主题概览

| 主题 | 涉及论文（编号） | 关键技术关键词 |
|------|-------------------|----------------|
| **无监督/自监督特征筛选与高维降维** | 1、11、15、20 | Multi‑step Markov transition、Semi‑supervised embedding、Synthetic data、Laplacian spectral embedding |
| **因果图结构学习与图神经网络** | 2、12、23 | Latent variables、Non‑local aggregation、LWF chain graphs、Markov blanket |
| **模型鲁棒性、可靠性与安全** | 4、10、14、22 | Certified robustness、Probabilistic CNN、Active learning for AML、Surprise Adequacy |
| **神经网络结构搜索、效率与可解释性** | 7、9、18、21、8 | Divide‑and‑Conquer NAS、Deep Convolutional Tensor Network、Geometric accuracy/decisiveness/robustness、OT‑Flow, Performance‑Explainability |
| **理论驱动的学习算法** | 5、6、13、16、17 | Single‑neuron agnostic learning、Spectral domain learning、Physics‑informed ODE, Differential privacy, Quasi‑orthonormal encoding |
| **强化学习综述** | 3 | Value‑based vs policy‑search, Actor‑critic, Risk‑averse extensions |
| **协同学习与元聚类** | 19 | Meta‑clustering, Select‑Exchange‑Cluster (SEC) |

> **总体趋势**：  
> 1. **“结构自由”与“证据可证”**：从 NLP 词替换的 certified robustness（4）到 OT‑Flow 对连续流的精确追踪（21），研究者正努力让模型在理论上可证明其安全性或正确性。  
> 2. **高维/稀疏标签的有效利用**：通过半监督嵌入（11）或合成数据（15）来克服维度灾难和标签短缺。  
> 3. **从“局部聚合”到“全局/非局部”**：非局部 GNN（12）和 InfiniteWalk 的非线性谱嵌入（20）展示了在图/网络表示上突破传统局部信息的需求。  
> 4. **理论‑实践结合的混合模型**：PINODE 将 Lagrangian 物理约束嵌入神经 ODE（13），而 MMFS 用多步马尔可夫转移解释特征间关系（1），显示了对模型可解释性和数据先验的重新关注。  

下面对每篇论文的 **核心贡献、方法特点、实验场景** 进行逐篇展开。

---

## 2. 代表性工作详解

### 2.1 无监督特征选择与高维降维  
| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验对象 / 数据集 |
|------|------|----------|----------|-------------------|
| **1** | *Unsupervised Feature Selection via Multi-step Markov Transition Probability* (MMFS) | 首创利用 **多步马尔可夫转移概率** 来刻画任意两点之间的关系，突破仅关注相邻点的局限。提出 **正向、负向及组合** 三种特征筛选策略。 | 正向视角：最大k步转移概率 → 保留紧凑结构；负向视角：最小k步转移概率 → 去除松散结构；三种算法均基于 **无监督** 的结构保持目标。 | 在 8 个真实世界数据集（包括基准 UCI 数据）上对比了 10+ 先进的无监督特征选择方法，显示显著的准确率提升与特征数压缩效果。 |
| **11** | *Semi-supervised Embedding Learning for High-dimensional Bayesian Optimization* (SILBO) | 结合 **有标签点 + 采样得到的未标签点** 进行 **半监督降维**，在每一次 BO 循环中迭代学习低维嵌入。提出两种映射策略 **SILBO_FZ** 与 **SILBO_FX**。 | 随机化投影矩阵生成降低计算成本；利用 acquisition function 产生的未标签样本指导嵌入学习，实现 **维度独立** 的 BO。 | 合成高维函数（如 Ackley、Rastrigin）以及超参数优化任务（如 SVM、XGBoost），在收敛速度和最终最优值上均超过现有高维 BO 方法。 |
| **15** | *Towards Context-Agnostic Learning Using Synthetic Data* | 提出 **上下文无关学习**（context‑agnostic）设定：图像可视化为两集合的笛卡尔积，其中 **一个集合完全决定标签**。给出 **偏差‑误差分解** 的新风险界。 | 利用 **独立采样** 的方式生成大量合成样本，仅需要每类 **单一真实样本** 即可训练；在实际视觉分类任务上实现 **跨域鲁棒**（真实与合成背景差异） | 在 CIFAR‑10、CIFAR‑100、ImageNet 子集上进行对比实验，合成‑only 训练的模型在真实测试集上仅略低于全真数据训练的基线，且对背景扰动更稳健。 |
| **20** | *InfiniteWalk: Deep Network Embeddings as Laplacian Embeddings with a Nonlinearity* | 通过 **窗口大小 T → ∞** 的极限分析，将 DeepWalk 目标转化为 **图拉普拉斯伪逆** 的因式分解，随后加入 **简易非线性**（如 ReLU、sigmoid）即可逼近有限 T 的效果。 | 证明 **非线性** 才是提升深度网络嵌入的关键，而非复杂的负采样或随机游走；提出 **二值阈值化** 方案，计算极其轻量。 | 在多标签节点分类基准（Cora, Citeseer, Pubmed, DBLP）上与 DeepWalk、node2vec、LINE 比较，得到相近或更好的宏 F1，且训练时间下降至原来的 **1/10** 左右。 |

**共性与差异**  
- **共性**：均围绕 **降低维度** 或 **压缩表示** 来提升后续学习（分类/优化）效率；强调 **无监督/少标签** 环境下的可行性。  
- **差异**：MMFS 侧重 **特征子集** 的选择，基于马尔可夫过程；SILBO 与 InfiniteWalk 关注 **嵌入空间的学习**；15 则通过 **合成数据生成** 完全规避真实标签需求，提供了一个全新学习范式。  

---

### 2.2 因果图结构学习与图神经网络  
| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验对象 |
|------|------|----------|----------|----------|
| **2** | *Bayesian network structure learning with causal effects in the presence of latent variables* (CCHM) | 在 **潜在变量导致的因果不足** 场景下，首次把 **do‑calculus** 融入 **约束 + 分数** 混合搜索，实现对 **祖先图**（ancestral graph）的更精准重建。 | 将 **cFCI** 的约束阶段与 **hill‑climbing** 的分数阶段相结合；分数阶段使用 **线性结构方程模型**（Gaussian）下的因果效应量化。 | 在随机生成的 10‑20 节点网络以及 **Alarm、Insurance** 等公开 BN 基准上，恢复的 **结构编辑距离** (SHD) 比最新的 **FCI、RFCI、cFCI** 均有显著下降。 |
| **12** | *Non-Local Graph Neural Networks* | 针对 **非同配图**（disassortative graphs）提出 **非局部聚合框架**：利用 **注意力‑引导排序** 将相似但非相邻节点直接联系，实现信息跨距离传播。 | 只需一次全局排序即可完成非局部聚合，计算复杂度 **O(N log N)**；兼容现有 GNN 层（GCN、GAT）作为基底。 | 在七个 **disassortative** 基准（e.g., Cornell, Texas, Wisconsin, Squirrel, Chameleon, etc.）上，准确率提升 3‑12%，且训练时间相较于 **GRAPL**、**MixHop** 下降约 30%。 |
| **23** | *Learning LWF Chain Graphs: A Markov Blanket Discovery Approach* | 为 **LWF 链图**（LWF CG）提供 **Markov Blanket** 的完整理论刻画，并实现 **可扩展的约束式学习框架**，兼容 **Grow‑Shrink、IAMB** 等传统 BN 发现算法。 | 证明这些算法在 LWF CG 上仍保持 **正确性**；提出 **LCD** 的改进版本，在 **稀疏** 与 **密集** 场景下均表现更佳。 | 在合成链图（50‑100 节点）以及真实 **Gene Regulatory** 数据集上，结构 F1 分数均超过原 LCD 5‑8%。 |

**共性与差异**  
- **共同点**：都在 **图结构学习** 中加入 **更强的全局信息**（因果 effect、非局部聚合、Markov blanket），突破传统 **仅局部邻居** 的限制。  
- **不同点**：CCHM 关注 **因果推断** 与潜变量；Non‑local GNN 关注 **图神经网络的消息传递机制**；LWF CG 工作则在 **约束学习** 层面提供 **理论保证**，适用于更广的 **链图** 场景。

---

### 2.3 模型鲁棒性、可靠性与安全  
| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验对象 |
|------|------|----------|----------|----------|
| **4** | *SAFER: A Structure‑free Approach for Certified Robustness to Adversarial Word Substitutions* | 第一次在 **大型预训练模型（BERT）** 上实现 **Certified robustness** 针对 **同义词替换** 的理论保证。 | 基于 **随机平滑**：在输入句子上随机进行同义词替换，构造 **stochastic ensemble**；利用 **统计置信区间** 计算可证的鲁棒半径。 | 在 **IMDB** 与 **Amazon** 文本分类任务上，certified accuracy 在 20%‑30% 区间显著高于 **Interval Bound Propagation**、**Word-Cert** 等最新方法。 |
| **10** | *Probabilistic Object Classification using CNN ML‑MAP layers* | 替代 **Softmax**，在 **Logit** 层直接进行 **贝叶斯推断**（ML、MAP），显著降低网络输出的 **过度自信**。 | 通过 **对数似然** 与 **先验分布**（高斯/拉普拉斯）构造 **概率层**，无需额外校准步骤；兼容 **RGB** 与 **LiDAR range‑view** 两种感知模态。 | 在 **KITTI** 数据集的 2D/3D 目标分类子任务上，ECE（Expected Calibration Error）下降约 40%，整体分类精度保持或略升。 |
| **14** | *Machine learning methods to detect money laundering in the Bitcoin blockchain in the presence of label scarcity* | 提出 **主动学习** 框架，仅使用 **5%** 的人工标注即可接近全监督基准的检测效果。 | 首先证实 **无监督异常检测**（Isolation Forest、AutoEncoder）在真实比特币交易图上表现不足；随后利用 **不确定性采样 + 人工标注** 迭代提升模型。 | 在真实 **Bitcoin** 交易链（约 1.2M 交易）上检测 **洗钱**（money‑laundering）模式，召回率提升 12%，误报率低于 3%。 |
| **22** | *Reducing DNN Labelling Cost using Surprise Adequacy: An Industrial Case Study for Autonomous Driving* | 将 **Surprise Adequacy (SA)** 与 **模型性能** 关联，用 SA 预测未标注样本的分割质量，从而 **削减标注成本**。 | 通过 **SA 曲线** 挑选 “低惊讶” 样本跳过人工标注；在 **端到端 DNN 目标分割** 流程中实现 **成本—精度** 的可调节权衡。 | 在某主流 **自动驾驶** 公司的内部数据集（约 30k 帧）上，标注成本下降 **≈50%**，分割 mIoU 下降 <0.5%。 |

**共性与差异**  
- **共性**：均致力于 **提升模型在安全/可靠场景** 的可信度，重点在 **理论证明**（4）或 **概率校准**（10）以及 **标签经济**（14、22）。  
- **差异**：4 关注 **自然语言** 的对抗鲁棒，使用 **随机平滑**；10 关注 **感知模块** 的概率解释；14 与 22 更偏业务层面，分别是 **区块链 AML** 与 **自动驾驶标注**，通过 **主动学习** 与 **SA 预测** 达到成本效益。

---

### 2.4 神经网络结构搜索、效率与可解释性  
| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验对象 |
|------|------|----------|----------|----------|
| **7** | *DC‑NAS: Divide‑and‑Conquer Neural Architecture Search* | 将 **NAS** 中的子网络评估改为 **聚类驱动的分层评估**，显著降低搜索成本并提升准确率。 | 通过 **层输出特征 / 参数变化** 构建网络表示；使用 **k‑means** 对相似网络聚类；在每个簇内部独立评估后 **合并** 最优子网络。 | 在 **ImageNet** 上实现 **75.1%** top‑1（比同搜索空间下的 **DARTS**、**ENAS** 高 1‑2%），搜索时间相较于基准下降约 40%。 |
| **9** | *Deep convolutional tensor network* (DCTN) | 将 **Tensor Network（TN）** 中的 **Entangled Plaquette States (EPS)** 设计为可反向传播的 **卷积层**，实现参数共享与局部性。 | 结构上兼具 **深度、局部、共享**
