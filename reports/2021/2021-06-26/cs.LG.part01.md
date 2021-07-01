# 2021-06-26 · cs.LG · Part 1/1

> 论文数：19 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑06‑26 cs.LG 当日研究动态报告**  
（共 19 篇论文，约 5 千字）  

---

## 一、热点方向概览

| 热点方向 | 涉及论文 | 关键技术点 | 产生的研究驱动 |
|----------|----------|------------|----------------|
| **高效训练 & 硬件协同** | ① Midpoint Regularization、② LNS‑Madam、12 Accelerating RNNs、15 Scalable GP、17 Automated Evolutionary Pipelines | label‑smoothing 进化、对数数制 (LNS) 与乘法更新、FPGA 低延迟 LSTM、变分推断 + 拉丁空间、进化搜索 + 工作流自动化 | ① 降低过度自信、提升鲁棒性 ② 在 8 bit 甚至更低比特下保持 FP32 精度 ③ 在天文级时序任务中实现毫秒级延迟 ④ 大规模混合离散‑连续设计的可扩展性 ⑤ 端到端自动化机器学习流水线 |
| **自监督 ↔ 强化学习融合** | 8 IM‑SSR、11 Value‑Aware Models、10 Contextual Best‑Arm Identification（间接关联） | 将自监督损失直接作为 **intrinsic reward**、价值感知模型学习 (value‑aware)、上下文信息用于样本复杂度最小化 | 通过把自监督信息嵌入决策过程，显著提升稀疏奖励任务的样本效率和泛化能力 |
| **持续学习 & 知识迁移** | 5 ISYANA、6 NADINE++、17 Automated Evolutionary Pipelines（可视为元学习） | 跨任务突触映射、动态网络容量、演化结构搜索 | 解决 **catastrophic forgetting**，在不断流入新任务的同时保持旧任务性能 |
| **时序/流式数据学习** | 6 NADINE++、14 TS‑TCC、12 Accelerating RNNs、7 Solar Irradiation Forecasting、19 GP‑Solar Cell | 1‑D/2‑D 卷积＋动态扩容、时间‑上下文对比、FPGA 加速 LSTM、遗传算法 + XGBoost、Gaussian Process 置信区间 | 对实时监控、工业质量、气象预测以及天文事件检测提出端到端、低延迟、可解释的学习方案 |
| **物理驱动的深度学习** | 13 PhyCRNet、15 Scalable GP、19 GP‑Solar Cell | 卷积‑LSTM 物理‑信息约束、潜在变量 GP、光学模拟‑GP 预测 | 融合 **domain knowledge** 与数据驱动模型，提升 PDE 求解、材料设计及光伏性能预测的精度与可解释性 |
| **组合优化 & 超图学习** | 3 Set‑to‑Hypergraph、4 Embodied Vision‑Language Planning、9 Contextual Inverse Optimization、16 MOAT | 正向边仅预测提升线性记忆、全局 EVLP 任务 taxonomy、在线逆优化的几何最小化、阶段式对抗训练 | 针对 **指数级** 超图边数或对抗样本生成的计算瓶颈提出新型记忆/优化策略 |
| **对抗鲁棒性** | 16 MOAT | 多阶段混合单/多步对抗样本、避免 catastrophic overfitting | 在保持训练成本的前提下，比单步或多步对抗训练更稳健 |
| **解释性 & 可解释机器学习** | 15 Scalable GP、19 GP‑Solar Cell、18 FCMI | 拉丁空间映射、置信区间、特征相关回归 | 为工业/材料设计提供 **可解释** 的因子影响解释，帮助决策者理解模型输出 |

---

## 二、代表性工作细致评述（按方向组织）

### 1. 高效训练与硬件协同

#### 1.1  Midpoint Regularization (Midpoint Regularization: from High Uncertainty Training to Conservative Classification)  
- **核心贡献**：在传统 **Label Smoothing (LS)** 基础上提出 **Pairwise Label Smoothing (PLS)**。先随机挑选两条样本，取其特征均值生成 **midpoint sample**；再为每个 midpoint 学习一个 **high‑uncertainty** 标签分布，使其在训练时更倾向于产生低置信度的预测。  
- **实验**：在 CIFAR‑10/100、ImageNet 等分类基准上，PLS 与 LS 相比 **相对错误率降低最高 30 %**。可视化表明 PLS 让模型在 **in‑distribution** 与 **out‑of‑distribution** 上的 softmax 最高分均显著下降，体现了更保守的决策风格。  
- **意义**：为防止模型在未知样本上过度自信提供了一种简单且通用的正则化手段。

#### 1.2  LNS‑Madam (Low‑Precision Training in Logarithmic Number System using Multiplicative Weight Update)  
- **核心贡献**：共同设计 **Logarithmic Number System (LNS)** 与 **Multiplicative Weight Update (Madam)**，实现 **仅 8 bit** 低精度训练而不保留高精度权重副本。  
- **理论**：通过在对数域进行乘法更新，量化误差在梯度传播阶段被严格控制，从而避免了常见的 **gradient‐underflow/overflow**。  
- **硬件实现**：提出专用 LNS 数据通路，显著降低了 **LNS‑to‑integer** 转换与 **partial‑sum** 累积的能耗。  
- **实验**：在 ImageNet、GLUE (自然语言) 等任务上，8‑bit LNS‑Madam 与 FP32 性能相差不足 1 %，能耗相比 FP32 减少 **>90 %**，对比 FP8 仍领先 **55 %**。  
- **意义**：为 **边缘 AI** 与 **专用加速器** 提供了低功耗、低存储的训练方案。

#### 1.3  Accelerating Recurrent Neural Networks for Gravitational Wave Experiments  
- **核心贡献**：针对 LIGO 时序数据的 **多层 LSTM**，在 FPGA 上通过 **平衡 Initiation Interval (II)** 与 **reuse factor** 的硬件参数搜索，实现 **低延迟、低资源** 的实现。  
- **实现细节**：提供可定制模板，使用高层次综合 (HLS) 在 **Zynq‑7045** 与 **U250** 两种 FPGA 上生成 RTL。  
- **结果**：在保持相同 II 的情况下，DSP 使用率下降 **42 %**；整体推理延迟比现有 LSTM FPGA 实现快 **4.9‑12.4×**。  
- **意义**：使得实时探测黑洞合并等稀有天文事件的 **低时延** 处理成为可能，对天文仪器的在线触发系统具备直接价值。

#### 1.4  Scalable Gaussian Processes for Data‑Driven Design using Big Data with Categorical Factors  
- **核心贡献**：在 **Latent Variable Gaussian Process (LVGP)** 基础上，引入 **变分推断 + inducing points**，实现对 **10⁴‑10⁵** 规模混合离散‑连续数据的可扩展建模。  
- **创新点**：  
  1. 将类别因子映射到 **连续潜在空间**，保留类别间相似度。  
  2. 通过 **线性组合独立潜函数** 处理 **多响应**（multiple outputs），每个响应可拥有不同核函数。  
- **实验**：在三元氧化物材料属性预测与多尺度 compliant mechanism 拓扑优化任务上，较 SOTA (Random Forest, Deep Neural Nets) **误差降低 5‑12 %**，且无需复杂超参数调优。  
- **意义**：为材料与结构设计提供 **可解释** 的潜在空间视图，帮助工程师快速定位关键离散因子。

#### 1.5  Automated Evolutionary Approach for the Design of Composite Machine Learning Pipelines  
- **核心贡献**：将 **AutoML** 与 **工作流管理** 合并，使用 **基于进化的搜索** 自动构造 **图结构**（pipeline）并进行 **敏感性分析、原子化、超参数调优**。  
- **实现**：开源框架在 Python 中提供可视化 DAG 表达，支持分类、回归、时间序列预测三大任务。  
- **实验**：在 10+ 公共数据集上，平均比 **TPOT**、**Auto‑sklearn** 提升 **2‑5 %** 的准确率，同时搜索时间相当。  
- **意义**：提供 **端到端**、可复现的复合模型构建工具，适用于业务快速原型化。

### 2. 自监督 ↔ 强化学习的融合

#### 2.1  Intrinsically Motivated Self‑Supervised learning in Reinforcement Learning (IM‑SSR)  
- **核心思想**：把 **self‑supervised loss**（如对比学习、预测任务等）直接看作 **intrinsic reward**，并将其加入原始环境奖励。  
- **理论分解**：证明自监督损失等价于 **(i) 探索新状态的激励** 与 **(ii) 消除噪声/扰动的鲁棒性提升**。  
- **实验**：在 **DeepMind Control Suite** 的视觉机器人任务（如 finger‑spin、cartpole）中，加入 IM‑SSR 后，样本效率提升 **30‑50 %**，在稀疏奖励设置下成功学习原本难以收敛的策略。  
- **优势**：几乎 **无额外计算开销**，可直接兼容已有基于自监督辅助任务的 RL 框架（如 RAD、DrQ）。

#### 2.2  Model‑Advantage and Value‑Aware Models for Model‑Based Reinforcement Learning  
- **核心贡献**：提出 **value‑aware model learning objective**，通过 **model‑advantage**（两个 MDP/模型在同一策略下的价值差）上界来约束模型学习。  
- **技术要点**：  
  1. 直接优化 **value‑aware loss** 而非传统最大似然 (MLE)；  
  2. 解决 **stale value estimates**：在 Dyna‑style 迭代中同步更新值函数，防止旧值函数导致的梯度失真。  
- **实验**：在 **SLBO**、**MBPO** 两大开源模型基RL框架中，无需调参即可在 **MuJoCo**、**Robosuite** 等连续控制任务上取得 **5‑15 %** 的累计奖励提升。  
- **意义**：将 **理论上** 优秀的价值感知模型成功落地，从而拉近 **理论-实践** 的差距。

### 3. 持续学习与知识迁移

#### 3.1  Continual Learning via Inter‑Task Synaptic Mapping (ISYANA)  
- **核心机制**：构建 **Task‑to‑Neuron** 与 **Concept‑to‑Concept** 双层映射，限制同一神经元在不同任务中承载不相干概念，从而实现 **知识共享** 与 **灾难性遗忘** 的双重抑制。  
- **对比**：传统正则化（LWF、SI、EWC）通过参数重要性约束导致 **重要性变量爆炸**，难以扩展到大规模任务。ISYANA 使用 **稀疏映射矩阵**，在 **Permuted MNIST**、**Split CIFAR‑100** 上取得 **平均 2‑4 %** 的增益。  
- **代码**：已开源于 GitHub，便于后续实验复现。

#### 3.2  Autonomous Deep Quality Monitoring in Streaming Environments (NADINE++)  
- **任务**：在 **注塑成型** 生产线中，对 **时序传感器** 与 **视觉图像** 进行实时质量监控。  
- **方法**：基于 **Neural Networks with Dynamically Evolved Capacity (NADINE)**，升级为 **NADINE++**，融合 **1‑D** 与 **2‑D** 卷积层，采用 **prequential test‑then‑train** 流式评估策略。  
- **结果**：在真实工厂 4 条注塑机数据流上，平均 **质量预测误差下降 4.68 %**，并实现 **模型容量随数据漂移自动增长/收缩**。  
- **意义**：展示了 **深度学习在工业流式监控** 场景的可行性与优势。

### 4. 时序/流式数据学习及预测

#### 4.1  Time‑Series Representation Learning via Temporal and Contextual Contrasting (TS‑TCC)  
- **核心思路**：通过 **weak / strong augmentation** 产生两视图；**Temporal Contrasting** 让模型跨视图预测未来时间步；**Contextual Contrasting** 强化同一序列不同上下文之间的相似性，抑制跨序列相似度。  
- **实验**：在 **UCR** 三大真实时序数据集上，用线性分类器评估，表现 **接近有监督基准**；在 **few‑label** 与 **transfer** 场景下表现尤为突出。  
- **意义**：提供了一套 **无标签学习** 的时序特征提取框架，可直接用于工业监测、健康监护等低标注领域。

#### 4.2  Solar Irradiation Forecasting using Genetic Algorithms  
- **方法**：结合 **Linear Regression**, **Extreme Gradient Boosting (XGB)** 与 **Genetic Algorithm (GA)** 进行超参数与特征子集搜索，提升 **Global Horizontal Irradiance (GHI)** 预测精度。  
- **数据**：使用美国 **SURFRAD** 三站点的气象观测（时间跨度 10 年）。  
- **结果**：GA 优化后 XGB 的 **RM
