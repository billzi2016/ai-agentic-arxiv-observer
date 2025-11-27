# 2025-11-23 · cs.LG · Part 1/1

> 论文数：51 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑11‑23 cs.LG 每日研究动态报告  

> **报告说明**  
> - 本报告全部基于当日提交的 51 篇论文摘要，未进行任何推断或杜撰。  
> - 为便于阅读，全文采用中文撰写，并保留所有专有名词、模型、数据集、方法的原英文表述。  
> - 报告从 **热点方向 → 代表性工作 → 新颖方法 → 值得关注的趋势** 四个层次展开，力求对每篇论文的核心贡献、技术特点、任务场景以及实验结论进行细致覆盖。  

---

## 1. 今日热点方向概览  

| 方向 | 涉及论文（序号） | 关键关键词 |
|------|------------------|------------|
| **量子机器学习的可靠性与不确定性** | 1 | Adaptive Conformal Prediction, Quantum Conformal Prediction, AQCP |
| **强化学习的极限性能分析（Regret Tail 分布）** | 2 | Optimistic RL, UCBVI, Optimistic Q‑learning, Sub‑Gaussian / Sub‑Weibull tail |
| **多智能体轨迹预测与体育分析** | 3 | CausalTraj, joint‑metric (minJADE / minJFDE), NBA SportVU |
| **算子学习 + 物理降维：加速参数化 PDE 求解** | 4、22 | RB‑DeepONet, Reduced‑Basis, Adaptive Mesh‑Quantization |
| **公平与资源替换的 OR‑ML 框架** | 5 | 资源替换, 运营研究 + ML, 大型快递网络 |
| **Tabular Foundation Model 的频谱特性** | 6 | TabPFN, Spectral Adaptivity, 频谱容量 |
| **条件生成（药物 / RNA → 细胞形态）** | 7 | TRIDENT, MorphoGene, AI‑Virtual‑Cell |
| **去中心化/分布式微调的低秩技术** | 8、13、14、23、31、39 | LoRA, ADF‑LoRA, AnyExperts, DynamiX, CycleSL, Fine‑tuning‑then‑Rectification |
| **脑电（EEG）解码与长上下文建模** | 9、29、38 | MultiDiffNet, SAMBA, OmniTFT |
| **基于 GNN 的大型芯片验证** | 10 | GROOT, And‑Inverter Graph (AIG), GPU‑kernel co‑design |
| **层次化 RAG 代理的材料发现** | 11 | Deep Research (DR) agent, DToR, 本地 RAG |
| **时间序列生成（Diffusion + State‑Space）** | 12、27、46 | DiM‑TS, TimePre, PeriodNet |
| **大模型的可解释性、对齐与安全** | 17、44、45、47、49 | LLM 预测能力, 压缩顺序, Xmodel‑2.5, Hierarchical Unlearning, RLHF‑Trilemma |
| **标签分布漂移的贝叶斯在线估计** | 33 | FMAPLS, Dirichlet 动态先验 |
| **Best‑of‑N 采样 / 选拔机制的改进** | 34 | Majority‑of‑the‑Best (MoB) |
| **跨学科科学网络的时序链接预测** | 35 | FOS benchmark |
| **生成模型的结构失真的理论解释** | 30 | Generative Myopia, Spectrally‑Weighted Diffusion |
| **前向‑前向 (Forward‑Forward) 训练的 goodness 函数基准** | 28 | FF algorithm, goodness function benchmark |
| **医学 AI 与智能家居** | 15、20、36、51 | 智能家居 UTI 预测, Selective Imaging, MedChat, Heat‑Pump Stress Detection |
| **空间转录组的辅助基因学习** | 16 | Auxiliary Gene Learning (AGL), Differentiable Top‑k |
| **分子图模型的多视图预训练** | 18 | MVCIB, 2D/3D 多视图, 信息瓶颈 |
| **范畴等变神经网络理论** | 19 | Categorical Equivariant Neural Networks (CENNs) |
| **随机森林的 GPU 加速与压缩** | 43 | RFX, QLORA |
| **图神经网络在 CSI 反馈中的持续学习** | 41 | GAN‑based memory, Continual Learning |
| **开放世界增量学习** | 42 | OpenCML |
| **图像伪造检测的半监督新框架** | 48 | TriDetect, Sinkhorn‑Knopp |
| **其他** | 21（源自由 CTTA）、24（RRaPINNs）、25（CHIPS）、26（Hyperspectral VAE）等 |  |

> **总体趋势**：本日稿件集中在 **可靠性/不确定性量化**（量子、RL、PINN、FF）、**大模型高效化**（压缩、低秩、GPU 加速、KV‑Cache 量化）、**条件生成与因果建模**（药物→形态、图像伪造检测）、以及 **跨模态/多任务协同**（RAG、联邦学习、长序列 EEG、时序图）等前沿方向。

---

## 2. 代表性工作深度解析  

下面按照主题对每篇论文的 **核心贡献**、**技术创新**、**实验验证** 进行逐项展开。为兼顾篇幅与信息密度，已将同类工作归并后分别说明其差异与亮点。

### 2.1 量子机器学习中的不确定性量化  

| 论文 | 核心贡献 | 方法特点 | 任务/数据 | 实验结果 |
|------|----------|----------|-----------|----------|
| **[1] Adaptive Conformal Prediction for Quantum Machine Learning** | 首次将 **Adaptive Conformal Inference** 引入量子机器学习，实现 **时间变化噪声** 下的覆盖率保证；提出 **AQCP**（Adaptive Quantum Conformal Prediction），在硬件噪声任意变化时仍可提供 **渐近平均覆盖**。 | - 将传统 **Conformal Prediction** 的校准机制改为 **在线重复再校准**；<br>- 只对 **预测集** 而非点预测进行校准，兼容量子采样的不可复制性。 | 在 IBM 真实量子处理器上对若干标准分类任务进行实验。 | AQCP 在目标覆盖率（如 90%）上达标，且相较于原始 **Quantum Conformal Prediction** 具有更小的 **覆盖宽度波动** 与更高的 **覆盖稳定性**。 |

> **意义**：解决了量子噪声随时间漂移导致的保守或失效的置信度问题，为量子机器学习在安全关键场景的部署提供了可靠的统计保障。

### 2.2 乐观强化学习的 Regret Tail 分布  

| 论文 | 核心贡献 | 方法特点 | 任务/数据 | 实验结果 |
|------|----------|----------|-----------|----------|
| **[2] Tail Distribution of Regret in Optimistic Reinforcement Learning** | 从 **期望 Regret** 扩展到 **Tail 分布**（$P(R_K \ge x)$）的 **instance‑dependent** 上界；提供 **两种探索奖金调度**（$K$‑dependent 与 anytime）并分析其对 **sub‑Gaussian** 与 **sub‑Weibull** 两段式衰减的影响。 | - 在 **UCBVI‑type**（模型基）与 **Optimistic Q‑learning**（模型自由）两类算法上给出系统化分析；<br>- 引入调节参数 $\alpha$ 以在 **期望 Regret** 与 **Tail 区间** 之间做权衡。 | 对有限视野的 **Tabular MDP**（有限状态、未知转移）进行理论推导，并在合成环境中验证。 | 证明了在实例相关尺度以下 Regret 服从 **sub‑Gaussian**，超过阈值后转为 **sub‑Weibull**；并展示了 **$\alpha$** 对两段式衰减区间的控制能力。 |

> **意义**：为安全关键 RL 系统（如机器人、金融）提供了 **置信度** 层面的性能保证，而非单纯的平均指标。

### 2.3 多智能体轨迹联合预测（团队体育）  

| 论文 | 核心贡献 | 方法特点 | 任务/数据 | 实验结果 |
|------|----------|----------|-----------|----------|
| **[3] Coherent Multi‑Agent Trajectory Forecasting in Team Sports with CausalTraj** | 首次强调 **joint metrics**（minJADE / minJFDE）来评估 **多智能体整体** 预测合理性；提出 **CausalTraj**，以 **因果时序** 与 **似然** 为目标，直接生成 **可联合** 的轨迹集合。 | - 基于 **temporally causal, likelihood‑based** 生成框架；<br>- 使用 **joint loss**，对每一组预测进行 **整体概率** 评估；<br>- 对比传统 **per‑agent** 评估（minADE / minFDE）提升模型的 **解释性**。 | NBA **SportVU**、Basketball‑U、Football‑U 三大公开体育轨迹数据集。 | 在 **per‑agent** 指标上保持竞争力，同时在 **joint** 指标上实现 **首位**（提升 4–7%），并展示了更具 **连贯性** 与 **可解释性** 的预测场景。 |

> **意义**：为体育战术分析、机器人协作、无人机编队等多主体系统提供了 **整体协同** 的评估与生成基准。

### 2.4 参数化 PDE 的算子学习（两篇）  

| 论文 | 核心贡献 | 方法特点 | 任务/数据 | 实验结果 |
|------|----------|----------|-----------|----------|
| **[4] Reduced‑Basis Deep Operator Learning for Parametric PDEs** | 将 **Reduced‑Basis (RB)** 与 **DeepONet** 的 **branch‑trunk** 架构相结合，实现 **物理可解释**、**误差可证** 的算子学习；首次实现 **label‑free** 训练（仅利用 **变分残差**），并针对 **独立变化的边界/源** 提出 **模态编码**。 | - **Trunk** 固定为离线构建的 **RB 空间**（Greedy 选取），保证 **数值稳定性** 与 **可解释系数**；<br>- **Branch** 预测 **RB 系数**，仅需少量参数；<br>- **Projected variational residual** 直接对 **RB‑Galerkin** 解进行监督。 | 多类参数化 PDE（热传导、Navier‑Stokes、弹性等）以及 **独立变动的边界/负载** 场景。 | 与 **intrusive RB‑Galerkin**、**POD‑DeepONet**、**FEONet** 比较，达到 **相近** 精度；参数量削减至 **原模型的 <5%**，在线预测时 **仅与 RB 维度** 成正比。 |
| **[22] Adaptive Mesh‑Quantization for Neural PDE Solvers** | 针对 **神经 PDE 求解器** 的 **计算资源分配不均**，提出 **Adaptive Mesh Quantization**：在 **节点/边/簇特征** 上动态调整 **位宽**，高难度区域使用
