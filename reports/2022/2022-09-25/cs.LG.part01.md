# 2022-09-25 · cs.LG · Part 1/1

> 论文数：14 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑09‑25  cs.LG（机器学习）每日研究动态报告**  
（共 14 篇论文）

---  

## Ⅰ 热点研究方向概览  

| 方向 | 涉及论文 | 研究动机/应用场景 |
|------|----------|-------------------|
| **大规模在线学习与批量化（Batched）** | 【1】 | 在需要极少交互轮次的 Web 排序、推荐系统中，如何在保持理论最优性的前提下，使用“批次”而非逐条更新。 |
| **神经网络结构搜索与高效推理** | 【2】 | 通过 NAS 同时优化 **Transformer** 精度与 **硬件延迟**，并在搜索时直接加入 **8‑bit 量化**，满足工业级低时延需求。 |
| **深度学习在科学建模/物理/时序系统中的可解释分析** | 【3】、【12】、【13】 | 将深度模型用于连续时间/空间物理过程（语言处理、地震波、儿童认知），强调保持可解释性或发现新规律。 |
| **持续学习（Continual Learning）与样本影响** | 【4】 | 通过 **Influence Function** 思路衡量单条样本对 **Stability / Plasticity** 的贡献，提出 **MetaSP** 与双目标融合策略。 |
| **特征选择与表示学习** | 【5】、【9】、【10】 | 从 **Complementary Feature Mask**、**Automunge**、**weather2vec** 三个角度提升特征工程的表达能力、效率或因果调整能力。 |
| **图神经网络（GNN）用于传统优化** | 【6】 | 给出 GNN 在 **Linear Program**（LP）可行性、界限性以及最优解预测上的理论保证。 |
| **强化学习中的结构化表征与鲁棒性** | 【7】、【11】、【14】 | 探索 **单状态 RMDP** 的梯度优化、**Temporally‑extended Successor Representations（t‑SR）**、以及在逆强化学习中加入 **结构动机（Structural Motifs）** 的新方法。 |
| **联邦学习的开放系统分析** | 【8】 | 在客户端动态加入/离开的情形下，引入 **Stability** 概念并对 **Local‑SGD / Local‑Adam** 的收敛半径进行理论与实验分析。 |

> **趋势解读**  
> 1. **批量化、低延迟与硬件感知的学习** 正在成为大规模在线系统的核心需求；NAS 与量化技术的结合表明学界正向“一站式”效率优化迈进。  
> 2. **可解释/因果‑友好的深度模型** 越来越受到关注，尤其在科学计算、因果推断以及认知建模等需要可靠解释的领域。  
> 3. **结构化信息的显式引入**（如任务动机、时序抽象、图结构）被证实能显著提升强化学习与逆强化学习的样本效率与鲁棒性。  
> 4. **理论与实践并重**：在 GNN 解决 LP、开放联邦学习的收敛半径等工作中，作者提供了严格的数学证明并配合真实数据实验，体现了对可验证性的新要求。  

---  

## Ⅱ  代表性工作详述  

### 1. 批量化对战（Dueling）Bandit —— **《An Asymptotically Optimal Batched Algorithm for the Dueling Bandit Problem》**  

- **核心贡献**：在 **Condorcet** 条件下，仅使用 **O(log T)** 次适应性批次即可取得 **O(K² log² K) + O(K log T)** 的渐近后悔上界，几乎等同于全自适应（每一步更新）算法的最佳已知界。  
- **方法要点**：将传统的 **pairwise comparison** 过程分批进行，每批内部并行收集比较结果；通过精心设计的批次长度和比较分配策略，保证信息量足以驱动后悔最小化。  
- **实验**：在真实网页排序和推荐数据集上对比全自适应基线，展示几乎相同的累计收益，验证了“少轮次”不损失性能的实用性。  

### 2. 低延迟 Transformer NAS —— **《SpeedLimit: Neural Architecture Search for Quantized Transformer Models》**  

- **核心贡献**：首次在 NAS 中同时考虑 **8‑bit 整数量化** 与 **硬件延迟约束**，搜索出在给定延迟上限下 **精度最高** 的 Transformer 架构。  
- **方法要点**：  
  1. 在搜索空间中加入 **量化感知层（Quantization‑aware layers）**；  
  2. 使用 **Latency‑aware reward**（在搜索目标中加入硬件测得的延迟计数），采用强化学习或进化搜索进行架构探索。  
- **实验**：在机器翻译、文本生成等基准上，对比现有量化 NAS 方法，展示在相同延迟预算下提升 **0.5‑1.2%** 的 BLEU / perplexity。  

### 3. 深度学习用于连续时间系统分析 —— **《A Deep Learning Approach to Analyzing Continuous‑Time Systems》**  

- **核心贡献**：提出一个 **可解释的深度函数逼近框架**，放宽了线性、平稳、同方差等传统假设，能够直接从 **连续时间观测序列** 学习系统动力学。  
- **方法要点**：  
  - 采用 **神经微分方程（Neural ODE）** 类似结构，引入 **可解释层**（如注意力加权的时序因子）帮助科学家解读模型。  
  - 在 **人类语言处理** 的脑电 / fMRI 数据上验证，显著提升行为预测和神经信号解释能力。  
- **实验**：与传统线性模型相比，行为预测的 **R²** 提升约 **15%**，且能够在探索性分析中发现先前未报告的时序模式。  

### 4. 示例影响在持续学习中的利用 —— **《Exploring Example Influence in Continual Learning》**  

- **核心贡献**：通过 **MetaSP** 算法近似 **Influence Function**（对每条训练样本的二阶敏感度）在 **Stability（记忆）** 与 **Plasticity（适应）** 之间的权衡，从而实现 **Pareto‑optimal** 的样本选择与回放存储。  
- **方法要点**：  
  - 直接对样本权重加微扰，利用 **元学习（Meta‑learning）** 框架模拟 **Hessian⁻¹** 的作用，避免高昂的矩阵计算。  
  - 将 **S‑aware** 与 **P‑aware** 两类影响通过 **双目标优化** 融合，得到统一的“融合影响”。  
- **实验**：在 **task‑incremental**（如 Split‑CIFAR‑100）与 **class‑incremental**（如 iCIFAR‑100）基准上，显著超越 **ER**, **DER**, **A‑GEM** 等最先进方法。  

### 5. 互补特征掩码的深度特征选择 —— **《Deep Feature Selection Using a Novel Complementary Feature Mask》**  

- **核心贡献**：提出 **Complementary Feature Mask（CFM）**，在深度网络训练时专门强化 **低重要度特征** 的学习，以防重要特征在梯度更新中被忽视。  
- **方法要点**：  
  - 通过 **mask‑generation network** 动态生成与梯度相反的掩码，使得“被低估”特征在反向传播时获得额外增益。  
  - 兼容现有 **deep feature selection** 方法（如 DeepFS、LassoNet），提升最终特征子集的 **representativeness** 与 **interpretability**。  
- **实验**：在 UCI、基因表达等标准数据集上，与最新特征选择基准相比，分类准确率平均提升 **2‑4%**，且选出的特征更符合领域专家的先验。  

### 6. GNN 表示线性规划 —— **《On Representing Linear Programs by Graph Neural Networks》**  

- **核心贡献**：给出 **首次严格的理论证明**：在任意固定规模的 LP 上，存在合适构造的 **GNN** 能够唯一映射每个 LP 到其 **可行性、界限性** 以及 **最优解**。  
- **方法要点**：  
  - 将 LP 的变量‑约束结构编码为 **双向异构图**；  
  - 依托 **Weisfeiler‑Lehman（WL）同构测试** 与 **GNN 表达能力** 的等价性，构造能够实现 **全局线性约束求解** 的消息传递层。  
- **实验**：训练一个 **简单 GNN**（3 层消息传递）在合成 LP 数据上，预测可行性准确率 **>99%**，并在 **OpenFWI** 中的 LP 形式子任务上成功恢复最优解向量。  

### 7. 单状态 RMDP 的梯度优化 —— **《Gradient Optimization for Single‑State RMDPs》**  

- **核心贡献**：在 **单状态马尔可夫决策过程（RMDP）** 中，引入 **梯度下降** 形式的 **对手（adversarial）学习** 框架，系统性分析何时能够收敛到 **稳定解**。  
- **方法要点**：  
  - 建立 **双玩家极小极大（min–max）** 目标：一个玩家最小化期望回报，另一玩家最大化最差情形的损失，从而逼近 **鲁棒** 策略。  
  - 通过 **理论收敛性分析** 给出梯度步长、对手强度等条件，使得学习过程可获得 **固定点**。  
- **实验**：在自动驾驶、医学诊断的仿真环境中，展示在对手强度适中时模型能实现 **稳健** 的决策表现。  

### 8. 开放式联邦学习的稳定性 —— **《On the Stability Analysis of Open Federated Learning Systems》**  

- **核心贡献**：在 **客户端动态加入/离开** 的开放 FL 场景下，提出 **Stability 半径** 作为模型波动的度量，并对 **Local‑SGD** 与 **Local‑Adam** 给出闭式上界。  
- **方法要点**：  
  - 假设每个本地目标函数 **强凸且平滑**，推导出模型在每轮更新后离最优解的 **最大偏移** 与 **条件数、梯度噪声方差** 的关系。  
  - 稳定性半径随 **客户端数波动**、**本地步数** 与 **学习率** 的变化而线性/次线性增长。  
- **实验**：在 **Synthetic** 与 **Federated EMNIST**、**Cifar‑10** 数据上，用数值模拟验证理论预测的半径趋势。  

### 9. Automunge 的特征编码基准 —— **《Feature Encodings for Gradient Boosting with Automunge》**  

- **核心贡献**：系统评估 **Automunge** 默认的 **二值化（binarization）** 与 **z‑score** 编码在 **梯度提升树（GBT）** 训练中的 **时长** 与 **预测性能**，验证其作为通用默认策略的有效性。  
- **实验发现**：  
  - 在 10+ 多样化数据集上，二值化的分类特征 **整体排名前 5**，且调参时长最短。  
  - **One‑hot** 编码在多数情况下表现逊色，不适合作为默认选项。  
- **实用价值**：为数据科学家提供了在缺乏领域经验时的 **快速预处理指引**。  

### 10. weather2vec：因果推断中的非局部混淆 —— **《Weather2vec: Representation Learning for Causal Inference with Non‑Local Confounding in Air Pollution and Climate Studies》**  

- **核心贡献**：首次将 **平衡分数（Balancing Score）** 框架与 **表示学习** 结合，学习 **非局部（spatial）混淆** 信息的向量（或标量），用于后续的 **因果效应估计**。  
- **方法要点**：  
  - 将每个空间单元的 **邻近天气特征** 通过 **自监督** 降维为 **weather2vec**。  
  - 在 **倾向评分匹配**、**逆概率加权（IPW）** 等因果方法中使用该表示，以抵消远距离天气对处理（政策）与结果（空气质量）的共同影响。  
- **实验**：在模拟数据和真实 **PM2.5**、**NO₂** 数据集上，使用 weather2vec 的因果估计比传统区域平均控制更 **偏差低 20‑30%**，且稳健性更强。  

### 11. 时间延伸的继任表示 —— **《Temporally Extended Successor Representations》**  

- **核心贡献**：提出 **t‑SR**，在 **继任表示（Successor Representation, SR）** 基础上对 **原始动作的重复（action repeats）** 进行建模，实现 **底层的时间抽象**，无需手工设计选项（options）。  
- **方法要点**：  
  - 通过对 **primitive action** 进行 **k‑step 重复**，构造 **扩展转移矩阵**；在此矩阵上学习 SR，使得对 **长时间跨度** 的预期转移进行压缩。  
  - 在稀疏奖励的 **gridworld** 环境中，t‑SR 以 **更少的采样** 收敛到接近最优的策略，且学习的策略采样频率低于标准 SR。  
- **意义**：为强化学习提供一种 **轻量化的时间抽象** 手段，适用于无需显式层次结构的任务。  

### 12. Fourier 神经算子求解可变速度地震波方程 —— **《Solving Seismic Wave Equations on Variable Velocity Models with Fourier Neural Operator》**  

- **核心贡献**：利用 **Fourier Neural Operator (FNO)** 与 **并行化 FNO（PFNO）**，在 **可变速度模型** 上学习 **声学波方程** 的映射，显著加速多源、多频情形的数值求解。  
- **方法要点**：  
  - 将 **速度模型 → 频域波场** 视作算子学习任务，使用 **离散傅里叶变换** 捕捉全局频谱特征。  
  - PFNO 将 **不同源位置、频率** 作为 **批次维度** 并行训练，以提升训练效率。  
- **实验**：在 **OpenFWI** 数据集的复杂层状与斜坡模型上，FNO / PFNO 的 **相对误差 < 2%**，并在 **跨数据集（out‑of‑distribution）** 场景下保持鲁棒；相较传统 **有限差分**，推理速度提升 **10‑30 倍**。  

### 13. SGD 与儿童物理学习的对应关系 —— **《Stochastic Gradient Descent Captures How Children Learn About Physics》**  

- **核心贡献**：通过 **生成式神经网络（GAN）** 在 **SGD** 训练过程中模拟儿童的物理概念发展，使用发展心理学的测评方法（如 **Boys‑Girls 排序任务**）对模型的认知阶段进行对标。  
- **发现**：模型在 **不同训练epoch** 上的错误模式与儿童在 **相同认知年龄段** 的错误模式高度吻合，提供了 **“学习是随机优化”** 的行为证据。  
- **意义**：为 **认知科学** 与 **机器学习** 的交叉提供了新的实验范式，暗示人工系统的学习轨迹可以映射到人类发展规律。  

### 14. 结构动机逆强化学习 —— **《Reward Learning using Structural Motifs in Inverse Reinforcement Learning》**  

- **核心贡献**：提出 **SMIRL**：先学习任务的 **有限状态自动机（FSA）** 表示（即结构动机），再利用该结构约束 **逆强化学习（IRL）** 的奖励函数推断。  
- **方法要点**：  
  - 通过 **序列模式挖掘**（如 **Suffix Tree**, **
