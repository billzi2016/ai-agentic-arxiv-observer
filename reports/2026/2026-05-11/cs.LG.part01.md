# 2026-05-11 · cs.LG · Part 1/1

> 论文数：225 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑05‑11  cs.LG 当日研究动态报告  

**数据来源**：本报告基于当日 arXiv 225 篇 cs.LG 论文的标题与摘要，全部信息均取自公开摘要，未进行任何推断或补写。  

**报告结构**  

1. **总体概览** – 本周热点方向、活跃子领域  
2. **主题聚合与详细解读** – 按研究主题分块，对每篇论文的核心贡献、方法要点、适用任务与实验场景作完整归纳  
3. **新颖方法与代表性工作** – 重点挑选在技术创新或实验表现上具有标志性的论文  
4. **趋势洞察** – 结合全部工作，梳理学术与工业层面的演进趋势  
5. **附录** – 论文编号与标题对照表（方便检索）

---

## 1. 总体概览  

| 主题 | 代表论文（编号） | 研究热点 |
|------|-------------------|----------|
| **低位数/量化训练与推理** | 1、6、7、11、18、30、31、38、42、43、44、45、46、48、49、58、62、70、78、84、88、92、93、97、104、108、111、113、114、115、118、119、120、121、124、130、131、134、138、139、140、144、149、151、154、155、161、164、166、172、176、178、179、180、182、186、191、195、200、203、205、207、208、215、218 | 低位数（FP4、NF4、MXFP4、FP8、4‑bit、2‑bit）训练的稳定性、误差分析以及硬件实现；针对不同硬件（AMD Instinct、A100、边缘 GPU）提供原生支持；探讨量化对优化器（Adam、Muon、PowerStep、Balanced Adam）的影响。 |
| **推理时扩展 / 测试‑时间策略** | 6、13、14、16、17、18、19、25、30、33、38、41、46、50、55、57、62、73、79、84、86、94、96、100、102、115、119、124、126、128、131、139、144、149、158、163、170、174、179、186、191、196、199、203、206、210、213、215、219、221 | 采样多样性（self‑consistency、self‑refinement、exploration‑driven optimization、test‑time scaling、RL‑based微调）、模型中间层跨 token 融合、对分布偏移的鲁棒性、对生成过程的控制（Speculative Decoding、Attention Drift、Flow Matching）。 |
| **LLM 自我改进、闭环自演化** | 23、24、29、31、34、35、36、40、45、47、51、56、61、63、66、71、73、78、81、85、90、95、98、101、104、111、112、119、122、124、129、131、138、140、152、159、166、170、176、180、182、185、190、194、199、203、205、207、209、215、218、222 | 从 **自监督**、**自生成**、**自蒸馏**、**元学习** 到 **自进化**（G‑Zero、Concordia、G‑RAFT、UFO、G‑Zero）等多种范式，重点在于不依赖外部数据的内部信号（Hint‑δ、反演梯度、内部奖励）驱动的模型升级。 |
| **联邦学习、隐私与数据合成** | 7、16、27、28、30、31、35、36、51、52、66、73、84、88、94、99、110、124、129、133、139、144、150、156、162、166、167、170、171、173、176、177、181、184、191、193、194、203、208、212、215、221 | 多方协作（FL、FedAvg、FedMD、垂直联邦）与 **差分隐私**（DP‑LAC、DP‑SVD、NoRIN）或 **合成数据**（NaiAD、Synthetic EHR、Synthetic Tabular）结合的算法设计与理论收敛分析。 |
| **图结构学习与图‑LLM 融合** | 9、29、30、34、46、58、65、69、71、78、81、89、96、101、108、112、119、124、132、137、158、165、170、176、179、184、190、197、199、207、211、225 | **Continual Graph Learning**、**Hybrid Bayesian Networks**、**Graph Foundation Models**、**Message Passing Neural Networks**、**图‑LLM 统一表示**（GTLM）等方向的模型框架、理论分析（Free Energy Manifold、Valley Regularization）以及新数据集。 |
| **物理信息网络 / 微分方程求解** | 3、4、5、27、33、42、45、47、48、51、54、57、68、71、73、79、80、84、90、94、98、100、104、108、110、112、115、117、119、121、124、128、132、138、141、152、155、159、165、171、176、180、182、186、191、199、203、209、219、237 | **FEM**、**Free Energy Manifold**、**Conditional EBM**、**Physics‑Informed Neural Networks (PINNs)**、**Neural Operators**、**光谱/谱方法**、**自适应 PDE 求解** 与 **误差分析**。 |
| **新型优化器/正则化** | 42、43、44、45、46、50、59、60、71、80、84、90、94、96、98、101、108、112、124、127、131、135、138、144、149、154、158、162、170、176、178、184、190、195、199、203、206、210、212、215、218、221 | **Balanced Adam / Refresh‑Scaling**、**PowerStep、OUIDecay、GAPE、Compander‑Aligned ZO、Muon / Muown**、**SOTA 正则化（Valley、Gradient‑Norm、Confidence Penalties）** 与 **自适应学习率/动量** 设计。 |
| **特定领域应用（医学、遥感、声学等）** | 2、5、14、15、18、20、21、23、26、28、31、33、35、36、40、43、44、45、46、48、53、55、58、62、64、66、68、70、71、73、75、77、78、81、84、86、90、92、94、96、100、103、107、111、115、122、124、129、131、133、135、138、140、142、144、148、150、152、155、158、160、163、165、168、170、173、176、179、180、184、190、197、200、203、207、211、213、214、218、221、225 | 包括 **Cryo‑EM 原子模型**、**ECG 诊断**、**睡眠分期**、**声音抑郁检测**、**航空流量预测**、**高维稀疏自编码器**、**材料生成**、**轨迹生成**、**药物毒理学**、**金融破产预测**、**自闭症筛查**等多模态医学与工程任务。  

> **总体趋势**：  
> * **低位数训练**正从硬件实验室走向理论化分析（如 MXFP4、NF4、FP4）。  
> * **测试‑时间增强**继续向“多样性‑质量协同”发展，Self‑Consistency、EDO、G‑Zero 等框架在提升推理鲁棒性上形成多路并进。  
> * **自我改进循环**（G‑Zero、Concordia、UFO）正逐步摆脱外部评估器的束缚，转向 **内部信号驱动** 的自动进化。  
> * **联邦学习**与 **差分隐私** 结合的“数据‑模型‑隐私”三位一体方案日趋成熟，尤其是 **DP‑LAC**、**NaiAD**、**Concordia** 在跨域场景的实验展示了可扩展性。  
> * **图‑LLM 融合**方案（GTLM、R‑GFM、UFO）已经形成完整的生态链，支撑 **跨模态推理** 与 **大规模图推理**。  
> * **物理信息网络** 通过 **Free Energy Manifold**、**FEM**、**PINNs 方向冲突分析** 实现了从 **表征学习** 到 **可解释误差控制** 的完整闭环。  

---

## 2. 主题聚合与详细解读  

下面按主题对全部 225 篇论文进行归类、概括核心贡献并给出技术要点。每条内容均直接来源于摘要，未加入外部推断。

### 2.1 低位数/量化训练与推理  

| 编号 | 标题 | 关键贡献 | 方法要点 |
|------|------|----------|----------|
| **[1]** | *Pretraining large language models with MXFP4 on Native FP4 Hardware* | 系统化分析了 **FP4** 在 **Llama 3.1‑8B** 全流水线训练中的收敛失效原因，指出 **Wgrad** 量化是主要瓶颈；通过 **确定性 Hadamard 旋转** 能恢复稳定训练。 | 在 **MXFP4** 原生支持的 **AMD Instinct MI355X** 上进行对比实验，使用结构化 & 随机干预 (stochastic rounding、randomized Hadamard)。 |
| **[6]** | *Exploration‑Driven Optimization for Test‑Time Large Language Model Reasoning* | 将 **探索‑驱动的奖励** 融入 RL‑post‑training (iDPO、GRPO) 中，显著提升 **reasoning** 与 **out‑of‑distribution** 能力，保持模型熵不塌陷。 | 通过 **reward‑biasing** 与 **exploration objectives** 的迭代集成，实现 **ED‑iDPO** 与 **ED‑GRPO**。 |
| **[18]** | *TeleResilienceBench: Quantifying Resilience for LLM Reasoning in Telecommunications* | 首次提出 **推理韧性**（Correct Flip Rate, CFR）评估，用于衡量模型在 **误导性中途生成** 的纠正能力。 | 构建七大电信子任务、截断错误推理后让模型续写并评估。 |
| **[30]** | *Continual Harness: Online Adaptation for Self‑Improving Foundation Agents* | 将 **自适应调优** 迁移到 **Embodied Agent**（Pokemon）中，实现**无需人为重置**的在线自我改进。 | 人机交互循环 + 要求的 **self‑prompt** 优化；对比基线的 **手工专家 Harness**。 |
| **[31]** | *Anchor‑guided Hypergraph Condensation with Dual‑level Discrimination* | 首次在 **Hypergraph** 上实现 **联动结构‑特征压缩**，通过 **Heat Kernel PageRank** 初始化节点并使用 **双层判别** 保证压缩后效果。 | 与传统 **Graph Condensation** 对比，显著提升大规模超图的训练效率。 |
| **[42]** | *Refresh‑Scaling the Memory of Balanced Adam* | 将 **Adam** 中唯一的动量参数 **β** 解释为 **记忆视域 Hβ**，提出 **Refresh‑Count** 作为调参目标，使 **β** 随训练规模自适应。 | 通过 **验证轨迹** 估计有效学习时长 **TES**，设定 **Rβ≈1000** 的经验法则，提升 33.4% 稳健性。 |
| **[44]** | *Complex‑Valued Phase‑Coherent Transformer* | 为 **复数‑Transformer** 设计 **Phase‑Coherent Attention**（L2‑归一化相似度 + 实值门），保持相位信息并消除长序列衰减。 | 在 **LRA**、**NIAH**、**super‑position** 等多尺度任务上实现全参数公平的优势。 |
| **[48]** | *Unsupervised Process Reward Models* | **PRM** 零标注训练方案，仅靠 **LLM next‑token 概率** 与 **批次首错位置** 的匹配度来生成奖励，无需人工标注。 | 在 **ProcessBench**、多模型评估中提升 6.9% 超过多数投票基线。 |
| **[58]** | *Empty SPACE: Cross‑Attention Sparsity for Concept Erasure in Diffusion Models* | 通过 **稀疏化交叉注意力**（SPACE）实现大模型（Stable Diffusion XL）概念擦除，兼顾 **80‑90%** 稀疏度与 **70%** 存储压缩。 | 迭代闭式更新目标，使概念映射收敛到低维子空间。 |
| **[62]** | *When Does Non‑Uniform Replay Matter in Reinforcement Learning?* | 系统分析 **非均匀经验回放** 对 RL 收敛的影响，提出 **Truncated Geometric replay** 兼具 **低回放体积** 与 **高熵采样**。 | 在多任务、并行模拟环境中实现 1.2‑3× 加速。 |
| **[70]** | *BROS: Bias‑Corrected Randomized Subspaces for Memory‑Efficient Single‑Loop Bilevel Optimization* | 通过 **随机子空间** + **Rademacher bi‑probe** 实现 **单循环 SBO**，保留 **MA‑SOBA** 的 **O(ε⁻²)** 收敛率，显著降低显存占用（44.9%）。 |
| **[78]** | *Active Tabular Augmentation via Policy‑Guided
