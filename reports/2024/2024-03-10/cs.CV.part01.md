# 2024-03-10 · cs.CV · Part 1/1

> 论文数：51 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑03‑10 计算机视觉（cs.CV）每日研究动态报告  

报告撰写原则  

* 完全基于各篇摘要，未出现的信息不做推断。  
* 保留所有专有名词、模型/数据集/方法的英文原词。  
* 采用中文进行科普式解释，使非专业读者也能把握核心贡献。  
* 结构化呈现：**热点方向 → 代表性工作 → 新颖方法 → 值得关注的趋势**，每一部分均展开阐述，避免“一句话概括”。  

---

## 一、热点研究方向（从 51 篇论文中梳理出的主流主题）

| 序号 | 方向 | 代表性论文（摘要标题） | 关键技术关键词 |
|------|------|------------------------|----------------|
| 1 | **视觉‑语言模型（VLM）适配、测试时 Prompt 学习** | 2‑TT‑DNA、18‑InCPL、21‑RESTORE、45‑SCL‑RHE、24‑DSCL | test‑time distribution learning、in‑context prompt、feature‑shift consistency、对标注错误的鲁棒对比学习 |
| 2 | **扩散模型的跨任务迁移与高效生成** | 8‑GenPercept、11‑VidProM、20‑MACE、42‑FastVideoEdit、51‑WorldGPT、29‑DiffuMatting、30‑TCDiff、34‑S‑DyRF、27‑Platypose | 一步/多步 fine‑tuning、概念擦除、文本‑视频大规模提示库、Consistency Model、轨迹可控扩散、时空样式迁移 |
| 3 | **知识蒸馏与模型压缩** | 4‑BRCD、7‑Decision‑Tree‑Distill、35‑V_kD、31‑Transformer‑based depth (自监督) | 对比蒸馏+位屏蔽、特征图转决策树、正交投影＋任务归一化、跨模态特征对齐 |
| 4 | **数据压缩、蒸馏与少样本学习** | 5‑MDC、9‑mi‑MLP、31‑Self‑supervised depth、32‑Mipha、33‑SuPRA | 多尺寸数据凝练、输入全层注入、Transformer‑based 动态深度预测、少量参数的多模态小语言模型、联合相位识别‑预测 |
| 5 | **三维感知与 LiDAR/点云** | 10‑QAF2D、17‑PSS‑BA、28‑Shift‑SSD、34‑S‑DyRF、31‑Depth‑Prediction‑AD | 2D‑引导 3D query、逐步空间平滑、跨簇位移、动态 Neural Radiance Field、时空自监督深度 |
| 6 | **视频时序建模与增量学习** | 12‑TCA、19‑ClickVOS、25‑GlanceVAD、37‑RST (Spike), 38‑BlazeBVD | 生成式动作回放、单点交互分割、glance 标注、连续脉冲变换、直方图辅助去闪烁 |
| 7 | **医学影像、合成数据与公平性** | 6‑In‑Vehicle facial attrs、13‑DNE、23‑Medical‑DataHub、41‑STAGD (轨迹异常) | 合成驱动的多任务面部属性、噪声编辑去偏、全链路数据平台、空间‑时间异常检测 |
| 8 | **纹理/无纹理目标的特征设计** | 1‑RCT‑Plus CBIR、14‑Edge‑based textureless | 冗余等高线变换、边缘特征+RGB 融合 |
| 9 | **长尾与类别不平衡的对比学习** | 24‑DSCL、22‑BSDA、45‑SCL‑RHE | 正负样本解耦、贝叶斯语义增强、对标签错误的鲁棒对比 |
| 10 | **跨模态融合与注意力创新** | 15‑CLEAR、50‑FOAA、47‑SSP+Hyperbolic distance | Cross‑Transformer+语言模型、外积算子注意力、会话专属提示+双曲距离 |
| 11 | **特殊感知任务的专用方法** | 40‑PKINet (遥感检测)、43‑UNICORN (超声 Nakagami)、46‑TICOD (图像描述+检测) | 多尺度卷积+上下文锚、分数匹配估计、统一 Transformer 多任务 |

> **科普小结**：当前计算机视觉的研究正围绕 **“把大模型搬到具体任务上、让模型更轻、更快、更公平”** 三个核心需求展开。视觉‑语言模型通过 **测试时 Prompt / Feature‑Shift** 进行高效适配；扩散模型被 **“一步 fine‑tune、概念擦除、文本‑视频提示库”** 的方式迁移至密集感知、视频生成等多样任务；而 **知识蒸馏、位屏蔽、正交投影** 等技术为 **模型压缩** 提供了新思路。与此同时，**数据凝练、少样本学习、增量 replay** 为 **端侧（on‑device）** 与 **持续学习** 场景奠定基础。  

---

## 二、代表性工作细分解读  

下面按照热点方向，对每篇论文的 **核心贡献、方法要点、实验对象/数据集、可能的应用场景** 进行逐一阐述（已按方向分组，便于比较）。  

### 1. 视觉‑语言模型适配与 Prompt 学习  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 任务场景 & 实验 |
|------|----------|----------|----------|----------------|
| **2** | **Test‑time Distribution Learning Adapter for Cross‑modal Visual Reasoning (TT‑DNA)** | 首次在 **测试时** 通过 **高斯分布估计** 来捕获 few‑shot 支持图片的视觉特征，以 **余弦相似度** 直接映射到 CLIP 的原始预测上。 | - 只在推理阶段无需重新训练 CLIP。<br>- 采用残差连接融合两类预测。 | 人体‑物体交互视觉推理，实验显示显著超越 SOTA。 |
| **18** | **In‑context Prompt Learning for Test‑time Vision Recognition with Frozen Vision‑language Model** | 借鉴 NLP 的 **in‑context learning**，将少量标记样本作为 “上下文” 供 CLIP 在 **测试时** 调整视觉 Prompt。 | - 语言‑to‑vision 翻译器构造 textual prior。<br>- 循环学习实现视觉‑文本 Prompt 的协同优化。 | 零样本图像分类、跨域任务，取得 SOTA。 |
| **21** | **RESTORE: Towards Feature Shift for Vision‑Language Prompt Learning** | 揭示单模态 Prompt 会导致 **feature misalignment**，提出 **feature‑shift consistency** 与 **surgery block**（双塔 Feed‑forward Adapter）约束跨模态特征同步变化。 | - 通过显式度量 “feature shift” 来正则化；<br>- 采用双模态 adapters 防止 shortcut hacking。 | 15 个下游任务的评测表明在不牺牲对齐的前提下提升性能。 |
| **45** | **Understanding and Mitigating Human‑Labelling Errors in Supervised Contrastive Learning** | 首次分析 **真实标注错误** 对 **Supervised Contrastive Learning (SCL)** 的危害，提出 **SCL‑RHE** 对此类低噪声错误具备鲁棒性。 | - 将错误样本视作 **false‑positive**，在对比学习中加入额外的正则项。 | 在 ImageNet、CIFAR 等多数据集上均提升表示学习质量。 |
| **24** | **Decoupled Contrastive Learning for Long‑Tailed Recognition (DSCL)** | 对 SCL 的 **正样本** 进行 **解耦**（数据增强 vs 同类样本），并用 **Patch‑based Self‑Distillation** 将 head 类知识迁移至 tail 类。 | - 通过 patch 共享视觉模式缓解长尾数据缺失。 | 在 ImageNet‑LT 等长尾基准上取得 57.7% top‑1，进一步与集成提升至 59.7%。 |

> **共同点**：均围绕 **“在保持 CLIP/其他 VLM 预训练特征不被破坏的前提下，实现高效、少数据的任务适配”**。  
> **差异**：TT‑DNA 侧重 **分布建模** 与 **残差合并**；InCPL 引入 **语言‑视觉跨模态上下文**；RESTORE 强调 **跨模态对齐**；DSCL 与 SCL‑RHE 专注 **对比学习本身的鲁棒性**，而非 VLM。  

### 2. 扩散模型的跨任务迁移与高效生成  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 任务/数据 |
|------|----------|----------|----------|-----------|
| **8** | **What Matters When Repurposing Diffusion Models for General Dense Perception Tasks?** | 系统性剖析 **文本‑到‑图像（T2I）扩散模型** 在 **密集感知**（深度、法线、分割、抠图）迁移时的关键因素。 | - 发现 **高质量微调数据** 最关键。<br>- 提出 **GenPercept**：仅用 **一次性 deterministic fine‑tune**（不再多步随机采样）。 | 在多个密集视觉任务上实现更快、同等或更好效果。 |
| **11** | **VidProM: A Million‑scale Real Prompt‑Gallery Dataset for Text‑to‑Video Diffusion Models** | 首个 **真实用户文本‑视频 Prompt** 大规模数据集（1.67M Prompt + 6.69M 生成视频），填补 Text‑to‑Video 领域缺少 Prompt 数据的空白。 | - 详细阐述数据收集与清洗流程。<br>- 对比 DiffusionDB 说明 **Prompt 多样性** 与 **视频内容** 的差异。 | 为 Prompt Engineering、视频生成效率、版权检测等提供基准。 |
| **20** | **MACE: Mass Concept Erasure in Diffusion Models** | 将 **概念擦除（concept erasure）** 扩展至 **上百概念**，实现 **通用性 vs 特异性** 的平衡。 | - 闭式 **cross‑attention refinement** + LoRA 微调。<br>- 多 LoRA 并行且无互相干扰。 | 在对象、名人、显式内容、艺术风格四类任务上均显著优于现有方法。 |
| **42** | **FastVideoEdit: Leveraging Consistency Models for Efficient Text‑to‑Video Editing** | 首次将 **Consistency Model（CM）** 的 **自洽性质** 用于 **零-shot 视频编辑**，省去传统 Diffusion 的 **逆向推理** 与 **多步采样**。 | - 只需少数采样步即可实现 **source→target** 直接映射。<br>- 特殊方差调度保证编辑质量与时间一致性。 | 在编辑速度、时序一致性、文本‑视频对齐三项指标上实现 SOTA。 |
| **51** | **WorldGPT: A Sora‑Inspired Video AI Agent as Rich World Models from Text and Image Inputs** | 通过 **ChatGPT‑驱动的 Prompt Enhancer** 与 **关键帧‑驱动的扩散**，构建 **文本‑图像‑视频** 的 **世界模型**，实现更
