# 2024-06-05 · cs.LG · Part 1/1

> 论文数：104 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑06‑05 cs.LG 每日研究动态报告  

> **报告原则**  
> - 依据摘要原文撰写，未出现的内容不作猜测。  
> - 专有名词、模型、数据集、方法均保留原英文形式。  
> - 每篇论文均给出核心贡献、技术要点、实验或应用场景。  
> - 同一研究方向的工作先概括共性，再逐篇指出差异与亮点。  
> - 结构化呈现：热点方向 → 代表性工作 → 新颖方法 → 值得关注的趋势。  
> - 附带科普解释，使非专业读者也能把握要旨。  

---

## 1. 今日热点方向概览  

| 方向 | 关键议题 | 代表性论文 (编号) |
|------|----------|-------------------|
| **生成式模型与时序预测** | Diffusion、Reservoir、Bayesian NN 在高度随机或稀疏的时间序列建模中的突破 | 1、4、27、33 |
| **图神经网络 (GNN) 与组合优化/结构学习** | 自动化 GNN 架构搜索、图对齐、解释、鲁棒性、理论分析 | 5、13、20、35、42、43、55、81 |
| **联邦学习、隐私保护与公平** | 异步/缓冲聚合、差分隐私合成、域特定忘记、DP 噪声估计、智能交通 | 7、14、32、35、91、96 |
| **大模型微调、稀疏化与高效推理** | 零阶（ZO）微调、LoRA 计算极限、剪枝度量自动搜索、KV‑Cache 量化、Prompt‑Tuning vs LoRA | 10、39、12、84、51、83 |
| **可解释性、解释影响与公平度量** | 解释的训练样本影响、局部/全局解释复杂度、特征污染、最大局部不公平性 | 21、18、67、56 |
| **强化学习（RL）与二阶优化** | 延迟环境、Hessian 近似、奖励模型过度优化、因果动力学学习 | 37、58、9、52 |
| **科学计算与物理驱动模型** | JAX‑实现的电子结构、Jet 重建、近场波束训练、PDE 求解（DEQs、NWoS） | 38、53、54、82、86 |
| **AutoML、元学习与新范式** | 人机交互的 AutoML、符号回归 vs GP、对称发现、分布式对抗损失、任务优先级 | 69、94、98、80、19 |

下面对每个方向进行深入梳理，并逐篇说明。

---

## 2. 生成式模型与时序预测  

### 2.1 共性概览  
- **核心挑战**：时间序列往往 **高度随机**（多变量、噪声大）或 **观测稀缺**（如手术场景、气候遥感）。传统 RNN/CNN 侧重于捕获局部关联，对不确定性建模不足。  
- **技术趋势**：借助 **diffusion probabilistic models**、**reservoir computing**、**Bayesian Neural Networks (BNNs)**，把 **不确定性/噪声视为可学习的潜在变量**，并在 **真实数据集** 上进行系统评估。  

### 2.2 代表性工作  

| 编号 | 论文标题 | 关键技术 | 主要贡献 | 实验/应用 |
|------|----------|----------|----------|-----------|
| **1** | *Stochastic Diffusion: A Diffusion Probabilistic Model for Stochastic Time Series Forecasting* | **Diffusion Probabilistic Model** + **Stochastic latent space** | 提出 **StochDiff**，在每个时间步学习数据驱动的先验；使用随机潜空间捕捉多变量时间序列的复杂不确定性。 | 在多个真实工业数据集上显著提升预测精度；实现 **手术导航** 原型，展示对医用时间序列的实际价值。 |
| **4** | *Oscillations enhance time-series prediction in reservoir computing with feedback* | **Oscillation‑driven Reservoir Computing (ODRC)** + **Feedback** | 将 **周期信号** 注入 reservoir，以稳定网络动力学并引入丰富的内部状态，从而提升长期预测能力。 | 在 **运动计时** 与 **混沌系统** 两大基准上超越传统 reservoir，能够在未见区间生成与目标相似的序列，暗示对大脑振荡的生物学解释。 |
| **27** | *Predicting unobserved climate time series data at distant areas via spatial correlation using reservoir computing* | **Reservoir Computing (RC)** + **Vector Autoregression (VAR) 对比** | 分析 **空间相关性** 对气候变量（温度、气压）预测的影响，量化 **距离阈值** 之内的有效预测范围。 | 在不同地理距离下，RC 在高度相关的站点上明显优于 VAR，验证了机器学习在低成本、远程气候预报中的潜力。 |
| **33** | *Learning Solutions of Stochastic Optimization Problems with Bayesian Neural Networks* | **BNN + Stochastic Programming** | 将 **预测不确定性** 通过 BNN 融入后端数学求解器，实现 **端到端** 的**决策风险最小化**。提出 **Decoupled** 与 **Combined** 两种学习模式。 | 在合成噪声数据与真实业务数据上均表现出更低的决策后悔（regret），证明不确定性传播提升了求解鲁棒性。 |
| **57** | *Deep Generative Models for Proton Zero Degree Calorimeter Simulations in ALICE, CERN* | **GAN (SDI‑GAN)** + **正则化/辅助回归** | 直接生成高能物理探测器响应，显著加速 Monte‑Carlo 仿真流程。 | 与传统 MC 对比，速度提升数十倍，保持物理精度。 |

> **科普小结**：  
> - **Diffusion**：类似“把噪声逐步去掉”来生成序列，适合不确定性大、噪声强的场景。  
> - **Reservoir**：把输入喂进一个固定随机网络，让网络内部状态自然演化，训练成本极低。  
> - **BNN**：对模型参数本身做概率建模，能够输出“预测置信区间”，再传递给后端数学求解器，形成 **不确定性‑驱动的决策**。

---

## 3. 图神经网络 (GNN) 与组合优化 / 结构学习  

### 3.1 共性概览  
- **任务**：NP‑hard 组合优化（MAX‑CUT、MIS、QUBO）、图自监督预训练、图解释、鲁棒性、防攻击、理论可解释性。  
- **技术趋势**：① **自动化 GNN 架构搜索**（AutoGNP）；② **跨图对齐的自监督**（GraphAlign）；③ **理论层面解释 GNN 表达能力**（WL‑对齐、计算复杂度分析、残差‑归一化防过平滑）；④ **高阶结构在解释与生成中的利用**（FORGE、E(n)‑Equivariant MP Cellular Nets、TraTopo）。  

### 3.2 代表性工作  

| 编号 | 论文标题 | 核心方法 | 创新点 | 实验/评估 |
|------|----------|----------|--------|-----------|
| **5** | *Combinatorial Optimization with Automated Graph Neural Networks* | **AutoGNP**（GNN‑NAS） | 引入 **两跳（two‑hop）算子**、**模拟退火 + 早停** 进行搜索，专为 **NP‑hard** 问题设计。 | 在 **MILP** 与 **QUBO** 基准上超越手工设计的 GNN，展示自动化搜索的优势。 |
| **13** | *GraphAlign: Pretraining One Graph Neural Network on Multiple Graphs via Feature Alignment* | **特征对齐**（编码、归一化、混合专家） | 统一 **跨域特征分布**，实现 **单模型预训练多图**，提升 **跨域/跨任务迁移** 能力。 | 在 **10+** 图数据集上显著提升 In‑Domain 与 Out‑of‑Domain 表现。 |
| **20** | *Residual Connections and Normalization Can Provably Prevent Oversmoothing in GNNs* | **残差 + BatchNorm** 的 **形式化理论** | 证明 **残差** 保持初始特征子空间、防止过平滑； **BatchNorm** 把节点表征压到 **前 k 个特征向量**。 | 通过 **GraphNormv2** 实验验证，提升深层 GNN 的训练稳定性。 |
| **35** | *Enhancing the Resilience of Graph Neural Networks to Topological Perturbations in Sparse Graphs* | **TraTopo**（拓扑驱动标签传播 + 贝叶斯转移 + 随机游走） | 解决 **稀疏图** 中的鲁棒性难题，采用 **最短路径 + 随机游走采样** 进行链接预测。 | 在稀疏节点分类基准上显著优于 GraphSS / LlnDT。 |
| **42** | *E(n) Equivariant Message Passing Cellular Networks* | **EMPCNs**（对 **CW‑complex** 扩展的 E(n)‑等变 GNN） | 通过 **decoupled** 设计实现高效的 **高阶单元**（cell）信息传播，达到或接近最先进的 **多体预测** 与 **动作捕获** 性能。 | 在 **many‑body** 和 **motion‑capture** 两大任务上接近 SOTA，且不需额外的 **steerability**。 |
| **43** | *Aligning Transformers with Weisfeiler–Leman* | **Transformer‑WL 对齐**（改进 positional encoding、低秩注意） | 让 **图 Transformer** 的表达能力严格对应 **k‑WL**，并在 **PCQM4Mv2**（大规模分子）上实现竞争性能。 | 实验证明在 **小规模** 分子数据集 fine‑tune 时也有强表现。 |
| **55** | *Higher Order Structures For Graph Explanations* | **FORGE**（高阶子图解释框架） | 把 **超边/子结构** 融入解释器，提升解释 **准确率**（≈2×）并保持可扩展性。 | 在 **GraphXAI benchmark** 与合成
