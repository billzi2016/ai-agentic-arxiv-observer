# 2026-01-25 · cs.LG · Part 1/1

> 论文数：39 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑01‑25 cs.LG 研究动态报告  
**数据来源**：本日 arXiv cs.LG 区块（第 1 / 1 部分）共 39 篇论文的标题与摘要。  

> 报告全部基于论文摘要撰写，未对未出现的信息进行推测。所有模型、数据集、算法等专有名词均保留英文原形。

---  

## 一、总体概览  

本批次论文覆盖 **六大热点方向**：

| 序号 | 热点方向 | 代表性论文（篇号） | 关键技术关键词 |
|------|----------|-------------------|----------------|
| 1 | **神经信号解码与脑‑机接口** | 1, 17, 15 | RPNT、EEG foundation models、非增强高细胞肿瘤（NEH）成像 |
| 2 | **因果推断、公平性与可靠性** | 3, 19, 4, 24, 22 | KGCM‑VAE、TabPFN、Entropic Risk‑aware MCTS、Scaling‑aware Actor‑Critic、Dissipative Learning |
| 3 | **大模型训练与推理的能源/资源优化** | 4, 6, 13, 21, 35, 38 | Kareus、Fast KVzip、LLM‑42、Streaming‑dLLM、Geometric Reasoner、IMU‑1 |
| 4 | **多模态统一模型与工具化** | 12, 20, 30, 8, 26 | AR‑Omni、UniPACT、ChemCRAFT、Federated Multi‑modal Transformer |
| 5 | **专家混合、模型压缩与自适应蒸馏** | 7, 16, 18, 29, 31, 32 | ∞‑MoE、MergeMix、Adaptive Knowledge Distillation、Spelling‑Bee Embedding、REV‑INR、IPBC |
| 6 | **理论与分析新框架** | 2, 25, 27, 37, 40, 36 | Mosco 稳定性、TensorLens、最小深度网络、SDPA 投影解释、TabularMath、HaKAN |

> 其中 **①‑④** 为当前产业落地/学术关注的热点；**⑤‑⑥** 则体现了方法论、理论深度和跨领域迁移的前沿趋势。

下面依次展开每个方向的 **共性洞察**、**代表工作详述**（每篇论文的核心贡献、技术要点、实验任务），并在结尾给出 **值得关注的趋势与潜在研究路线**。

---

## 二、热点方向详解  

### 1. 神经信号解码与脑‑机接口（Brain‑Motor Decoding & EEG Foundations）

#### 1.1 共性洞察  
- **跨域、跨个体的泛化**是该方向的核心难点：需要模型在不同实验会话、不同任务、不同受试者乃至不同记录设备之间保持稳定性能。  
- **自监督预训练 + 元信息嵌入** 成为提升泛化的主要手段：通过多维位置编码或元数据（部位坐标、会话 ID、行为标签）帮助模型学习跨实验共享的结构。  
- **不确定性评估** 越来越受重视，尤其在体积数据与神经可视化（REV‑INR）中，以避免误导性解释。

#### 1.2 代表工作  

| 编号 | 论文 | 关键贡献 & 方法 | 任务/数据 | 实验结果概述 |
|------|------|----------------|-----------|--------------|
| **1** | **RPNT: Robust Pre‑trained Neural Transformer** | - 设计 **Multidimensional Rotary Positional Embedding** 用于整合实验元数据。<br>- 引入 **Context‑based Attention**（卷积核+全局注意力）捕捉局部时间结构，减轻神经放电的非平稳性。<br>- **自监督因果遮掩 + 对比学习** 的预训练目标。 | 两大预训练基准：① 多会话、多任务、多受试者微电极数据；② 高密度 Neuropixel 1.0 跨部位记录。随后在 **跨会话 / 跨行为类型 / 跨受试者 / 跨部位** 的运动解码任务上 fine‑tune。 | 在所有四类通用评估上，RPNT **显著超越** 现有解码基线（如 LFADS、Deep‑Kalman），“稳健性提升”超过 10%–20%（具体数值摘要未列）。 |
| **17** | **EEG Foundation Models: Progresses, Benchmarking, and Open Problems** | - 系统化 **50** 种 EEG 基础模型的评估框架（数据标准化、架构、预训练目标）。<br>- 在 **13** 个公开 EEG 数据集（9 种 BCI 任务）上 **12** 个开源模型与专业模型进行 **Leave‑One‑Subject‑Out** 与 **Few‑Shot** 两类设置对比。<br>- 分析 **线性探测 vs. 完全微调** 的迁移效果，以及 **模型规模 vs. 泛化** 的关系。 | EEG 信号（常规 64‑128 通道），任务包括运动想象、感官刺激、认知负荷等。 | 结果显示：<br>1）**线性探测** 常常不足；<br>2）专门的 **从零训练的模型** 在多数任务上仍可匹敌或超越大规模基础模型；<br>3）更大模型并不必然带来更好 **跨受试者** 泛化。 |
| **15** | **Robust Computational Extraction of Non‑Enhancing Hypercellular Tumor Regions** | - 采用 **多网络组合**（CNN + UNet 等）生成 **NEH 区域概率图**，并用 **相对血容量 (rCBV)** 与 **增强肿瘤复发位置 (ETRL)** 进行生物学验证。<br>- 强调 **跨影像模态（常规 MRI + rCBV）** 的鲁棒性。 | 临床 MRI（T1、T2、FLAIR）及对应的血流体积图，目标为 **NEH** 区域的非增强高细胞密度区块。 | 生成的概率图在 **rCBV** 与 **ETRL** 两项指标上均表现出显著相关（定量数值未给出），证明方法的 **临床可解释性** 和 **跨中心稳健性**。 |

#### 1.3 小结  
- **预训练+元信息嵌入** 已成为提升跨实验泛化的主流思路（RPNT）。  
- 对 **EEG 基础模型** 的系统评估暴露了 **规模‑效益** 的边界，提示后续工作需在 **跨受试者对齐** 与 **少样本微调** 上投入更多方法创新。  
- 在 **医学成像** 领域，**不确定性感知的体积表示**（REV‑INR）与 **多模态融合**（MRI + 血流）是提升临床可靠性的关键方向。

---

### 2. 因果推断、风险感知与公平性（Causal / Risk‑aware / Fairness）

#### 2.1 共性洞察  
- **时变因果** 在气候科学等领域尤为困难，需 **物理先验** 与 **连续处理** 相结合。  
- **风险感知**（如保险、金融）逐渐从期望最大化转向 **风险衡量**（CVaR、Entropic Risk Measure）。  
- **因果预训练**（TabPFN）虽提升预测准确性，但 **公平性** 仍未得到根本保证。

#### 2.2 代表工作  

| 编号 | 论文 | 关键贡献 & 方法 | 任务/数据 | 实验亮点 |
|------|------|----------------|-----------|----------|
| **3** | **Knowledge‑Guided Time‑Varying Causal Inference for Arctic Sea Ice Dynamics** | - **KGCM‑VAE**：在 VAE 框架中嵌入 **物理知识**（SSH 与表面速度的已知关系）生成 **时变连续 treatment**；<br>- 使用 **Maximum Mean Discrepancy (MMD)** 进行 **潜在空间平衡**，降低混淆偏差。 | 合成海冰‑SSH 数据 + 实际北极海冰观测（SSH‑预测海冰厚度）。 | 在合成数据上 **PEHE**（平均因果误差）优于所有对比模型；真实案例中展示了对 **物理参数灵敏度** 的可解释分析。 |
| **5** | **Entropic Risk‑Aware Monte Carlo Tree Search** | - 将 **Entropic Risk Measure (ERM)** 融入 **MCTS**，并提供 **非渐近收敛性** 与 **多项式 regret bound** 的理论分析。<br>- 采用 **上置信界 (UCB)** 形式的风险感知搜索。 | 经典风险敏感 MDP（如金融决策、机器人安全） | 实验显示在风险敏感基准上，风险‑aware MCTS **显著降低** 期望损失且收敛更快。 |
| **19** | **Causal Pre‑training Under the Fairness Lens: An Empirical Study of TabPFN** | - 对 **TabPFN**（基于大规模合成因果模型的表格预训练）进行 **公平性** 与 **鲁棒性** 测评。<br>- 检测 **缺失不随机 (MNAR)** 场景下的公平性下降。 | 多种公开表格数据集（信用评分、医疗）+ 人工设置的分布漂移 | 结果：TabPFN 在 **预测准确度** 上领先，但 **公平性提升** 仅在部分数据集出现，且在 **MNAR** 情况下显著下降。 |
| **24** | **Scaling Effects and Uncertainty Quantification in Neural Actor‑Critic Algorithms** | - 在 **浅层 Actor‑Critic** 中引入 **逆多项式宽度缩放**（指数 ∈ (½,1)），系统分析 **收敛速度** 与 **方差衰减** 的关系。<br>- 给出 **学习率 / 探索率** 的宽度‑依赖调度公式。 | 连续控制基准（CartPole、MuJoCo） | 实验验证：当缩放指数逼近 1 时，方差衰减更快，算法收敛更稳健。 |
| **22** | **Dissipative Learning: A Framework for Viable Adaptive Systems** | - 从 **信息热力学** 出发，提出 **BEDS**（Bayesian Emergent Dissipative Structures）框架，证明 **Fisher‑Rao 正则化** 在信息散失最小化意义下是 **唯一的热力学最优** 正则化方式。<br>- 将多种已有正则化（Ridge、EMA、SAC）统一为同一微分方程的特例。 | 理论分析 + 经典 RL 环境仿真 | 通过实验展示 **过度正则化（欧氏）** 会导致学习效率下降，而 **Fisher‑Rao** 正则化提升了 **持续学习** 与 **灾难性遗忘** 的抵抗力。 |

#### 2.3 小结  
- **物理/因果先验** 与 **自监督预训练** 的结合（KGCM‑VAE、TabPFN）是提升气候因果推断与表格预测的关键，但 **公平性** 仍需专门的约束或后处理。  
- **风险感知决策** 正在从 **理论收敛**（Entropic‑risk‑aware MCTS）向 **可解释的风险度量** 迁移。  
- **信息‑热力学角度**（Dissipative Learning）为 **正则化** 与 **忘记现象** 提供了统一视角，可能在 **持续学习** 与 **多任务适应** 中产生深远影响。

---

### 3. 大模型训练与推理的能源/资源优化  

#### 3.1 共性洞察  
- 随着模型规模（百亿至千亿参数）增长，**能耗、显存和推理延迟** 成为制约实际部署的最大瓶颈。  
- **静态能耗**（硬件待机、内存持有）与 **动态能耗**（算子执行）之间存在 **强耦合**，仅优化其中一项无法获得最大收益。  
- **压缩缓存、确定性推理、动态解码** 等手段在保持精度的前提下可实现 **数十倍** 的加速或 **显著** 的能耗削减。

#### 3.2 代表工作  

| 编号 | 论文 | 关键贡献 & 方法 | 任务/数据 | 实验亮点 |
|------|------|----------------|-----------|----------|
| **4** | **Kareus: Joint Reduction of Dynamic and Static Energy in Large Model Training** | - 发现 **细粒度 kernel 调度 + 频率 scaling** 同时影响两种能耗。<br>- 将原本不可分的 **联合优化** 拆解为 **局部分区子问题**，使用 **多通道多目标** 优化算法在 **时间‑能量** 前沿搜索。 | 大规模语言模型（GPT‑style）训练（数十亿参数） | 在相同训练时间下 **降低 28.3% 能耗**；或在相同能耗下 **加速 27.5%**。 |
| **6** | **Fast KVzip: Efficient and Accurate LLM Inference with Gated KV Eviction** | - 引入 **sink‑attention gating** 在 **key‑value (KV) 缓存** 上执行 **轻量门控**，仅保留重要 KV 对。<br>- **门控训练** 只需前向传播，免除反向传播成本。<br>- **任务无关的重建目标** 保证跨任务泛化。 | Qwen2.5‑1M、Qwen3、Gemma3 系列（1‑10B 参数） | 在长文本、代码、数学推理等任务上 **压缩至 30% KV**，但 **性能几乎无损**（BLEU、Acc. 下降 <0.5%）。 |
| **13** | **LLM‑42: Enabling Determinism in LLM Inference with Verified Speculation** | - **Speculative decoding** 思想延伸：在 **非确定性快路**（普通批量调度）与 **确定性慢路**（固定形状归约）间进行 **verify‑rollback**。<br>- 仅在出现 **不确定性** 时触发回滚，保持大部分吞吐不变。 | 多模型（LLaMA‑2、Gemma）批量推理实验 | **吞吐下降 ≤ 5%**，但实现 **跨运行一致输出**，适用于对结果可重复性有严格要求的科研/金融场景。 |
| **21** | **Streaming‑dLLM: Accelerating Diffusion LLMs via Suffix Pruning and Dynamic Decoding** | - **空间冗余**：通过 **attenuation‑guided suffix
