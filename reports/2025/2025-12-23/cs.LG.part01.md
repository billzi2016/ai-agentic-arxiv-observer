# 2025-12-23 · cs.LG · Part 1/1

> 论文数：60 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑12‑23 cs.LG 每日研究动态报告  

**数据来源**：当日 arXiv cs.LG 类别（共 60 篇）论文的标题与摘要。  
**撰写原则**  

- 仅依据摘要内容，绝不捏造信息。  
- 专有名词、模型、数据集、方法均保留原英文写法。  
- 结构化、层次分明，先概览热点方向，再对每篇论文的核心贡献、关键技术、实验任务与评估结果进行详细阐述。  
- 对同一方向的多篇工作，先归纳共性，再逐篇指出差异与创新点。  
- 兼顾学术深度与科普可读性，帮助非专业读者快速把握技术要点。

---

## Ⅰ 热点方向概览  

| 方向 | 关键技术/模型 | 主要应用场景 | 代表性论文（编号） |
|------|----------------|----------------|-------------------|
| **时空图神经网络 & 可解释预测** | Spatio‑Temporal Graph Neural Networks (STGNN)、Jensen‑Shannon Divergence Message‑Passing (JSDMP) | 农业可持续性、海事异常检测、气候/海洋数据 | 1, 10, 11 |
| **大模型（LLM）推理与调优** | 期望最大化 (EM) + Reward‑based FEM、Prompt Posterior Sampling (PPS)、BRIDGE、TableGPT‑R1、LoFT‑LLM、Performative Policy Gradient (PePG) | 代码生成、表格推理、金融/能源预测、强化学习环境 | 14, 24, 31, 3, 37 |
| **扩散模型与生成模型** | Control‑Variate Score Matching (CVSI)、Diffusion LLM (dLLM) 采样策略、Bias Amplification 研究 | 图像合成、文本生成、科学模拟 | 4, 36, 19 |
| **时间序列预测与解释** | 低频学习 + LLM 校准 (LoFT‑LLM)、DecoKAN（DWT+KAN）、SHAPformer、Field‑Space Attention、Adaptive Multi‑task Load Forecasting | 金融/能源、加密货币、负荷预测、全球气温超分辨率 | 3, 6, 35, 28, 18 |
| **联邦学习与跨云协同** | Cost‑TrustFL、FedDPC、Clust‑PSI‑PFL、FedMPDD、FedMPDD、FedMPDD、FedMPDD (多种实现) | 多云环境、数据非 IID、通信成本、隐私保护 | 16, 25, 29, 51 |
| **物理‑驱动混合模型** | Neural‑guided hybrid GGCM (NeuralCrop)、Physics‑guided NN for shaft power、DeepONet‑accelerated Bayesian inversion、GeoTransolver、Field‑Space Transformers | 农业产量、航运燃料消耗、复合材料浸渍、空气动力学仿真、地球系统建模 | 15, 27, 21, 30, 28 |
| **模型可解释性与解释稳定性** | SHAP‑free Transformer解释、EvoXplain、JSDMP、Relu‑game、BRIDGE、Linear Probes for LLM Judges | 解释可信度、因果推理、模型鲁棒性 | 35, 56, 11, 31, 62 |
| **高效生成与采样加速** | PairFlow（离散流模型少步采样）、Inverse Autoregressive Flows (IAF) 在高能物理模拟、HGAN‑SDE、DiRL、FailFast（Speculative Decoding） | 离散数据生成、粒子探测器仿真、随机微分方程、数学推理 | 8, 26, 22, 54, 36 |
| **安全、鲁棒与防御** | Soft‑Gated Fractional MoE + 随机对抗训练、Bloom Filter 编码（带隐私遮蔽） | 对抗攻击防御、内存节省、数据隐私 | 52, 2 |
| **数据质量与标签一致性** | 质量度量、标注一致性分析、手动标签改进 | 监督学习数据集构建 | 38 |

> **总体趋势**  
1. **跨模态与跨领域融合**：如 QE‑Catalytic（语言+图）和 BrainROI（fMRI+自然语言）显示，图结构、文本与视觉信息的深度耦合正成为提升预测与解释能力的关键。  
2. **从“黑箱”向“可解释、可验证”转变**：大量工作（JSDMP、SHAPformer、EvoXplain、BRIDGE）聚焦在提供可解释的预测或在模型训练阶段直接嵌入验证/约束。  
3. **大模型推理的低成本化**：BRIDGE、FailFast、DiRL 等提出的中间教师或高效采样框架，显著降低了高算力模型的部署成本。  
4. **强化学习与演化理论的结合**：PePG、Emergent Temporal Abstractions、Saddle‑to‑Saddle 等把 RL 的理论性质与大模型的训练机制相结合，为“自我调节”提供了数学保障。  
5. **联邦学习的经济与安全并重**：Cost‑TrustFL、FedMPDD、Clust‑PSI‑PFL 等在保证模型精度的同时，显式地把通信费用、声誉评估、隐私约束纳入优化目标，预示着在多云/边缘部署场景的实用化进程。  

---

## Ⅱ 方向细分报告  

### 1. 时空图神经网络 & 结构化图表示  
| 论文编号 | 核心贡献 | 方法亮点 | 任务 / 数据 | 关键实验 |
|----------|----------|----------|-------------|----------|
| **1** | 首次在 **县级** 规模使用 **Spatio‑Temporal Graph Neural Networks (STGNN)** 预测奶牛养殖的 **可持续性指数** | - 端到端流水线，使用 **Variational Autoencoder (VAE)** 对 ICBF（爱尔兰奶牛育种联合会）数据进行稀疏性抑制并保持联合分布<br>- 通过 **PCA** 构造四大支柱（Reproductive Efficiency、Genetic Management、Herd Health、Herd Management）并加权合成指数<br>- novel STGNN 结构显式捕获地理依赖和非线性时间动态 | 预测 2026‑2030 年的复合可持续性指数（基于奶牛群运营记录） | 在真实 ICBF 县级数据上进行多年度滚动预测，展示了对空间‑时间交互的捕获能力 |
| **10** | 提出 **海事异常检测基准**，对应 **非网格** 时空图（船舶轨迹） | - 将 Open Maritime Traffic Analysis Dataset (OMTAD) 扩展为三层异常（node、edge、graph）<br>- 使用两类 **LLM‑agent**（Trajectory Synthesizer 与 Anomaly Injector）自动生成多粒度异常样本 | 海事轨迹异常检测 | 为 ST‑GNN 评估提供统一数据，促进了非格点时空图模型的复现和对比 |
| **11** | 引入 **Jensen‑Shannon Divergence Message‑Passing (JSDMP)**，对 **rich‑text 图** 同时建模相似性与**不相似性** | - 在消息权重中融合 **JSD**（对称 KL）与传统相似度<br>- 基于此构建两种 GNN：**DMPGCN** 与 **DMPPRG** | 文本-结构混合图（如 citation + 内容） | 在公开 rich‑text 图数据集上超越现有基线，证明计入不相似性的有效性 |
| **9** | **QE‑Catalytic**：多模态 **图‑语言** 基模型，融合 **Qwen**（大语言模型） 与 **Equiformer‑V2**（E(3)‑equivariant Graph Transformer） | - 同时使用三维原子坐标和结构化文本描述<br>- 通过 **graph‑text alignment** 将 3D 信息注入语言通道，实现仅文本输入时的高性能预测<br>- 支持 **逆向设计**（自动生成 CIF） | OC20（Catalytic adsorption）数据集 | 降低 relaxed adsorption energy MAE 从 0.713 eV → 0.486 eV，显著领先 CatBERTa 系列 |
| **12** | 信息导向抽样（IDS）在 **两状态 Bernoulli bandit** 的系统化阐述 | - 通过修改信息测度并加入折扣因子，将 IDS 推广到无限时域<br>- 对称 bandit 与“一枚公平硬币”两类情形进行严谨 regret 分析 | 多臂赌博 (Bandit) 理论 | 证明在对称情形下 IDS 实现有界累积 regret，提供了教学价值的“原理实验” |
| **13** | **Sample‑Filtering** 提升 **离线 RL** 中的 **policy‑constraint** 方法 | - 用 **平均奖励 & 折扣奖励** 给转移样本打分，仅保留高分样本进行学习<br>- 兼容多种离线 RL 算法 | 离线 RL 基准任务（例如 MuJoCo） | 在多种离线 RL 算法上均显著提升 sample‑efficiency 与最终回报 |
| **14** | 将 **EM** 与 **reward‑based** 视角统一，用于 LLM 推理的 **latent rationales** 学习 | - 设计 **FEM**（Filtered EM）目标，将抽样分布视为 **rationale** 生成器<br>- 对比 **rejection sampling、STaR、PPS** 三种采样策略 | LLM‑as‑judge 校准、摘要任务 | PPS 在 “summarization from feedback” 场景显著优于其它采样，验证了抽样分布对推理质量的影响 |
| **15** | **NeuralCrop**：**可微分混合**全局作物模型（GGCM）+ 数据驱动模块 | - 先训练神经网络 **模仿** 传统 GGCM，再在观测数据上微调<br>- 在欧洲小麦、美国玉米带实现年际产量变动与 **干旱极端** 场景的精确捕获 | 全球格点作物产量预测 | 与顶级 GGCM 相当的准确度；在大规模长期模拟上 **数量级** 加速 |
| **16** | **Cost‑TrustFL**：层次联邦学习、**轻量 Shapley 估算** 评估声誉、显式 **跨云通信成本** 优化 | - 将 Shapley 值的计算从指数降至线性，支持大量客户端快速声誉评估<br>- 采用 **cost‑aware** 聚合，优先本云通信 | CIFAR‑10、FEMNIST 在多云环境 | 在 30% 恶意客户端下仍保持 86.7% 准确率，通信费用下降 32% |
| **17** | 多任务 **Fitted Q‑Iteration** 理论分析，展示 **低秩共享价值函数** 如何提升离线 RL 的 **样本效率** | - 通过联合学习共享低秩子空间，实现误差收敛率 $O(1/\sqrt{nT})$（$n$ 为单任务样本，$T$ 为任务数）<br>- 进一步探讨 **下游任务** 在已有子空间上的迁移效益 | 多任务离线 RL（任务共享动作价值低秩结构） | 理论保证并通过仿真验证了跨任务数据整合的效用 |
| **18** | **自适应多任务学习** 用于 **概率负荷预测**，基于 **向量值 HMM** 动态递归更新 | - 兼顾 **负荷不确定性** 与 **实体间相关性**，在模型内部实现在线参数递推<br>- 采用 **递归过程** 实时捕获消费模式变化 | 多地区/建筑的负荷时间序列 | 在多变负荷数据集上优于传统离线多任务学习，在不确定性评估上表现更佳 |
| **19** | 首次分析 **sampling 超参数** 对 **扩散模型** **bias amplification** 的影响 | - 在 **Biased MNIST、Multi‑Color MNIST、BFFHQ、Stable Diffusion** 上系统实验<br>- 发现不同采样策略（步数、噪声调度）可 **降低或放大** 数据偏差 | 生成式图像合成 | 为生成模型公平性评估提供新视角 |
| **20** | **BrainROI**：跨受试者 **软 ROI 融合** 进行 **多模态脑解码**（fMRI → 文本描述） | - 使用 **多atlas soft‑ROI** 作为跨受试者共享空间<br>- 引入 **Voxel‑gate**（像素级门控）融合，并通过 **本地 Qwen** 循环优化 **可解释 Prompt** | NSD (Natural Scenes Dataset) 脑-文本对齐 | 在 BLEU‑4、CIDEr 等指标上显著超越最新基线，提升跨受试者迁移能力 |
| **21** | **DeepONet** 加速 **贝叶斯逆问题**（移动边界流动） | - 用 DeepONet 训练 **Darcy 单相流** 的快速代理<br>- 与 **Ensemble Kalman Inversion (EKI)** 结合，实现对复合材料渗透率/孔隙率的实时估计 | RTM（树脂传递模塑）过程监控 | 相比完整 EKI 加速数个数量级；对任意传感器布置具 **网格无关** 泛化能力 |
| **22** | **HGAN‑SDEs**：利用 **Hermite 函数** 构造轻量 **GAN 判别器** 学习 SDE 路径分布 | - Hermite 基函数提供高表达但 **计算成本低** 的路径特征<br>- 理论证明对广义 SDE 目标分布的 **万能逼近** | 合成 / 真实 SDE 数据 | 在样本质量与训练效率上超越传统 CDE 判别器 |
| **23** | **CDSP‑MoE**：用 **梯度冲突** 驱动子空间拓扑剪枝，实现 **指令‑无关** 的模块化 MoE | - 通过 **Lagged Gradient Game** 将冲突梯度转化为结构约束，自动剪枝冲突通路<br>- 共享物理子空间而非孤立专家，避免灾难性遗忘 | 多任务 / 多指令情形 | 在无显式任务标签的设定下仍能保持专家语义专精，代码已公开 |
| **24** | **TableGPT‑R1**：基于 **强化学习** 解决表格多步推理、代码执行的瓶颈 | - 通过 **难度分层的 agentic trajectory** 生成高质量 SFT 数据<br>- **任务自适应奖励**（规则验证 + reward model） + **过程级奖励整形**<br>- 多阶段训练先稳固推理再专化表格 | 多表格基准（SQL、Python 代码生成等） | 在权威表格评测上刷新 SOTA，同时保持通用能力 |
| **25** | **FedDPC**：双重投影机制同时缓解 **数据异质** 与 **部分客户端参与** 的方差问题 | - 将本地更新 **投影到前一轮全局更新**，控制本地/全局方差<br>- 采用 **自适应缩放** 加速收敛 | 图像分类（CIFAR‑10、FEMNIST） | 相比 SOTA FL 方法收敛更快，精度更高 |
| **26** | 使用 **Inverse Autoregressive Flows (IAF)** 为 **ALICE ZDC** 提供 **fast simulation** | - 创新 **loss** 与 **output‑variability scaling**，提升对粒子 shower 形态的捕捉<br>- 在 **teacher‑student NF 框架** 中实现 421
