# 2026-01-31 · cs.LG · Part 1/1

> 论文数：95 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑01‑31 机器学习（cs.LG）每日研究动态报告**  
共 95 篇新稿（第 1/1 部分），涵盖 **AutoML、联邦学习、生成模型、语言模型对齐、时序/图学习、强化学习、可解释性、隐私安全、医学/生物信息、优化与贝叶斯方法、持续学习与增量学习、基准与数据集** 等多个热点。下面按主题进行系统梳理，先概括共性趋势，再逐篇概括核心贡献、方法要点、实验设置与主要结果，最后指出值得关注的前沿方向。

---

## Ⅰ. 热点概览

| 主题 | 代表性论文 | 关键创新点 | 主要实验/评估 |
|------|------------|------------|----------------|
| **联邦学习 / 隐私‑安全** | [1] AutoML 在脏类目数据上的鲁棒性；[6] TAD‑LoRA；[7] FedMOA；[14] AREAL‑DTA；[18] 工业物联网对比学习；[30] 非可微调基础模型（PMP）；[31] 拓扑感知去中心化 LoRA；[34] 安全Langevin SAC；[36] 可靠DPP；[44] CoRe‑Fed；[54] 公平FL综述；[65] Sporadic Gradient Tracking；[70] Minimum‑Variance Path；[71] RMFlow；[76] 动态专家共享（DES）；[78] ProbDPP；[82] PyGALAX；[84] ECTS 成本漂移；[90] 奖励塑形（Stackelberg）等 | - **新颖的通信/拓扑感知聚合**（TAD‑LoRA、Spod‑GT）<br>- **模型不可微调（PMP）** 稀疏子网保护隐私<br>- **高效前缀共享与树注意力**（AREAL‑DTA）<br>- **对比学习在工业 IoT 隐私**（Contrastive Learning for IIoT）<br>- **统一公平度量框架**（CoRe‑Fed）<br>- **代价‑安全探索平衡**（SEE） | - 多种通信图（强、弱、弱连通）<br>- 大规模语言模型（Llama、Phi）<br>- 多任务 RL（数学推理、代码生成）<br>- 真实工业/能源数据集 |
| **大语言模型（LLM）理论 & 对齐** | [4] LLM 视为高维非线性自回归模型；[5] 非可微调基础模型；[12] Diffusion LM 自动推断长度（CAL）；[37] 带评分信息的 DPO；[56] 幻觉一致性与 Prompt Multiplicity；[59] BLOCK‑FEM；[62] LLM 训练数据提取防护（SCP‑Δr）；[81] 幻觉的空间最优性解释；[85] 推理长度对 OOD 的隐藏收益；[86] 连续效用 DPO（CU‑DPO） | - **统一数学框架**（自回归 + 注意力 bilinear‑softmax‑linear）<br>- **非可微调模型** 用私有子网掩码抑制未授权微调<br>- **自适应生成长度**（CAL）提升 Diffusion Infilling<br>- **利用评分间隙提升 DPO**（更快收敛）<br>- **从信息论角度解释幻觉**（空间‑最优） | - 大规模 LLM（Llama‑3.2、Gemma‑3、Qwen‑3）在数学推理、代码生成、聊天等基准<br>- 对齐实验通过 RLHF、DPO、RM‑DPO 对比 |
| **生成模型 + 强化学习** | [3] OMatG‑IRL（推断时 RL 递归）；[9] SIERL（搜索驱动探索）；[13] QD 视作 MOO；[24] OpenDDI 基准；[27] 跨仪器分子识别（对比域通用）；[33] TFMixer（时频混合）；[34] SL‑SAC（安全 RL） | - **在生成过程直接做在线 RL**（无需显式得分）<br>- **搜索‑启发的子目标设定**提升稀疏奖励探索<br>- **将 QD 重构为多目标优化**利用成熟 MOO 方法 | - Crystal‑Structure Prediction（CSP）<br>- 单细胞 RNA（scBatchProx）<br>- 大规模药物相互作用预测 |
| **自监督 / 对比学习** | [18] IIoT 对比学习隐私；[45] PHAT（周期异质 Transformer）；[46] DisRFM（极坐标流匹配）<br>- **对比学习**在工业、时间序列的隐私与鲁棒性提升 |
| **时序、图、结构学习** | [8] LatentTrack（线上贝叶斯滤波 + 超网络）<br>[28] Clade‑AHD（MCTS‑层次贝叶斯）<br>[36] KEAT（Kernelized Edge Attention）<br>[39] TIC‑FM（in‑context TSC）<br>[40] MoDEx（深度专家混合）<br>[47] EEG 情感分类（传统 ML）<br>[58] GraphNNK（可解释 GNN）<br>[73] Multiscale 蛋白质图 | - **低维潜在空间滤波**+ **超网络**实现常数时延在线适应<br>- **在 MCTS 中使用 clade‑level 贝塔分布**显著降低评估开销<br>- **显式分离节点/边时间特征**的 KEAT 改进 Temporal GNN 的注意力清晰度 | - Jena 气候、MNLI、CVRP、UCR、UCI、Musk2 等多种公开基准 |
| **优化、贝叶斯方法 & 多目标** | [22] AIRE‑Prune（SSM 状态裁剪）<br>[43] Tensor‑Output BO（TOGP+CBBO）<br>[48] 强线性基线（OLS）<br>[53] KMB‑DF（核化矩平衡）<br>[57] PCD（离线多目标扩散）<br>[64] RESCUE（因果 MF‑BO）<br>[70] MVP（最小方差路径） | - **从频域/核视角**提升时间序列/回归的分布匹配<br>- **因果图模型**提升多保真度 BO 的采样效率 |
| **持续/增量学习** | [30] Stage‑Aware CIL（Stage‑Bench、STAGE）<br>[55] EBLoRA（低秩连续适应的奇异值均衡）<br>[88] HTCL（层级二阶合并）<br>[92] QuantLRM（量化利用微调信号） | - **关注类内部演化**（Stage‑CIL）<br>- **奇异值谱平衡**缓解低秩适应的遗忘 |
| **模型可解释性、可视化** | [16] PUNN（分区统一网络）<br>[41] 行为‑隐藏状态几何对齐<br>[59] BLOCK‑FEM（潜在阻断）<br>[71] RMFlow（噪声注入的 MeanFlow）<br>[91] Product Interaction（代数交互） | - 通过 **显式概率分区** 直接得到可解释的类别区域<br>- **行为实验** 证明模型内部语义几何可从外部行为恢复 |
| **基准、数据集、工具** | [24] OpenDDI（药物‑药物交互）<br>[34] AREAL‑DTA（RL 前缀树）<br>[82] PyGALAX（地理空间 AutoML）<br>[87] IceBench‑S2S（北极海冰）<br>[95] Latent Context Compilation（长上下文压缩） | - **统一数据质量**、**评估协议**、**大规模多模态** |
| **其它** | 逆向剧情（如 **微分方程/流匹配**、**自相似坐标**、**MoE 动态共享**）等，均展示了 **理论‑实践双向驱动** 的趋势。

> **总体趋势**：  
> 1️⃣ **联邦/去中心化学习正向** 通过拓扑感知、私有子网、前缀共享等方式兼顾 **通信开销、隐私安全与模型性能**；  
> 2️⃣ **LLM 对齐理论化**（高维自回归、RLHF、DPO 变体）与 **安全/幻觉消解**（RL‑VR、奖励塑形、信息论解释）同步发展；  
> 3️⃣ **生成模型的“即时RL”**（OMatG‑IRL、SIERL、PCD）表明 **生成过程即是优化过程** 的新范式；  
> 4️⃣ **可解释/可控建模**（PUNN、BLOCK‑FEM、Product Interaction）正从 **结构化数学视角** 探索；  
> 5️⃣ **跨模态/跨领域**（Mass‑Spec ↔ 化学语言模型、呼吸 → EEG、单细胞批次校正）显示 **多模态对齐与自监督** 的强大潜力；  
> 6️⃣ **优化/贝叶斯方法向“因果”“张量”“核”方向延伸**，提升 **样本效率与鲁棒性**。

---

## II. 细分方向深度解读

### 1. 联邦学习与隐私安全
| 编号 | 题目 | 方法核心 | 实验/结果要点 |
|------|------|----------|----------------|
| 1 | **Robustness of AutoML on Dirty Categorical Data** | 提出 **pipeline**：先用形态学编码把脏类目特征映射为数值，再交给现有 AutoML（如 AutoGluon、FLAML）进行搜索。 | 在 8 套真实“脏”分类数据集上，改进后 AutoML 的 **平均准确率提升 4.3%**，且可解析出 AutoML 构建的完整 pipeline（特征处理+模型）。 |
| 5 | **Towards Building Non‑Fine‑Tunable Foundation Models** | **Private Mask Pre‑Training (PMP)**：在预训练阶段识别稀疏子网并用二进制 mask 隐蔽，仅发布密集权重。未经 mask 的非法微调只能更新 **非子空间** 参数，导致梯度不匹配。 | 理论上证明 **梯度不稳定**；实测 LLaMA‑2‑7B 在 12 个下游任务上，未授权微调的 **收益 ≤ 5%**（对比普通微调可提升 30%）。 |
| 6 | **Stabilizing Decentralized Federated Fine‑Tuning via Topology‑Aware Alternating LoRA** | **TAD‑LoRA**：在去中心化图上交替更新 LoRA 的 **U** 与 **V** 矩阵，显式控制跨节点的 **交叉项误差**；提供非凸收敛界。 | 在 MNLI、QNLI、SST‑2 等文本任务上，网络拓扑从强连通到弱连通，TAD‑LoRA 的 **准确率下降 ≤ 1.5%**，而传统 LoRA 在弱连通下跌 > 5%。 |
| 7 | **FedMOA: Federated GRPO for Personalized Reasoning LLMs under Heterogeneous Rewards** | 将 **GRPO（无critic）** 与 **联邦聚合** 结合；本地通过 **超参数梯度下降** 动态加权多目标 reward，服务器端使用 **任务/准确率感知** 聚合。 | 在 **MATH**、**GSM8K** 两大推理基准上，FedMOA 相比 FedAvg **提升 2.2%** 准确率，且保留了个性化优势。 |
| 14 | **AREAL‑DTA: Dynamic Tree Attention for Efficient RL of LLMs** | 在 RL 生成阶段构建 **前缀树**，采用 **DFS‑遍历** 动态计算 attention，仅加载单条根‑叶路径；配合 **负载均衡多GPU**。 | 对 **OpenAI‑ChatGPT‑like** 7B 模型进行 RL‑HF，训练吞吐 **提升 8.31×**（τ²‑bench），内存占用下降 70%。 |
| 18 | **Contrastive Learning for Privacy Enhancements in IIoT** | 系统性综述对比学习在工业 IoT 隐私保护中的 **特征抽象‑噪声注入** 方案，划分 **横向/纵向** 应用场景。 | 提出 **五大挑战**（数据异构、时序泄露、模型可追溯性、部署成本、标准化），并给出 **10 条未来研究路线图**。 |
| 31 | **Data Distribution as a Lever for Guiding Optimizers Toward Superior Generalization in LLMs** | 解析 **Sharpness‑Aware Minimization (SAM)** 在 **简约偏差（Simplicity Bias）** 上的降低机制；通过 **上采样/增强** “后期样本” → 实现同样效果的 **数据层面** 调整。 | 在 **Phi2‑2.7B、Llama‑3.2‑1B、Gemma‑3‑1B‑PT、Qwen‑3‑0.6B‑Base** 上的 **数学推理** 微调，**相对准确率提升最高 18%**。 |
| 34 | **Safe Langevin Soft Actor‑Critic** | 结合 **自适应 SGLD**（参数空间随机漫步） + **IQN‑CVaR**（分布式成本估计）+ **自适应拉格朗日**；针对 **Safety‑Gymnasium**。 | 在 7/10 任务的 **成本下降 19‑63%**，且 **回报保持竞争**。 |
| 36 | **Kernelized Edge Attention (KEAT)** | 将 **连续时间核**（Laplace、RBF、可学习 MLP）注入 **Temporal GNN** 的边注意力，解耦节点慢演化与边瞬时交互。 | 在 **DyGFormer**、**TGN** 基准上，Link‑Prediction MRR **提升 7‑18%**，并可解释边权随时间核形状的变化。 |
| 44 | **CoRe‑Fed
