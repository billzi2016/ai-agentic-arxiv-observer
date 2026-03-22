# 2026-03-18 · cs.LG · Part 1/1

> 论文数：91 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2026‑03‑18 cs.LG 当日研究动态报告  

**总览**  
本日 arXiv cs.LG 分类共 91 篇论文，涵盖 **跨模态表征、模型压缩、生成式扩散与流、因果推断、强化学习、时序预测、隐私联邦学习、可解释性、科学机器学习以及多轮 LLM 对齐** 等多个热点。下面按主题划分，先概括每一方向的共性和最新趋势，再逐篇点出核心贡献、方法要点、实验规模与评估指标。报告力求完整保留所有专有名词（模型、数据集、算法），不对摘要之外的内容进行推断。

---

### 1️⃣ 关键热点一览
| 热点 | 代表性论文 (编号) | 主要驱动因素 |
|------|-------------------|----------------|
| **跨模态/医学 VLM** | ①、③ | 探索 “modality gap” 与跨域对齐；在 ECG、医学图像等专业数据上压缩跨模态分离。 |
| **蛋白质工程 + 量子/组合优化** | ② | 将预训练蛋白语言模型映射到二进制潜空间，构建 QUBO 供量子退火使用。 |
| **标签噪声鲁棒学习** | ④ | 基于变分推断的噪声校正 (VRI) 与元学习框架。 |
| **序数分类与软件生态** | ⑤ | 统一的 Classifier‑Pooling + 开源 Python 包。 |
| **流网络 (Flow Nets) 在机器人/决策中的新训练范式** | ⑥、⑦、⑧、⑩、⑬、⑭、⑮、⑩、⑦ | 采用 **CFlowNets、Flow Matching、Soft‑Rank Diffusion** 等连续/离散流模型，实现高效探索、稳健逆向、物理驱动生成。 |
| **模型压缩、混合精度、权重聚类** | ⑧、⑨、⑫、⑭、⑤5、④5、⑥2 | NSDS、CARE、RAMP、MUD、Only‑relative‑ranks 等多路压缩技巧，兼顾性能、硬件兼容与解释性。 |
| **因果表示学习 & 反事实** | ⑬、⑭、⑮、⑲、⑭0、⑱、⑲、⑱1 | 从 **Sheaf‑theoretic** 视角到 **Causal Uncertainty Principle**，提供拓扑/测度层面的反事实不可达性分析。 |
| **强化学习效率 & 安全** | ⑩、⑬、⑭、⑮、⑱1、⑲0、⑲1、⑲4、⑲5、⑲8、⑲9、⑲0、⑲1 | RLHF 的 **Efficient Exploration at Scale**, **GuidedSAC**, **WINFlowNets**, **FMER**, **Vector‑field Reward Shaping** 等新颖探索/信任机制。 |
| **时序预测、非平稳归一化** | ⑰、⑱、⑲、⑲3、⑲7 | **TimeAPN**, **Baguan‑TS**, **Adaptive Amplitude‑Phase Normalization**, **Step‑Level Experience Augmented RL** (SLEA‑RL) 等。 |
| **隐私与联邦学习** | ⑳、⑳1、⑳2、⑳5、⑳6、⑳7 | **QuantFL**, **Meta‑BayFL**, **ARES**, **FedDistRL**, **RAMP**, **Tula** 等在通信、能耗、攻击防御方面的系统性进展。 |
| **可解释/解释性与结构分析** | ⑲4、⑲5、⑲6、⑲7、⑲8、⑲9 | **ULCMOD**, **Gradient‑Sink / Attention‑Sink**, **Weight‑Clustering**, **Fundamental Limits of Sparsification**, **FoMo‑X** 等。 |
| **科学计算与物理驱动生成** | ⑲0、⑲1、⑲2、⑲4、⑲6、⑲9、⑲0、⑲1 | **GMFlow**, **AirDDE**, **MaxViT‑based permeability**, **SymPINN**, **Full‑waveform Diffusion Inversion**, **RHYME‑XT**, **Ground‑Motion Flow** 等。 |
| **多轮 LLM 对齐 & 安全** | ⑲5、⑲6、⑲7、⑲8、⑲9 | **SaFeR‑Steer**, **VC‑Soup**, **BlindTrade**, **Detection‑is‑Cheap**, **Dynamic Constraints** 等新框架。 |

> **总体趋势**：  
> 1. **跨模态/专业化大模型** 正从通用 VLM/PLM 向 **任务‑特定调节**（如医疗、蛋白质、 ECG）迁移；“modality gap” 被视作可调超参数而非必须最小化。  
> 2. **压缩‑感知学习** 越来越强调 **双重敏感度**（数值 + 结构）与 **层级/局部稀疏**，并通过 **权重排序、激活聚类、混合精度** 直接面向硬件（GPU/CPU/Edge）部署。  
> 3. **扩散/流生成** 正从离散置换（Soft‑Rank Diffusion）扩展到 **连续流匹配**（Flow Matching Policy Opt., GMFlow），并在 **物理模拟、机器人、时序生成** 中实现 **10⁴‑级加速**。  
> 4. **因果与反事实** 研究从 **概率图模型** 转向 **代数拓扑**（Sheaf‑Causal, Causal Uncertainty Principle），提供 **计量学可解释性** 与 **拓扑层面的不可达性** 理论。  
> 5. **RLHF 与 RL 采样** 的 **信息‑导向探索**（信息导向探索、信息‑正向强化）与 **元学习** 结合，大幅降低标注成本（10×–1000×）。  
> 6. **隐私‑联邦** 与 **攻击防御** 同时探索 **激活‑层级泄露**（ARES）和 **分布式分位数 critic**（FedDistRL）等新型威胁模型。  
> 7. **可解释性** 研究聚焦 **模块化解耦、注意力梯度池化、权重相对排序**，提出 **可解释性崩溃的下限** 与 **解释信号的轻量化**（FoMo‑X）。  
> 8. **科学机器学习** 趋向 **物理约束、对称性约简、端到端高效采样**（SymPINN, MaxViT‑permeability, GMFlow），实现 **大规模场景**（九百万网格点）即时合成。  
> 9. **多轮对话安全** 逐步从 **“检测‑拒绝”** 向 **“检测‑路由‑生成”** 迁移，加入 **动态约束、实时经验检索** 与 **价值一致性融合**（VC‑Soup）。  

---

## 2️⃣ 跨模态·医学/生物专用模型

| 编号 | 题目 | 核心贡献 | 方法细节 | 任务/数据 | 关键发现 |
|------|------|----------|----------|-----------|-----------|
| ① | **On the Cone Effect and Modality Gap in Medical Vision‑Language Embeddings** | 把 *modality gap* 视为可调参数 λ；提出 **轻量后置机制**（冻结预训练 VLM，单超参控制跨模态分离）。 | 在 CLIP、SigLIP、BioMedCLIP、MedSigLIP 上保持编码器冻结，使用 λ 调整 *cross‑modal distance*；对下游监督多模态任务不需重新训练。 | 多种医疗数据集（X‑ray、CT、报告）与自然图像数据集。 | 医疗数据对 gap 敏感度最高；完全压缩 gap 并非最优，**中等分离** 常带来最好性能。 |
| ③ | **Pathology‑Aware Multi‑View Contrastive Learning for Patient‑Independent ECG Reconstruction** | 引入 **病理感知多视图对比学习**，在潜空间加入 **病理流形** 并通过监督对比对齐来滤除解剖噪声。 | 高保真时域波形 + 病理嵌入 → 对比损失最大化潜空间与临床标签的互信息；使用 **PTB‑XL** 进行 12‑lead → 3‑lead 重建。 | 12‑lead ECG 重建（patient‑independent） | RMSE 相比最优基线下降约 **76%**；跨数据集（PTB Diagnostic）表现同样优异，证明对硬件可移植性有重要价值。 |
| ② | **Binary Latent Protein Fitness Landscapes for Quantum Annealing Optimization** | 将 **蛋白序列** 编码至 **二进制潜空间**，构建 **QUBO** 表达式以供 **模拟退火 / 遗传算法** 以及未来 **量子退火** 使用。 | 使用预训练 **protein language model**（如 ESM‑2）产生连续嵌入 → 简单 binarization → QUBO 近似。实验包括 **ProteinGym** 基准。 | 蛋白适应度预测、变体搜索 | 二进制潜空间在高维时对 **进化搜索** 更友好；在最强配置下，找到的序列其最近邻均位于训练分布的 top‑fraction。提供 **ML ↔ 组合优化** 的桥梁。 |
| ④ | **Variational Rectification Inference for Learning with Noisy Labels** | 用 **层级贝叶斯** 将 **校正向量** 视为潜变量，采用 **变分推断** 在元学习框架中学习 **随机校正**。 | 两层网络：Meta‑Network 估计后验（amortized），Prior‑Network 生成先验；在 **bi‑level** 优化中对**open‑set** 噪声稳健。 | 各类公开噪声数据集（CIFAR‑10N、WebVision） | 与现有基于 Re‑weight 或 Loss‑Rectify 方法相比，在 **Open‑Set 噪声** 环境下显著提升 **泛化**；理论上可避免 **Dirac‑delta collapse**。 |
| ⑤ | **Classifier Pooling for Modern Ordinal Classification** | 提出 **模型不可知的 Ordinal Pooling**，能把任何 **非序数分类器** 转化为序数预测器；并提供 **Python 包**。 | 对多个基分类器的 logits 进行 **monotonic池化**（如累计链接函数）实现序数约束；在小样本、多类别情形下表现更佳。 | 医疗风险分级、信用评级等公共序数数据集 | 在数据量小或类别多时，平均 **提升 3–8%** 的指标（准确率、MAE）且训练成本不变。 |

**趋势解读**  
- **医学 VLM** 正在从“尽量消除模态差距”转向“**把差距当作调节手段**”。  
- **跨模态对比学习** 通过加入 **病理/临床标签** （③）显著提升 **鲁棒性、跨患者迁移**。  
- **量子/组合优化** 在 **蛋白质工程** 中的潜在应用已经从概念验证走向 **实测基准**（②），表明 **离散潜空间 + QUBO** 已具备可扩展性。  

---

## 3️⃣ 高效模型压缩、混合精度与量化

| 编号 | 题目 | 关键技术 | 关注维度 | 实验亮点 |
|------|------|----------|----------|----------|
| ⑧ | **Beyond Outliers: A Data‑Free Layer‑wise Mixed‑Precision Quantization …** | **NSDS**：数值 + 结构双敏感度；层级分解 → **MAD‑Sigmoid** + **Soft‑OR** 聚合。 | **不使用任何校准数据**；对每层内部 **操作角色** 进行细粒度敏感度评估。 | 在 **ResNet‑50、ViT‑B/16** 等模型上，压缩到 **3‑4bit** 层仍保持 **<1%** 的 Top‑1 下降。 |
| ⑨ | **Variational Kernel Design for Internal Noise** | 提出 **Gaussian Chaos Noise (GCh)** 通过 **Dirichlet Laplacian** 生成的 **Gaussian Green kernel**；对 **dropout/硬掩码** 进行几何分析。 | 侧重 **内部噪声的几何兼容性**，提供 **margin‑sensitive ranking stability** 理论。 | 在 **ImageNet / ImageNet‑C** 上 GCh 改善 **校准度** 与 **NLL**，同时保持竞争性 **精准度**。 |
| ⑭ | **RAMP: Reinforcement Adaptive Mixed Precision Quantization** | 使用 **Soft Actor‑Critic** 训练 per‑layer bit‑width 策略；**Scale‑Folding** 迁移激活 outlier 至权重；**Quality‑Prioritized Reward**。 | **Zero‑shot** 跨模型迁移（同一策略可直接用于 Llama‑2‑13B、Mistral‑7B）。 | 在 **Llama‑2‑7B** 达 **3.68 GB**（≈3.65 bit）时 **perplexity 5.54**，比 **AWQ 4‑bit** 改进 **≈6%** 大小、**≈1‑3%** 质量。 |
|
