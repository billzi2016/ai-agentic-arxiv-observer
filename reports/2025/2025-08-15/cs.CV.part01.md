# 2025-08-15 · cs.CV · Part 1/1

> 论文数：76 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑08‑15 cs.CV 每日研究动态报告**  
（共 76 篇论文，全文基于摘要，未作任何捏造）

---

## 1️⃣ 本日热点概览

| 热点方向 | 受关注程度（稿件数量） | 主要技术趋势 |
|----------|----------------------|--------------|
| **图像/视频恢复与去噪** | 7 篇（1, 4, 37, 57, 58, 60, 62） | ‑ 双向/桥接扩散模型（Bidirectional Diffusion、Brownian Bridge）<br>‑ 只用少量采样步数实现高效去雾或降噪<br>‑ 将生成模型噪声视作可学习的“好噪声”(NoOp) <br>‑ 通过显式时空分块提升视频去噪与恢复质量 |
| **跨模态/多模态推理** | 12 篇 | ‑ 对比学习 + 多尺度图像‑文本对齐（2）<br>‑ 大语言模型（LLM）驱动的视觉对话与任务指导（11）<br>‑ 视觉‑语言模型（VLM）在逻辑推理、偏见检测、知识蒸馏等方面的局限与改进（17, 25, 27, 31, 63）<br>‑ 使用 Vision Foundation Model（VFM）增强检测、对齐与伪标签（5, 12, 32, 40） |
| **生成式 AI 与布局/故事驱动** | 6 篇 | ‑ Layout‑aware Diffusion 生成教育插图（3）<br>‑ 电影级转场视频生成（48）<br>‑ 跨模态人像动画的多维偏好优化（15）<br>‑ 面部年龄编辑的精细控制（22）<br>‑ 3D 场景编辑一致性（62）<br>‑ LoRA 多技能组合的无训练实现（64） |
| **开放词汇/稠密感知** | 5 篇 | ‑ DeCLIP 通过 content / context 解耦提升 CLIP 在目标检测、分割等稠密任务的表现（16）<br>‑ 采用 Vision‑Foundation‑Model 做多层特征对齐的源‑Free 检测（5）<br>‑ 3D 点云跨域几何学习（18）<br>‑ 多尺度特征蒸馏用于增量检测（29） |
| **三维感知与跟踪** | 9 篇 | ‑ 单目 3D 检测的相机高度鲁棒化（10）<br>‑ 动态场景 Cue‑Consistency 跟踪（26）<br>‑ 基于 2D‑Gaussian Splatting 的视频 tokenization（9）<br>‑ 3D 重建融合相机/深度先验（36）<br>‑ 3D 多目标跟踪的几何 cue 对齐（26）<br>‑ 3D 编辑残余评估基准（41） |
| **医学/生物图像分析** | 8 篇 | ‑ 半监督去雾模型用于医学显微图像（4）<br>‑ 细胞分割的无标签自适应（38）<br>‑ 视网膜光盘/杯分割（33）<br>‑ 胎儿/组织重建的端摄像头位姿估计（21）<br>‑ 牙颌硬组织通用重建（68）<br>‑ 超声-CT 多模态眼科诊断融合（67）<br>‑ 高效医学图像分类（56）<br>‑ 脑血管/肺部异常检测（58） |
| **模型训练/微调新范式** | 10 篇 | ‑ 整体微调 + LoRA 适配器（8, 35）<br>‑ Reinforcement Learning 与 Group‑Relative‑Policy‑Optimization（GRPO）在多模态推理中的使用（12, 32, 57, 66）<br>‑ 整体对话生成与 CoT 促进的 VLM 训练（42, 63）<br>‑ 多阶段强化学习和奖励引导的生成（15, 40, 52）<br>‑ 轻量级的自监督遮蔽技术提升解释性（53） |
| **数据/基准建设** | 6 篇 | ‑ 供应链透明的构建大规模任务对话数据集 HowToDIV（11）<br>‑ 航拍遥感大规模公开数据集与评测（47）<br>‑ 跨模态对话、属性抽取、视频 AVE 基准（70）<br>‑ 逻辑推理基准 LogicBench（25）<br>‑ 人体姿态蒸馏的两阶段框架（13）<br>‑ 计量偏见合成框架 GANDiff FR（28） |

> **总体趋势**：从“**单一视觉任务**”向**跨模态、跨域、生成+推理的联合系统**迁移；**对抗噪声/噪声学习**成为提升扩散分类/生成鲁棒性的关键；**大模型（VFM/LLM）**在**少量标注、源‑Free/无标签学习**中的教师或评估作用日益重要；**细粒度可解释性与公平性评估**（性别偏见、逻辑盲点）进入主流关注。

---

## 2️⃣ 细分方向深度分析

### 2.1 图像/视频恢复与去噪（7 篇）

| 论文 | 核心贡献 | 方法亮点 | 适用场景 |
|------|----------|----------|----------|
| **[1] Residual‑based Efficient Bidirectional Diffusion Model for Image Dehazing and Haze Generation** | 首次在单一模型中实现去雾 ↔ 雾生成双向转换。 | 双马尔可夫链 + 残差驱动的条件扩散；统一 **patch‑level** Score Function，15 步采样即可完成大小无关的转换。 | 实际工程中需要既能去雾又能合成雾的图像增强/渲染。 |
| **[4] Semi‑supervised Image Dehazing via Expectation‑Maximization and Bidirectional Brownian Bridge Diffusion Models** | 通过 EM 将配对分布拆解为两个条件分布，并用 **Brownian Bridge Diffusion** 捕获结构相关性。 | 引入 **Residual Difference Convolution (RDC)** 捕获梯度级细节；两阶段训练利用海量无配对数据。 | 对厚雾、真实场景缺少配对数据的去雾任务。 |
| **[37] RMFAT: Recurrent Multi‑scale Feature Atmospheric Turbulence Mitigator** | 只用两帧即可实现大气湍流视频恢复，极大降低时空窗口规模。 | 递归框架 + 多尺度特征 + 双向空间‑时间扭曲模块；推理速度提升 4×，SSIM 增益 ≈ 9%。 | 实时天文、监控、无人机图像的湍流抑制。 |
| **[57] Reinforcing Video Reasoning Segmentation to Think Before It Segments** | 将 **GRPO + CoT** 融入视频分割推理，显式强化时空推理链。 | 预训练 CoT‑SFT → GRPO 强化探索；奖励兼顾空间对齐与时间一致性。 | 视频目标分割、交互式编辑。 |
| **[58] Training‑Free Anomaly Generation via Dual‑Attention Enhancement in Diffusion Model** | 在 Stable Diffusion 基础上 **无训练** 产生局部异常，兼顾真实感与完整性。 | **Cross‑Attention Enhancement** 强化掩码对应区域 ↔ 文本；**Self‑Attention Enhancement** 保持整体纹理一致。 | 工业检测数据增广、异常检测模型的增强。 |
| **[60] Causality Matters: How Temporal Information Emerges in Video Language Models** | 系统分析 **PE** 与 **因果注意力** 在 VideoLM 中的时间信息形成机制。 | 发现时间信息通过跨帧注意力逐层累积；提出 **Staged Cross‑Modal Attention** 与 **Temporal Exit** 提升效率。 | VideoLM 设计、时序理解任务。 |
| **[62] CoreEditor: Correspondence‑constrained Diffusion for Consistent 3D Editing** | 通过 **Correspondence‑constrained Attention** 保证多视图 3D 文本编辑的一致性。 | 融合几何对应与语义相似度；提供 **Selective Editing** 交互。 | 多视角 3D 场景或模型的文本驱动编辑。 |

**共性**：利用 **扩散模型的噪声估计** 进行条件控制；**双向/桥接** 的思想让模型既可**正向生成**也可**逆向恢复**。  
**差异**：① 1/4 侧重 **图像** 去雾，使用 **残差 / Brownian Bridge**；② 37、57、60 强调 **时空** 推理；③ 58、62 则把 **生成** 用于 **异常合成** 或 **3D 编辑**，实现**高保真**且 **无额外训练**。

---

### 2.2 跨模态信息抽取与谣言检测（2 篇）

| 论文 | 贡献 | 关键技术 |
|------|------|----------|
| **[2] A Cross‑Modal Rumor Detection Scheme via Contrastive Learning by Exploring Text and Image internal Correlations** | 首次利用 **多尺度图像‑文本内部关联** 进行谣言检测。 | **SCLIP** 编码器做跨模态对比预训练；**Cross‑Modal Multi‑Scale Alignment** 通过信息瓶颈与互信息最大化挑选相关图像块；**Scale‑aware Fusion** 赋权不同尺度特征。 |
| **[31] Semantically Guided Adversarial Testing of Vision Models Using Language Models** | 用 **LLM/CLIP** 评估对手攻击的目标标签选择，提升可解释性与可复现性。 | 采用 **BERT、TinyLLAMA、CLIP** 计算语义相似度，产生 **best‑/worst‑case** 攻击标签；对比 WordNet 等静态词库。 |

**共性**：都把 **语言模型的语义表示** 引入视觉任务的 **标签/特征对齐**，提升跨模态鲁棒性。  
**亮点**：2 通过 **多尺度对齐** 捕捉细粒度图文对应；31 把 **语言模型** 变为 **攻击目标生成器**，为对抗评估提供新范式。

---

### 2.3 生成式 AI 与布局/故事驱动（6 篇）

| 论文 | 任务 | 创新点 |
|------|------|--------|
| **[3] LEARN: A Story‑Driven Layout‑to‑Image Generation Framework for STEM Instruction** | 为 STEM 教材自动绘制 **情节‑驱动、布局感知** 插图。 | 构建 **BookCover** 数据集的 **Narrative Layout**；布局条件 + 对比视觉‑语义训练；结合 Bloom’s Taxonomy 与 Cognitive Load Theory。 |
| **[15] FantasyTalking2: Timestep‑Layer Adaptive Preference Optimization for Audio‑Driven Portrait Animation** | 音频驱动人像动画 + 多维人类偏好对齐。 | **Talking‑Critic** 评估多维偏好；**TLPO** 将偏好拆解为时间‑层专家模块，防止冲突。 |
| **[22] TimeMachine: Fine‑Grained Facial Age Editing with Identity Preservation** | 精细化面部年龄编辑。 | **Multi‑Cross Attention** 明确分离年龄/身份特征；**Age Classifier Guidance** 在潜空间直接预测年龄；大规模 **HFFA** 数据集。 |
| **[48] CineTrans: Learning to Generate Videos with Cinematic Transitions via Masked Diffusion Models** | 生成 **多镜头** 电影级转场视频。 | **Cine250K** 数据集；利用 **Attention‑Map ↔ Shot‑Boundary** 关系设计 **Mask‑Control**；提出转场、时序、一致性专属评估指标。 |
| **[64] LoRAtorio: An intrinsic approach to LoRA Skill Composition** | **无训练** 合成多 LoRA 技能的图片生成。 | 通过 **噪声相似度** 自动加权不同 LoRA 输出；改进 **Classifier‑Free Guidance** 融合基模型无条件得分。 |
| **[70] VideoAVE: A Multi‑Attribute Video‑to‑Text Attribute Value Extraction Dataset and Benchmark Models** | 视频电商属性值抽取（AV​E）。 | **CLIP‑MoE** 过滤低匹配度样本；构建 **224k** 训练 + **25k** 测试；评估多模态 VLM 在 **属性‑值** 预测上的表现。 |

**共性**：围绕 **“布局/结构+语义”** 或 **“多维偏好”** 两大主题，用 **扩散模型** 或 **LoRA** 实现 **细粒度控制**。  
**差异**：3 与 48 关注 **时间线/故事**（静态插图 vs 视频转场）；15/22 关注 **细节一致性**（口型、身份保
