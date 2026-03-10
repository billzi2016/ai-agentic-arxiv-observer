# 2026-03-08 · cs.CV · Part 1/1

> 论文数：76 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑03‑08 cs.CV 当日研究动态报告**  
（共 76 篇论文，全部基于原始摘要撰写，未添加任何假设信息）

---

## Ⅰ 热点概览  

| 方向 | 关键议题 | 代表性工作 | 近期趋势 |
|------|----------|------------|----------|
| **多模态视觉‑语言大模型（VLM/MLLM）** | 歧义理解、策略化答复、文案质量、医学/牙科专用、生成安全、鲁棒性、持续自我进化 | AQuA、VIVECaption、Prompt‑Based Caption for Dental Images、DocCogito、Med‑Evo、Overthinking、SC​I、PureCC、OrdinalBench | ① 从“答案”向“策略”迁移（AQuA） ② 系统化评价指标与数据集（VIVECaption） ③ 针对特定领域构建细粒度数据（牙科、文档） ④ 自监督/强化学习驱动的测试时自进化（Med‑Evo） ⑤ 对抗/安全评估（StructAttack、Overthinking） |
| **可解释医学影像与诊断** | 概念瓶颈模型、形状生成、治疗决策、跨模态推理 | Interpretable Aneurysm Classification (3D‑CBM)、High‑Fidelity Medical Shape Generation、Brain‑WM、Med‑Evo、MedQ‑Deg | 将**解释性约束**（概念瓶颈、语言引导）直接嵌入模型内部，实现“可解释即可用”。|
| **图像/视频恢复与去噪** | 通用图像恢复、Snapshot Compressive Imaging、光谱‑时序去噪、反射建模 | UnSCAR、RobustSCI、RobustSCI‑C、Ref‑DGS、RobustCFormer、RobustCFormer‑C | 多专家/混合专家结构、**任务‑适配的子网络**成为处理多种退化的关键；从“重建”向“恢复”(恢复真实场景)转向。|
| **3D 重建、检测与跨视角推理** | 单图像动物/人体重建、GPU‑efficient 3D GS、跨模态传感融合、鲁棒检测、尺度恢复 | DogWeave、ReconDrive、RayD3D、Multi‑Modal Decouple‑and‑Recouple、SIGMAE、Scale‑Aware UAV‑to‑Satellite、4DRC‑OCC、SiamGM | **混合高效表示**（Gaussian Splatting + MoE）与**自适应尺度/多模态解耦**成为提升真实场景鲁棒性的主流手段。|
| **小样本/持续学习 & 检索** | 增量汉字、跨域检索、跨模态对齐、概念检索 | AMR‑CCR、EvolveReason、PARSE、GLASS、ThingiPrint、DocCogito、Embedding‑Driven Talking‑Head（EmbedTalk） | 通过**模块化检索/字典**或 **视觉‑语言空间对齐** 实现 **零/少样本分类** 与 **增量扩展**。 |
| **轻量化与高效推理** | 超轻点云网络、快速点云采样、低功耗 Glottis 检测、实时轨迹追踪 | SLNet、Fast Attention‑Based LiDAR Simplification、Mobile GlottisNet、SiamGM、HybridStitch | **非参数嵌入 + 极小 MLP**、**注意力‑驱动采样** 成为在资源受限设备上保持精度的首选。 |
| **扩散/生成模型的加速与控制** | 文本‑条件定制、分离式语义先验、少步强化学习、模型拼接 | DTPSR、EVLF、PureCC、TDM‑R1、HybridStitch、UNet‑Free Dataset Distillation（EVLF）、Early Vision‑Language Fusion（EVLF） | **多分支/分层先验**、**跨模态早期融合**、**置信度‑驱动的模型拼接**在保持高保真度的同时显著降低算力。 |
| **机器人/强化学习** | 视觉‑语言代理、对抗域、对称探索、动作一致性 | QdaVPR、AndroidWorld‑Generalization、DreamSAC、MWM | **对抗域不变学习** 与 **对称/守恒探索** 成为提升跨域泛化与物理推理的核心。 |
| **空间‑几何推理与跨视图** | UAV↔卫星定位、正交视图推理、部件层次关系、空间智能数据集 | Scale‑Aware UAV‑to‑Satellite、3ViewSense、PARSE、Holi‑Spatial、GLASS | **几何先验+语义嵌入** 的双向耦合在解决尺度、视角及部件交互时表现出 **显著提升**。|
| **产业化、数据合成与评估** | 合成托盘检测、3D‑打印对象、文档形状对应、农作物生物量、基于合成的训练 | ThingiPrint、Synthetic Baggage‑Trolley、OrdianlBench、FusionRegister、Pasture‑Biomass (Fusion Complexity Inversion) | **高保真合成管线 + 系统化评估** 正在快速填补真实标注的缺口，促进 AI 在制造、物流、农业等垂直领域的落地。|

---

## Ⅱ 细分方向深度解读  

### 1️⃣ 多模态视觉‑语言大模型（VLM/MLLM）  

| 编号 | 题目 | 方法亮点 | 任务/实验 | 关键发现 |
|------|------|-----------|-----------|----------|
| 1 | **AQuA: Toward Strategic Response Generation for Ambiguous Visual Questions** | 首次构建**四层模糊度划分**并标注**最佳响应策略**；在 AQuA 数据集上微调 VLM，实现 **直接回答 / 推断意图 / 列举可能 / 请求澄清** 四种策略的自适应切换。 | VQA（含歧义） | 大多数公开 VLM 只能给出**过度自信**的单一答案；AQuA‑微调后显著提升策略匹配率。 |
| 3 | **VIVECaption: A Split Approach to Caption Quality Improvement** | 提出了 **通用 vs. 实例‑特定** 两类评价指标的完整taxonomy；采用 **金标准数据集构建 + 上下文对齐 + SFT** 双向调优。 | 图像/视频标题生成 | 通过细粒度对齐和微调字符检测模型，可显著提升 **图像‑标题一致性**，并为“vegan”数据（非版权）提供生成路径。 |
| 4 | **Prompt‑Based Caption Generation for Single‑Tooth Dental Images Using Vision‑Language Models** | 首次聚焦 **单牙图像**，构造 **引导式 Prompt**，利用 VLM 生成牙齿结构、疾病评分等细粒度描述。 | 牙科图像描述 | 结果表明 **Prompt** 能显著提升生成文本在视觉细节上的锚定度。 |
| 22 | **DocCogito: Aligning Layout Cognition and Step‑Level Grounded Reasoning for Document Understanding** | 融合 **全局布局塔**（layout prior tokens）与 **视觉‑语义链 (VSC)**，并引入 **GRPO、硬‑软奖励** 进行细粒度、基于证据的推理。 | 文档 QA（六大基准） | 在四个基准上实现 SOTA，尤其在**跨域布局**上表现稳定。 |
| 25 | **EvolveReason: Self‑Evolving Reasoning Paradigm for Explainable Deepfake Facial Image Identification** | 构建 **CoT‑Face** 链式思维数据集，使用 **强化学习自演化** 优化解释文本。 | Deepfake 检测（解释） | 在保持最前沿检测精度的同时，显著提升解释的细节与可信度。 |
| 45 | **Overthinking Causes Hallucination: Tracing Confounder Propagation in Vision Language Models** | 通过对 **decoder 各层** 的注意力与熵分布进行分析，提出 **Overthinking Score** 捕捉“层间假设波动”。 | Hallucination 检测（MSCOCO / AMBER） | 该度量在两套基准上提升 F1 至 78.9% / 71.58%。 |
| 50 | **Scaling Test‑Time Robustness of Vision‑Language Models via Self‑Critical Inference Framework** | 采用 **多轮 Counterfactual 推理**（视觉‑语言扰动）并可动态增大轮数；同时提出 **DRBench** 进行模型‑特定鲁棒性评估。 | LVLM 鲁棒性 | 多轮推理显著提升在 DRBench 上的鲁棒得分，验证 **推理深度** 与 **鲁棒性** 成正相关。 |
| 33 | **PureCC: Pure Learning for Text‑to‑Image Concept Customization** | **双分支**（冻结 extractor + 可训练 flow）实现概念学习时对原模型的**完全保留**；引入 **自适应指导系数 λ\*** 动态平衡定制与保留。 | 概念定制（多概念、保持原功能） | 在保持原模型行为的同时，实现高保真概念注入，超越现有方法。 |
| 65 | **OrdinalBench: A Benchmark Dataset for Diagnosing Generalization Limits in Ordinal Number Understanding of Vision‑Language Models** | 设计 **N‑th 物体定位** 任务，覆盖 0‑300 规模、不同路径复杂度、对象数量；要求模型输出**步级推理轨迹**。 | VLM 序数推理 | 多款主流 VLM 在大序数及复杂路径上出现明显退化，提示 **序数推理** 仍是薄弱环节。 |
| 41 | **Models as Lego Builders: Assembling Malice from Benign Blocks via Semantic Blueprints** | 揭示 **结构化槽位填充** 的安全漏洞；提出 **StructAttack**（黑盒单查询 jailbreak），利用视觉提示（mind map、表格）隐蔽组合恶意语义。 | LVLM 安全性 | 实验证明在多模型上均可产生不受安全过滤的有害输出。 |
| 11 | **Med‑Evo: Test‑time Self‑evolution for Medical Multimodal Large Language Models** | **自演化**（Feature‑driven Pseudo‑Labeling + Hard‑Soft Reward）在 **无标签测试数据** 上进行 RL；在 SLAKE 数据集上提升 10.43% 准确率。 | 医疗 VQA | 在不增加标注成本的前提下，实现显著性能提升。 |
| 62 | **MedQ‑Deg: A Multidimensional Benchmark for Evaluating MLLMs Across Medical Image Quality Degradations** | 18 类降质、7 种模态、30 项能力维度的**全维度**评估；引入 **Calibration Shift** 衡量 confidence‑accuracy 差。 | 医疗 MLLM 稳健性 | 发现 **AI Dunning‑Kruger** 效应普遍，模型在严重降质下仍保持过高置信。 |

**趋势解读**  
- **从“答案”到“策略”**：AQuA 的响应策略化展示了 VLM 在面对模糊问题时的潜在路线；未来可能出现更多“交互式”VLM（如请求澄清）。  
- **对齐与解释的双向强化**：DocCogito、EvolveReason、PureCC 通过显式布局/链式推理或双分支训练实现 **可解释性不牺牲生成质量**。  
- **鲁棒性评估系统化**：SC​I、DRBench、OrdinalBench、MedQ‑Deg 等提供了 **任务‑级、尺度‑级、质量‑级** 的细分基准，预示未来会出现更细粒度的**自测/自适应**机制。  
- **安全/攻击视角**：StructAttack 与 Overthinking 分析提醒社区在 **安全审计** 与 **模型思维追踪** 上仍有大量工作。  

---

### 2️⃣ 可解释医学影像与诊断  

| 编号 | 题目 | 方法核心 | 数据/实验 | 关键成果 |
|------|------|-----------|-----------|----------|
| 2 | **Interpretable Aneurysm Classification via 3D Concept Bottleneck Models** | 3D‑CBM（ResNet‑34 / DenseNet‑121）→软瓶颈层映射到 **形态学+血流学概念**，联合 **诊断 focal loss + 概念 MSE**；5‑折交叉验证。 | CTA 体积 | 分类准确率 93.33%（ResNet）/91.43%（DenseNet），TTA‑8‑pass 平均 88.31%；概念解释直接对应临床指标。 |
| 24 | **High‑Fidelity Medical Shape Generation via Skeletal Latent Diffusion** | 采用 **骨架化模块** 产生全局结构，再通过 **形状潜空间扩散 + 隐式场解码** 获得高保真网格；构建 **MedSDF**（包含多解剖类）| 多类解剖体点云 + SDF | 重建/生成质量均优于现有方法，且计算更高效。 |
| 34 | **Brain‑WM: Brain Glioblastoma World Model** | **Y‑形 MoT**（两条Transformer）共享潜空间，实现 **治疗决策 + 未来 MRI 生成**；多时间点掩码对齐。 | 多中心 GBM 数据 | 治疗规划准确率 91.5%；FLAIR、T1CE、T2W SSIM 分别 0.8524/0.8581/0.8404。 |
| 11 | **Med‑Evo**（已在 VLM 部分列出） | **Feature‑driven Pseudo‑Labeling** + **Hard‑Soft Reward**，在三个 VQA 基准上提升
