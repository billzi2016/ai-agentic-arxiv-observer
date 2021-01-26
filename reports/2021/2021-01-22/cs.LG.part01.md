# 2021-01-22 · cs.LG · Part 1/1

> 论文数：21 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑01‑22 cs.LG 当日研究动态报告**  
（共 21 篇论文，全部基于摘要信息撰写，未进行任何捏造）

---

## Ⅰ. 当日热点研究方向概览

| 方向 | 主流问题 / 任务 | 代表性论文（编号） | 关键技术点 |
|------|----------------|-------------------|-----------|
| **主动推理与强化学习的交叉** | 将 **Active Inference**（基于自由能原理的贝叶斯大脑模型） 与 **RL** 中的价值函数对应起来；学习专家的**先验偏好**。 | [1] | 把 **Expected Free Energy (EFE)** 视为负值函数；提出 **基于专家的先验偏好学习** 方法；实验验证对逆强化学习（inverse RL）有效。 |
| **非平稳随机多臂赌博机** | 奖励分布随时间变化且受 **total‑variation budget** 约束；在 **最坏情况（minimax）** regret 下设计算法上界。 | [2] | 三种 **UCB** 扩展：周期重置、滑动窗口、折扣因子；对 **重尾（heavy‑tailed）** 分布提供鲁棒版本；论证 **order‑optimal**。 |
| **稀疏 RNN 训练** | 在保持或提升性能的同时，以 **稀疏参数** 加速 RNN 训练与推理。 | [3] | **Selfish Sparse RNN Training**：允许门控之间非均匀稀疏分配；提出 **SNT‑ASGD**（一种改进的平均随机梯度）提升稀疏 RNN 表现；在 PTB、WikiText‑2 上超越密集‑to‑稀疏基准。 |
| **对抗样本生成与鲁棒性认证** | ① 自适应搜索区域提高对抗样本发现效率；② 通过 **branch‑and‑bound** 对 ReLU 网络进行 **LP / SDP** 认证，降低松弛误差。 | [6]、[18] | **Adaptive Neighbourhoods**：根据数据密度自调搜索半径；**Optimal Branching**：针对单层网络给出闭式分支策略，证明 **NP‑hard** 的粗糙分支优化，提出实用启发式。 |
| **生成模型在特殊分布与边缘学习中的扩展** | ① 重尾分布的 GAN 表示能力；② 边缘设备在 **有限数据** 条件下的 **continual generative learning**。 | [7]、[13] | **Pareto GAN**：融合极值理论，实现重尾分布的渐进匹配；**Wasserstein‑1 Barycenter + Adaptive Coalescence**：把多个预训练模型视为 **Wasserstein balls**，求其 **barycenter** 用作元模型初始化。 |
| **图神经网络结构搜索与超参数优化** | 自动发现高效 GNN 架构；在资源受限环境下实现 **硬件感知 NAS**。 | [16]、[21] | **HESGA**（层次评估遗传算法）：全评估 + 早停快速评估相结合；**HW‑NAS**综述：从搜索空间、策略、加速、硬件代价四维度系统化梳理。 |
| **模型可解释性与交互式分析** | 让解释过程可交互、可组合，满足不同用户需求。 | [17] | **i‑Algebra**：原子可组合算子库 + 声明式查询语言，支持 **drill‑down / comparative / what‑if** 等分析工作流；用户实验验证可用性。 |
| **新型梯度优化器与信任域层** | 设计算法提升训练收敛稳定性，或在 RL 中实现严格的 **trust region**。 | [10]、[11] | **Gravity Optimizer**：基于运动学的三超参数设计，表现比 **Adam / RMSProp** 更平稳；**Differentiable Trust Region Layers**：对每个状态分别投影到 **KL / Wasserstein‑L2 / Frobenius** 约束下的闭式层，实现与现有 RL 算法即插即用。 |
| **时序金融图模型与资产配置** | 用图模型捕捉资产协方差随时间的变化，实现超越基准的投资组合。 | [12] | 组合 **PCA‑KMeans、autoencoders、动态聚类、结构学习**；在多资产回测中实现 **低风险、稳增**，跑赢 **S&P 500**。 |
| **知识图谱与关系预测** | 从实体对预测缺失关系，提升 KG 完成效率。 | [5] | **SHALLOM**：浅层神经网络，类 **C‑BOW** 结构，将 (s,o) 视作上下文预测中心关系 p；在 **FB15K‑237 / WN18RR** 上提升 3%~8% 绝对指标，训练时间 ≤ 8 分钟。 |
| **数学定理证明的向量表征** | 将逻辑公式映射到可逆的密集向量，保留结构与语义，用于自动定理证明任务。 | [8] | 双解码器设计：① 抽取根符号，② 抽取子树向量；构建 **可逆** 编码；在 **Mizar** 前提选择实验中验证效果。 |
| **张量列车（Tensor‑Train）网络压缩** | 用 TT 分解大幅压缩 MLP 参数，同时保持或提升预测性能。 | [9] | 将 MLP 权重转化为 **TT‑format**（压缩率高达 95%），提出基于 **交替最小二乘（ALS）** 的高效学习算法，对 **Mackey‑Glass** 噪声序列和 **NASDAQ** 指数表现出更稳健的收敛。 |
| **医学诊断的机器学习** | 用传统机器学习方法对 **ASD**（自闭症谱系障碍）进行早期筛查。 | [15] | 比较多种分类器，**SVM（Gaussian RBF）** 在公开 ASD 数据集上取得 **95%** 准确率。 |
| **银行存款的生成模型预测** | 估计美国产业中的 **零售 vs. 批发** 存款结构并预测宏观冲击（如 QE）。 | [14] | 假设两类对数正态分布，利用 **生成式模型 + 时间序列回归**，发现 **QE** 主要提升批发存款。 |
| **过程预测的深度学习综述** | 对 **process mining** 中的 **process prediction** 研究进行系统梳理。 | [19] | 归纳深度学习在 **outcome、time、control‑flow** 预测中的数据预处理、网络拓扑、评估指标差异，提供对比基准的全景视图。 |

> **总体趋势**：2021‑01‑22 的论文展示了 **跨学科方法**（如把贝叶斯主动推理与强化学习桥接、把极值理论引入 GAN），以及 **对资源受限环境的关注**（稀疏 RNN、HW‑NAS、边缘持续学习）。在 **对抗鲁棒性** 方面，同样出现了 **自适应搜索** 与 **分支松弛** 两条技术路径，说明社区正从不同角度攻克对抗样本的发现与认证难题。

---

## Ⅱ. 代表性工作细化

### 1. **主动推理与 RL 的统一视角**（[1]）
- **核心贡献**：证明 **Expected Free Energy (EFE)** 可以视作 RL 中的**负值函数**，从而把主动推理问题映射为标准 RL 框架。
- **方法亮点**：基于专家示例学习 **prior preference**（先验偏好），打开了 **逆强化学习**（inverse RL）新的求解思路。
- **实验**：使用 EFE‑based reward 成功在逆 RL 任务上复现专家行为，验证了理论连接的可行性。

### 2. **非平稳多臂赌博机的最优 UCB**（[2]）
- **核心贡献**：在 **reward distribution 总变差受限** 的非平稳环境中，提出三种 **UCB** 变体，证明它们在 **minimax regret** 下是 **order‑optimal**。
- **技术细节**：- **周期性重置**、**滑动窗口**、**折扣因子** 三种机制分别对应不同的变化速率；对 **重尾奖励** 给出 **鲁棒版 UCB**，放宽了 **sub‑Gaussian** 假设。
- **实验**：在合成非平稳数据集上验证各变体的最坏情况 regret 与理论界限相吻合。

### 3. **Selfish Sparse RNN Training**（[3]）
- **核心贡献**：首次在 **RNN**（包括 LSTM、GRU）上实现 **稀疏‑to‑稀疏** 训练且性能超越 **dense‑to‑sparse** 基准。
- **创新点**：① **非均匀门控稀疏重分配**（gate‑wise sparsity）提升正则化；② **SNT‑ASGD**（Sparse‑Network‑Tailored Averaged SGD）显著提升收敛速度与最终 perplexity。
- **实验**：在 **Penn TreeBank** 与 **WikiText‑2** 两大语言模型基准上实现 **state‑of‑the‑art** 稀疏训练效果。

### 4. **自适应邻域对抗样本搜索**（[6]）
- **核心贡献**：将固定半径邻域搜索改为 **基于数据密度和任务复杂度的自适应半径**，提升对抗样本探索效率且降低误标签风险。
- **方法要点**：利用局部样本稀疏程度自动调节搜索尺度，适用于图像、时序等多模态数据。

### 5. **Pareto GAN：重尾分布学习**（[7]）
- **核心贡献**：针对 **heavy‑tailed** 分布的 GAN 表示不足，提出 **Pareto GAN**，融合 **极值理论（Extreme Value Theory）** 与网络的函数特性，实现 **渐进尾部匹配**。
- **技术细节**：① 通过 **Pareto 分布** 参数化边缘分布；② 替换常用的 **Wasserstein / JS** 损失为更适用于无限矩的度量空间；③ 在金融、物理等真实重尾数据集上表现出更稳定的梯度与收敛。

### 6. **Wasserstein‑1 Barycenter 与 Adaptive Coalescence**（[13]）
- **核心贡献**：在 **边缘设备** 上进行 **生成模型的持续学习**，通过 **Wasserstein‑1 Barycenter** 将多源预训练模型融合为元模型，再进行快速微调。
- **两阶段框架**：① 离线 **barycenter** 计算（利用 **displacement interpolation** 实现递归 WGAN）；② 在线 **元模型初始化 → 本地微调**；同时加入 **权重量化（ternarization）** 进一步压缩模型体积。

### 7. **Differentiable Trust Region Layers**（[11]）
- **核心贡献**：为 **深度高斯策略** 直接在网络中嵌入 **可微分的信任域投影层**，实现 **状态级别** 的 KL、Wasserstein‑L2 与 Frobenius 投影。
- **优势**：避免 TRPO / PPO 中的近似与实现细节依赖，几乎不受特定实现的影响，实验在连续/离散控制任务上达到或超越基准。

### 8. **Gravity Optimizer**（[10]）
- **核心贡献**：提出 **基于运动学的 Gradient 更新规则**，仅用 **三个直观超参数** 即可在多任务上保持 **稳定收敛**，且对 **模型结构** 与 **数据集** 的依赖极低。
- **实验**：在 **CIFAR‑10/100、Fashion‑MNIST、SVHN、TinyImageNet** 上的 **VGG** 系列模型训练 100 epoch，验证了 **验证准确率** 超过 **Adam / RMSProp**，且 **不需要额外正则化**（如 dropout）。

### 9. **Graph Neural Network 超参数进化搜索（HESGA）**（[16]）
- **核心贡献**：设计 **层次评估策略** 的遗传算法，结合 **full evaluation**（完整训练）与 **fast early‑stop** 两种评估，实现在 **成本可控** 前提下搜索更优的 GNN 超参数。
- **实验**：在 **CU‑Boulder、MUTAG、ZINC** 等三大基准上相较于 **Bayesian Optimization** 有显著 **RMSE** 提升。

### 10. **硬件感知 NAS 综合综述**（[21]）
- **核心贡献**：首次系统化 **HW‑NAS** 领域，基于 **搜索空间、搜索策略、加速技术、硬件代价估计** 四大维度划分，并指出 **多目标（latency、energy、memory）** 优化仍是主要瓶颈。
- **价值**：为后续研究提供统一的概念框架与评估基准，指明 **NAS 与硬件协同设计** 的研究方向。

---

## Ⅲ. 新颖方法逐条罗列（对应论文编号）

| 编号 | 方法名称 / 关键技术 | 简要描述 |
|------|-------------------|----------|
| [1] | **EFE‑as‑Negative‑Value‑Function** + **Expert‑Driven Prior Preference Learning** | 把自由能的期望转化为 RL 价值函数，利用专家示例学习先验偏好。 |
| [2] | **Periodic‑Reset UCB**, **Sliding‑Window UCB**, **Discounted‑UCB**, **Robust Heavy‑Tail UCB** | 三种针对非平稳变化的 UCB 改进及对重尾奖励的稳健化。 |
| [3] | **Selfish Sparse RNN**, **SNT‑ASGD** | 稀疏门控分配 + 改进的平均 SGD，用于单次训练完成的稀疏 RNN。 |
| [4] | **Online Uniform Law of Large Numbers** + **Littlestone‑Dimension Regret Bounds** | 将在线可学习类与统一大数律等价，给出最优在线分类 regret。 |
| [5] | **SHALLOM**（Shallow neural model for relation prediction） | 类 C‑BOW 的浅层网络，直接做 **relation multi‑label classification**。 |
| [6] | **Adaptive Neighbourhoods** | 根据数据局部密度自调搜索半径，提高对抗样本发现效率。 |
| [7] | **Pareto GAN** | 将 **极值理论** 融入 GAN，使用 Pareto 分布匹配重尾特性，改进损失函数。 |
| [8] | **Reversible
