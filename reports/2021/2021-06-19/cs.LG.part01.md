# 2021-06-19 · cs.LG · Part 1/1

> 论文数：21 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑06‑19 cs.LG 研究动态报告  
**数据来源**：本日 arXiv cs.LG 类别共 21 篇论文（标题 + 摘要）。报告完全依据摘要撰写，未进行任何捏造或推断，所有模型、数据集、方法名称均保留英文原词。  

---

## 一、热点研究方向概览  

| 方向 | 涉及论文（编号） | 研究动机/核心问题 | 主要技术手段 |
|------|-------------------|-------------------|--------------|
| **1. 稀疏训练与网络剪枝** | 1 | 传统的后训练剪枝（iterative magnitude pruning）计算成本高；初始化剪枝（pruning at initialization）性能不足。 | 引入 **神经再生 (neuroregeneration)** 与 **Gradual Magnitude Pruning (GMP)**，提出 **GraNet**（gradual pruning + zero‑cost neuroregeneration），实现稀疏‑到‑稀疏训练，保持 ImageNet 上 ResNet‑50 性能且不延长训练时间。 |
| **2. 生成模型的新范式** | 2, 11, 18 | ① 生成模型如何在理论上保证逼近目标分布？ ② 时序数据缺少通用的表示学习框架。 ③ 过参数化对无监督生成模型的影响尚不明。 | ① 采用 **Schrödinger Bridge** 通过 **entropy interpolation** 结合 **deep score estimator** 与 **deep density‑ratio estimator**； ② **TS2Vec** 用层次化对比学习在 **augmented context views** 上学习时间戳级别表征； ③ 对 **Normalizing Flows (NFs)** 进行 **over‑parameterization** 理论分析，区分 **constrained NFs**（过参数化有害）与 **unconstrained NFs**（可高效学习任意分布）。 |
| **3. 离线强化学习与安全评估** | 3, 15, 19, 6 | ① 在没有在线交互的情况下学得近似最优策略； ② 探索‑利用权衡的不足； ③ 稀有高风险事件的评估缺乏可扩展性； ④ 对抗模仿学习的泛化理论尚未统一。 | ① **AQL**（Action‑conditioned Q‑learning）使用 **残差生成模型** 减少策略逼近误差； ② **Max‑Min Entropy** 框架将探索目标从高熵状态转向 **低熵状态的最大熵**，并在一般 MDP 下给出高效算法； ③ **Accelerated Policy Evaluation (APE)** 把环境当作对手，采用 **自适应重要抽样** 学习零方差采样分布，实现稀有事件概率的低偏差估计； ④ 对 **Adversarial Imitation Learning (AIL)** 与 **Behavioral Cloning (BC)** 在已知/未知转移模型下分别给出负、正的样本复杂度结果，提出 **reward‑free exploration** 方案。 |
| **4. 联邦学习的样本‑通信复杂度** | 8 | 在非凸任务中，如何同步选择 **本地更新频率、批大小、动量方向**，使样本数与通信轮数同时接近理论下界？ | **STEM**（Stochastic Two‑Sided Momentum）在客户端和服务器端均使用 **随机动量估计器**，实现 $\tilde O(\varepsilon^{-3/2})$ 采样复杂度与 $\tilde O(\varepsilon^{-1})$ 通信复杂度的**近最优**平衡；给出本地更新频率与批大小的 **trade‑off 曲线**，并对 **FedAvg**（无动量）进行对比。 |
| **5. 图神经网络与电力/控制系统** | 16, 17, 9 | ① 随机图结构（链路失效）对 GCN 稳定性的理论缺口； ② 大规模电力系统的 **OPF**（Optimal Power Flow）需要快速、拓扑适应的价格预测； ③ 路径规划可视为 **概率推断** 而非传统 DP。 | ① 在图谱域证明 **GCN 输出误差** 与 **链路丢失概率** 成线性关系，量化 **非线性激活、宽度、深度** 对鲁棒性的影响； ② 设计 **Physics‑aware GNN** 结合 **局部性** 正则化，用于实时电价预测并显著提升 **模型复杂度‑适应性**； ③ 将 **路径规划** 建模为 **因子图 (factor graph)** 上的 **概率推断**，统一 **Sum‑product、Max‑product、Dynamic Programming、Reward/Entropy** 等递推形式，提供平滑与锐化策略的扩展。 |
| **6. 结构化学习与可解释性** | 5, 7, 12, 13, 14, 10 | ① 大规模异常（outlier）对 **张量补全** 的破坏； ② 组合式泛化在分类任务中的缺失； ③ 分类模型在 **不平衡** 数据上如何度量信息； ④ 可再生能源聚合预测的解释需求； ⑤ 蒸馏过程中的子群偏差； ⑥ 人脸生长方向预测的医学挑战。 | ① **Coarse‑to‑Fine 两阶段** 框架 + **M‑estimator** 强化 **Tensor Ring** 恢复，自动识别并抑制大量异常； ② 将 **parse tree** 与 **entity link** 作为 **Transformer** 的注意力掩码，显著提升 **compositional generalization**； ③ 将 **softmax + cross‑entropy** 视为 **变分互信息** 估计器，针对 **imbalanced** 数据提出改进的 **softmax**； ④ 采用 **Integrated Gradients / Expected Gradients / DeepLIFT** 与 **Bayesian NN** 估计不确定性，实现对 PV 聚合预测的 **全局特征重要性** 与 **局部贡献** 可视化； ⑤ 通过 **teacher softening**（对低置信度子群降低教师影响）缓解蒸馏偏差； ⑥ 首次使用 **机器学习**（包括 **Logistic Regression、树模型、神经网络**）对 2D X‑ray 预测面部生长方向，达到 71%‑75% 的分类准确率。 |
| **7. 元学习与超参数优化** | 20 | 现有 **gradient‑based元学习** 需计算二阶导数、保存长计算图，限制了可扩展性。 | **EvoGrad** 用 **进化策略** 近似 **hyper‑gradient**，完全避免二阶梯度和图存储，显著提升效率，使 **ResNet10 → ResNet34** 的大模型元学习成为可能。 |
| **8. 方法学与实验规范** | 21 | AI 大模型实验常出现 **后选择 (Post‑Selection)**，导致结果不可复现、评价失真。 | 论文系统地划分 **PSUVS**（基于验证集）与 **PSUTS**（基于测试集），指出 **cross‑validation** 缺失与 **protocol violation**，提出 **Developmental Errors** 指标与 **Developmental Networks**（在三种学习条件下自动生成 **Turing Machine**）以根除后选择。 |

> **总体趋势**：  
> 1. **理论‑实践统一** 越来越明显——例如在生成模型、RL 安全评估、NF 过参数化等方向，作者不仅给出算法，还提供 **一致性/最优性证明**。  
> 2. **资源效率** 成为主流考量：稀疏训练、联邦学习、元学习、离线 RL 等均围绕 **计算/通信/样本成本** 的极致削减展开。  
> 3. **鲁棒性与可解释性** 被并行推进：从 GCN 对随机扰动的谱分析到能源预测的梯度解释、蒸馏偏差缓解，均体现对 **真实系统部署** 的关注。  
> 4. **跨学科迁移**：生成模型的 **Schrödinger Bridge** 与 **SDE** 诱导的熵插值被用于 **图像插值/修复**，而 **Tensor Ring** 与 **M‑estimator** 结合用于视觉张量；同样，**Factor Graph** 的概率推断为 **路径规划** 提供统一视角，暗示 **控制—推断** 双向融合的潜在价值。

---

## 二、代表性工作详细解读  

### 1. 稀疏训练 – GraNet（论文 [1]）  
- **核心贡献**：提出 **pruning plasticity** 概念，即被剪枝网络在训练期间恢复原有性能的能力。  
- **关键技术**：  
  1. **Neuroregeneration**：在每一步剪枝后，同步 **重新生成** 同等数量的连接，模拟大脑的突触再生机制。  
  2. **Gradual Magnitude Pruning (GMP)** 与 **zero‑cost neuroregeneration** 融合为 **GraNet**。  
- **实验成果**：在 **ResNet‑50 / ImageNet** 上，Sparse‑to‑Sparse 训练的最终精度超过所有已有的 **Dense‑to‑Sparse** 基线，且 **训练时间** 与普通训练相同。  
- **意义**：打开了 **training‑time pruning** 新的研究大门，为在资源受限硬件上实现 **即时稀疏化** 提供可行路径。

### 2. Schrödinger Bridge 生成模型（论文 [2]）  
- **核心贡献**：将 **生成学习** 抽象为 **entropy interpolation**，即在 **KL 散度** 下从参考分布平滑过渡到目标分布。  
- **技术实现**：  
  - 在 **[0,1]** 时间区间上构造 **SDE**，漂移项由 **deep score estimator** 与 **deep density‑ratio estimator** 估计。  
  - 使用 **Euler‑Maruyama** 数值积分得到采样路径。  
- **理论保证**：在目标分布满足轻微光滑假设时，证明 **score** 与 **density‑ratio** 的一致性，进而保证 **Schrödinger Bridge** 生成的分布收敛至目标。  
- **实验**：在 **多模态合成数据** 与若干 **benchmark** 上，生成质量可与最先进的 **GAN** 相媲美，并展示了在 **图像插值** 与 **图像修补** 中的实际效用。  

### 3. Offline RL 与残差生成模型（论文 [3]）  
- **核心贡献**：指出 **离线 RL** 中 **生成模型误差传播** 的重要性，提出 **Action‑conditioned Q‑learning (AQL)**。  
- **方法亮点**：  
  - **Residual Generative Modeling**：在传统的行为模型上学习残差，以降低 **policy approximation error**。  
  - 在 **MOBA** 游戏 **Honor of Kings** 的复杂控制任务中验证了更高的 **policy performance**。  
- **价值**：为离线 RL 提供了 **生成模型校正** 的新思路，补足了现有仅关注 **value‑function bootstrapping** 的不足。  

### 4. 方差依赖的最佳臂识别（论文 [4]）  
- **核心贡献**：提出 **Grouped Median Elimination**，显式利用每条臂的 **方差 $\sigma_i^2$** 与奖励间隙 $\Delta_i$ 来自适应抽样。  
- **样本复杂度**：  
  \[
  O\!\Bigl(\sum_{i=1}^{n}\bigl(\frac{\sigma_i^2}{\Delta_i^2}+\frac{1}{\Delta_i}\bigr)(\ln \tfrac1\delta+\ln\ln\tfrac1{\Delta_i})\Bigr)
  \]  
  - 与变方差无关的经典算法相比，在 **方差差异显著** 时大幅降低抽样次数。  
- **下界匹配**：给出 $\Omega$ 下界，表明该算法在 **双对数因子** 之外是 **最优** 的。  

### 5. 鲁棒张量补全 — Coarse‑to‑Fine 两阶段（论文 [5]）  
- **核心贡献**：针对视觉张量数据的大规模 **gross corruption**（非稀疏离群），设计 **两阶段** 框架：  
  1. **全局粗糙补全** 产生初步估计；  
  2. **局部 Patch Refinement** 使用 **M‑estimator‑based Tensor Ring** 进行细化，并自适应识别异常。  
- **实验**：在多个视觉张量数据集上显著超越现有 **鲁棒张量补全** 基线。  

### 6. 对抗模仿学习的泛化分析（论文 [6]）  
- **核心贡献**：系统性比较 **Adversarial Imitation Learning (AIL)** 与 **Behavioral Cloning (BC)** 的 **样本复杂度** 与 **泛化能力**，在 **已知** 与 **未知转移** 两种设置下给出正负两类结论。  
- **关键发现**：  
  - 在某些 MDP 中，**状态‑动作分布匹配** 的弱约束导致 AIL **样本复杂度更差**。  
  - 在另一类 MDP 中，AIL 的 **无视限**（horizon‑free）样本复杂度 **优于 BC**。  
- **扩展**：在未知转移情形下，引入 **reward‑free 探索** 与 **AIL** 结合的框架，提升 **交互复杂度** 与 **样本效率**。  

### 7. 结构注释提升组合泛化（论文 [7]）  
- **核心贡献**：提出 **将自然语言 seq2seq 数据转换为分类任务** 的
