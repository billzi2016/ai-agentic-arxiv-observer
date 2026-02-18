# 2026-02-14 · cs.LG · Part 1/1

> 论文数：34 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑02‑14 cs.LG 每日研究动态报告  

**数据来源**：本日 arXiv cs.LG 类别共 34 篇论文（标题 + 摘要）。报告严格基于摘要内容撰写，未对未出现的信息进行任何推断。所有模型、数据集、方法等专有名词均保持原英文写法。

---

## Ⅰ 热点方向概览  

| 方向 | 关键技术/概念 | 代表性论文（篇号） | 关注要点 |
|------|--------------|-------------------|----------|
| **可信、可解释、鲁棒 AI** | Out‑of‑Support (OoS) 泛化、风险控制集合、注意力熵、基准泄漏 | 3、11、16、6 | ① 将 extrapolation 视为权重序列建模（WeightCaster） ② 引入 OCE‑RCPS 以控制 CVaR、熵风险 ③ 通过 Head Entropy 直接从注意力分布判断答案正确性 ④ 发现 LLM 在推荐基准上可能记忆训练数据导致伪造性能 |
| **高效/轻量化学习** | 零阶优化、乘除法免除、1‑bit后训练量化、无优化图嵌入、快速物理驱动网络 | 2、10、19、7、26 | ① Swap‑based 局部搜索实现乘法免除的维度约简 ② ZO‑LD SD 通过可学习的方向采样显著降低方差 ③ HBVLA 通过 Hessian‑aware稀疏正交变换实现 1‑bit 量化 ④ Distributional Kernel 直接给出社区检测嵌入，无需梯度迭代 ⑤ PDF‑solver 将逆散射的空间维度压到低频 Fourier 基 |
| **基础模型的跨域/跨模态适配** | 记忆化 Domain Knowledge、Prompt‑驱动、视觉‑语言‑动作、医学规划 | 23、24、31、12、13、15 | ① MEMTS 用 Parameterized Memory 内化时序域知识实现检索‑自由适配 ② MechPert 用机制共识推动 LLM 生成有向调控假设 ③ sleep2vec 通过跨模态对齐学习统一夜间生理表示 ④ ALMo 交互式 Pareto 探索实现 HDR brachytherapy 多目标规划 ⑤ VILA 双分支校准视觉‑语言特征保持 Analytic CIL 效率 ⑥ 物理约束（散度‑自由、E(3)‑等变）提升磁导航网络 |
| **图结构与图神经网络** | 社区检测、相关聚类稀疏、仓库级 bug 定位、结构化 SBI | 7、14、33、29 | ① 加权分布感知 Kernel 对抗 over‑smoothing ② 通过边采样实现 Correlation Clustering 的近似稀疏化 ③ GREPO 建立首个仓库级 GNN Bug Localization 基准 ④ Pawsterior 将几何约束引入流匹配，实现离散‑连续混合的 SBI |
| **序列/时序建模的新范式** | 量子 Reservoir、Joint Time‑Series Chain、工具增强决策、分布式时序预测 | 1、8、25、27、30 | ① QuaRK 将量子 Reservoir 与核读出结合，提供可调的宽度/深度/测量预算   ② JointTSC 定义跨序列的 “Joint Time Series Chain” 以捕捉破坏性趋势 ③ Cast‑R1 与 AnomaMind 把时序预测/异常检测包装成多轮工具交互的 agentic 流程 ④ CTM‑Conditional 通过固定参考集避免污染，实现更快分布漂移检测 |
| **决策理论与强化学习** | 上下文 bandit/MDP 的最优 regret、流式策略、瞬时速度约束 | 17、18、28 | ① 通过高概率分析实现 Contextual Bandit 的 $\widetilde O(\sqrt{K|A|\log|F|})$ 最优 regret ② OPO‑CMDP 将同样的最优性扩展到 Contextual MDP，依赖离线函数逼近 ③ MVP 以瞬时速度约束提升 flow‑based policy 的一次采样效率，显著加速机器人控制 |
| **工业与工程优化** | 热电系统层次优化、稀疏化聚类、风险控制、量化 | 20、5、9、14、32 | ① ANN‑KKT 把上下层 ANN + KKT 融合，实现 660 MW 煤电站等大规模热电系统的秒级优化 ② 多路分裂决策树将聚类转化为 0‑1 ILP，提升解释性与计算效率 ③ Cumulative Utility Parity 在间歇式客户端参与下重新定义公平性 ④ 相关聚类稀疏化理论展示 $\tilde O(n^{3/2})$ 边的逼近极限 ⑤ 给出 ReLU 深网在最小范数插值时的低秩/子网稳定条件 |
| **科学计算与物理驱动** | 逆散射、等噪声特征分解、临界转折检测 | 21、26、34 | ① Discrete Double‑Bracket Flow 在 $SO(n)$ 上实现 $\sigma^2$‑不变的特征分解 ② PDF‑solver 将非线性逆散射问题压缩到 Fourier 系数，达到 100× 加速 ③ EINN 用平衡点逆向学习检测 saddle‑node、multi‑stability 等临界阈值 |

> **整体趋势**：  
> - **“Foundation Model + Domain Knowledge”** 正在从**后训练微调**向**内部化、约束驱动**迁移（MEMTS、MechPert、ALMo、Physics‑Aware NN）。  
> - **可信 AI** 通过**理论风险控制**（OCE‑RCPS）和**内部模型信号分析**（Head Entropy、WeightCaster）得到快速发展。  
> - **轻量化、免梯度** 的学习方案（Zero‑order、1‑bit、无优化 Kernel）在资源受限的嵌入式或边缘场景（机器人、卫星、6G）日益重要。  
> - **图/结构化推理** 进入 **大规模系统**（软件仓库、能源系统、物理约束的 SBI）阶段，稀疏化与几何约束成为核心技术。  

---

## Ⅱ 代表性工作细分与核心贡献  

### 1. 可信、可解释、鲁棒 AI  

| 论文 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|----------|----------|-----------|
| **[3] Out‑of‑Support Generalisation via Weight‑Space Sequence Modelling** | 将 OoS 泛化重构为 **权重空间序列建模**，把训练样本划分为同心壳并按序列步进；实现 **可解释、带不确定性估计** 的预测 | WeightCaster 框架无需显式归纳偏置，使用轻量级序列模型在权重空间上预测超出训练范围的值 | 在合成 cosine 数据集和实际空气质量传感器数据上表现优于 SOTA，展示在安全关键场景下提升可靠性 |
| **[11] Optimized Certainty Equivalent Risk‑Controlling Prediction Sets (OCE‑RCPS)** | 将 **风险度量**（CVaR、熵风险）引入 **RCPS**，提供 **高概率的尾部风险保证** 而非仅期望风险 | 通过上置信界（UCB）选择预测集阈值，理论上满足用户设定的风险容忍度；对误覆盖率、假阴率均有显式约束 | 在医学图像分割任务中多种风险指标上均实现目标达成率，显著优于传统 RCPS |
| **[16] Attention Head Entropy of LLMs Predicts Answer Correctness** | 发现 **注意力熵**（2‑Renyi）与答案正确性高度相关；仅凭**生成前**的注意力分布即可预测错误 | 用稀疏逻辑回归在每个 head 的熵特征上做二分类；在 5 种指令微调 LLM 与 3 类 QA 数据集上 **AUROC 提升 8.5%**，跨域提升 17.7% | 对医药、法律等高风险问答场景提供轻量化安全监测手段 |
| **[6] Benchmark Leakage Trap: Can We Trust LLM‑based Recommendation?** | 揭示 **LLM 在推荐基准上可能出现数据泄漏**，导致 **虚假性能提升**；系统性评估泄漏对模型表现的双向效应（有益 vs 有害） | 通过继续预训练在混合语料（含/不含目标领域交互）上模拟泄漏；区分 **domain‑relevant** 与 **domain‑irrelevant** 泄漏 | 实验显示 domain‑relevant 泄漏可提升数十百分点的指标，然而 domain‑irrelevant 泄漏会显著降低准确率；提供代码供社区复现 |

### 2. 高效/轻量化学习  

| 论文 | 关键技术 | 主要创新 | 效果 |
|------|----------|----------|------|
| **[2] Fast Swap‑Based Element Selection for Multiplication‑Free Dimension Reduction** | **Swap‑based局部搜索** + **矩阵求逆引理** | 通过快速计算交换后目标函数变化，实现 **仅选取元素**（无乘法）且接近最优的降维 | 在 MNIST 上显著降低 MSE，展示在资源受限设备上的可行性 |
| **[10] Zero‑Order Optimization for LLM Fine‑Tuning via Learnable Direction Sampling** | **可学习的方向采样分布**（policy‑driven ZO） | 采用强化学习式策略更新采样分布，降低估计方差，理论上 **去除 $d$ 维度依赖** 的收敛上界 | 在多个 LLM 微调基准上超越传统 ZO 方法，内存占用仅为一次前向传播的 1/2 |
| **[19] HBVLA: Pushing 1‑Bit Post‑Training Quantization for Vision‑Language‑Action Models** | **Policy‑aware Hessian** + **稀疏正交变换** + **Harr 域分组量化** | 只对**关键权重**进行 Hessian‑引导保留，对其余采用低熵变换；在 **Harr** 域完成 1‑bit 量化 | 在 LIBERO 与 SimplerEnv 上分别保持 92.2% / 93.6% 的原始性能，远超已有二值化方案 |
| **[7] Optimization‑Free Graph Embedding via Distributional Kernel for Community Detection** | **加权分布感知 Kernel**，无需梯度优化 | 同时考虑 **节点分布** 与 **度分布**，提供显式闭式嵌入；保持 **WL** 可分辨性即使迭代 many 次 | 在标准社区检测基准上通过谱聚类超越 GNN 与深度方法，且算子复杂度仅为一次矩阵乘 |
| **[26] Fast Physics‑Driven Untrained Network for Highly Nonlinear Inverse Scattering Problems** | **Fourier‑Spectral 参数化** + **收敛积分方程 (CIE)** + **对比度补偿算子 (CCO)** | 将空间维度压到 **低频 Fourier 基**，大幅降低优化自由度；加入专门的边界抑制 loss | 与最先进的 UNN 相比 **速度提升 100×**，在噪声和天线误差下仍保持鲁棒重建 |

### 3. 基础模型跨域/跨模态适配  

| 论文 | 场景 | 方法概述 | 亮点 |
|------|------|----------|------|
| **[23] MEMTS: Internalizing Domain Knowledge via Parameterized Memory for Retrieval‑Free Domain Adaptation of Time Series Foundation Models** | 时序预测的行业垂直场景（如能源、金融） | 在冻结的 TSFM 主干上接入 **Knowledge Persistence Module (KPM)**，学习 **可参数化原型** 捕获季节性、趋势等域特征；推理时 **常数时间** 查询 | 在多数据集上实现 SOTA，解决检索开销，实现 **零延迟** 域适配 |
| **[24] MechPert: Mechanistic Consensus as an Inductive Bias for Unseen Perturbation Prediction** | 基因表达对未知基因敲除/过表达的预测 | 多 LLM 代理独立生成 **有向调控假设** 与置信度，随后 **共识聚合** 过滤噪声，得到加权的调控邻域用于下游预测 | 在 Perturb‑seq 四个细胞系上，当仅有 50 条训练扰动时提升 **Pearson** 10.5%，并在实验设计阶段显著提升 anchor gene 选择质量 |
| **[31] sleep2vec: Unified Cross‑Modal Alignment for Heterogeneous Nocturnal Biosignals** | 睡眠监测（EEG、EOG、ECG、Sp
