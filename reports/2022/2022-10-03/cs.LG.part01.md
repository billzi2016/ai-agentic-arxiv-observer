# 2022-10-03 · cs.LG · Part 1/1

> 论文数：65 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑10‑03  cs.LG（机器学习）每日研究动态报告**  
*共 65 篇论文（第 1/1 部分）*  

---

## Ⅰ. 本日热点研究方向概览  

| 编号 | 方向 | 关键关键词 | 研究动机 |
|------|------|------------|----------|
| 1、9、30 | **生成模型与统计效率** | self‑terminating LM、Score Matching、Adaptive Importance Sampling (AIS) | 解决大模型训练中的退化（非终止、低效统计）以及提升贝叶斯推断的可扩展性。 |
| 2、4、13、46、48、61 | **联邦学习（Federated Learning）与鲁棒/隐私** | One‑bit compressors、FAT‑Clipping、Data Digest、FedBuff、Personalized async FL、共享嵌入 | 在数据异构、通信受限、拜占庭攻击、隐私泄露以及异步更新等场景下，提出更高效、更安全的算法框架。 |
| 5、14、19、31、34、54、62 | **强化学习（RL）效率与安全** | Reward‑Free、Differentiable Function Approximation、Continuous‑time MDP, Latent‑State Marginalization, Reward Trees, Goal‑Directed RL | 关注 **样本/部署成本**（Reward‑Free、低部署次数）、**理论可证性**（PFQL、Regret Bounds）以及 **安全/解释**（Safe BO、Option Discovery）。 |
| 6、10、33、47、53、57、58、59 | **图神经网络（GNN）与时空建模** | CDVGM、Negative Samples、Adaptive Structure (ASGNN)、TPGNN、Robust Active Distillation、Random Orthogonal Filters、Frequency Sensitivity, Random Weight Factorization | 兼顾 **时空依赖、长程记忆、鲁棒性、训练效率** 以及 **频率偏置** 的新型图 / 神经网络结构。 |
| 7、11、12、42、43、41、40 | **迁移/域适应与无监督模型选择** | 信息论 UDA、Spatial Domain Generalization、Bus Arrival Prediction, EEG Normalisation, Online Active Learning, Unsupervised Anomaly Model Selection, Operator Learning with Discontinuities | 通过 **信息论界、空间插值、轻量特征、噪声稳健** 等手段提升跨域、跨任务的泛化能力。 |
| 15、32、49、50、51、65 | **自监督 / 元学习 / 小样本学习** | Meta‑Learning Priors for Safe BO、Mutual‑Information Classifiers、Rank‑N‑Contrast, Voice‑Based PD Diagnosis, Functional Movement Screening, Meta‑Learning for Communications | 通过 **多任务/对比学习、信息论目标、元学习框架** 在数据稀缺情形下实现更快、更稳的学习。 |
| 18、24、27、52、60、67 | **优化算法与约束学习** | Self‑omics, Block‑wise ResNet Training, NCVX (PyGRANSO), spred L1‑SGD, Alternating Differentiation, Alt‑Diff | 关注 **层级/块级训练、约束求解、稀疏正则、显式微分**，为大规模深度学习提供更可靠的数值后端。 |
| 20、56、57、64、68 | **系统化、平台化与工程化** | MSRL (fragmented dataflow), CaiRL toolkit, Random Orthogonal Additive Filters, ML‑based Algorithm Selection for Min‑Cost‑Flow, Data‑Collection Optimization (LOC) | 通过 **抽象执行层、底层高效实现、自动化调度** 为机器学习实验提供可伸缩、低能耗的基础设施。 |
| 23、44、45、46、55、58 | **交叉学科应用与可解释性** | Multi‑UAV RL, Grokking beyond algorithms, Wheel‑Impact DL, Unbounded Gradient FL, Goal‑Directed RL, CNN Frequency Theory | 将机器学习方法推广至 **智能交通、材料科学、制造仿真**，并探讨 **模型可解释性** 与 **学习动力学**。 |

> **总体趋势**：  
> 1. **联邦学习的安全与通信压缩** 正成为热点，出现了 **Ada‑StoSign / β‑StoSign**、**FAT‑Clipping**、**FedDig** 等基于 **一位/二位压缩**、**剪枝**、**差分隐私** 的新算法，且理论上开始覆盖 **非凸、拜占庭、异步** 场景。  
> 2. **强化学习从“样本”向“部署/安全”转移**：Reward‑Free、低部署次数的线性 MDP、离线 RL 的 **PFQL**、以及 **安全 BO** 的元学习先验等，均在 **样本复杂度** 与 **安全约束** 之间寻找理论最优。  
> 3. **图模型与时空图的高阶信息捕获**：从 **CDVGM** 的空间‑时间同步图拉普拉斯、到 **TPGNN** 的高阶时序传播、再到 **ASGNN** 的自适应结构，显示出 **高阶邻居、动态图、鲁棒性** 正成为 GNN 设计的主线。  
> 4. **自监督与元学习在数据稀缺场景的渗透**：多数工作通过 **对比对齐、跨模态恢复、元学习先验**（如 **F‑PACOH**、**MILC**、**Rank‑N‑Contrast**）显著提升 **少标签** 任务的表现。  
> 5. **数值稳定性、稀疏正则、约束求解** 再次受到关注：**随机正交加法滤波器**、**spred**、**Alternating Differentiation** 等在理论可证明的前提下，提供了 **梯度不爆/不消、稀疏化、快速微分** 的新工具。  

---

## Ⅱ. 代表性工作深度解读  

### 1. **自终止语言模型（Non‑monotonic Self‑terminating LM）**  
- **核心贡献**：在生成式语言模型的 **解码过程**（greedy、top‑k、nucleus）中，提出 **非单调自终止概率** 机制，放宽原先 **单调递增** 的假设。证明该模型在 **不完整概率解码** 与 **beam search** 下均能避免 **非终止序列**。  
- **实验**：在多种 **序列补全任务** 与 **不同网络结构**（Transformer、RNN 等）上验证，显著降低了 **无限循环** 与 **提前终止** 的错误率。  

### 2. **Ada‑StoSign 与 β‑StoSign（One‑bit Gradient Compression）**  
- **问题背景**：联邦学习中 **通信成本** 是瓶颈，尤其在 **异构、非凸** 任务下。  
- **技术亮点**：  
  - **Ada‑StoSign** 引入 **norm‑tracking function** 动态估计局部梯度的 $\ell_\infty$，在 **未界梯度** 条件下仍保持 **收敛**；  
  - **β‑StoSign** 在 **有界梯度** 前提下提供 **拜占庭容错** 与 **差分隐私** 保证，且支持 **部分客户端参与** 与 **小批量**。  
- **理论**：收敛速率 $O(\log T/\sqrt{T}+1/\sqrt{M})$（$M$ 为客户端数），在 **大规模客户端** 场景下优于经典 **sign‑SGD** ($O(T^{-1/4})$)。  

### 3. **FAT‑Clipping（Fat‑tailed Noise in FL）**  
- **挑战**：多数 FL 收敛分析要求 **噪声方差有限**，但实际测得 **fat‑tailed**（$\alpha\in(1,2]$）噪声。  
- **方案**：两层 **双侧学习率 + 梯度裁剪**（FAT‑Clipping‑PR / PI），在 **有界 $\alpha$‑矩** 条件下得到 **强凸** 与 **非凸** 的收敛率：  
  - 强凸 $O((mT)^{\frac{2-\alpha}{\alpha}})$；  
  - 非凸 $O((mT)^{\frac{1-\alpha}{3\alpha-2}})$。  
- **创新**：PI 变体通过 **更频繁的裁剪** 获得 **线性加速**（随本地更新数），并且 **匹配下界**（order‑optimal）。  

### 4. **Reward‑Free 部署高效 RL（Linear Function Approximation）**  
- **设定**：**Reward‑Free 探索** → 先收集通用实验数据，再对任意后置奖励求解 $\epsilon$‑最优策略。  
- **算法要点**：  
  - **探索‑保持的策略离散化** + **广义 G‑optimal 实验设计**，强制每一次部署收集 **信息最丰富** 的轨迹。  
  - 达到 **$\widetilde O(d^2 H^5/\epsilon^2)$** 的 **部署次数**（接近信息论下界），并保持 **样本复杂度** 对特征维度 $d$ 的 **线性** 依赖。  
- **附加贡献**：给出 **低适应性 RL** 中 **切换成本** 与 **批量复杂度** 的信息论下界。  

### 5. **CDVGM（Combined Dynamic Virtual Graph Mapping）**  
- **针对**：城市交通 **时空预测** 的两类缺陷：① 空间‑时间解耦导致弱泛化；② 同步模型难以捕获**长时依赖**。  
- **核心模块**：  
  - **Dynamic Virtual Graph Laplacian (DVGL)**：在拉普拉斯算子中同步 **空间信号流** 与 **时间特征**；  
  - **Long‑term Temporal Strengthen (LT²S)**：对时间序列施加 **长期强化正则**，提升预测 **稳定性**。  
- **实验**：在真实道路网络上实现 **收敛快**、**资源占用低**，在 **MAE / RMSE** 上突破当前 SOTA。  

### 6. **信息论视角的无监督域自适应（Information‑Theoretic Analysis of UDA）**  
- **方法**：给出两类 **Generalization Error** 的上界：  
  - **源‑目标风险差** → 与传统 **$\mathcal{H}\Delta\mathcal{H}$-距离** 类似；  
  - **目标风险 VS 源经验风险** → **算法依赖**（基于 KL、MI）上界，提供 **两条提升通路**：① **特征对齐**；② **目标伪标签正则**。  
- **实验**：在 **Office‑31、VisDA‑2017** 等标准 UDA 数据集上验证，两种 **简易技巧**（特征约束+伪标签平衡）即可显著提升性能。  

### 7. **Meta‑Learning for Continual Learning (Taylor Expansion Approx.)**  
- **问题**：传统 **梯度‑基元学习** 在 **连续任务** 中仍会产生 **灾难性遗忘**，因为过去任务数据不可得。  
- **创新**：  
  - 通过 **Taylor 展开** 近似 **参数重要性**，动态调节 **正则项系数** 与 **学习率**，避免二阶导数的高昂计算。  
  - 引入 **Proximal Gradient Descent** 进一步提升 **计算效率** 与 **数值稳定性**。  
- **结果**：在 **Split‑CIFAR100、Permuted‑MNIST** 等基准上，取得 **与 SOTA**（如 **EWC、AGEM**) 相当或更佳的准确率，同时 **训练时间下降 30‑50%**。  

### 8. **Score Matching 与等势常数的统计效率（Score Matching: Isoperimetry）**  
- **理论突破**：将 **Score Matching** 的 **统计效率** 与 **分布的等势常数**（Poincaré、Log‑Sobolev）关联。  
  - 当 **等势常数小**（即分布易混合）时，Score Matching 与 **Maximum Likelihood** 的效率相当；  
  - 当 **等势常数大**（如某些指数族）时，Score Matching 明显劣势。  
- **意义**：为 **能量模型**、**Langevin 动力学** 提供 **选择训练方法的准则**，并在 **离散情形**（伪似然）给出对应的 **熵张量化** 结果。  

### 9. **Self‑omics：多组学自监督框架**  
- **挑战**：多组学数据 **维度高、标注稀缺**，且不同组学之间 **关联结构** 复杂。  
- **框架**：集合 **对比对齐、数据恢复、跨组学恢复** 三类自监督任务；  
  - **对比对齐** 在不同组学间学习 **共享潜在表征**；  
  - **交叉恢复** 通过一种组学恢复另一种组学的缺失信息。  
- **性能**：在 **TCGA 全癌种** 分类任务上，**半监督** 设置下的准确率提升 **>10%**，且预训练编码器在 **零样本罕见癌症** 预测中表现出色。  

### 10. **NCVX – 第一个支持约束深度学习的自动微分求解器**  
- **技术点**：  
  - **PyGRANSO**：基于 **PyTorch** 的 **梯度‑可微** 优化器，兼容 **GPU 加速** 与 **自动求导**；  
  - 支持 **非光滑约束**（如 LMI、集合约束）以及 **自定义投影**。  
- **价值**：为 **可信 AI**（如对抗鲁棒性、物理约束）提供 **不需手写优化循环** 的“即插即用”层。  

### 11. **Data Budgeting for Machine Learning**  
- **任务**：给定 **小规模 pilot 数据**，预测 **饱和值** 与 **所需样本量**，从而 **预算数据采集成本**。  
- **方法**：基于 **383** 个真实表格数据集的 **性能‑数据曲线**，训练 **学习‑基** 回归模型（取代传统 **Power‑Law**）。  
- **实验**：在 **仅 50 条样本** 的 pilot 数据上，可预测 **10%** 以内的饱和性能误差，展示 **低成本预估** 的可行性。  

### 12. **Policy Gradient for RL with General Utilities**  
- **突破**：把 **RL** 从 **线性占据度（Linear RL）** 扩展到 **任意非线性效用函数**（如 **apprenticeship learning、pure exploration**）。  
- **核心
