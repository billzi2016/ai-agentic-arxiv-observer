# 2024-08-19 · cs.LG · Part 1/1

> 论文数：69 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑08‑19 cs.LG 每日研究动态报告**  

**一、当日热点概览**  

| 主题 | 关键趋势 | 代表性工作（篇号） |
|------|----------|-------------------|
| **大模型压缩与高效推理** | 结构化分解、稀疏化、专家模型、零样本模型融合；压缩不依赖梯度微调，显著降低计算/存储成本。 | 1（MoDeGPT），52（AdapMoE），48（SMILE），31（Implicit Sparsification），30（AdaResNet） |
| **联邦学习与层级/顺序架构** | 将层级联邦（HFL）与顺序联邦（SFL）结合，进一步削减通信；无约束优化的Frank‑Wolfe 方法；大规模 ASR 模型首次在真实 FL 环境下训练。 | 10（Fed‑CHS），44（FedFW），65（FL for large ASR） |
| **对抗鲁棒与安全** | 用 𝜙‑散度正则化替代 ∞‑Wasserstein；参数效率的关键层微调；探索‑利用平衡的熵驱动自适应框架；OOD 检测在受限访问情形下的增益。 | 4（𝜙‑divergence regularization），50（CLAT），33（AdaZero），45（MixDiff） |
| **对比学习与表征学习新进展** | 从信息论视角解释对比学习的噪声；加入结构对比与模块化聚类提升图聚类；显式削除冗余信息（SuperInfo）。 | 13（SECL），29（PiNDA），57（SuperInfo），28（Temporal Message Passing） |
| **图神经网络与图学习** | 社区映射式快速图删记、结构增强聚类、图逆问题结合先验、无监督增量学习、图逆问题的正则化框架。 | 6（CGE），13（SECL），63（Learning Regularization for Graph Inverse Problems），39（UCIL），24（GINO‑Q） |
| **时序预测与大气/金融/医学** | 轻量化位置嵌入取代 Transformer 注意力、模块化卷积捕获序列‑时间信息、LSTM 变体提升长期记忆。 | 5（STELLA），8（sTransformer），37（P‑sLSTM），58（EEG‑LSTM），67（LightCNN） |
| **物理驱动机器学习 & 科学计算** | 基于拉普拉斯/傅里叶嵌入的液体神经网络、SympNets 兼容哈密顿系统、深度宏观金融求解器、软约束 PINN 与 ODE/ PDE 应用。 | 17（LFLDNets），18（SympNets），61（Deep‑MacroFin），68（Soft‑constrained PINN），38（PinnDE） |
| **少样本 / 开放世界学习** | 元学习在基因表达小样本癌症检测、开放世界 Few‑Shot 系统综述、基于演示选择提升 LLM 在表格任务中的公平性。 | 2（Meta‑Learning on Gene Expr），7（Open‑World FSL Review），9（Strategic Demo Selection） |
| **模型融合、蒸馏与跨模态** | 零样本稀疏低秩专家混合、Transformer→SSM 蒸馏、文本‑图统一扩散模型、LLM+小模型混合的分子表示学习。 | 48（SMILE），49（MOHAWK），26（UTGDiff），46（MolGraph‑LarDo） |
| **生成模型在化学 / 音频** | 无监督可组合表征学习实现高质量盲源分离，指令驱动图生成提升逆合成质量。 | 14（Unsupervised Composable Audio），53（BatGPT‑Chem） |
| **解释性、公平性与可持续 AI** | 本地解释区域自适应（MASALA），公平‑质量聚类权衡全 Pareto 前沿，提示式对抗训练提升模型鲁棒且节能，哲学层面的“少权重多洞见”。 | 43（MASALA），36（Fairness‑Quality Trade‑off），56（Chatbots and Zero Sales Resistance），31（Implicit Sparsification） |
| **新兴大模型方向** | 大规模 SNN 与 Spiking Transformer 调研、Kolmogorov‑Arnold 网络在科学发现中的应用、对齐多模态的对抗提示。 | 69（SNN Survey），51（KAN 2.0），15（Adversarial Prompting） |

---

**二、代表性工作详细拆解**  

> 为保持信息完整，以下在每个子主题下逐篇列出核心贡献、方法亮点、实验场景与评估结果。  

---

### 1. 大模型压缩与高效推理  

| 篇号 | 题目 | 核心贡献 |
|------|------|----------|
| **1** | **MoDeGPT: Modular Decomposition for Large Language Model Compression** | - 提出 **MoDe**（Modular Decomposition）框架：把 Transformer Block 划分为若干 **matrix‑pair modules**，在 **模块级** 通过 Nyström、CR、SVD 三种低秩分解重构输出。<br>- **无需梯度微调**，仅基于结构分解即可完成压缩，计算成本下降 **98 %**（13B模型）；压缩后 **零样本性能 90‑95 %**，压缩率 25‑30 %。<br>- 单 GPU 数小时完成压缩；推理吞吐量提升 **最高 46 %**。 |
| **52** | **AdapMoE: Adaptive Sensitivity‑based Expert Gating and Management for Efficient MoE Inference** | - 针对 **Mixture‑of‑Experts** 在边缘设备的 **加载开销**，提出 **敏感度驱动的动态专家门控**。<br>- 通过 **预取+缓存** 与 **层/Token 异构性分析**，实现 **激活专家数降低 25 %**，整体推理 **1.35×** 加速，精度不降。 |
| **48** | **SMILE: Zero‑Shot Sparse Mixture of Low‑Rank Experts Construction From Pre‑Trained Foundation Models** | - 视 **微调的线性层** 为 **子空间** 变化，定义 **参数干扰优化问题**，随后在 **高维扩展空间** 用 **稀疏低秩专家** 直接构造 **MoE**，无需额外数据或再训练。<br>- 在 **CLIP、Flan‑T5、Mistral‑7B** 上验证，兼容 **Full‑Finetuning 与 LoRA**，显著提升模型容量与可解释性。 |
| **31** | **Mask in the Mirror: Implicit Sparsification** | - 通过 **镜像流 (mirror flow)** 分析 **Mask‑Weight 联合学习** 的隐式正则化过程：早期近似 **L₂**，后期转向 **L₁**。<br>- 提出 **PILoT** 动态调控隐式偏置，配合 **时间依赖 Bregman 潜能**，在 **欠定线性回归** 上提供收敛及最优性证明，实验上稳超基线。 |
| **30** | **AdaResNet: Enhancing Residual Networks with Dynamic Weight Adjustment for Improved Feature Integration** | - 为 ResNet 引入 **可学习的加权系数** 𝛼，使 **skip‑connection** 与 **变换路径** 的贡献比 **动态适配** 而非固定相等。<br>- 训练期间 𝛼 通过反向传播自动调节，实验证明 **准确率提升最高 50 %**（相对传统 ResNet）。 |
| **52**、**48** 共同展示了 **专家模型（MoE）** 在 **推理效率** 与 **参数利用率** 方面的最新突破，而 **MoDeGPT** 则侧重 **结构化低秩分解**，三者互补构成当日大模型压缩的技术全景。 |

---

### 2. 联邦学习、层级与顺序架构  

| 篇号 | 题目 | 关键点 |
|------|------|--------|
| **10** | **Sequential Federated Learning in Hierarchical Architecture on Non‑IID Datasets** | - 首次将 **Sequential FL (SFL)** 与 **Hierarchical FL (HFL)** 融合，提出 **Fed‑CHS**：去中心化的 **全局模型在相邻 Edge Server 之间传递**，省去 Parameter Server。<br>- 在 **强凸** 与 **非凸** 损失下给出 **收敛上界**，实验显示 **通信开销降低显著** 且 **测试精度与基线持平或更优**。 |
| **44** | **Federated Frank‑Wolfe Algorithm** | - 将 **Frank‑Wolfe (FW)** 投入 **联邦约束优化**，实现 **稀疏/投影免费** 的更新。<br>- 在 **光滑凸** 情形达到 **O(ε⁻²)** 迭代复杂度；在 **光滑非凸** 为 **O(ε⁻³)**。实验覆蓋 **稀疏分类、矩阵因式分解** 等任务。 |
| **65** | **Federated Learning of Large ASR Models in the Real World** | - 首次在真实产业环境训练 **130 M 参数 Conformer** ASR 模型，克服 **内存/算力瓶颈**。<br>- 除了标准 FL 通讯压缩，还引入 **数据/标签质量提升** 的 **客户端自适应清洗**，显著提升 **词错误率 (WER)**。 |

> **趋势**：从 **中心化** 向 **层级+顺序** 架构演进，强调 **通信效率** 与 **异构数据**（非 i.i.d.）的 **收敛理论** 支撑，配合 **稀疏/投影‑free** 迭代（FW）实现 **资源受限设备** 的大模型训练。

---

### 3. 对抗鲁棒与安全  

| 篇号 | 题目 | 亮点 |
|------|------|------|
| **4** | **Regularization for Adversarial Robust Learning** | - 将 **𝜙‑divergence** 引入 **分布式鲁棒风险**，化解 **∞‑Wasserstein** 的计算难题。<br>- 采用 **带偏差的随机梯度** 近似，达 **近似最优样本复杂度**。实验覆盖 **监督学习、强化学习、上下文学习**，在多种对抗攻击下取得 **SOTA**。 |
| **50** | **Criticality Leveraged Adversarial Training (CLAT)** | - 只微调 **关键层**（对抗关键层），其余层冻结，实现 **参数效率 95 %** 的压缩。<br>- 通过 **动态层重要性评估**，在相同迭代数下 **对抗鲁棒提升 ≥2 %**，且 **干净精度提升**。 |
| **33** | **The Exploration‑Exploitation Dilemma Revisited: An Entropy Perspective** | - 基于 **熵** 的 **AdaZero** 自适应框架，自动平衡 **探索‑利用**；在 **Atari、MuJoCo, Montezuma** 等高难度基准上 **一次性超参** 即可获得 **15 倍回报提升**。 |
| **45** | **Perturb‑and‑Compare Approach for Detecting Out‑of‑Distribution Samples in Constrained Access Environments** | - **MixDiff** 通过对 **同分布（ID）样本** 与 **待测样本** 同时加噪声，比较 **输出差异** 来判别 OOD，**模型不可访问** 时仍可工作。<br>- 理论上证明对 **过度自信输出** 的检测有效，实验覆盖 **视觉、文本** 多数据集。 |

> **整体趋势**：对抗训练正从 **全模型** 向 **层级/子空间** 迁移，结合 **信息论/熵** 视角实现 **自适应** 与 **低成本** 的鲁棒提升，同时 **OOD 检测** 与 **分布鲁棒** 的关注度同步上升。

---

### 4. 对比学习与表征学习新进展  

| 篇号 | 题目 | 创新点 |
|------|------|--------|
| **13** | **Structure‑enhanced Contrastive Learning for Graph Clustering** (SECL) | - **跨视图对比** + **结构对比** 双模块；使用 **模块度最大化** 捕获 **高阶社区结构**，无需精细数据增强。<br>- 在 **6 大数据集** 上显著超越 SOTA 图聚类。 |
| **29** | **Data Augmentation of Contrastive Learning is Estimating Positive‑incentive Noise** (PiNDA) | - 将 **对比损失** 转化为 **高斯噪声模型**，定义 **任务熵** 与 **π‑Noise**；证明标准 data augmentation ≈ **π‑Noise 点估计**。<br>- 设计 **π‑Noise 生成器** 学习更有效增强，兼容任意对比模型，实验展示 **显著提升**。 |
| **57** | **Leveraging Superfluous Information in Contrastive Representation Learning** (SuperInfo) | - 发现 **冗余信息** 存在于常规对比学习表征中，提出 **SuperInfo** 损失：**预测信息 + 超额信息**
