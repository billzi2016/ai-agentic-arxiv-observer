# 2025-09-10 · cs.LG · Part 1/1

> 论文数：65 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑09‑10 cs.LG 每日研究动态报告  

> **报告目标**  
> - 依据 65 篇论文的标题与摘要，完整、客观地呈现当日的研究热点、代表性工作、创新方法以及值得关注的趋势。  
> - 用中文阐释技术要点，保留所有专有名词、模型/数据集/方法的英文原始写法，帮助非专业读者快速把握核心贡献。  

---

## Ⅰ. 当日热点方向概览  

| 方向 | 涉及篇数 | 主要研究问题 | 代表性关键词 |
|------|----------|--------------|--------------|
| **分布式/联邦学习与通信/隐私效率** | 6（2、12、30、32、49、62） | 如何在保持数据隐私的前提下降低通信开销、提高收敛速度、处理类不平衡/竞争情境 | *Compression, Local Training, Personalization, Scafflix, Cohort‑Squeeze, SymWanda, Perfect‑Private Secure Aggregation, Torus, TEE, Carbon‑aware scheduling, CoCoGen* |
| **大模型（LLM/VLM）压缩、推理与安全** | 7（4、8、10、13、30、58、42） | 在保持下游任务性能的前提下，裁剪 KV 缓存、专家参数、模型权重，或在加密环境中实现高效解码 | *Forgetting‑Aware Pruning, EvolKV, MoEpic, cutmax, ALS, Merge‑of‑Thought Distillation* |
| **自监督 / 任务导向学习** | 3（1、5、11） | 用少量标签或无标签数据提升模型鲁棒性、预测‑决策一致性 | *Ensemble Distribution Distillation (EDD), physics‑reasoning benchmark, Prediction‑Loss‑Guided DFL* |
| **医学/健康数据与临床 AI** | 6（3、29、31、39、47、41） | 大规模多中心 EHR 标准化、信号质量校准、跨机构模型迁移、脑电/语言模型辅助诊断 | *CRISP, Signal Fidelity Index (SFI), speech‑arrest prediction, MasTER, ADHDeepNet, FoundationalECGNet* |
| **时空 / 气象 / 环境预测** | 4（6、22、54、65） | 多模型集成、谱‑时序融合、专家混合、空间结构注意力 | *Matrix Profile‑Weighted Ensemble (MPWE), MAESTRO, MoWE, S²Transformer* |
| **强化学习加速 & 稳健性** | 4（9、38、45、46） | 让 RL 在稀疏奖励、异步/噪声环境中更快收敛、降低对随机种子的敏感度 | *LLM‑as‑Tutor, AgentGym‑RL, Corruption‑Tolerant Asynchronous Q‑Learning, Group DRO* |
| **生成模型与数据增益** | 3（27、35、37） | 用生成模型提升训练数据质量或直接生成 SDE 路径 | *Generative Data Refinement (GDR), diffusion‑SDE generation, ChemBOMAS* |
| **解释性、可解释机器学习** | 5（16、21、25、41、48） | 让模型输出可解释、提供透明的特征贡献 | *Actuarial Neural Additive Model, Data Skeleton Learning, XNNTab, ADHDeepNet attention visualisation, LRP bounds* |
| **图/基础模型与信息瓶颈** | 2（14、44） | 解决图基础模型中的退化与信息瓶颈 | *MoT (information tinker), Instance‑optimal MMWU* |
| **其他新颖方法** | 12（10、18、20、23、30、33、40、43、50、51、55、56） | 包含 KV‑cache 进化压缩、动量 GD 修正、热设计生成、解释性对齐、CNN 混合剪枝、Fourier 网络、TinyML 蜂箱监测、主动学习化学聚合物、快速注意力、功率系统保护综述、地理时序预测工具箱等。 |

> **总体趋势**：  
> 1. **效率优先**——压缩、通信、计算成本成为大模型与分布式学习的核心议题。  
> 2. **安全与隐私并进**——同态加密、完整隐私聚合、TEE、碳感知调度等方法交叉出现。  
> 3. **跨模态与科学推理**——VLM 对物理、核物理、气象等科学任务的评估和改进日益成熟。  
> 4. **可解释性上升**——从保险定价到神经网络 Attribution，解释性被提升为模型设计的硬性约束。  
> 5. **大规模真实数据管道**——CRISP、MAESTRO、GTS‑Forecaster 之类的端到端数据处理与基准套件，显著降低科研门槛。

---

## Ⅱ. 代表性工作细分与核心贡献  

下面按照上述热点方向，对每篇论文进行**统一概述 + 关键亮点**的双层描述。所有解释均严格基于摘要内容，没有任何捏造。

### 1. 分布式／联邦学习与通信/隐私效率  

| 编号 | 论文标题 | 核心贡献（统一概述） | 亮点及创新点 |
|------|----------|--------------------|---------------|
| **[2]** | *Strategies for Improving Communication Efficiency in Distributed and Federated Learning: Compression, Local Training, and Personalization* | 建立统一的压缩算子理论框架（有偏/无偏），并在此基础上提出自适应本地训练与个性化目标的 **Scafflix**、层次化聚合的 **Cohort‑Squeeze**，以及零训练的对称后训练剪枝 **SymWanda**。 | - 统一收敛分析覆盖所有压缩算子。<br>- **Scafflix** 在 IID 与非 IID 环境下均显著提升收敛速度。<br>- **Cohort‑Squeeze** 通过分层聚合大幅削减跨设备通信。<br>- **SymWanda** 在极高稀疏度下仍保持准确率，无需重新训练。 |
| **[12]** | *Rethinking the Backbone in Class Imbalanced Federated Source Free Domain Adaptation: The Utility of Vision Foundation Models* | 在 **CI‑FFREEDA** 场景（类不平衡、源‑目标标签漂移）中，实验显示**冻结的 Vision Foundation Model (VFM)** 作为特征提取器即可显著提升整体准确率，并降低通信与计算负担。 | - 直接把 **VFM** 作为 backbone，避免对聚合/适配算法的繁重调参。<br>- 在非 IID 客户端环境下同样表现稳健。 |
| **[30]** | *Perfectly‑Private Analog Secure Aggregation in Federated Learning* | 提出基于 **torus**（而非有限域）的安全聚合协议，实现 **完美隐私**（均匀分布）且避免浮点数精度损失，实验表明在精度和余弦相似度上均优于传统有限域方法。 | - 利用 **torus** 的环结构保留实数尺度，克服模运算导致的数值压缩。<br>- 与原模型几乎无差距的实用性。 |
| **[32]** | *Securing Private Federated Learning in a Malicious Setting: A Scalable TEE‑Based Approach with Client Auditing* | 为 **DP‑FTRL** 引入 **ephemeral TEE** 服务器端模块，生成可验证的执行证明；选定的客户端进行审计以防止 **forking attack**，并保持系统的可伸缩性与活性。 | - 将 **交互式差分隐私** 与 TEE 结合，得到恶意服务器环境下的正式隐私保证。<br>- 客户端审计开销常数级，适用于大规模跨设备 FL。 |
| **[49]** | *Green Federated Learning via Carbon‑Aware Client and Time Slot Scheduling* | 基于真实的 **Carbon Intensity (CI)** 数据，提出 **碳感知调度**：利用“松弛时间”让客户端在低碳时段执行本地训练，并通过 **α‑fair** 碳分配与全局微调实现 **碳预算** 与模型精度的双赢。 | - 明确量化 **碳排放节省** 与 **模型准确率** 的权衡曲线。<br>- 在紧张碳预算下仍能维持较高精度。 |
| **[62]** | *A Coopetitive‑Compatible Data Generation Framework for Cross‑silo Federated Learning* | 将 **生成式 AI + 潜在博弈** 用于 **CoCoGen**，在统计异构与经济竞争并存的跨机构 FL 场景中，通过生成合成数据提升整体社会福利。 | - 将 **潜在博弈** 引入 FL 合作/竞争分析，提供理论与实验两层面的收益验证。 |

> **小结**：本方向的研究正从单一的“压缩”向“全栈”考虑：压缩、个性化、隐私、碳排放、经济竞争乃至模型骨干的大模型迁移，形成了**端到端**的效率与可持续性解决方案。

---

### 2. 大模型压缩、推理与安全（LLM/VLM）

| 编号 | 论文标题 | 统一概述 | 创新点 |
|------|----------|----------|--------|
| **[4]** | *Mitigating Catastrophic Forgetting in Large Language Models with Forgetting‑aware Pruning* | 通过 **FAPM（Forgetting‑Aware Pruning Metric）** 根据 **task vector / pretrained 参数比例** 进行剪枝，几乎不影响下游任务（99.67 %准确率），且 CF 下降至 0.25 %。 | - 无需修改训练流程或网络结构。<br>- 只利用权重层级信息完成 **CF‑aware** 剪枝。 |
| **[8]** | *EvolKV: Evolutionary KV Cache Compression for LLM Inference* | 将 KV 缓存层级视为多目标优化问题，用 **进化搜索** 直接为每层分配预算，并在 **长上下文任务** 上实现比所有基线高 7% 以上的性能提升。 | - 首次使用 **进化搜索** 解决层‑级缓存分配。<br>- 在 **code‑completion** 任务上，以 1.5 % 预算超越完整缓存。 |
| **[10]** | *Accelerating Mixture‑of‑Expert Inference with Adaptive Expert Split Mechanism* | 引入 **MoEpic**：将每个专家垂直切分为 **top / bottom** 两段，缓存 **top** 段以提升 VRAM 命中率；通过 **divide‑and‑conquer 固定点迭代** 自动配置每层的 VRAM 预算和切分比例。 | - 在同等显存预算下，将 **GPU 成本** 减半，推理延迟降低 37‑66 %。 |
| **[13]** | *Efficient Decoding Methods for Language Models on Encrypted Data* | 提出 **cutmax**（HE‑友好 argmax）和首个 **HE‑compatible nucleus (top‑p) sampling**，均为多项式时间算法，并提供 **指数放大** 的收敛证明；在 LLM 输出上实现 24‑35× 延迟降低。 | - 首个在同态加密下实现 **随机抽样**（top‑p）。<br>- 同时保持 **可微** 性，便于端到端梯度优化。 |
| **[58]** | *Amortized Latent Steering: Low‑Cost Alternative to Test‑Time Optimization* | 将 **LatentSeek** 的迭代优化压缩为一次离线计算的 **方向向量**（成功‑失败隐藏状态差），在推理时只做一次线性投影，即可实现 **2‑5×** 加速。 | - 将 **测试时优化** 彻底“离线化”，兼顾 **效率** 与 **准确率**。 |
| **[42]** | *Merge‑of‑Thought Distillation* | 在 **CoT（Chain‑of‑Thought）** 任务中，交替进行 **教师‑特定微调** 与 **权重空间合并**，让学生从 **多个教师** 中综合推理能力，仅用 200 条 CoT 样本就超越 **DeepSeek‑R1**、**Qwen3‑32B** 等大模型。 | - 第一次系统化 **多教师合并** 与 **权重空间融合** 的蒸馏策略。<br>- 在跨分布与算子冲突下仍保持 **一致性推理**。 |

> **小结**：压缩与安全解码不再是“单一技巧”，而是**任务‑驱动的全局搜索**（进化、固定点迭代）和**跨模型融合**（MoT、MoEpic）相结合的趋势，且在同态加密、低算力设备（RISC‑V、Edge）上已有可落地实现。

---

### 3. 自监督、任务导向学习与决策聚焦  

| 编号 | 论文标题 | 统一概述 | 亮点 |
|------|----------|-----------|------|
| **[1]** | *Ensemble Distribution Distillation for Self‑Supervised Human Activity Recognition* | 将 **Ensemble Distribution Distillation (EDD)** 嵌入自监督学习框架，利用 **未标记数据 + 部分监督** 训练，提升 HAR 的准确率、鲁棒的 **不确定性估计** 与对 **对抗扰动** 的抵抗力，且推理时不增加计算成本。 | - 新的 **HAR 数据增强** 方案。<br>- 在多个公开数据集上证实 **不确定性** 与 **对抗鲁棒性** 同时
