# 2025-02-10 · cs.LG · Part 1/1

> 论文数：123 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑02‑10 机器学习（cs.LG）每日研究动态报告**  
（共 123 篇论文，依据摘要逐条归纳，未进行任何推断或捏造）

---

## 一、总体热点概览
1. **自适应标注 / 主动学习**——将标签获取建模为 **Markov 决策过程**（Paper 1）并提出低方差的 **Smoothed‑Autodiff** 方法；同时提出 **候选集查询（CS‑AL）** 降低标注成本（Paper 19）。  
2. **扩散模型与引导技术**——离散扩散的 **序列蒙特卡罗（SMC）** 去偏导（Paper 2）；**Boost‑and‑Skip** 仅通过方差提升与跳步实现少数族群生成（Paper 55）；**Habitizing Diffusion Planning (Habi)** 将慢速扩散规划转化为千赫兹级的 **habit‑like** 决策（Paper 46）。  
3. **物理‑驱动基础模型**——**PGFM** 融合预训练大模型与物理模拟，面向复杂耦合过程（Paper 3）；**DGenNO** 将 **Deep Generative Neural Operator** 与物理约束结合，解决高维 PDE 正反问题（Paper 22）；**TimeKAN** 与 **FG‑FNN** 将 **KAN** 与物理/频率分解结合用于时间序列与生物系统建模（Paper 94、121）。  
4. **可计算学习理论**——引入 **可计算 Natarajan 维度** 与 **可计算 distinguishers** 完整表征 **CPAC** 可计算多分类学习（Paper 4）；对 **Rational ReLU** 网络的深度下界进行细粒度分析（Paper 27）；研究 **功能张量分解的复杂度自适应**（Paper 15）以及 **随机偏移分布下的低维函数可学习性**（Paper 51）。  
5. **联邦学习 / 边缘安全**——面向 **CAV/IoT** 的 **混合服务器‑边缘 FL** 框架显著降低内存与训练时延（Paper 5）；**Provably Near‑Optimal Federated Ensemble Distillation** 通过 **client discriminator** 加权实现近最优伪标签（Paper 36）；**MaTU** 通过 **task vector** 统一多任务联邦学习（Paper 41）。  
6. **模型解释性与学习动态**——将 **微调视为子图搜索**（Paper 6），提出 **circuit‑tuning**；**Spaced KD** 将记忆间隔理论引入知识蒸馏（Paper 18）；**PROMPTCGL** 通过 **prompt‑驱动** 实现持续图学习（Paper 33）。  
7. **图神经网络（GNN）与动态图聚类**——**DyG‑MF** 引入 **时间分离矩阵分解** 与 **双聚类正则化** 提升大规模动态图聚类的可扩展性与鲁棒性（Paper 7）；**Quaternion Message Passing Neural Networks (QMPNN)** 在四元数空间实现 **1/4 参数** 的 GNN（Paper 10）；**IceBerg** 通过 **双平衡** 与 **解耦传播/变换** 改进类不平衡节点分类（Paper 26）。  
8. **时间序列与递归模型**——**Recency‑Biased Causal Attention** 为 Transformer 注入局部偏置，提高时序预测（Paper 12）；**Functional‑Complexity‑Adaptive Temporal Tensor Decomposition (Catte)** 融合 **Fourier 特征** 与 **神经 ODE** 实现自适应模型复杂度（Paper 15）；**TimeKAN** 用 **KAN** 的频率分解提升多频时间序列预测（Paper 94）。  
9. **大模型在医疗/健康中的落地**——**ARES** 基于 **ETHOS** 实时、个性化风险估计（Paper 8）；**FEMBA** 使用 **Bidirectional Mamba** 架构实现高效 EEG 分析（Paper 50）；**LA³** 通过 LLM 增强分子‑自然语言标注，提升 **LaMolT5** 在分子生成与描述上的效果（Paper 64）。  
10. **多任务/多模态学习与数据混合**——**PiKE** 动态估计 **K‑task** 采样权重，利用 **非冲突梯度** 优化大规模预训练（Paper 21）；**Koopman‑Equivariant GP** 将 **Koopman 等价** 引入 GP，提升动力系统学习（Paper 66）；**EquiTabPFN** 通过完全目标‑等变结构消除 **equivariance gap**（Paper 69）。  
11. **隐私、对抗与安全**——**Hyperparameters in Score‑Based Membership Inference Attacks** 提出无需目标超参数的 **Shadow‑Model** 选取方法（Paper 40）；**DP‑synthetic via LLM API** 评估 API 访问对私有合成数据的帮助（Paper 58）；**KFC** 将 **区块链** 与 **Krum** 结合防御联邦学习的拜占庭/后门攻击（Paper 97）。  
12. **持续学习与进化**——**Evolving Continual Learning (ECL)** 通过进化维护任务专属专家模型，实现显著 CL 增益（Paper 20）；**Sequence Transferability** 提出 **前向/后向任务转移度量** 并用于任务顺序选择（Paper 56）。  
13. **硬件‑感知与系统优化**——**DVFS‑Aware DNN Inference on GPUs** 建立精准的延迟模型，实现 66%+ 推理时间与 69%+ 能耗降低（Paper 28）；**Analog In‑memory Training** 针对 **非理想电阻元件** 提出 **Residual Learning** 使梯度训练收敛（Paper 31）；**MoETuner** 通过 **ILP** 优化 MoE 的 **expert placement & token routing**（Paper 65）。  
14. **其 他创新**——**Microcanonical Langevin Ensembles** 将 **MCLMC** 与 **ensemble** 结合，实现 BNN 抽样速度提升一个量级（Paper 34）；**Universal Approximation of VAR Transformers** 证明单层 VAR Transformer 为通用逼近器（Paper 16）；**Prompt‑Tuning Bandits** 用 **多臂强盗** 动态挑选最信息化的 trajectory prompt（Paper 38）；**Execution‑Tuning** 直接在 **程序执行轨迹** 上进行训练，显著提升 LLM 的代码推理能力（Paper 123）。  

---

## 二、热点方向深度梳理

### 1. 主动标签 / 主动学习
| 论文 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|----------|----------|------------|
| **A Planning Framework for Adaptive Labeling** (Paper 1) | 把标签获取建模为 **MDP**，批次式行动最小化最终不确定性。 | ① **连续策略参数化** 适配任意不确定性量化；② **Smoothed‑Autodiff**：对原始不可微 MDP 进行光滑化，实现低方差、可微的策略梯度。 | 在真实与合成数据集上，一步前瞻策略显著优于常见自适应标注启发式；展示 REINFORCE 方差问题并验证新梯度估计的有效性。 |
| **Enhancing Cost Efficiency in Active Learning with Candidate Set Query** (Paper 19) | 设计 **候选集查询**：将标签查询空间从全部类别压缩到含真值的候选子集，配合 **conformal prediction** 动态生成子集。 | 新的 **acquisition function** 兼顾信息增益与查询成本；采用 **候选集** 大幅降低标注费用。 | 在 CIFAR‑10/100、ImageNet64x64 上实验，ImageNet64x64 标注成本下降 48%，验证了成本‑效益的平衡。 |

> **共同点**：均聚焦在 **降低标签获取成本**；不同之处在于 Paper 1 强调 **全局规划**（MDP、策略梯度），而 Paper 19 侧重 **查询集合** 与 **统计置信**（conformal）来减小单次标注开销。

### 2. 扩散模型与少数/引导生成
| 论文 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|----------|----------|------------|
| **Debiasing Guidance for Discrete Diffusion with Sequential Monte Carlo** (Paper 2) | 为离散扩散模型提供 **无偏** 的 **SMC** 引导，实现 $p_0(x_0)p(\zeta|x_0)^\alpha$ 目标分布采样。 | 利用 **learned unconditional & guided process**，在低维、受控图像与文本生成上保持低 perplexity。 |
| **Boost-and-Skip** (Paper 55) | 仅通过 **方差提升的初始化** 与 **时间步跳过** 两项改动，实现 **guidance‑free** 的少数族群样本生成。 | 在多种基准上与最先进的 **guidance‑based** 方法相媲美，且计算量显著更低。 |
| **Habitizing Diffusion Planning (Habi)** (Paper 46) | 将扩散规划 **habit‑化**：在 CPU 上实现 >800 Hz 的决策频率，保持或提升 D4RL 基准性能。 | 通过 **认知式** 的 “从目标导向到习惯化” 过程，提出 **Diffusion Forcing Transformer** 与 **habit‑policy** 双层架构。 |
| **Version‑Free Diffusion Sampling** (Paper 70) | 通过 **time‑dependent normalizing flow** 替代传统轨迹模拟，实现 **simulation‑free** 训练；指出 **Langevin 预处理** 是防止模式崩溃的关键。 | 对比多种目标函数，展示缺少 **Langevin** 预处理时的模式塌陷现象。 |

> **趋势**：从 **高成本的引导**（SMC、CFG）向 **轻量化、无引导或局部改动**（Boost‑and‑Skip、Habi）转变；同时，**离散扩散** 与 **少数族群生成** 成为新兴需求。

### 3. 物理‑驱动基础模型
